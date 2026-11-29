"""순서 규칙과 멈춤 규칙을 작업 전 기록에 적용해 "이 방법으로 읽었다면 몇 번 호출하고 무엇이 남았을까"를 계산한다.
LLM도 임베딩 API도 부르지 않는다. 질문 임베딩은 results/pruning_question_embeddings.npz에 저장해 둔 것을 읽는다.

예)
  python pruning_method.py                                  # 표 세 개를 화면에 내고 문항별 결과를 CSV로 쓴다
  python pruning_method.py --wave 25 --window 15 --gain 0   # 멈춤 규칙의 값을 바꿔서 문항별 결과를 본다

규칙과 열의 뜻은 docs/pruning_method.md에 있다.

계산 방법
  순서 규칙     보고서마다 질문과의 유사도를 세 가지로 잰다. R: 보고서 본문의 임베딩, T: 그 커뮤니티에 속한 메일 조각
                가운데 가장 높은 것, E: 그 커뮤니티에 속한 엔티티 설명 가운데 가장 높은 것. 세 순위를
                1 / (60 + 순위)로 바꿔 더하고(RRF), 값이 큰 보고서부터 읽는다. 유사도가 같은 보고서는 같은 순위를
                받는다. 임베딩은 그래프를 만들 때 enron/output/lancedb에 저장된 것을 쓴다.
  묶음          graphrag와 같은 방식으로 만든다. 보고서를 순서대로 넣다가 12,000토큰을 넘으면 새 묶음을 시작한다.
  문장이 모이는 때  핵심 문장이 인용한 보고서([Data: Reports (...)])를 모두 읽었을 때 그 문장이 나온다고 가정한다.
                인용이 없거나 "+more"로 잘린 문장은 작업 전에 그 문장이 나온 묶음의 보고서를 모두 읽어야 나온다고 본다.
  reduce 입력   graphrag와 같은 규칙. 점수가 높은 문장부터 12,000토큰까지. 동점은 먼저 읽은 묶음의 문장이 앞이다.
  멈춤 규칙     W묶음씩 읽는다. 한 차례가 끝날 때마다 reduce 입력의 점수 합 G를 구하고, 가장 최근 m묶음을 읽는 동안
                G가 ε(비율) 넘게 늘지 않았으면 멈춘다. 핵심 문장이 하나도 없으면 2W묶음까지 읽고 멈춘다.
"""
from __future__ import annotations

import argparse
import csv
import itertools
import json
import math
import re
import sys
from pathlib import Path

import numpy as np
import pandas as pd
import tiktoken

HERE = Path(__file__).resolve().parent
DEFAULT_RUN = HERE / "results" / "20261127-211144_L2_before"
OUTPUT = HERE / "enron" / "output"
EMB_FILE = HERE / "results" / "pruning_question_embeddings.npz"

# graphrag global_search의 max_context_tokens(묶음 하나)와 data_max_tokens(reduce 입력) 기본값. 둘 다 12,000이다.
LIMIT = 12000
# graphrag 3.3.0은 두 한도를 모델의 LiteLLM 토크나이저로 센다. gpt-6-luna에서는 cl100k_base와 같다.
ENC = tiktoken.get_encoding("cl100k_base")
RRF_K = 60  # RRF에서 흔히 쓰는 값 (Cormack 외, 2009)

CITE = re.compile(r"\[Data:\s*([^\]]*)\]")
COLUMNS = ["id", "kind", "n_reduce", "calls", "waves", "keep", "same", "read_keep", "n_in", "cut_score", "mean_score"]
KINDS = [("none", "핵심 문장이 없는 문항"), ("open", "한도에 걸리지 않는 문항"),
         ("limit", "한도에 걸리는 문항 (Q01~Q30)"), ("broad", "포괄 질문 (Q31~Q45)")]


def cited(text: str) -> set[int]:
    """[Data: Reports (1, 2, +more)]에서 보고서 번호를 뽑는다."""
    ids: set[int] = set()
    for block in CITE.findall(text):
        for m in re.finditer(r"Reports?\s*\(([^)]*)\)", block):
            ids |= {int(t) for t in (x.strip() for x in m.group(1).split(",")) if t.isdigit()}
    return ids


class Graph:
    """2층까지의 보고서와, 질문과의 유사도를 재는 데 쓰는 임베딩."""

    def __init__(self, coms: list[int]):
        import lancedb

        self.coms = coms                                  # 보고서(커뮤니티) 번호. 작업 전에 읽은 순서다
        self.index = {c: i for i, c in enumerate(coms)}
        com = pd.read_parquet(OUTPUT / "communities.parquet").set_index("community")
        self.level = com.level[coms].to_numpy()
        rep = pd.read_parquet(OUTPUT / "community_reports.parquet").set_index("community")
        ent = pd.read_parquet(OUTPUT / "entities.parquet", columns=["id", "text_unit_ids"]).set_index("id").text_unit_ids
        db = lancedb.connect(str(OUTPUT / "lancedb"))

        def table(name: str):
            t = db.open_table(name).to_pandas()[["id", "vector"]]
            v = np.stack(t.vector.values).astype(np.float32)
            return {x: i for i, x in enumerate(t.id)}, v / np.linalg.norm(v, axis=1, keepdims=True)

        r_at, rv = table("community_full_content")
        self.rv = rv[[r_at[rep.id[c]] for c in coms]]
        t_at, self.tv = table("text_unit_text")
        e_at, self.ev = table("entity_description")
        # 커뮤니티마다 속한 메일 조각과 엔티티의 위치를 한 줄로 이어 붙여 둔다 (np.maximum.reduceat용)
        self.t_idx, self.t_off = self._members([[t_at[x] for x in com.text_unit_ids[c]] for c in coms])
        self.e_idx, self.e_off = self._members([[e_at[x] for x in com.entity_ids[c]] for c in coms])

        # 묶음을 만들 때 graphrag가 세는 보고서 한 줄의 토큰. 줄의 모양은 "번호|제목|가중치|본문|rank"다.
        weight = {c: len({t for e in com.entity_ids[c] for t in ent[e]}) for c in coms}
        top = max(weight.values())
        self.row_tokens = [len(ENC.encode(f"{c}|{rep.title[c]}|{weight[c] / top}|{rep.full_content[c]}|{rep['rank'][c]}\n"))
                           for c in coms]
        self.head_tokens = len(ENC.encode("-----Reports-----\nid|title|occurrence weight|content|rank\n"))

    @staticmethod
    def _members(groups: list[list[int]]):
        return np.concatenate(groups), np.cumsum([0] + [len(g) for g in groups])[:-1]

    def scores(self, q: np.ndarray, parts: str = "RTE", k: int = RRF_K) -> np.ndarray:
        """보고서마다 읽는 순서를 정하는 값을 돌려준다. 클수록 먼저 읽는다."""
        sims = {
            "R": lambda: self.rv @ q,
            "T": lambda: np.maximum.reduceat((self.tv @ q)[self.t_idx], self.t_off),
            "E": lambda: np.maximum.reduceat((self.ev @ q)[self.e_idx], self.e_off),
        }
        total = np.zeros(len(self.coms))
        for p in parts:
            # 유사도가 같은 보고서는 같은 순위(그 가운데 가장 앞 순위)를 받는다. 저장된 순서에 따라 순위가 달라지지 않게 한다
            _, group, size = np.unique(-sims[p](), return_inverse=True, return_counts=True)
            total += 1.0 / (k + (np.cumsum(size) - size + 1)[group])
        return total

    def order(self, q: np.ndarray, parts: str = "RTE", k: int = RRF_K) -> np.ndarray:
        """읽는 순서대로 보고서의 위치를 돌려준다. 값이 같으면 번호가 작은 보고서가 먼저다."""
        return np.lexsort((self.coms, -self.scores(q, parts, k)))

    def pack(self, order) -> np.ndarray:
        """order 순서로 묶음을 만들고, 보고서마다 몇 번째 묶음에 들어가는지 돌려준다 (1부터)."""
        where = np.empty(len(self.coms), dtype=int)
        batch, tokens = 1, self.head_tokens
        for i in order:
            if tokens + self.row_tokens[i] > LIMIT:
                batch, tokens = batch + 1, self.head_tokens
            where[i] = batch
            tokens += self.row_tokens[i]
        return where


def load_question(rec: dict, g: Graph) -> dict:
    """기록 하나에서 핵심 문장(점수, 토큰, 인용한 보고서)과 작업 전 reduce 입력의 크기를 뽑는다."""
    in_batch = {b["index"]: set(b["report_ids"]) for b in rec["batches"]}
    sents = []
    for p in rec["key_points"]:   # 점수가 높은 순서, 동점은 묶음 번호 순서. graphrag의 reduce와 같은 순서다
        text = f"----Analyst {p['analyst']}----\nImportance Score: {p['score']}\n{p['answer']}"
        cites = cited(p["answer"]) & in_batch[p["analyst"]]
        if not cites or "+more" in p["answer"]:
            cites = in_batch[p["analyst"]]
        sents.append({"score": p["score"], "tokens": len(ENC.encode(text)), "cites": np.array([g.index[c] for c in cites])})
    n_reduce = total = 0
    for s in sents:
        if total + s["tokens"] > LIMIT:
            break
        total += s["tokens"]
        n_reduce += 1
    if not sents:
        kind = "none"
    elif rec["id"] > "Q30":
        kind = "broad"
    else:
        kind = "limit" if n_reduce < len(sents) else "open"
    answer_cites = np.array([g.index[c] for c in cited(rec["response"]) if c in g.index], dtype=int)
    return {"id": rec["id"], "kind": kind, "sents": sents, "n_reduce": n_reduce, "answer_cites": answer_cites}


def read_in_order(q: dict, where: np.ndarray) -> dict:
    """where대로 묶음을 읽을 때 묶음마다 그때의 reduce 입력을 구한다."""
    sents, n_batches = q["sents"], int(where.max())
    ready = [int(where[s["cites"]].max()) for s in sents]   # 그 문장이 모이는 묶음
    by_reduce = sorted(range(len(sents)), key=lambda i: (-sents[i]["score"], ready[i], i))
    steps = []
    for k in range(1, n_batches + 1):
        total, chosen = 0, []
        for i in by_reduce:
            if ready[i] > k:
                continue
            if total + sents[i]["tokens"] > LIMIT:
                break
            total += sents[i]["tokens"]
            chosen.append(i)
        steps.append(chosen)
    return {"ready": ready, "steps": steps, "gain": [sum(sents[i]["score"] for i in c) for c in steps], "where": where}


def stop_at(gain: list[int], wave: int, window: int, eps: float) -> tuple[int, int]:
    """멈춤 규칙을 적용해 (읽은 묶음 수, 차례 수)를 돌려준다."""
    k = waves = 0
    while k < len(gain):
        k = min(len(gain), k + wave)
        waves += 1
        now = gain[k - 1]
        if now == 0:
            if k >= 2 * wave:
                break
        elif now - (gain[k - window - 1] if k > window else 0) <= eps * now:
            break
    return k, waves


def result(q: dict, run: dict, k: int, waves: int) -> dict:
    """k묶음에서 멈췄을 때의 값."""
    n, sents, chosen = q["n_reduce"], q["sents"], run["steps"][k - 1]
    scores = [sents[i]["score"] for i in chosen]
    cites = q["answer_cites"]
    return {
        "id": q["id"], "kind": q["kind"], "n_reduce": n, "calls": k, "waves": waves,
        "keep": sum(r <= k for r in run["ready"][:n]) / n if n else None,
        "same": sum(i < n for i in chosen) / n if n else None,
        "read_keep": float((run["where"][cites] <= k).mean()) if len(cites) else None,
        "n_in": len(chosen), "cut_score": min(scores) if scores else None,
        "mean_score": round(sum(scores) / len(scores), 1) if scores else None,
    }


def cell(v, percent: bool = False) -> str:
    if v is None:
        return "-"
    return f"{v * 100:.0f}%" if percent else str(v)


def print_orders(questions: list[dict], g: Graph, emb: dict) -> None:
    """표 1. 순서 규칙만 바꿨을 때 작업 전 reduce 입력의 90%, 100%가 모일 때까지의 호출 수 합계."""
    current = np.arange(len(g.coms))
    orders = [
        ("지금 순서", lambda q: current),
        ("위층 먼저 (0층, 1층, 2층 순서)", lambda q: np.argsort(g.level, kind="stable")),
        ("보고서 임베딩 (한국어 질문)", lambda q: g.order(emb["ko"][q["id"]], "R")),
        ("세 임베딩 (한국어 질문)", lambda q: g.order(emb["ko"][q["id"]])),
        ("보고서 임베딩 (영어 질문)", lambda q: g.order(emb["en"][q["id"]], "R")),
        ("메일 조각 임베딩 (영어 질문)", lambda q: g.order(emb["en"][q["id"]], "T")),
        ("엔티티 임베딩 (영어 질문)", lambda q: g.order(emb["en"][q["id"]], "E")),
        ("세 임베딩 (영어 질문) ← 고른 규칙", lambda q: g.order(emb["en"][q["id"]])),
        ("세 임베딩 (영어 질문), RRF 상수 10", lambda q: g.order(emb["en"][q["id"]], k=10)),
        ("세 임베딩 (영어 질문), RRF 상수 100", lambda q: g.order(emb["en"][q["id"]], k=100)),
    ]
    need = lambda q: np.bincount(np.concatenate([s["cites"] for s in q["sents"][:q["n_reduce"]]]), minlength=len(g.coms))
    orders.append(("가장 좋은 순서 (결과를 알아야 만들 수 있는 한도)", lambda q: np.argsort(-need(q), kind="stable")))

    answered = [q for q in questions if q["kind"] != "none"]
    groups = [("open", "한도에 걸리지 않는 21문항"), ("limit", "한도에 걸리는 5문항"), ("broad", "포괄 15문항")]
    print("| 순서 규칙 | " + " | ".join(f"{name} 90% | {name} 100%" for _, name in groups) + " | 41문항 90% | 41문항 100% |")
    print("|---|" + "--:|" * (2 * len(groups) + 2))
    for name, make in orders:
        at = {}
        for q in answered:
            where = g.pack(make(q))
            pos = sorted(int(where[s["cites"]].max()) for s in q["sents"][:q["n_reduce"]])
            at[q["id"]] = (pos[math.ceil(0.9 * len(pos)) - 1], pos[-1])
        cells = []
        for kind in [k for k, _ in groups] + [None]:
            ids = [q["id"] for q in answered if kind in (None, q["kind"])]
            cells += [str(sum(at[i][0] for i in ids)), str(sum(at[i][1] for i in ids))]
        print(f"| {name} | " + " | ".join(cells) + " |")


def summarize(rows: list[dict]) -> list[str]:
    df = pd.DataFrame(rows)
    sp, br, no = df[df.kind.isin(["open", "limit"])], df[df.kind == "broad"], df[df.kind == "none"]
    return [
        str(df.calls.sum()), f"{df.calls.sum() / (276 * len(df)) * 100:.0f}%", f"{df.waves.mean():.1f}",
        str(no.calls.sum()),
        str(sp.calls.sum()), f"{sp.waves.mean():.1f}", f"{sp.keep.mean() * 100:.1f}%", f"{sp.keep.min() * 100:.0f}%",
        f"{(sp.read_keep == 1).sum()}/{len(sp)}",
        str(br.calls.sum()), f"{br.waves.mean():.1f}", f"{br.keep.mean() * 100:.0f}%", f"{br.read_keep.mean() * 100:.0f}%",
        f"{br.mean_score.mean():.1f}",
    ]


def print_settings(questions: list[dict], runs: dict, chosen: tuple) -> None:
    """표 2. 고른 순서에서 멈춤 규칙의 값을 바꿨을 때."""
    head = ["W", "m", "ε", "호출", "작업 전 대비", "차례", "답 없음 4문항 호출",
            "특정 26문항 호출", "특정 차례", "특정 유지", "특정 유지 최저", "특정 읽기 유지 100%",
            "포괄 15문항 호출", "포괄 차례", "포괄 유지", "포괄 읽기 유지", "포괄 평균 점수"]
    print("| " + " | ".join(head) + " |")
    print("|" + "--:|" * len(head))
    everything = [result(q, runs[q["id"]], len(runs[q["id"]]["gain"]), math.ceil(len(runs[q["id"]]["gain"]) / 25)) for q in questions]
    print("| 모두 읽음 | | | " + " | ".join(summarize(everything)) + " |")
    for wave, window, eps in itertools.product((10, 15, 25), (10, 15, 25), (0, 0.01, 0.02, 0.05)):
        rows = [result(q, runs[q["id"]], *stop_at(runs[q["id"]]["gain"], wave, window, eps)) for q in questions]
        mark = " ←" if (wave, window, eps) == chosen else ""
        print(f"| {wave} | {window} | {eps * 100:g}%{mark} | " + " | ".join(summarize(rows)) + " |")


def print_questions(rows: list[dict]) -> None:
    """표 3. 고른 값에서의 문항별 결과."""
    print("| 문항 | 종류 | 작업 전 reduce 입력 | 호출 | 차례 | 유지 | 같은 reduce 입력 | 읽기 유지 | reduce 입력 | 최저 점수 | 평균 점수 |")
    print("|---|---|--:|--:|--:|--:|--:|--:|--:|--:|--:|")
    names = dict(KINDS)
    for r in rows:
        cells = [cell(r[c], percent=c in ("keep", "same", "read_keep")) for c in COLUMNS[2:]]
        print("| " + " | ".join([r["id"], names[r["kind"]].split(" (")[0]] + cells) + " |")


def main() -> None:
    ap = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    ap.add_argument("run", nargs="?", default=str(DEFAULT_RUN), help="작업 전 기록 폴더 (records/Q??.json이 있는 곳)")
    ap.add_argument("--wave", type=int, default=25, help="W: 한 차례에 읽는 묶음 수")
    ap.add_argument("--window", type=int, default=25, help="m: 늘었는지 볼 때 살펴보는 최근 묶음 수")
    ap.add_argument("--gain", type=float, default=0.01, help="ε: reduce 입력의 점수 합이 이 비율 넘게 늘지 않으면 멈춘다")
    ap.add_argument("--out", default=str(HERE / "results" / "pruning_method.csv"), help="문항별 결과를 쓸 CSV")
    args = ap.parse_args()

    files = sorted((Path(args.run) / "records").glob("Q*.json"))
    if not files:
        sys.exit(f"기록이 없다: {args.run}")
    recs = [json.loads(f.read_text(encoding="utf-8")) for f in files]

    g = Graph([c for b in recs[0]["batches"] for c in b["report_ids"]])
    z = np.load(EMB_FILE)
    emb = {lang: {i: v / np.linalg.norm(v) for i, v in zip(z["ids"].tolist(), z[lang])} for lang in ("ko", "en")}
    questions = [load_question(r, g) for r in recs]

    print("표 1. 순서 규칙별로 작업 전 reduce 입력의 90%, 100%가 모일 때까지의 map 호출 수 (답이 나온 41문항)\n")
    print_orders(questions, g, emb)

    runs = {q["id"]: read_in_order(q, g.pack(g.order(emb["en"][q["id"]]))) for q in questions}
    print("\n표 2. 고른 순서에 멈춤 규칙을 적용했을 때 (45문항)\n")
    print_settings(questions, runs, (args.wave, args.window, args.gain))

    rows = [result(q, runs[q["id"]], *stop_at(runs[q["id"]]["gain"], args.wave, args.window, args.gain)) for q in questions]
    print(f"\n표 3. 문항별 결과 (W={args.wave}, m={args.window}, ε={args.gain * 100:g}%)\n")
    print_questions(rows)

    with open(args.out, "w", newline="", encoding="utf-8-sig") as f:
        w = csv.DictWriter(f, fieldnames=COLUMNS)
        w.writeheader()
        w.writerows(rows)
    print(f"\n{len(rows)}문항 -> {args.out}", file=sys.stderr)


if __name__ == "__main__":
    main()
