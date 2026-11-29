"""작업 전 기록만으로 "묶음을 다른 순서로 읽고 일찍 멈췄다면 어떻게 됐을까"를 계산한다. LLM을 부르지 않는다.

예)
  python pruning_precheck.py                                # results/20261127-211144_L2_before 를 읽는다
  python pruning_precheck.py results/<폴더> --out 표.csv

문항마다 한 줄을 CSV로 쓰고, 같은 표를 마크다운으로 화면에 낸다. 열의 뜻은 docs/pruning_precheck.md에 있다.

계산 방법
  reduce 입력   graphrag와 같은 규칙으로 고른다. 핵심 문장을 점수가 높은 순서로 놓고(동점은 묶음 번호 순서),
                "----Analyst N----\\nImportance Score: S\\n문장"의 토큰을 더해 12,000을 넘기 직전까지 넣는다.
  유지 비율     작업 전 reduce 입력의 문장 가운데, 그때까지 읽은 묶음에서 나온 문장의 비율.
                읽은 묶음에서 나온 작업 전 reduce 입력 문장은 그 시점의 reduce 입력에도 반드시 들어간다.
  지금 순서     묶음 번호 순서(1, 2, ..., 276).
  가장 좋은 순서  작업 전 reduce 입력 문장이 많이 나온 묶음부터. 결과를 알아야 만들 수 있는 순서라서
                실제 방법이 닿을 수 없는 한도다.
  멈춤 규칙     읽은 묶음에서 나온 핵심 문장의 토큰 합이 12,000을 넘으면(reduce 입력이 가득 차면) 멈춘다.
"""
from __future__ import annotations

import argparse
import csv
import json
import sys
from collections import Counter
from pathlib import Path

import tiktoken

HERE = Path(__file__).resolve().parent
DEFAULT_RUN = HERE / "results" / "20261127-211144_L2_before"

# graphrag global_search의 data_max_tokens 기본값. enron/settings.yaml에서 바꾸지 않았다.
LIMIT = 12000
# graphrag 3.3.0은 reduce 입력의 토큰을 모델의 LiteLLM 토크나이저로 센다. gpt-6-luna에서는 cl100k_base와 같다
# (작업 전 기록의 핵심 문장 12,791개에서 두 값이 모두 같았다). settings.yaml의 encoding_model(o200k_base)은
# 여기에 쓰이지 않는다.
ENC = tiktoken.get_encoding("cl100k_base")

COLUMNS = [
    "id", "status", "n_key_points", "key_point_tokens", "n_reduce", "limit_hit", "cut_score", "n_ge_cut",
    "content_batches", "reduce_batches",
    "cur_k90", "cur_k100", "cur_stop", "cur_stop_keep", "cur_stop_min_score",
    "best_k90", "best_k100", "best_stop", "best_stop_keep", "best_stop_min_score",
]


def reduce_count(tokens: list[int]) -> int:
    """앞에서부터 몇 문장이 reduce 입력에 들어가는지 센다."""
    total = n = 0
    for t in tokens:
        if total + t > LIMIT:
            break
        total += t
        n += 1
    return n


def walk(order: list[int], points: list[dict], n_reduce: int) -> dict:
    """order 순서로 묶음을 읽을 때 유지 비율이 90%, 100%가 되는 위치와 멈춤 규칙이 작동하는 위치를 구한다."""
    tok = Counter()
    kept = Counter()
    for i, p in enumerate(points):
        tok[p["batch"]] += p["tokens"]
        if i < n_reduce:
            kept[p["batch"]] += 1

    out = {"k90": None, "k100": None, "stop": None, "stop_keep": None, "stop_min_score": None}
    total = got = 0
    for k, b in enumerate(order, 1):
        total += tok[b]
        got += kept[b]
        if n_reduce and out["k90"] is None and got >= 0.9 * n_reduce:
            out["k90"] = k
        if n_reduce and out["k100"] is None and got == n_reduce:
            out["k100"] = k
        if out["stop"] is None and total > LIMIT:
            read = set(order[:k])
            avail = [p for p in points if p["batch"] in read]
            n = reduce_count([p["tokens"] for p in avail])
            out.update(stop=k, stop_keep=round(got / n_reduce, 3), stop_min_score=avail[n - 1]["score"])
    return out


def analyze(rec: dict) -> dict:
    # 기록의 key_points는 점수가 높은 순서이고 동점은 묶음 번호 순서다. graphrag의 reduce와 같은 순서다.
    points = [
        {
            "batch": p["analyst"],
            "score": p["score"],
            "tokens": len(ENC.encode(f"----Analyst {p['analyst']}----\nImportance Score: {p['score']}\n{p['answer']}")),
        }
        for p in rec["key_points"]
    ]
    n_reduce = reduce_count([p["tokens"] for p in points])
    limit_hit = n_reduce < len(points)
    cut = points[n_reduce - 1]["score"] if limit_hit else None
    reduce_per_batch = Counter(p["batch"] for p in points[:n_reduce])

    batches = [b["index"] for b in rec["batches"]]
    cur = walk(batches, points, n_reduce)
    best = walk(sorted(batches, key=lambda b: -reduce_per_batch[b]), points, n_reduce)

    row = {
        "id": rec["id"],
        "status": rec["status"],
        "n_key_points": len(points),
        "key_point_tokens": sum(p["tokens"] for p in points),
        "n_reduce": n_reduce,
        "limit_hit": int(limit_hit),
        "cut_score": cut,
        "n_ge_cut": sum(p["score"] >= cut for p in points) if limit_hit else None,
        "content_batches": len({p["batch"] for p in points}),
        "reduce_batches": len(reduce_per_batch),
        "n_batches": len(batches),
    }
    row.update({f"cur_{k}": v for k, v in cur.items()})
    row.update({f"best_{k}": v for k, v in best.items()})
    return row


def cell(v) -> str:
    if v is None:
        return "-"
    if isinstance(v, float):
        return f"{v * 100:.0f}%"
    return str(v)


def print_table(rows: list[dict]) -> None:
    print("| 문항 | 핵심 문장 | reduce 입력 | 컷 점수 | 내용 묶음 | 지금 순서 90% | 지금 순서 100% | 가장 좋은 순서 90% | 가장 좋은 순서 100% "
          "| 멈춤 위치 (지금) | 유지 (지금) | 최저 점수 (지금) | 멈춤 위치 (가장 좋은) | 유지 (가장 좋은) |")
    print("|---|--:|--:|--:|--:|--:|--:|--:|--:|--:|--:|--:|--:|--:|")
    keys = ["id", "n_key_points", "n_reduce", "cut_score", "content_batches", "cur_k90", "cur_k100", "best_k90", "best_k100",
            "cur_stop", "cur_stop_keep", "cur_stop_min_score", "best_stop", "best_stop_keep"]
    for r in rows:
        print("| " + " | ".join(cell(r[k]) for k in keys) + " |")


def print_totals(rows: list[dict]) -> None:
    """문항 종류별로 map 호출 수를 더한다. 멈춤 규칙이 작동하지 않는 문항은 끝까지 읽는 것으로 센다.
    유지 한도는 가장 좋은 순서에서 그 비율에 닿는 묶음 수이고, 핵심 문장이 없는 문항은 0으로 센다."""
    groups = [
        ("핵심 문장이 없는 문항", lambda r: r["n_key_points"] == 0),
        ("한도에 걸리지 않는 문항", lambda r: r["n_key_points"] > 0 and not r["limit_hit"]),
        ("한도에 걸리는 문항 (Q01~Q30)", lambda r: r["limit_hit"] and r["id"] <= "Q30"),
        ("한도에 걸리는 문항 (Q31~Q45)", lambda r: r["limit_hit"] and r["id"] > "Q30"),
        ("전체", lambda r: True),
    ]
    print()
    print("| 문항 종류 | 문항 수 | 작업 전 | 멈춤 규칙만 (지금 순서) | 멈춤 규칙 (가장 좋은 순서) | 90% 유지 한도 | 100% 유지 한도 |")
    print("|---|--:|--:|--:|--:|--:|--:|")
    for name, cond in groups:
        g = [r for r in rows if cond(r)]
        stop = lambda r, k: r[k] if r[k] is not None else r["n_batches"]
        print(f"| {name} | {len(g)} | {sum(r['n_batches'] for r in g)} | {sum(stop(r, 'cur_stop') for r in g)} "
              f"| {sum(stop(r, 'best_stop') for r in g)} | {sum(r['best_k90'] or 0 for r in g)} "
              f"| {sum(r['best_k100'] or 0 for r in g)} |")


def main() -> None:
    ap = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    ap.add_argument("run", nargs="?", default=str(DEFAULT_RUN), help="작업 전 기록 폴더 (records/Q??.json이 있는 곳)")
    ap.add_argument("--out", default=str(HERE / "results" / "pruning_precheck.csv"), help="문항별 표를 쓸 CSV")
    args = ap.parse_args()

    files = sorted((Path(args.run) / "records").glob("Q*.json"))
    if not files:
        sys.exit(f"기록이 없다: {args.run}")
    rows = [analyze(json.loads(f.read_text(encoding="utf-8"))) for f in files]

    with open(args.out, "w", newline="", encoding="utf-8-sig") as f:
        w = csv.DictWriter(f, fieldnames=COLUMNS, extrasaction="ignore")
        w.writeheader()
        w.writerows(rows)

    print_table(rows)
    print_totals(rows)
    print(f"\n{len(rows)}문항 -> {args.out}", file=sys.stderr)


if __name__ == "__main__":
    main()
