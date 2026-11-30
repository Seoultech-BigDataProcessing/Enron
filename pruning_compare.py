"""두 기록 폴더(작업 전, 작업 후)를 문항별로 비교한다. 비교 방법과 값의 뜻은 docs/before_after.md에 있다.

예)
  python pruning_compare.py results/20261127-211144_L2_before results/<작업 후 폴더> [<작업 후 폴더> ...]
  python pruning_compare.py <작업 전> <작업 후> --judge     # 응답 변화 판정까지 한다 (문항마다 LLM 호출 1번)

양쪽에 모두 있는 문항만 비교한다. 작업 후 기록이 여러 폴더에 나뉘어 있으면(지시문 포함 실행과 --plain 실행) 모두 적는다.
결과는 화면의 표와 --out의 CSV(문항마다 한 줄)로 나온다.

기록에서 계산하는 값(보고서 선택 변화, map 호출, 토큰, 시간)은 LLM을 부르지 않는다.
--judge를 주면 문항마다 두 응답을 LLM에게 보여 주고 같음 / 조금 다름 / 많이 다름을 판정받는다. 판정은 CSV에 남는다.
다시 실행할 때 두 응답이 그대로인 문항은 CSV의 판정을 다시 쓰고 LLM을 부르지 않는다.
"""
from __future__ import annotations

import argparse
import asyncio
import csv
import hashlib
import json
import re
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
COLUMNS = ["id", "change", "status_before", "status_after", "chars_before", "chars_after", "read_before", "read_after",
           "read_keep", "cite_keep", "new_cites", "more", "calls_before", "calls_after", "tokens_before", "tokens_after",
           "seconds_before", "seconds_after", "missing", "added", "pair"]
LABELS = ("같음", "조금 다름", "많이 다름")
STATUS_KO = {"answered": "응답", "no_data": "답 없음"}
CITE_MARK = re.compile(r"\s*\[Data:[^\]]*\]")

# docs/before_after.md 2절의 판정 프롬프트
JUDGE_PROMPT = """다음은 같은 질문에 대한 두 응답이다. 응답 A는 작업 전, 응답 B는 작업 후다.
질문이 요구한 내용(값, 항목, 결론)을 기준으로 B가 A와 얼마나 달라졌는지 판정하라.
표현이나 순서가 달라도 담은 사실이 같으면 달라진 것이 아니다.

변화: 같음, 조금 다름, 많이 다름 중 하나
- 같음: 담은 사실이 같다.
- 조금 다름: 핵심 내용은 같고 일부 사실이 빠지거나 새로 생겼다.
- 많이 다름: 결론이나 주요 사실이 다르다. 한쪽만 답하지 못했다고 한 경우도 여기에 든다.
빠진 내용: A에는 있고 B에는 없는 사실. 한 줄씩. 없으면 "없음"
새 내용: B에는 있고 A에는 없는 사실. 한 줄씩. 없으면 "없음"

[질문]
{question}

[응답 A]
{before}

[응답 B]
{after}
"""


def load(folders: list[str]) -> dict[str, dict]:
    recs: dict[str, dict] = {}
    for folder in folders:
        for p in sorted((Path(folder) / "records").glob("Q??.json")):
            if p.stem in recs:
                sys.exit(f"{p.stem}의 기록이 여러 폴더에 있다: {folder}")
            recs[p.stem] = json.loads(p.read_text(encoding="utf-8"))
    return recs


def compare(b: dict, a: dict) -> dict:
    """한 문항의 작업 전 기록 b와 작업 후 기록 a에서 LLM 없이 계산할 수 있는 값."""
    read_b = {c for x in b["batches"] for c in x["report_ids"]}
    read_a = {c for x in a["batches"] for c in x["report_ids"]}
    cite_b = set(b["cited"]["by_kind"].get("Reports", []))
    cite_a = set(a["cited"]["by_kind"].get("Reports", []))
    tokens = lambda r: r["usage_estimate"]["prompt_tokens"] + r["usage_estimate"]["output_tokens"]
    return {
        "id": b["id"], "change": "", "status_before": b["status"], "status_after": a["status"],
        "chars_before": len(b["response"]), "chars_after": len(a["response"]),
        "read_before": len(read_b), "read_after": len(read_a),
        "read_keep": len(cite_b & read_a) / len(cite_b) if cite_b else None,
        "cite_keep": len(cite_b & cite_a) / len(cite_b) if cite_b else None,
        "new_cites": len(cite_a - cite_b),
        "more": bool(b["cited"]["has_more"] or a["cited"]["has_more"]),
        "calls_before": b["context"]["n_batches"], "calls_after": a["context"]["n_batches"],
        "tokens_before": tokens(b), "tokens_after": tokens(a),
        "seconds_before": b["seconds"], "seconds_after": a["seconds"],
        "missing": "", "added": "",
        # 두 응답이 바뀌었는지 알아보는 값. 같으면 저장된 판정을 다시 쓴다
        "pair": hashlib.sha1((b["response"] + "\0" + a["response"]).encode("utf-8")).hexdigest()[:12],
    }


def parse_judgment(text: str) -> dict:
    """LLM의 판정 글에서 변화, 빠진 내용, 새 내용을 뽑는다."""
    plain = text.replace("*", "")
    change = re.search(r"변화\s*:\s*(같음|조금 다름|많이 다름)", plain)
    if not change:
        return {"change": "판정 실패", "missing": " / ".join(ln.strip() for ln in text.splitlines() if ln.strip()), "added": ""}

    def part(pattern: str) -> str:
        m = re.search(pattern, plain, re.S)
        lines = [ln.strip(" -•\t\"") for ln in m.group(1).splitlines()] if m else []
        return " / ".join(ln for ln in lines if ln)

    return {"change": change.group(1), "missing": part(r"빠진 내용\s*:(.*?)(?=새 내용\s*:|\Z)"), "added": part(r"새 내용\s*:(.*)")}


async def judge(rows: list[dict], before: dict, after: dict) -> None:
    """rows의 문항마다 LLM 호출 1번으로 판정을 받아 채운다."""
    from graphrag.config.load_config import load_config
    from graphrag_llm.completion import create_completion
    from graphrag_llm.utils import CompletionMessagesBuilder, gather_completion_response_async

    config = load_config(root_dir=HERE / "enron")  # 작업 폴더를 enron으로 바꾼다
    settings = config.get_completion_model_config(config.global_search.completion_model_id)
    model, limit = create_completion(settings), asyncio.Semaphore(config.concurrent_requests)

    async def one(row: dict) -> None:
        b, a = before[row["id"]], after[row["id"]]
        prompt = JUDGE_PROMPT.format(question=b["question"], before=CITE_MARK.sub("", b["response"]),
                                     after=CITE_MARK.sub("", a["response"]))
        async with limit:
            text = await gather_completion_response_async(await model.completion_async(
                messages=CompletionMessagesBuilder().add_user_message(prompt).build(), **(settings.call_args or {})))
        row.update(parse_judgment(text))

    await asyncio.gather(*[one(r) for r in rows])


def mean(values) -> float | None:
    values = [v for v in values if v is not None]
    return sum(values) / len(values) if values else None


def print_table(rows: list[dict]) -> None:
    pct = lambda v: "-" if v is None else f"{v * 100:.0f}%"
    pair = lambda b, a, f: f"{f(b)} → {f(a)}"
    num, man, sec = (lambda v: f"{v:,.0f}"), (lambda v: f"{v / 1e4:,.0f}만"), (lambda v: f"{v:.0f}")
    print("| 문항 | 응답 변화 | 상태 | 글자 수 | 읽은 수 | 읽기 유지 | 인용 유지 | 새 인용 | map 호출 | 토큰 | 시간(초) |")
    print("|---|---|---|--:|--:|--:|--:|--:|--:|--:|--:|")
    for r in rows:
        status = STATUS_KO[r["status_after"]] if r["status_before"] == r["status_after"] else \
            f"{STATUS_KO[r['status_before']]} → {STATUS_KO[r['status_after']]}"
        print(f"| {r['id']} | {r['change'] or '-'} | {status} | {pair(r['chars_before'], r['chars_after'], num)} | "
              f"{pair(r['read_before'], r['read_after'], num)} | {pct(r['read_keep'])} | {pct(r['cite_keep'])}{'*' if r['more'] else ''} | "
              f"{r['new_cites']} | {pair(r['calls_before'], r['calls_after'], num)} | {pair(r['tokens_before'], r['tokens_after'], man)} | "
              f"{pair(r['seconds_before'], r['seconds_after'], sec)} |")
    col = lambda k: mean(r[k] for r in rows)
    counts = " · ".join(f"{x} {sum(r['change'] == x for r in rows)}" for x in (*LABELS, "판정 실패") if any(r["change"] == x for r in rows))
    print(f"| 평균 ({len(rows)}문항) | {counts or '-'} | 바뀐 문항 {sum(r['status_before'] != r['status_after'] for r in rows)} | "
          f"{pair(col('chars_before'), col('chars_after'), num)} | {pair(col('read_before'), col('read_after'), num)} | "
          f"{pct(col('read_keep'))} | {pct(col('cite_keep'))} | {col('new_cites'):.1f} | {pair(col('calls_before'), col('calls_after'), num)} | "
          f"{pair(col('tokens_before'), col('tokens_after'), man)} | {pair(col('seconds_before'), col('seconds_after'), sec)} |")
    if any(r["more"] for r in rows):
        print("\n\\* 인용 목록이 `+more`로 잘린 응답이 있어 인용 유지가 실제보다 낮게 나올 수 있다.")
    for r in rows:
        if r["change"] in ("많이 다름", "판정 실패"):
            print(f"\n- {r['id']} ({r['change']}) 빠진 내용: {r['missing'] or '없음'}\n  새 내용: {r['added'] or '없음'}")


def main() -> None:
    ap = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    ap.add_argument("before", help="작업 전 기록 폴더 (records/Q??.json이 있는 곳)")
    ap.add_argument("after", nargs="+", help="작업 후 기록 폴더. 여러 개를 적을 수 있다")
    ap.add_argument("--judge", action="store_true", help="응답 변화를 LLM에게 판정받는다 (판정이 없는 문항마다 호출 1번)")
    ap.add_argument("--out", help="문항별 결과를 쓸 CSV. 기본은 results/pruning_compare_<첫 작업 후 폴더 이름>.csv")
    args = ap.parse_args()
    for stream in (sys.stdout, sys.stderr):  # 윈도우 콘솔(cp949)에서 한글 출력 오류를 막는다
        stream.reconfigure(encoding="utf-8", errors="replace")

    before, after = load([args.before]), load(args.after)
    ids = sorted(before.keys() & after.keys())
    if not ids:
        sys.exit("양쪽에 모두 있는 문항이 없다.")
    out = Path(args.out).resolve() if args.out else HERE / "results" / f"pruning_compare_{Path(args.after[0]).resolve().name}.csv"
    rows = [compare(before[i], after[i]) for i in ids]

    saved = {r["id"]: r for r in csv.DictReader(out.open(encoding="utf-8-sig"))} if out.exists() else {}
    todo = []
    for r in rows:
        s = saved.get(r["id"])
        if s and s["pair"] == r["pair"] and s["change"] in LABELS:
            r.update(change=s["change"], missing=s["missing"], added=s["added"])
        else:
            todo.append(r)
    if args.judge and todo:
        print(f"판정 호출 {len(todo)}번 (저장된 판정을 다시 쓰는 문항 {len(rows) - len(todo)}개)", file=sys.stderr)
        asyncio.run(judge(todo, before, after))

    with out.open("w", newline="", encoding="utf-8-sig") as f:
        w = csv.DictWriter(f, fieldnames=COLUMNS)
        w.writeheader()
        w.writerows(rows)
    print_table(rows)
    print(f"\n{len(rows)}문항 -> {out}", file=sys.stderr)


if __name__ == "__main__":
    main()
