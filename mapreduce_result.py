"""맵리듀스 작업(docs/mapreduce.md)의 작업 전·후 기록을 유형별로 정리해 마크다운 표로 출력한다. LLM을 부르지 않는다.

예)
  python mapreduce_result.py --before results/20261127-211144_L2_before \
      --after results/<시각>_L2_mr results/<시각>_L2_mr_Q02Q10 results/<시각>_L2_mr_plain \
      --sameday results/<시각>_L2_before_sameday results/<시각>_L2_before_sameday_plain \
      --judge results/mapreduce_compare_<시각>_L2_mr.csv --judge-sameday results/mapreduce_compare_<시각>_L2_before_sameday.csv

--judge는 pruning_compare.py --judge가 만든 CSV다. 유형은 문항 번호로 나눈다(상위 Q01~Q10, 나열 Q11~Q20, 추세 Q21~Q30, 포괄 Q31~Q45).
시간은 같은 날 같은 컴퓨터에서 잰 값끼리만 비교할 수 있다. 작업 전 기록(다른 날)과의 시간 비교는 참고용이다.
"""
from __future__ import annotations

import argparse
import csv
import json
import re
import statistics as st
import sys
from datetime import datetime
from pathlib import Path

import tiktoken

HERE = Path(__file__).resolve().parent
ENC = tiktoken.get_encoding("cl100k_base")  # graphrag가 이 모델의 Reduce 예산을 셀 때 쓰는 토크나이저와 같다
HANGUL = re.compile(r"[가-힣]")
CANT = re.compile(r"확인할 수 없|확인되지 않|확인 불가|찾을 수 없|제시되지 않|나오지 않|기재되어 있지 않|명시되지 않|알 수 없")
TYPES = [("상위", 1, 10), ("나열", 11, 20), ("추세", 21, 30), ("포괄", 31, 45)]
METRICS = re.compile(r"(\d{4}-\d{2}-\d{2} \d{2}:\d{2}:\d{2})\.\d+ - INFO - graphrag_llm\.metrics\.log_metrics_writer - "
                     r"Metrics for [^\n]*: (\{.*?\n\})", re.S)


def load(folders: list[str]) -> dict[str, dict]:
    recs: dict[str, dict] = {}
    for folder in folders:
        for p in sorted((Path(folder) / "records").glob("Q??.json")):
            recs[p.stem] = json.loads(p.read_text(encoding="utf-8"))
    return recs


def kind(qid: str) -> str:
    n = int(qid[1:])
    return next(name for name, lo, hi in TYPES if lo <= n <= hi)


def reduce_n(rec: dict) -> int:
    """Reduce에 들어간 핵심 문장 수. 새 기록은 reduce_input에 있고, 작업 전 기록은 같은 규칙으로 센다."""
    if rec.get("reduce_input"):
        return rec["reduce_input"]["n_points"]
    total = n = 0
    for p in rec["key_points"]:
        t = len(ENC.encode(f"----Analyst {p['analyst']}----\nImportance Score: {p['score']}\n{p['answer']}"))
        if total + t > 12000:
            break
        total, n = total + t, n + 1
    return n


def latencies(rec: dict) -> list[tuple[float, bool]]:
    """호출마다 (걸린 시간, 근거 없음). 기록의 seconds는 세마포어를 기다린 시간을 포함한 끝난 시각이라,
    번호 순서로 25개씩 자리를 잡는다고 보고 시작 시각을 되살린다(graphrag 기본 경로의 동시 실행과 같다)."""
    bs = sorted(rec["batches"], key=lambda b: b["index"])
    finish = [b["seconds"] for b in bs]
    start = [0.0] * 25 + sorted(finish)[: max(0, len(bs) - 25)]
    return [(f - s, b["n_key_points"] == 0) for f, s, b in zip(finish, start, bs)]


def hedges(rec: dict) -> int | None:
    """최종 답 속 '확인할 수 없다' 류 표현의 수. 답 없음(정형 문장)은 세지 않는다."""
    return len(CANT.findall(rec["response"])) if rec["status"] == "answered" else None


def row(rec: dict) -> dict:
    lat = latencies(rec)
    empty = [b for b in rec["batches"] if b["n_key_points"] == 0]
    red = reduce_n(rec)
    return {
        "seconds": rec["seconds"],
        "map_seconds": max(b["seconds"] for b in rec["batches"]),
        "lat_sum_25": sum(x for x, _ in lat) / 25,  # 호출 시간의 합 ÷ 동시 실행 수: 느린 호출이 없을 때의 map 단계
        "lat_max": max(x for x, _ in lat),
        "n_over_10s": sum(x > 10 for x, _ in lat),
        "hedges": hedges(rec),
        "prompt_tokens": rec["usage_estimate"]["prompt_tokens"],
        "output_tokens": rec["usage_estimate"]["output_tokens"],
        "no_evidence": len(empty),
        "empty_list": sum(b.get("n_zero_points", -1) == 0 and not b["failed"] for b in empty),
        "no_evidence_out": st.median([b["output_tokens"] for b in empty]) if empty else None,
        "lat_empty": [x for x, e in lat if e],
        "lat_evidence": [x for x, e in lat if not e],
        "key_points": len(rec["key_points"]),
        "reduce": red,
        "cant_in_reduce": sum(bool(CANT.search(k["answer"][:120])) for k in rec["key_points"][:red]),
        "foreign_batches": len({k["analyst"] for k in rec["key_points"] if not HANGUL.search(k["answer"])}),
        "status": rec["status"],
        "chars": len(rec["response"]),
    }


def fisher(a: int, n1: int, c: int, n2: int) -> float:
    """두 비율(a/n1, c/n2)의 피셔 정확 검정, 양측 p값."""
    from math import comb

    k, n = a + c, n1 + n2
    p = lambda x: comb(n1, x) * comb(n2, k - x) / comb(n, k)
    return sum(p(x) for x in range(max(0, k - n2), min(k, n1) + 1) if p(x) <= p(a) + 1e-12)


def med(xs) -> float | None:
    xs = [x for x in xs if x is not None]
    return st.median(xs) if xs else None


def pct90(xs) -> float | None:
    xs = sorted(xs)
    return xs[int(0.9 * (len(xs) - 1))] if xs else None


def fmt(x, nd=0) -> str:
    return "-" if x is None else f"{x:,.{nd}f}"


def query_log_blocks() -> list[dict]:
    log = (HERE / "enron/logs/query.log").read_text(encoding="utf-8", errors="replace")
    return [json.loads(m.group(2)) | {"at": m.group(1)} for m in METRICS.finditer(log)]


def block_for(folder: str, blocks: list[dict]) -> dict | None:
    """실행 하나가 끝날 때 query.log에 남는 Metrics 블록. 그 실행의 첫 문항 시작 시각 뒤에 처음 나온 블록이다."""
    recs = load([folder])
    if not recs:
        return None
    first = min(datetime.fromisoformat(r["started_at"]).replace(tzinfo=None) for r in recs.values())
    later = [b for b in blocks if datetime.fromisoformat(b["at"]) >= first]
    return later[0] if later else None


def main() -> None:
    ap = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    ap.add_argument("--before", required=True)
    ap.add_argument("--after", nargs="+", required=True)
    ap.add_argument("--sameday", nargs="*", default=[], help="같은 날 작업 전 방식으로 다시 돌린 기록 폴더")
    ap.add_argument("--check", nargs="*", default=[], help="작업 후 실행 중간·끝에 같은 문항을 작업 전 방식으로 한 번 더 돌린 폴더")
    ap.add_argument("--natural", nargs="*", default=[], help="작업 전 방식 재실행 폴더(자연 변동 기준). 최종 답의 단서 표현 수를 비교한다")
    ap.add_argument("--judge", help="작업 전 대 작업 후 판정 CSV (pruning_compare.py)")
    ap.add_argument("--judge-sameday", help="작업 전 대 같은 날 재실행 판정 CSV")
    ap.add_argument("--judge-natural", nargs="*", default=[],
                    help="같은 방식을 다시 돌린 판정 CSV들(자연 변동). 작업 후의 `많이 다름` 수와 피셔 정확 검정으로 비교한다")
    args = ap.parse_args()
    for stream in (sys.stdout, sys.stderr):
        stream.reconfigure(encoding="utf-8", errors="replace")

    before, after, same = load([args.before]), load(args.after), load(args.sameday)
    ids = sorted(before.keys() & after.keys())
    rb = {q: row(before[q]) for q in ids}
    ra = {q: row(after[q]) for q in ids}
    rs = {q: row(same[q]) for q in same}
    rc = {q: row(r) for q, r in load(args.check).items()}
    judge = {r["id"]: r for r in csv.DictReader(open(args.judge, encoding="utf-8-sig"))} if args.judge else {}
    judge_s = {r["id"]: r for r in csv.DictReader(open(args.judge_sameday, encoding="utf-8-sig"))} if args.judge_sameday else {}

    print("## 유형별 요약 (작업 전 → 작업 후, 중앙값)\n")
    print("| 유형 | 문항 | 시간(초) | map 단계(초) | 근거 없는 호출 지연(초) | 그 상위 10%(초) | 근거 있는 호출 지연(초) | 입력 토큰 | 보이는 출력 토큰 |")
    print("|---|--:|--:|--:|--:|--:|--:|--:|--:|")
    for name, lo, hi in TYPES + [("전체", 1, 45)]:
        qs = [q for q in ids if lo <= int(q[1:]) <= hi]
        if not qs:
            continue
        m = lambda d, k: med(d[q][k] for q in qs)
        le = lambda d: [x for q in qs for x in d[q]["lat_empty"]]
        lv = lambda d: [x for q in qs for x in d[q]["lat_evidence"]]
        print(f"| {name} | {len(qs)} | {fmt(m(rb, 'seconds'))} → {fmt(m(ra, 'seconds'))} | {fmt(m(rb, 'map_seconds'))} → {fmt(m(ra, 'map_seconds'))} | "
              f"{fmt(med(le(rb)), 2)} → {fmt(med(le(ra)), 2)} | {fmt(pct90(le(rb)), 1)} → {fmt(pct90(le(ra)), 1)} | "
              f"{fmt(med(lv(rb)), 1)} → {fmt(med(lv(ra)), 1)} | {fmt(m(rb, 'prompt_tokens'))} → {fmt(m(ra, 'prompt_tokens'))} | "
              f"{fmt(m(rb, 'output_tokens'))} → {fmt(m(ra, 'output_tokens'))} |")

    print("\n## 유형별 내용과 판정\n")
    print("| 유형 | 근거 없는 묶음 중 빈 목록 | 핵심 문장 (합) | Reduce 입력 안 '확인할 수 없다' (합) | 최종 답 속 '확인할 수 없다' (합) | "
          "다른 언어로 답한 묶음 (합) | 판정: 같음 · 조금 다름 · 많이 다름 |")
    print("|---|--:|--:|--:|--:|--:|---|")
    for name, lo, hi in TYPES + [("전체", 1, 45)]:
        qs = [q for q in ids if lo <= int(q[1:]) <= hi]
        if not qs:
            continue
        s = lambda d, k: sum(d[q][k] or 0 for q in qs)
        ne, el = s(ra, "no_evidence"), s(ra, "empty_list")
        counts = " · ".join(str(sum(judge.get(q, {}).get("change") == c for q in qs)) for c in ("같음", "조금 다름", "많이 다름"))
        both = [q for q in qs if rb[q]["hedges"] is not None and ra[q]["hedges"] is not None]
        hed = f"{sum(rb[q]['hedges'] for q in both)} → {sum(ra[q]['hedges'] for q in both)}"
        print(f"| {name} | {f'{el:,} / {ne:,} ({100 * el / ne:.0f}%)' if ne else '-'} | {s(rb, 'key_points'):,} → {s(ra, 'key_points'):,} | "
              f"{s(rb, 'cant_in_reduce'):,} → {s(ra, 'cant_in_reduce'):,} | {hed} | {s(rb, 'foreign_batches')} → {s(ra, 'foreign_batches')} | "
              f"{counts if judge else '-'} |")
    for folder in args.natural + args.sameday:
        nat = load([folder])
        qs = [q for q in nat if q in rb and rb[q]["hedges"] is not None and hedges(nat[q]) is not None]
        print(f"| (재실행) {Path(folder).name} | | | | {sum(rb[q]['hedges'] for q in qs)} → {sum(hedges(nat[q]) for q in qs)} ({len(qs)}문항) | | |")

    if rs:
        print("\n## 같은 날 기준 (작업 전 방식 재실행 → 작업 후)\n")
        print("| 문항 | 유형 | 시간(초) | map 단계(초) | 호출 시간 합 ÷ 25(초) | 가장 느린 호출(초) | 10초 넘는 호출 | "
              "근거 없는 호출 지연 중앙값(초) | 판정: 재실행 / 작업 후 |")
        print("|---|---|--:|--:|--:|--:|--:|--:|---|")
        for q in sorted(rs):
            if q not in ra:
                continue
            chk = f" (확인 {fmt(rc[q]['seconds'])})" if q in rc else ""
            print(f"| {q} | {kind(q)} | {fmt(rs[q]['seconds'])}{chk} → {fmt(ra[q]['seconds'])} | {fmt(rs[q]['map_seconds'])} → {fmt(ra[q]['map_seconds'])} | "
                  f"{fmt(rs[q]['lat_sum_25'], 1)} → {fmt(ra[q]['lat_sum_25'], 1)} | {fmt(rs[q]['lat_max'], 1)} → {fmt(ra[q]['lat_max'], 1)} | "
                  f"{rs[q]['n_over_10s']} → {ra[q]['n_over_10s']} | {fmt(med(rs[q]['lat_empty']), 2)} → {fmt(med(ra[q]['lat_empty']), 2)} | "
                  f"{judge_s.get(q, {}).get('change', '-')} / {judge.get(q, {}).get('change', '-')} |")
        qs = [q for q in rs if q in ra]
        print(f"| 합 | | {fmt(sum(rs[q]['seconds'] for q in qs))} → {fmt(sum(ra[q]['seconds'] for q in qs))} | "
              f"{fmt(sum(rs[q]['map_seconds'] for q in qs))} → {fmt(sum(ra[q]['map_seconds'] for q in qs))} | "
              f"{fmt(sum(rs[q]['lat_sum_25'] for q in qs), 1)} → {fmt(sum(ra[q]['lat_sum_25'] for q in qs), 1)} | | | | |")

    print("\n## 분석\n")
    if judge and args.judge_natural:
        nat = [r for path in args.judge_natural for r in csv.DictReader(open(path, encoding="utf-8-sig"))]
        a, n1 = sum(r["change"] == "많이 다름" for r in judge.values()), len(judge)
        c, n2 = sum(r["change"] == "많이 다름" for r in nat), len(nat)
        print(f"- `많이 다름`: 작업 후 {a}/{n1}, 자연 변동 {c}/{n2}. 피셔 정확 검정(양측) p = {fisher(a, n1, c, n2):.2f}")
    for label, folders in [("작업 후", None)] + [(f"재실행 {Path(f).name}", [f]) for f in args.natural + args.sameday]:
        d = after if folders is None else load(folders)
        qs = [q for q in d if q in before and hedges(before[q]) is not None and hedges(d[q]) is not None]
        if qs:
            up = sum(hedges(d[q]) > hedges(before[q]) for q in qs)
            down = sum(hedges(d[q]) < hedges(before[q]) for q in qs)
            print(f"- 최종 답의 단서 표현이 작업 전보다 늘어난 문항 ({label}): {up}/{len(qs)} ({100 * up / len(qs):.0f}%), 줄어든 문항 {down}")
    spec = [q for q in ids if int(q[1:]) <= 30]
    for label, d, qs in (("작업 전, 개별 질문", before, spec), ("작업 후, 개별 질문", after, spec)) + (
            (("같은 날 재실행", same, [q for q in same if int(q[1:]) <= 30]), ("작업 후, 같은 문항", after, [q for q in same if int(q[1:]) <= 30]))
            if same else ()):
        slow = [(e, b["output_tokens"], x) for q in qs
                for (x, e), b in zip(latencies(d[q]), sorted(d[q]["batches"], key=lambda b: b["index"])) if x > 10]
        e = [s for s in slow if s[0]]
        print(f"- 10초 넘는 호출 ({label}, {len(qs)}문항): {len(slow)}개, 그중 근거 없는 호출 {len(e)}개"
              + (f" (보이는 출력 중앙값 {med([s[1] for s in e]):.0f}토큰, 지연 중앙값 {med([s[2] for s in e]):.1f}초)" if e else ""))
    over = lambda r: r["map_seconds"] - r["lat_sum_25"]  # Map 단계 가운데 느린 호출이 더한 시간
    for name, lo, hi in TYPES:
        qs = [q for q in ids if lo <= int(q[1:]) <= hi]
        if qs:
            print(f"- Map 단계 − 호출 시간 합 ÷ 25 ({name}, 중앙값): {fmt(med([over(rb[q]) for q in qs]), 1)} → {fmt(med([over(ra[q]) for q in qs]), 1)}초")
    for q in sorted(rs):
        if q in ra:
            print(f"- Map 단계 − 호출 시간 합 ÷ 25 ({q}, 같은 날 재실행 → 작업 후): {fmt(over(rs[q]), 1)} → {fmt(over(ra[q]), 1)}초")

    blocks = query_log_blocks()
    print("\n## query.log (실행마다 API가 센 토큰)\n")
    print("| 실행 | 문항 | 요청 | 실패 | 입력 | 출력 | 문항당 입력 | 문항당 출력 |")
    print("|---|--:|--:|--:|--:|--:|--:|--:|")
    for folder in args.after + args.sameday:
        b, n = block_for(folder, blocks), len(load([folder]))
        if b:
            print(f"| {Path(folder).name} | {n} | {b['attempted_request_count']:,} | {b['failed_response_count']} | {b['prompt_tokens']:,} | "
                  f"{b['completion_tokens']:,} | {b['prompt_tokens'] / n:,.0f} | {b['completion_tokens'] / n:,.0f} |")
    run = json.loads((Path(args.before) / "run.json").read_text(encoding="utf-8"))
    tot = run.get("query_log_metrics", {}).get("total")
    if tot:
        print(f"| 작업 전 28문항 (run.json) | 28 | {tot['requests']:,} | {tot['failed']} | {tot['prompt_tokens']:,} | {tot['completion_tokens']:,} | "
              f"{tot['prompt_tokens'] / 28:,.0f} | {tot['completion_tokens'] / 28:,.0f} |")

    print("\n## 문항별\n")
    print("| 문항 | 유형 | 판정 | 상태 | 시간(초) | 입력 토큰 | 핵심 문장 | Reduce 입력 | 근거 없는 묶음 → 빈 목록 | 글자 수 |")
    print("|---|---|---|---|--:|--:|--:|--:|--:|--:|")
    for q in ids:
        b, a = rb[q], ra[q]
        st_ = b["status"] if b["status"] == a["status"] else f"{b['status']} → {a['status']}"
        print(f"| {q} | {kind(q)} | {judge.get(q, {}).get('change', '-')} | {st_} | {fmt(b['seconds'])} → {fmt(a['seconds'])} | "
              f"{fmt(b['prompt_tokens'])} → {fmt(a['prompt_tokens'])} | {b['key_points']} → {a['key_points']} | {b['reduce']} → {a['reduce']} | "
              f"{a['no_evidence']} → {a['empty_list']} | {b['chars']:,} → {a['chars']:,} |")
    for q in ids:
        j = judge.get(q, {})
        if j.get("change") == "많이 다름":
            print(f"\n- {q} 빠진 내용: {j.get('missing') or '없음'}\n  새 내용: {j.get('added') or '없음'}")


if __name__ == "__main__":
    main()
