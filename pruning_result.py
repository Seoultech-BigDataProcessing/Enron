"""6단계 결과를 한 파일로 모은다. LLM을 부르지 않는다.

예)
  python pruning_result.py          # results/pruning_result.json을 쓰고 요약을 화면에 낸다

모으는 것: 세 기록 폴더(작업 전, 작업 후, 작업 전 방식 재실행)의 문항별 값, pruning_compare.py가 남긴 판정,
그리고 "작업 전 reduce 입력이 다음 실행에서 어떻게 됐는지"의 계산이다.

reduce 입력은 map 호출이 낸 핵심 문장을 점수가 높은 순서로 12,000토큰까지 고른 것이고, 마지막 응답은 이것만 보고 쓴다.
작업 전 reduce 입력의 핵심 문장마다, 그 문장이 인용한 보고서를 기준으로 다음 넷 가운데 하나로 나눈다(점수로 가중).
  unread   : 인용한 보고서 가운데 다음 실행이 읽지 않은 것이 있다 (가지치기와 조기 멈춤 때문)
  no_point : 모두 읽었지만 map이 그 보고서로 핵심 문장을 내지 않았다
  cut      : map은 핵심 문장을 냈지만 reduce 입력의 한도 안에 들지 못했다
  kept     : 그 보고서를 인용한 핵심 문장이 다음 실행의 reduce 입력에도 있다
"""
from __future__ import annotations

import csv
import json
import re
import sys
from pathlib import Path

import tiktoken

HERE = Path(__file__).resolve().parent
RESULTS = HERE / "results"
BEFORE, AFTER, RERUN = "20261127-211144_L2_before", "20261129-212320_L2_after", "20261129-212320_L2_before_rerun"
OUT = RESULTS / "pruning_result.json"
LIMIT = 12000  # graphrag global_search의 data_max_tokens
ENC = tiktoken.get_encoding("cl100k_base")  # reduce 입력의 토큰을 세는 방식 (pruning_precheck.py와 같다)
LABELS = ("같음", "조금 다름", "많이 다름")


def load(folder: str) -> dict[str, dict]:
    return {p.stem: json.loads(p.read_text(encoding="utf-8")) for p in sorted((RESULTS / folder / "records").glob("Q??.json"))}


def judgments(folder: str) -> dict[str, dict]:
    with (RESULTS / f"pruning_compare_{folder}.csv").open(encoding="utf-8-sig") as f:
        return {r["id"]: r for r in csv.DictReader(f)}


def cited(text: str) -> set[int]:
    return {int(n) for m in re.finditer(r"Reports\s*\(([^)]*)\)", text) for n in re.findall(r"\d+", m.group(1))}


def reduce_input(rec: dict) -> list[dict]:
    """기록의 key_points는 reduce가 고르는 순서(점수가 높은 순서)다. 앞에서부터 한도까지가 reduce 입력이다."""
    out, total = [], 0
    for p in rec["key_points"]:
        n = len(ENC.encode(f"----Analyst {p['analyst']}----\nImportance Score: {p['score']}\n{p['answer']}"))
        if total + n > LIMIT:
            break
        total += n
        out.append(p)
    return out


def kept(before: dict, other: dict) -> dict | None:
    """작업 전 reduce 입력의 점수 합을 unread, no_point, cut, kept의 비율로 나눈다."""
    read = {int(c) for b in other["batches"] for c in b["report_ids"]}
    any_point = set().union(*[cited(p["answer"]) for p in other["key_points"]]) if other["key_points"] else set()
    in_reduce = set().union(*[cited(p["answer"]) for p in reduce_input(other)]) if other["key_points"] else set()
    share = dict.fromkeys(("unread", "no_point", "cut", "kept"), 0)
    for p in reduce_input(before):
        ids = cited(p["answer"])
        key = "unread" if not ids <= read else "kept" if ids & in_reduce else "cut" if ids & any_point else "no_point"
        share[key] += p["score"]
    total = sum(share.values())
    return {k: round(v / total, 4) for k, v in share.items()} if total else None


def side(rec: dict) -> dict:
    return {
        "status": rec["status"], "calls": rec["context"]["n_batches"], "reports": rec["context"]["n_reports"],
        "tokens": rec["usage_estimate"]["prompt_tokens"] + rec["usage_estimate"]["output_tokens"],
        "seconds": rec["seconds"], "key_points": len(rec["key_points"]), "reduce_points": len(reduce_input(rec)),
        "response": rec["response"],
    }


def judged(row: dict) -> dict:
    num = lambda v: round(float(v), 4) if v else None
    return {"change": row["change"], "missing": [s for s in row["missing"].split(" / ") if s and s != "없음"],
            "added": [s for s in row["added"].split(" / ") if s and s != "없음"],
            "read_keep": num(row["read_keep"]), "cite_keep": num(row["cite_keep"]), "new_cites": int(row["new_cites"]),
            "more": row["more"] == "True"}


def main() -> None:
    for stream in (sys.stdout, sys.stderr):
        stream.reconfigure(encoding="utf-8", errors="replace")
    before, after, rerun = load(BEFORE), load(AFTER), load(RERUN)
    j_after, j_rerun = judgments(AFTER), judgments(RERUN)

    questions = []
    for q, b in before.items():
        a, r = after[q], rerun.get(q)
        item = {
            "id": q, "topic": b["topic"], "section": b["section"], "broad": "포괄" in b["section"], "question": b["question"],
            "before": side(b), "after": side(a), "rerun": side(r) if r else None,
            "stop_reason": a["pruning"]["stop_reason"], "gains": a["pruning"]["gains"],
            "batches_total": a["pruning"]["n_batches_total"],
            "judge_after": judged(j_after[q]), "judge_rerun": judged(j_rerun[q]) if r else None,
            "kept_after": kept(b, a), "kept_rerun": kept(b, r) if r else None,
        }
        questions.append(item)

    same = [x for x in questions if x["rerun"]]  # 같은 날 다시 돌린 문항
    total = lambda rows, side_, key: sum(x[side_][key] for x in rows)
    count = lambda rows, key: {lab: sum(x[key]["change"] == lab for x in rows) for lab in LABELS}
    totals = {
        "n": len(questions), "n_same_day": len(same), "same_day_ids": [x["id"] for x in same],
        "calls_before": total(questions, "before", "calls"), "calls_after": total(questions, "after", "calls"),
        "tokens_before": total(questions, "before", "tokens"), "tokens_after": total(questions, "after", "tokens"),
        "seconds_before_other_computer": round(total(questions, "before", "seconds"), 1),
        "seconds_after": round(total(questions, "after", "seconds"), 1),
        "same_day_seconds_rerun": round(total(same, "rerun", "seconds"), 1),
        "same_day_seconds_after": round(total(same, "after", "seconds"), 1),
        "judge_after": count(questions, "judge_after"), "judge_after_same_day": count(same, "judge_after"),
        "judge_rerun": count(same, "judge_rerun"),
        "status_changed_after": [x["id"] for x in questions if x["before"]["status"] != x["after"]["status"]],
        "status_changed_rerun": [x["id"] for x in same if x["before"]["status"] != x["rerun"]["status"]],
    }
    data = {"folders": {"before": BEFORE, "after": AFTER, "rerun": RERUN}, "totals": totals, "questions": questions}
    OUT.write_text(json.dumps(data, ensure_ascii=False, indent=1), encoding="utf-8")

    pct = lambda v: "  -" if v is None else f"{v * 100:3.0f}%"
    print("| 문항 | 판정(작업 후) | 판정(재실행) | map 호출 | 읽지 않음 | 핵심 문장 없음 | 한도에서 빠짐 | 다시 들어감 | 재실행: 다시 들어감 |")
    print("|---|---|---|--:|--:|--:|--:|--:|--:|")
    for x in questions:
        k, kr = x["kept_after"] or {}, x["kept_rerun"] or {}
        print(f"| {x['id']} | {x['judge_after']['change']} | {x['judge_rerun']['change'] if x['judge_rerun'] else '-'} | "
              f"{x['after']['calls']} | {pct(k.get('unread'))} | {pct(k.get('no_point'))} | {pct(k.get('cut'))} | {pct(k.get('kept'))} | "
              f"{pct(kr.get('kept'))} |")
    print()
    for key, value in totals.items():
        print(f"{key}: {value}")
    print(f"\n{len(questions)}문항 -> {OUT}", file=sys.stderr)


if __name__ == "__main__":
    main()
