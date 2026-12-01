"""가지치기·조기 종료와 맵리듀스 1번(인용 빼기)을 합친 실행(docs/mapreduce.md 7단계)을 정리해 마크다운으로 출력한다.
LLM을 부르지 않는다. 정리한 글은 docs/mapreduce_result.md 8절에 있다.

예)
  python combined_result.py

비교하는 기록 (모두 results/ 아래)
  작업 전       20261127-211144_L2_before            graphrag 그대로 (2026-11-25~27)
  가지치기만    20261129-212320_L2_after             팀원의 작업 후 (2026-11-29, 다른 컴퓨터)
  합침          20261201-144229_L2_pruning_mr*       --pruning --strip-citations (2026-12-01)
  같은 날 기준  20261201-144229_L2_pruning_sameday*  같은 날 가지치기만 (Q03 Q12 Q24 Q33 Q42)
  확인          20261201-144229_L2_pruning_check*    합친 실행의 중간과 끝에 가지치기만 (Q24, Q42)
판정은 pruning_compare.py --judge가 남긴 CSV를 읽는다(docs/mapreduce_result.md의 "다시 계산하는 방법").

가지치기 경로는 25묶음을 한꺼번에 보내고, 가장 느린 호출이 끝나야 다음 차례를 보낸다. 그래서 기록의 batches[].seconds는
기다림 없는 호출 시간이고, Map 단계는 차례마다 가장 느린 호출 시간의 합이다. graphrag 기본 경로의 기록은 기다림을 포함한
끝난 시각이라 계산이 다르다(mapreduce_result.py).
"""
from __future__ import annotations

import csv
import json
import re
import statistics as st
import sys
from datetime import datetime
from pathlib import Path

from mapreduce_result import TYPES, fisher, kind, reduce_n

HERE = Path(__file__).resolve().parent
RESULTS = HERE / "results"
BEFORE, PRUNE, RUN = "20261127-211144_L2_before", "20261129-212320_L2_after", "20261201-144229_L2"
COMB = [f"{RUN}_pruning_mr", f"{RUN}_pruning_mr_Q02Q10", f"{RUN}_pruning_mr_plain"]
SAME = [f"{RUN}_pruning_sameday", f"{RUN}_pruning_sameday_plain"]
CHECK = [f"{RUN}_pruning_check", f"{RUN}_pruning_check_plain"]
JUDGES = {  # 비교 이름 → 판정 CSV (pruning_compare.py --judge)
    "작업 전 → 가지치기만": ["pruning_compare_20261129-212320_L2_after.csv"],
    "작업 전 → 합침": [f"mapreduce_compare_{RUN}_pruning_mr.csv"],
    "작업 전 → 작업 전 재실행 (자연 변동)": ["pruning_compare_20261129-212320_L2_before_rerun.csv",
                                    "mapreduce_compare_20261130-211319_L2_before_sameday.csv",
                                    "mapreduce_compare_20261130-212135_L2_before_check.csv"],
    "가지치기만 → 합침": [f"mapreduce_compare_{RUN}_pruning_mr_vs_pruning.csv"],
    "가지치기만 → 가지치기만 재실행": [f"mapreduce_compare_{RUN}_pruning_sameday.csv", f"mapreduce_compare_{RUN}_pruning_check.csv"],
}
LABELS = ("같음", "조금 다름", "많이 다름")
STATUS_KO = {"answered": "응답", "no_data": "답 없음"}
METRICS = re.compile(r"(\d{4}-\d{2}-\d{2} \d{2}:\d{2}:\d{2})\.\d+ - INFO - graphrag_llm\.metrics\.log_metrics_writer - "
                     r"Metrics for ([^:\n]+): (\{.*?\n\})", re.S)


def load(folders: list[str]) -> dict[str, dict]:
    recs: dict[str, dict] = {}
    for folder in folders:
        for p in sorted((RESULTS / folder / "records").glob("Q??.json")):
            recs[p.stem] = json.loads(p.read_text(encoding="utf-8"))
    return recs


def batches(rec: dict) -> list[dict]:
    return sorted(rec["batches"], key=lambda b: b["index"])


def timing(rec: dict) -> dict:
    lat = [b["seconds"] for b in batches(rec)]
    waves = [lat[i:i + 25] for i in range(0, len(lat), 25)]
    return {"seconds": rec["seconds"], "order": rec["pruning"]["order_seconds"], "map": sum(max(w) for w in waves),
            "lat25": sum(lat) / 25, "median": st.median(lat), "calls": len(lat),
            "out": st.mean(b["output_tokens"] for b in rec["batches"])}


def judge_rows(names: list[str]) -> list[dict]:
    rows = []
    for name in names:
        path = RESULTS / name
        if not path.exists():
            sys.exit(f"판정 CSV가 없다: {path} (docs/mapreduce_result.md의 \"다시 계산하는 방법\"을 먼저 실행한다)")
        rows += list(csv.DictReader(open(path, encoding="utf-8-sig")))
    return rows


def api_block(folder: str, blocks: list[dict], model: str) -> dict | None:
    """실행 하나가 끝날 때 query.log에 남는 모델별 Metrics 블록. 그 실행의 첫 문항 시작 시각 뒤에 처음 나온 것이다."""
    first = min(datetime.fromisoformat(r["started_at"]).replace(tzinfo=None) for r in load([folder]).values())
    later = [b for b in blocks if b["model"].split("/")[-1] == model and datetime.fromisoformat(b["at"]) >= first]
    return later[0] if later else None


def pct(a: float, b: float) -> str:
    return f"{(b - a) / a:+.1%}".replace("-", "−") if a else "-"


def main() -> None:
    for stream in (sys.stdout, sys.stderr):
        stream.reconfigure(encoding="utf-8", errors="replace")
    before, prune, comb, same, check = load([BEFORE]), load([PRUNE]), load(COMB), load(SAME), load(CHECK)
    ids = sorted(prune.keys() & comb.keys())

    print("## 토큰과 호출 (기록의 Map 추정치)\n")
    print("| 유형 | Map 호출: 작업 전 → 가지치기만 → 합침 | Map 입력: 작업 전 → 가지치기만 → 합침 | 가지치기만 대비 | 작업 전의 몇 % |")
    print("|---|---|---|--:|--:|")
    for name, lo, hi in TYPES + [("전체", 1, 45)]:
        qs = [q for q in ids if lo <= int(q[1:]) <= hi]
        calls = [sum(len(d[q]["batches"]) for q in qs) for d in (before, prune, comb)]
        tok = [sum(d[q]["usage_estimate"]["prompt_tokens"] for q in qs) for d in (before, prune, comb)]
        print(f"| {name} | {calls[0]:,} → {calls[1]:,} → {calls[2]:,} | {tok[0] / 1e6:.1f}M → {tok[1] / 1e6:.1f}M → {tok[2] / 1e6:.1f}M | "
              f"{pct(tok[1], tok[2])} | {tok[2] / tok[0]:.0%} |")
    out = [sum(d[q]["usage_estimate"]["output_tokens"] for q in ids) for d in (prune, comb)]
    print(f"\n- 보이는 출력(기록): 가지치기만 {out[0]:,} → 합침 {out[1]:,} ({pct(*out)})")
    ta = tb = n = both = 0
    for q in ids:  # 같은 자리(index)에 같은 보고서 번호로 묶인 묶음끼리: 인용 빼기만의 효과
        bc = {b["index"]: b for b in comb[q]["batches"]}
        both += min(len(prune[q]["batches"]), len(comb[q]["batches"]))
        for b in prune[q]["batches"]:
            c = bc.get(b["index"])
            if c and c["report_ids"] == b["report_ids"]:
                ta, tb, n = ta + b["prompt_tokens"], tb + c["prompt_tokens"], n + 1
    print(f"- 같은 자리에 같은 보고서로 묶인 묶음 {n:,}개 (두 실행이 함께 읽은 자리 {both:,}개 중): Map 입력 {ta:,} → {tb:,} ({pct(ta, tb)})")
    stop = lambda d: ", ".join(f"{s} {sum(d[q]['pruning']['stop_reason'] == s for q in ids)}" for s in ("no_gain", "no_key_points", "all_read"))
    print(f"- 멈춘 이유: 가지치기만 {stop(prune)} · 합침 {stop(comb)}")
    changed = [q for q in ids if len(prune[q]["batches"]) != len(comb[q]["batches"])]
    more = sum(len(comb[q]["batches"]) > len(prune[q]["batches"]) for q in changed)
    print(f"- 읽은 묶음 수가 달라진 문항 {len(changed)}개 (늘어남 {more}, 줄어듦 {len(changed) - more}): "
          + ", ".join(f"{q} {len(prune[q]['batches'])}→{len(comb[q]['batches'])}" for q in changed))

    print("\n## API 집계 (query.log, Map·Reduce·번역 호출)\n")
    log = HERE / "enron" / "logs" / "query.log"
    blocks = [{"at": m.group(1), "model": m.group(2), **json.loads(m.group(3))}
              for m in METRICS.finditer(log.read_text(encoding="utf-8", errors="replace"))] if log.exists() else []
    model = next(iter(comb.values()))["settings"]["model"]
    print("| 실행 | 문항 | 요청 | 실패 | 입력 | 출력 |")
    print("|---|--:|--:|--:|--:|--:|")
    for folder in COMB + SAME + CHECK:
        b = api_block(folder, blocks, model)
        if b:
            print(f"| `{folder}` | {len(load([folder]))} | {b['attempted_request_count']:,} | {b['failed_response_count']} | "
                  f"{b['prompt_tokens']:,} | {b['completion_tokens']:,} |")
    tot = json.loads((RESULTS / BEFORE / "run.json").read_text(encoding="utf-8")).get("query_log_metrics", {}).get("total")
    if tot:
        print(f"| 작업 전 28문항 (run.json) | 28 | {tot['requests']:,} | {tot['failed']} | {tot['prompt_tokens']:,} | {tot['completion_tokens']:,} |")

    print("\n## 시간: 같은 날, 호출 수가 같은 쌍 (가지치기만 → 합침)\n")
    print("| 문항 (호출 수) | 가지치기만 기록 | 시간 (초) | 번역·순서 (초) | Map 단계 (초) | 호출 시간 합 ÷ 25 (초) | 호출 지연 중앙값 (초) | 호출당 보이는 출력 (토큰) |")
    print("|---|---|--:|--:|--:|--:|--:|--:|")
    pairs = []
    for q in sorted(same.keys() | check.keys()):
        for label, d in (("같은 날 기준", same), ("확인", check)):
            if q in d and len(d[q]["batches"]) == len(comb[q]["batches"]):
                pairs.append((q, label, timing(d[q]), timing(comb[q])))
                break
    for q, label, a, b in pairs:
        print(f"| {q} ({a['calls']}) | {label} | {a['seconds']:.0f} → {b['seconds']:.0f} | {a['order']:.1f} → {b['order']:.1f} | "
              f"{a['map']:.1f} → {b['map']:.1f} | {a['lat25']:.1f} → {b['lat25']:.1f} | {a['median']:.2f} → {b['median']:.2f} | "
              f"{a['out']:.0f} → {b['out']:.0f} |")
    s = lambda k, i: sum(p[i][k] for p in pairs)
    print(f"| 합 | | {s('seconds', 2):.0f} → {s('seconds', 3):.0f} | | {s('map', 2):.1f} → {s('map', 3):.1f} | "
          f"{s('lat25', 2):.1f} → {s('lat25', 3):.1f} | | |")

    print("\n## 같은 날 5문항: 읽은 묶음 수와 시간\n")
    print("| 문항 | 유형 | 읽은 묶음: 가지치기만 (11/29) · 같은 날 기준 · 확인 → 합침 | 시간 (초): 같은 날 기준 (확인) → 합침 |")
    print("|---|---|---|---|")
    for q in sorted(same):
        chk_n = f"{len(check[q]['batches'])}" if q in check else "-"
        chk_s = f" ({check[q]['seconds']:.0f})" if q in check else ""
        print(f"| {q} | {kind(q)} | {len(prune[q]['batches'])} · {len(same[q]['batches'])} · {chk_n} → {len(comb[q]['batches'])} | "
              f"{same[q]['seconds']:.0f}{chk_s} → {comb[q]['seconds']:.0f} |")
    print(f"| 합 | | 같은 날 기준 {sum(len(same[q]['batches']) for q in same)} → {sum(len(comb[q]['batches']) for q in same)} | "
          f"{sum(same[q]['seconds'] for q in same):.0f} → {sum(comb[q]['seconds'] for q in same):.0f} |")

    print("\n## 질문 번역과 읽는 순서\n")
    diff = [q for q in ids if prune[q]["pruning"]["question_en"].strip() != comb[q]["pruning"]["question_en"].strip()]

    def same_prefix(q: str) -> int:
        a, b, k = batches(prune[q]), batches(comb[q]), 0
        while k < min(len(a), len(b)) and a[k]["report_ids"] == b[k]["report_ids"]:
            k += 1
        return k

    eq = [same_prefix(q) for q in ids if q not in diff]
    ne = [same_prefix(q) for q in diff]
    print(f"- 영어 번역이 가지치기만 기록과 다른 문항: {len(diff)}/{len(ids)}")
    print(f"- 앞에서부터 같은 묶음 수 중앙값: 번역이 같은 {len(eq)}문항 {st.median(eq) if eq else '-'}, 번역이 다른 {len(ne)}문항 {st.median(ne) if ne else '-'}")

    print("\n## 응답 변화 (pruning_compare.py 판정)\n")
    J = {name: judge_rows(names) for name, names in JUDGES.items()}
    big = lambda rows: sum(r["change"] == "많이 다름" for r in rows)
    print("| 비교 | 문항 | " + " | ".join(LABELS) + " | 읽기 유지 | 인용 유지 |")
    print("|---|--:|--:|--:|--:|--:|--:|")
    for name, rows in J.items():
        keep = [float(r["read_keep"]) for r in rows if r.get("read_keep")]
        cite = [float(r["cite_keep"]) for r in rows if r.get("cite_keep")]
        print(f"| {name} | {len(rows)} | " + " | ".join(str(sum(r["change"] == c for r in rows)) for c in LABELS)
              + f" | {100 * st.mean(keep):.0f}% | {100 * st.mean(cite):.0f}% |")
    for a, b in (("작업 전 → 합침", "작업 전 → 작업 전 재실행 (자연 변동)"), ("작업 전 → 합침", "작업 전 → 가지치기만"),
                 ("가지치기만 → 합침", "가지치기만 → 가지치기만 재실행")):
        x, y = J[a], J[b]
        print(f"- 피셔 정확 검정 `많이 다름` {a} {big(x)}/{len(x)} 대 {b} {big(y)}/{len(y)}: p = {fisher(big(x), len(x), big(y), len(y)):.2f}")
    for name in ("작업 전 → 가지치기만", "작업 전 → 합침", "가지치기만 → 합침"):
        print(f"- `많이 다름` ({name}): {', '.join(sorted(r['id'] for r in J[name] if r['change'] == '많이 다름'))}")

    print("\n## 답 없음\n")
    for label, d in (("작업 전", before), ("가지치기만", prune), ("합침", comb), ("같은 날 기준", same), ("확인", check)):
        print(f"- {label}: {', '.join(sorted(q for q, r in d.items() if r['status'] == 'no_data')) or '없음'}")

    print("\n## 문항별 (가지치기만 → 합침)\n")
    jb = {r["id"]: r["change"] for r in J["작업 전 → 합침"]}
    jp = {r["id"]: r["change"] for r in J["작업 전 → 가지치기만"]}
    jc = {r["id"]: r["change"] for r in J["가지치기만 → 합침"]}
    print("| 문항 | 유형 | 작업 전 대비 판정: 가지치기만 / 합침 | 가지치기만 → 합침 판정 | 상태 | 읽은 묶음 | Map 입력 | Reduce 입력 문장 | 시간 (초, 참고) |")
    print("|---|---|---|---|---|--:|--:|--:|--:|")
    for q in ids:
        p, c = prune[q], comb[q]
        status = STATUS_KO[c["status"]] if p["status"] == c["status"] else f"{STATUS_KO[p['status']]} → {STATUS_KO[c['status']]}"
        print(f"| {q} | {kind(q)} | {jp.get(q, '-')} / {jb.get(q, '-')} | {jc.get(q, '-')} | {status} | "
              f"{len(p['batches'])} → {len(c['batches'])} | {p['usage_estimate']['prompt_tokens']:,} → {c['usage_estimate']['prompt_tokens']:,} | "
              f"{reduce_n(p)} → {reduce_n(c)} | {p['seconds']:.0f} → {c['seconds']:.0f} |")


if __name__ == "__main__":
    main()
