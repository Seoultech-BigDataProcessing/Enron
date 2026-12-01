# 질문 응답 기록

- 실행: 2026-12-01T14:46:21+09:00 (갱신 2026-12-01T15:01:06+09:00)
- 설정: 층 2 · 동적 선택 끔 · 응답 형식 Multiple Paragraphs · 공통 지시문 + 유형별 지시문 + 질문 전송 · 모델 gpt-6-luna
- 맵리듀스 작업: Map 지시문 `설정 그대로` · 묶음 글의 엔티티·관계 인용 지움 (docs/mapreduce.md)
- 진행: 28 / 28문항 기록 (응답 24, 답 없음 4)
- 추정 사용량: 입력 18,423,901 · 출력 454,398 토큰 ≈ $2.04 (map 단계 토큰 × 캐시 없는 단가 기준 추정이라 캐시가 적용되면 실제는 더 낮다. 정확한 금액은 OpenAI 콘솔)
- 응답의 `[Data: Reports (n)]`에서 n은 커뮤니티 보고서 번호다 (community_reports.parquet의 community 열).

| ID | 주제 | 상태 | 인용 보고서 수 |
|---|---|---|---|
| Q01 | 발전 프로젝트의 설비용량 | 응답 | 4 |
| Q03 | 캘리포니아 전력 환급 논의 금액 | 응답 | 14 |
| Q04 | 캘리포니아 천연가스 수송 계획 | 응답 | 10 |
| Q05 | 캘리포니아 전력 부족 전망 | 답 없음(정형 문장) | 0 |
| Q06 | 캘리포니아 발전소 건설 인센티브 | 답 없음(정형 문장) | 0 |
| Q07 | 다볼 발전회사 지분 | 응답 | 5 |
| Q08 | 미국 지역 송전기구의 최대부하 | 답 없음(정형 문장) | 0 |
| Q09 | 텍사스 전력시장 합병 검토 | 응답 | 2 |
| Q11 | 직접구매 중단 기준일 | 응답 | 10 |
| Q12 | DWR 장기계약 비용 | 답 없음(정형 문장) | 0 |
| Q13 | PG&E 채권 신고와 재편안 | 응답 | 6 |
| Q14 | 미 동남부 송전기구 조정 | 응답 | 15 |
| Q15 | 9월 출장 직원 귀가 지원 | 응답 | 1 |
| Q16 | 미국 발전소 다중오염물질 규제안 | 응답 | 5 |
| Q17 | 다이너지 합병 발표의 투자 계획 | 응답 | 5 |
| Q18 | 거래상대방 담보 | 응답 | 3 |
| Q19 | 12월 추가 파산 신청 법인 | 응답 | 1 |
| Q20 | 다볼 미지급금과 지급보증 | 응답 | 15 |
| Q21 | 직접구매 중단과 기존 계약 검증 | 응답 | 8 |
| Q22 | DWR 계약 비용과 소비자 요금 | 응답 | 15 |
| Q23 | PG&E 파산 절차와 사업 분리 | 응답 | 7 |
| Q24 | 캘리포니아 도매전력 환급 절차 | 응답 | 13 |
| Q25 | 미 동북부 지역 송전기구 통합 | 응답 | 11 |
| Q26 | SEC 조사 대응과 정보 공개 | 응답 | 14 |
| Q27 | 퇴직급여 검토와 인력 감축 후 지원 | 응답 | 11 |
| Q28 | NEPOOL 재무보증과 선납 협상 | 응답 | 6 |
| Q29 | 교토의정서 이행과 배출권거래 | 응답 | 5 |
| Q30 | 다볼 발전사업 협상 | 응답 | 19 |

## Q01 · 발전 프로젝트의 설비용량

*상위 몇 개 · 응답 · 27초 · 읽은 보고서 807개 · 묶음 75개 · 점수 붙은 핵심 문장 3개*

**질문**

> 10월 Project Phoenix 발전사업 검토와 같은 달 거래 심사(underwriters) 회의에 나온 신규 거래 요약들을 비교할 때, 설비용량이 가장 큰 발전사업 세 곳은 어디인가? 사업명과 MW를 적고 동률을 표시하라.

**응답**

> 제공된 자료만으로는 질문에서 지정한 **10월 Project Phoenix 검토와 같은 달 underwriters 회의의 신규 거래 요약에 모두 포함된 발전사업** 중 설비용량 상위 세 곳을 확정할 수 없습니다. 확인 가능한 용량을 단순 비교하면 FPL/Kelley 1,080 MW, NRG/Gila Bend 800 MW, FPL/Anderson 540 MW이며 동률은 없습니다. 하지만 Project Phoenix 검토 대상 세 사업 가운데 자료에 이름이 명시된 것은 FPL/Anderson뿐이고, 이 세 사업이 모두 10월 거래 요약에 포함됐는지는 확인되지 않습니다. 따라서 이 순위를 질문의 범위에 해당하는 최종 순위로 볼 수는 없습니다. [Data: Reports (734, 4009)]
>
> 10월 26일 underwriters 회의에서 발표된 거래로 확인되는 Columbia 프로젝트는 워싱턴주 롱뷰의 복합화력 사업으로 290 MW입니다. 한편 Allegheny/La Paz 복합화력은 1,080 MW로 제시되지만, 해당 자료는 이 사업이 10월 회의에 나왔다고 특정하지 않습니다. [Data: Reports (907)] [Data: Reports (3926)]

**응답이 인용한 보고서**

- 734 · L1 · NRG, FPL, and Regional Power Projects
- 4009 · L2 · NRG and the Gila Bend Generation Projects
- 907 · L2 · Columbia Deal, Jake Thomas, and Tariff Discussions
- 3926 · L2 · Steve Montovano and Enron’s Eastern Seaboard Operations

## Q03 · 캘리포니아 전력 환급 논의 금액

*상위 몇 개 · 응답 · 29초 · 읽은 보고서 853개 · 묶음 75개 · 점수 붙은 핵심 문장 15개*

**질문**

> 7월 CAISO의 캘리포니아 전력 환급 추정 하향 보도에서 주정부 주장, CAISO가 FERC에 제출한 수정 추정, FERC 행정판사 전망, 전력공급자 합의 제안의 금액을 비교하라. 금액이 큰 세 항목의 주체·금액·성격을 밝혀라.

**응답**

> ### 확인 가능한 금액
>
> 제공된 보고서만으로는 네 항목의 금액을 동일한 기준으로 비교해 상위 세 항목을 정할 수 없습니다. 7월 보도에서 언급된 **CAISO의 FERC 제출 수정 추정액**과 **FERC 행정판사의 전망액**은 구체적으로 확인되지 않습니다. [Data: Reports (1632, 385, 2461, 90, 1635, +more)]
>
> 확인되는 주정부 수치는 캘리포니아주가 발전사로부터 환급받겠다고 주장한 **89억 달러**입니다. 이는 확정 환급액이 아닌 주장액이며, Wagner 행정판사는 그 청구액의 입증이 충분하지 않다고 판단했습니다. [Data: Reports (382, 2405)]
>
> 전력공급자들의 합의 제안 총액은 **7억 1,610만 달러**였습니다. 이는 협상 중 제안된 환급액이며, 15일간의 협상은 2001년 7월 9일 합의 없이 끝났습니다. [Data: Reports (2401, 2757, 1496)]
>
> ### 순위 판단의 한계
>
> CAISO가 공급자들의 가격 전략과 관련해 잠재적 초과이익을 약 **63억 달러**로 추산했다는 보도도 있지만, 이 수치가 질문에서 지정한 ‘FERC 제출 수정 환급 추정액’인지는 확인되지 않으므로 그 항목의 금액으로 간주할 수 없습니다. [Data: Reports (1753)]
>
> 따라서 명확히 확인되는 두 금액만 놓고 보면 주정부 주장액 89억 달러가 공급자 제안액 7억 1,610만 달러보다 큽니다. 그러나 CAISO 수정 추정액과 행정판사 전망액이 빠져 있어, **요구된 네 항목 가운데 금액이 큰 세 항목의 순위는 확정할 수 없습니다.** [Data: Reports (2535, 2757, 2507, 3120)]

**응답이 인용한 보고서** (목록 일부 생략: +more)

- 1632 · L2 · California Energy-Crisis Power Procurement and Financing
- 385 · L1 · CAISO, FERC, and California Electricity Markets
- 2461 · L2 · Cal PX, FERC Proceedings, and California Electricity Refunds
- 90 · L1 · Enron Western Energy Regulatory Affairs Network
- 1635 · L2 · California Power-Market Refunds and Federal Oversight
- 382 · L1 · California Power Refunds and FERC Market Proceedings
- 2405 · L2 · California Power Refund Proceeding and Curtis Wagner
- 2401 · L2 · California Power Refund Settlement Talks
- 2757 · L2 · Enron Settlement Process and Supplier Offer
- 1496 · L2 · Edison, SB 78, and Supplier Disputes
- 1753 · L2 · California Power Refund and PG&E Negotiations
- 2535 · L2 · FERC Refund Orders and Ninth Circuit Jurisdiction Dispute
- 2507 · L2 · Senate Governmental Affairs Hearing on California Energy
- 3120 · L2 · U.S. Congress and Federal Energy Policy

## Q04 · 캘리포니아 천연가스 수송 계획

*상위 몇 개 · 응답 · 33초 · 읽은 보고서 506개 · 묶음 50개 · 점수 붙은 핵심 문장 9개*

**질문**

> 3월 말 엔론이 지지한 Kern River·El Paso 긴급 증설안과 6월 Kramer Junction 보도에 제시된 증설 용량 또는 확정 인도 용량을 비교하라. 큰 세 항목을 일일 백만 입방피트(MMcf/d)로 환산하고 시설별로 어떤 계획인지 적어라.

**응답**

> 제공된 보고서만으로는 질문에서 지정한 **3월 말 엔론 지지**나 **6월 Kramer Junction 보도**의 날짜와 관련성을 모두 확인할 수 없습니다. 따라서 아래는 보고서에 명시된 관련 용량을 큰 순서로 정리한 것이며, 엔론의 지지 사실이나 각 수치가 해당 시점의 보도에 속한다는 점은 확인되지 않습니다. [Data: Reports (19, 3166, 519, 3172)]
>
> 1. **500 MMcf/d — Kramer Junction 제안 계량소의 최대 확정 인도 용량.** 이는 수취 지점 용량과는 별개의 수치입니다. [Data: Reports (519, 3172, 3173)]
> 2. **230 MMcf/d — El Paso Line 2000 전환 계획.** 보고서에는 El Paso 남부 시스템에 약 230,000 Mcf/d의 용량을 더하는 제안으로 설명되어 있으며, 여름 시스템 시험 중 발생할 수 있는 중단에 대비해 유연성을 제공하려는 목적이었습니다. [Data: Reports (19, 3204)]
> 3. **200 MMcf/d — Kramer Junction 제안 수취 지점 용량.** 이는 위의 500 MMcf/d 확정 인도 용량과 다른 항목입니다. [Data: Reports (519, 3172)]
>
> 참고로 Kern River 긴급 증설안에는 **135 MMcf/d**의 추가 수송 용량이 제시되어 있습니다. 이는 위 세 항목보다 작아 상위 세 값에는 들지 않습니다. 보고서는 이를 제안·조건부 증설로 다루며, 실제 가동 여부는 확인하지 않습니다. [Data: Reports (3166, 3161, 517)]
>
> 따라서 세 수치가 모두 같은 종류의 용량을 뜻하는 것은 아닙니다. 특히 Kramer Junction의 500 MMcf/d는 확정 인도 용량, 200 MMcf/d는 수취 지점 용량입니다. 보고서에 환산 기준이 제시되지 않은 Dth/d 수치는 이 순위에 포함하지 않았습니다. [Data: Reports (3175, 3177)]

**응답이 인용한 보고서**

- 19 · L0 · El Paso and California Gas Pipeline Regulation
- 3166 · L2 · Williams’ California Emergency Action and Kern River Expansion Projects
- 519 · L1 · Kern River, Wheeler Ridge, and California Gas Expansion
- 3172 · L2 · Kern River Gas Transmission Expansion Network
- 3173 · L2 · Wheeler Ridge, Kern River, and SoCalGas
- 3204 · L2 · El Paso Expansion Proposal and Summer System Testing
- 3161 · L2 · Kern River Pipeline Expansion and SoCal Gas Rights
- 517 · L1 · Kern River Pipeline Expansions and Capacity Rights
- 3175 · L2 · Kern River Expansion and FERC Approval
- 3177 · L2 · Topock, Mojave, and El Paso Gas Infrastructure

## Q05 · 캘리포니아 전력 부족 전망

*상위 몇 개 · 답 없음(정형 문장) · 12초 · 읽은 보고서 527개 · 묶음 50개 · 점수 붙은 핵심 문장 0개*

**질문**

> 2월 말 보도에 인용된 캘리포니아 계통운영기관의 5~8월 전망에서 전력 부족량이 가장 큰 세 달은 언제인가? 기본 전망을 기준으로 각 달의 부족량을 MW로 적어라.

**응답**

> I am sorry but I am unable to answer this question given the provided data.

## Q06 · 캘리포니아 발전소 건설 인센티브

*상위 몇 개 · 답 없음(정형 문장) · 11초 · 읽은 보고서 520개 · 묶음 50개 · 점수 붙은 핵심 문장 0개*

**질문**

> 캘리포니아 행정명령 D-32-01의 발전소 건설 인센티브를 가동 개시일과 평균 출력 구간별로 비교하라. 여섯 조합 중 MW당 지급 단가가 가장 높은 세 조합과 금액은 무엇인가?

**응답**

> I am sorry but I am unable to answer this question given the provided data.

## Q07 · 다볼 발전회사 지분

*상위 몇 개 · 응답 · 25초 · 읽은 보고서 530개 · 묶음 50개 · 점수 붙은 핵심 문장 5개*

**질문**

> 9월과 11월에 공유된 다볼 발전회사 관련 보도에 나타난 지분 구조에서 지분율이 가장 높은 주주 두 곳은 어디인가? 지분율과 함께 큰 순서대로 적어라.

**응답**

> Enron이 **65%**로 가장 큰 주주로 나타납니다. [Data: Reports (418, 2677, 2680, 2696, 2631, +more)]
>
> 두 번째 주주는 보고서 간 수치가 일치하지 않습니다. 한 기록은 Maharashtra State Electricity Board(MSEB)가 **15%**라고 하고, 다른 기록은 Maharashtra 주정부가 **30%**라고 합니다. 따라서 두 번째 지분율은 자료만으로 하나로 확정하기 어렵습니다. [Data: Reports (418, 2677, 2680, 2696)]

**응답이 인용한 보고서** (목록 일부 생략: +more)

- 418 · L1 · Dabhol Power Project: Enron, DPC, and MSEB
- 2677 · L2 · Dabhol Power Company, Enron, and the MSEB Dispute
- 2680 · L2 · Maharashtra Government and Dabhol Power Dispute
- 2696 · L2 · Enron, Dabhol, and India’s Power-Sector Dispute
- 2631 · L2 · Enron Corp. and Its Energy, Trading, and Regulatory Network

## Q08 · 미국 지역 송전기구의 최대부하

*상위 몇 개 · 답 없음(정형 문장) · 13초 · 읽은 보고서 523개 · 묶음 50개 · 점수 붙은 핵심 문장 0개*

**질문**

> 10월 바턴의 지역 송전기구(RTO) 규모 기준을 검토할 때 작성한 최대부하 목록과 보충 목록을 비교하라. 값이 큰 세 권역과 각각의 MW는 얼마인가? 권역이 겹쳐도 합산하지 말고 목록에 표기된 값을 사용하라.

**응답**

> I am sorry but I am unable to answer this question given the provided data.

## Q09 · 텍사스 전력시장 합병 검토

*상위 몇 개 · 응답 · 18초 · 읽은 보고서 500개 · 묶음 50개 · 점수 붙은 핵심 문장 2개*

**질문**

> 11월 ‘Merger Analysis - ERCOT Market Share’ 이메일 대화에서 수치로 명시된 용량이 가장 큰 시설·연계선 두 곳은 어디인가? 각각의 MW를 적고, 그 수치가 계획 규모, 시설 전체 용량, 당시 엔론의 확보·통제 용량 중 무엇을 뜻하는지 설명하라.

**응답**

> 제공된 보고서만으로는 11월 ‘Merger Analysis - ERCOT Market Share’ 이메일 대화에서 용량이 가장 큰 두 시설·연계선을 확인하거나 순위를 매길 수 없습니다. 이메일 대화의 시설별 수치가 보고서에 제시되어 있지 않습니다. [Data: Reports (3920)]
>
> 관련 자료에서 확인되는 ERCOT 발전 자산 용량은 Ponderosa Pine Energy Partners Ltd의 **263 MW**입니다. 이는 분석 대상 ERCOT 시장의 발전 자산 용량으로 기재되어 있을 뿐, 당시 엔론이 확보하거나 통제한 용량이라고 명시되지는 않았습니다. [Data: Reports (3842)]
>
> 또 다른 관련 수치는 ERCOT과 멕시코를 연결하는 제안된 HVDC 연계선의 **300 MW**입니다. 이는 계획 규모이며, 당시 대통령 허가 신청이 계류 중이었습니다. 보고서는 이를 운영 용량이나 엔론이 확보·통제한 용량이라고 밝히지 않으며, 해당 연계선이 이메일 대화의 상위 두 항목인지도 확인할 수 없습니다. [Data: Reports (3920)]

**응답이 인용한 보고서**

- 3920 · L2 · Brownsville Energy Projects: ERCOT–Mexico Tie and Coal Development
- 3842 · L2 · ERCOT, Sam Jones, and Texas Electricity Market Operations

## Q11 · 직접구매 중단 기준일

*전부 나열 · 응답 · 29초 · 읽은 보고서 551개 · 묶음 50개 · 점수 붙은 핵심 문장 13개*

**질문**

> CPUC의 8월 직접구매 중단 초안과 같은 달 수정 초안이 각각 제시한 기준일을 적어라. 이어 9월 표결이 정한 효력일과 그때도 소급 적용 대상으로 검토 중이던 날짜를 구별해 적어라.

**응답**

> 8월 CPUC 직접구매 중단 **초안에서 확인되는 기준일은 2001년 7월 1일**입니다. 다만 같은 달의 **수정 초안이 제시한 별도의 기준일은 제공된 보고서에서 확인되지 않으므로**, 두 초안의 날짜를 모두 확정해 제시할 수는 없습니다. [Data: Reports (1613, 1734, 1538, 1606, 391, +more)]
>
> 9월 표결로 정해진 효력일은 **2001년 9월 20일**입니다. 이와 구별해, **2001년 7월 1일까지 소급 적용하는 방안은 표결 당시에도 검토 중**이었으며, 확정된 효력일이나 채택된 소급 기준일로 볼 수는 없습니다. [Data: Reports (97, 1488, 1594, 1655, 267, +more)]

**응답이 인용한 보고서** (목록 일부 생략: +more)

- 1613 · L2 · President Lynch and the Direct Access Suspension Vote
- 1734 · L2 · California PUC Direct Access Suspension
- 1538 · L2 · Jeanne Bennett, Meet & Confer, and Proposed CPUC Filing
- 1606 · L2 · Commissioner Bilas and CPUC Utility Proceedings
- 391 · L1 · Commission, Judge, and Energy-Regulation Proceedings
- 97 · L1 · CPUC Direct Access Suspension Vote and September 20 Email
- 1488 · L2 · PUC and California Energy Regulation Disputes
- 1594 · L2 · California Public Utilities Commission and Energy Regulation
- 1655 · L2 · California Power Crisis: Angelides, Procurement and Bond Financing
- 267 · L1 · California Public Utilities Commission and Energy-Crisis Response

## Q12 · DWR 장기계약 비용

*전부 나열 · 답 없음(정형 문장) · 16초 · 읽은 보고서 495개 · 묶음 50개 · 점수 붙은 핵심 문장 0개*

**질문**

> SP15 피크시간대 선도가격을 기준으로 한 6월 평가와 West Trading 리스크 분석팀의 7월 재평가에서 엔론이 추정한 DWR 계약의 시장가격 초과비용을 모두 적어라. 각 금액의 할인 여부·할인율과 7월 분석의 계약 범위도 밝혀라.

**응답**

> I am sorry but I am unable to answer this question given the provided data.

## Q13 · PG&E 채권 신고와 재편안

*전부 나열 · 응답 · 29초 · 읽은 보고서 823개 · 묶음 75개 · 점수 붙은 핵심 문장 6개*

**질문**

> 5월 PG&E의 Schedule F에서 분쟁 중이라고 기재된 PX 크레딧 가운데 개별 엔론 법인의 금액이 명시된 항목을 모두 적어라. 금액은 가장 가까운 백만 달러로 반올림하라. 이어 9월 법원에 제출된 재편안에서 변제 방식이 명시된 채권자 범주와 범주별 현금·장기어음 비율을 모두 적어라.

**응답**

> ### 5월 PG&E Schedule F의 분쟁 중 PX 크레딧
>
> 제공된 보고서에서 개별 엔론 법인과 금액이 함께 확인되는 항목은 다음과 같습니다.
>
> - **Enron Energy Marketing:** $201,964,905.64, 가장 가까운 백만 달러로 반올림하면 **약 2억 2백만 달러**입니다. [Data: Reports (1439, 238)]
> - **Enron Energy Services (EES):** $19,737,979.97, 반올림하면 **약 2천만 달러**입니다. [Data: Reports (1260, 209)]
>
> ### 9월 법원 제출 재편안의 변제 방식
>
> 9월 20일 제출된 재편안은 **채권액이 10만 달러를 초과하는 채권자**에게 현금 60%, 장기어음(보고서 표현은 bonds) 40%를 지급하도록 제안했습니다. **대부분의 담보채권자**는 허용된 청구액 전액을 현금으로 받도록 제안되었습니다. [Data: Reports (1434, 1797)]
>
> 자료에는 채권액이 10만 달러 이하인 채권자 범주의 개별 현금·장기어음 비율은 제시되어 있지 않습니다. 재편안의 총액은 현금 91억 달러와 채권 41억 달러로 보고되었습니다. [Data: Reports (1434, 1797)]

**응답이 인용한 보고서**

- 1439 · L2 · PG&E Bankruptcy, Creditors, and California Restructuring
- 238 · L1 · PG&E, Enron, and California’s Energy-Crisis Proceedings
- 1260 · L2 · Enron Energy Services: Energy Markets, Customers, and Oversight
- 209 · L1 · Enron Environmental Strategies and Energy Services Network
- 1434 · L2 · PG&E Bankruptcy and Reorganization
- 1797 · L2 · California Energy Disputes and Bankruptcy Proceedings

## Q14 · 미 동남부 송전기구 조정

*전부 나열 · 응답 · 35초 · 읽은 보고서 553개 · 묶음 50개 · 점수 붙은 핵심 문장 17개*

**질문**

> 3월 말 FERC가 조건부 승인하거나 거절한 동남부 지역 송전기구(RTO)의 전체 구성안을 나열하고 각각 어떤 결정을 내렸는지 적어라. 7월의 동남부 단일 RTO 조정에서는 이름이 명시된 RTO들을 참여 의무와 권고로 구분하라.

**응답**

> ## 3월 말 FERC 결정
>
> 제공된 보고서만으로는 각 제안 RTO의 **전체 구성원 명단**을 빠짐없이 나열할 수 없습니다. 확인되는 제안과 결정은 다음과 같습니다.
>
> - **GridSouth:** 조건부 승인됐다. 회원 확대와 이사회 선임 절차 수정, 독립 이사회 설치 등 조건이 붙었고, 독립성이 충분하지 않다는 판단에 따라 조정과 90일 이내 준수 신고도 요구됐다. 보고서에는 전체 구성원 명단이 제시되지 않는다. [Data: Reports (2558, 2383, 2557, 2413, 2428)]
> - **GridFlorida:** 이해관계자 참여, 신뢰도·인터페이스 기능, 수동적 소유자의 권리에 관한 지시를 조건으로 승인됐다. 전체 구성안의 구성원 명단은 확인되지 않는다. [Data: Reports (2558, 2383, 2490, 2533, 3661)]
> - **SPP·Entergy 공동 RTO안:** 전체 범위와 구성이 Order No. 2000 요건에 맞지 않아 승인되지 않았다. 다만 일부 지배구조 절차는 승인됐고, 제안된 RTO 범위에 관한 보고서 제출이 요구됐다. [Data: Reports (2383, 381, 2555)]
> - **SPP 하이브리드 RTO안:** 3월 28일 FERC는 범위·지역 구성의 요건 미충족과 필수 보고서 누락을 이유로 이 안을 거절했다. SPP가 다른 RTO에 가입하도록 허용하거나 이사회 선정안을 승인한 조치는 하이브리드 RTO 전체를 승인한 것이 아니다. [Data: Reports (2561, 2352)]
> - **Southern Company안:** 범위가 불충분하다고 판단돼 조정에 회부됐다는 보고가 있다. 한 보고서는 이를 거절로 표현하지만, 다른 보고서는 FERC가 명시적으로 ‘기각’했다고 쓰지 않고 불충분 판정 및 조정 지시와 구분한다. 따라서 자료상 결론은 조정 회부로 확인되며, 전체 구성원 명단도 확인되지 않는다. [Data: Reports (2383, 2557, 2413, 410)]
>
> 따라서 위 안들의 **전체 구성**을 모두 열거하는 것은 제공된 자료로 뒷받침되지 않는다. [Data: Reports (2490, 2533, 3661)]
>
> ## 7월 동남부 단일 RTO 조정
>
> 조정에서 **참여 의무가 명시된 RTO**는 Grid South, SE Trans, SETrans다. 보고서가 SE Trans와 SETrans를 서로 다른 표기로 기재하므로 여기서도 구분해 적었다. **GridFlorida는 참여 의무가 아니라 참여 권고**를 받은 것으로 기록돼 있다. [Data: Reports (2557)]
>
> 별도 보고서는 조정 참여 지시 대상으로 SPP·Entergy 제안의 참여자, Southern Company, GridSouth 참여자들을 언급하며 이를 권고가 아닌 조정 참여 지시로 설명한다. 다만 다른 보고서는 Southern Company와 GridSouth의 참여가 의무였는지 권고였는지 확정할 수 없다고 하므로, 이 당사자들을 앞서 명시된 RTO별 구분과 동일한 수준으로 분류할 수는 없다. 조정은 7월 17일 시작 예정으로 기록돼 있다. [Data: Reports (2383, 2561, 2556, 2525)]

**응답이 인용한 보고서**

- 2558 · L2 · GridSouth and Southeast RTO Proposals
- 2383 · L2 · FERC Review of SPP, Entergy, and Southern Company RTO Proposals
- 2557 · L2 · Southeast RTO Mediation: Bobbie McCartney and Grid South
- 2413 · L2 · Southeast RTO Orders and Southern Company
- 2428 · L2 · FERC Market, RTO, and Pipeline Regulation
- 2490 · L2 · Regional Transmission Organizations and FERC Policy
- 2533 · L2 · FERC, RTO Governance, and Minnesota Utility Policy
- 3661 · L2 · Florida Energy Grid, Utilities, and RTO Governance
- 381 · L1 · FERC, Enron, and Energy-Market Regulation
- 2555 · L2 · Entergy, SPP, and Regional Transmission Organization Proceedings
- 2561 · L2 · Southwest Power Pool and Regional Electricity Markets
- 2352 · L2 · FERC, Enron, and U.S. Energy Regulation
- 410 · L1 · Southern Company Services, FERC, and Gulf Power Interconnection
- 2556 · L2 · Southern, SE Trans, and GridSouth
- 2525 · L2 · Southern Co., Southeast RTO Talks, and Energy Strategy

## Q15 · 9월 출장 직원 귀가 지원

*전부 나열 · 응답 · 17초 · 읽은 보고서 548개 · 묶음 50개 · 점수 붙은 핵심 문장 2개*

**질문**

> 9·11 이후 귀가가 어려워진 출장 직원에게 엔론은 어디에서 정보를 구하라고 했고, 이동 비용과 체류 연장에 관해 어떤 지원을 안내했나? 후속 여행 지원 현황에서 보고한 예약과 주말 운영 조치도 모두 적어라.

**응답**

> 9·11 이후 귀가가 어려워진 출장 직원은 **Enron의 Travel Agency in the Park에 전화로 문의**하라는 안내를 받았다. Tracy Ramsey는 도움이 필요한 직원은 자신에게 알리라고 했고, Ramsey의 직원들도 여행사와 협력해 출장자들이 안전하게 귀가하도록 지원하겠다고 밝혔다. 여행사는 항공편과 숙박을 마련하고 전화 지원을 제공한다고 안내했다. [Data: Reports (1144)]
>
> 이동 비용을 누가 부담하거나 지원하는지, 체류 연장을 어떻게 처리하는지에 관한 구체적인 안내는 보고서에 없다. 후속 여행 지원 현황에 대해서도 완료되었거나 진행 중인 예약의 건수·내역은 확인되지 않는다. 확인되는 운영 조치는 여행사가 전담 비상 인력을 두고 24시간 운영한다는 것이다. [Data: Reports (1144)]

**응답이 인용한 보고서**

- 1144 · L2 · Amy Kim, Tracy Ramsey, and Enron Coordination

## Q16 · 미국 발전소 다중오염물질 규제안

*전부 나열 · 응답 · 26초 · 읽은 보고서 522개 · 묶음 50개 · 점수 붙은 핵심 문장 6개*

**질문**

> 8월에 공유된 Clean Power Group의 발전소 규제안에서 의무 배출 상한과 전국 배출권거래를 적용하자고 제안한 오염물질을 모두 나열하라. CO₂ 감축의 성격과 배출권 가격이 기준을 넘을 때 적용하는 조치도 밝혀라.

**응답**

> 8월(연도 미표기 날짜는 2001년으로 해석) Clean Power Group 발전소 규제안의 핵심 오염물질은 질소산화물(NOx), 이산화황(SO₂), 수은입니다. 이들에는 의무적 감축 상한과 거래 가능한 배출권을 적용하는 구상이 제시됐습니다. 다만 전국 단위 배출권거래제를 명시적으로 제안한 자료는 관련 Enron안에 관한 보고이며, 그것이 Clean Power Group안과 같은 문서인지 확인되지는 않습니다. 따라서 Clean Power Group안 자체가 전국 단위 거래를 제안했다고 단정하기는 어렵습니다. [Data: Reports (3032, 3033, 485, 15, 1192)]
>
> CO₂ 감축은 이들 핵심 오염물질의 의무 상한과 달리 선택 사항이었으며, EPA가 CO₂를 규제하기로 할 경우 다룰 수 있도록 한 옵션으로 설명됩니다. 다만 이를 자발적 감축 약속으로 명시했는지는 확인되지 않습니다. 배출권 가격이 기준인 ‘회로차단기’ 수준을 넘으면 감축을 일시 중단하는 조치가 제안됐습니다. [Data: Reports (3032, 3033, 485, 15)]

**응답이 인용한 보고서**

- 3032 · L2 · Clean Energy Group and Power-Plant Emissions Proposals
- 3033 · L2 · Enron and the Clean Power Group Multipollutant Initiative
- 485 · L1 · Enron, Jeff Keeler, and Multipollutant Policy
- 15 · L0 · Enron, Federal Energy Policy, and California
- 1192 · L2 · Enron Environmental Strategies and Lisa Jacobson

## Q17 · 다이너지 합병 발표의 투자 계획

*전부 나열 · 응답 · 29초 · 읽은 보고서 538개 · 묶음 50개 · 점수 붙은 핵심 문장 4개*

**질문**

> 11월 엔론과 다이너지의 합병 발표에 명시된 신규 투자 약정을 모두 적어라. 각 투자 약정의 투자자·대상·금액·시점과 우선주 조건을 구별하라.

**응답**

> ### 11월 합병 발표에 명시된 투자 약정
>
> 2001년 11월 9일 발표된 합병 계획에는 다이너지가 엔론의 자회사인 천연가스 파이프라인 회사 Northern Natural Gas에 **15억 달러를 투자**하고, 그 대가로 **우선주를 받는** 내용이 포함됐다. 이는 계획된 투자로 기술돼 있다. [Data: Reports (176, 1186, 2217, 2206)]
>
> 이 우선주에는 합병이 무산될 경우 다이너지가 파이프라인 사업부를 인수할 수 있는 선택권이 연계돼 있었다. 또한 다이너지는 추가 대가 없이 우선주를 파이프라인 사업부 주식 또는 엔론 주식으로 전환할 권리를 받는 것으로 기재돼 있다. 자료는 선택권이 실제 행사됐는지는 밝히지 않는다. [Data: Reports (2217)]
>
> ChevronTexaco는 다이너지의 엔론 인수 자금 조달과 연계해 **25억 달러를 현금으로 제공한 것으로** 보고됐다. 다만 자료는 구체적인 수령 대상이나 지급 시점을 밝히지 않고, 이 약정에 우선주 조건이 있었는지도 명시하지 않는다. 별도 기록에는 ChevronTexaco가 인수 종결 시 추가 투자를 계획했다고 나와 있지만, 그 금액은 제시돼 있지 않다. [Data: Reports (2217, 1180)]
>
> ### 별도로 보고된 15억 달러 지급
>
> 합병 계약에 따라 다이너지가 엔론에 **15억 달러의 현금을 전달했다**는 별도 기록도 있다. 이는 앞서 언급한 Northern Natural Gas 투자와 금액이 같지만, 자료만으로 두 건이 동일한 거래라고 단정할 수는 없다. 또 이 별도 지급 기록에는 우선주 조건이 명시돼 있지 않다. [Data: Reports (2217)]

**응답이 인용한 보고서**

- 176 · L1 · Enron–Dynegy Merger and Energy Trading Community
- 1186 · L2 · Northern Natural Gas, Dynegy Investment, and OFO
- 2217 · L2 · Dynegy, Enron, and California Power-Market Controversies
- 2206 · L2 · Enron's Conference Calls and Dynegy Cash Infusion
- 1180 · L2 · Dynegy–Enron Merger and Energy-Regulatory Community

## Q18 · 거래상대방 담보

*전부 나열 · 응답 · 25초 · 읽은 보고서 533개 · 묶음 50개 · 점수 붙은 핵심 문장 3개*

**질문**

> 11월 말 EES의 담보 요구 현황에서 신용관리팀(Credit)에 최근 2주간 증거금 문제로 연락한 사업자와, Risk Desk의 ISO 담보 지원 안내에서 담당자를 지정한 시장을 각각 모두 나열하라.

**응답**

> 11월 말 EES 담보 현황 자료에는 최근 2주간 증거금 문제로 Credit에 연락한 사업자 목록이 제시되어 있지 않아, 해당 사업자를 모두 확인할 수 없습니다. 자료에는 Niagara Mohawk가 11월 19일 EES에 가스 사업의 정산·불균형 위험을 담보하기 위해 430만 달러의 증거금 납부를 요구한 사실이 나오지만, 이것만으로 Niagara Mohawk가 Credit에 연락했다고 단정할 수는 없습니다. [Data: Reports (226)]
>
> Risk Desk의 ISO 담보 지원 담당자는 ERCOT—Sanjay Hemani, PJM—Michelle Raque, NYISO—Juan Padron으로 지정되어 있습니다. [Data: Reports (1079)] NE-ISO와 Enron의 담보·결제 관련 연결은 언급되지만, 해당 시장의 담당자는 확인되지 않습니다. [Data: Reports (1072)]

**응답이 인용한 보고서**

- 226 · L1 · Niagara Mohawk, Andersen, and Energy-Industry Policy
- 1079 · L2 · Enron Risk Group, Juan Padron, and NYISO Credit
- 1072 · L2 · Enron Payments, Wade Stubblefield, and EEMC Service Risk

## Q19 · 12월 추가 파산 신청 법인

*전부 나열 · 응답 · 12초 · 읽은 보고서 539개 · 묶음 50개 · 점수 붙은 핵심 문장 1개*

**질문**

> 12월 엔론의 추가 파산 신청 안내와 같은 날 보낸 법인명 정정 메일을 종합하면, 안내에 적힌 신청 법인들의 최종 명칭은 무엇인가? 모두 적어라.

**응답**

> 최종 명칭은 **Enron Energy Information Solutions, Inc.**, **Enron Merchant Investments, Inc.**, **Tenant Services, Inc.**, **Enron Federal Solutions, Inc.**입니다. 같은 날 보낸 정정 메일에 따라 안내에 적힌 “Enron Energy Solutions, Inc.”는 “Enron Energy Information Solutions, Inc.”로 바로잡았습니다. [Data: Reports (36)]

**응답이 인용한 보고서**

- 36 · L0 · Enron-Affiliated Bankruptcy Filings and Name Correction

## Q20 · 다볼 미지급금과 지급보증

*전부 나열 · 응답 · 44초 · 읽은 보고서 796개 · 묶음 75개 · 점수 붙은 핵심 문장 20개*

**질문**

> 1~2월 다볼 발전사업 메일에서 미지급 전력 대금의 보증 청구 대상으로 등장한 정부를 모두 적어라. 각 상대에게 취한 조치와 원문에서 확인할 수 있는 날짜를 밝히고, 실제 청구일과 이메일 보고일이 다르면 구별하라.

**응답**

> 제공된 보고서에는 질문에서 지정한 1~2월 메일의 발신일이 확인되지 않습니다. 따라서 이 메일 기간에 해당하는 정부를 빠짐없이 확정하거나, 실제 보증 청구일과 이메일 보고일을 대조할 수는 없습니다. 아래 날짜는 보고서에 확인되는 **실제 조치일**이며, 1~2월 이메일 발신일을 뜻하지 않습니다. [Data: Reports (2737, 2699, 1159, 2669, 2692)]
>
> **인도 중앙정부(Government of India, GOI)**는 다볼 미지급 대금 회수를 위한 보증 또는 반대보증 청구 대상으로 확인됩니다. 보고서에는 DPC가 연방정부 보증을 **2001년 9월 7일 실제 청구했다**고 적혀 있습니다. 다른 기록에도 보증 청구 또는 발동 내용이 있으나, 그 기록만으로 별도의 실제 청구일이나 이메일 발신일을 특정할 수는 없습니다. [Data: Reports (2683, 2677, 2636, 423, 2696, +more)]
>
> **마하라슈트라 주정부(GOM)**에 대해서는 보고서 간 서술에 차이가 있습니다. 한 기록은 DPC가 주정부 보증을 **2001년 8월 29일 실제 청구했다**고 하고, 또 다른 기록은 11월분 미지급액 8,900만 루피(약 1,900만 달러)를 주 보증에서 회수하겠다는 통지를 언급하지만 통지일은 제시하지 않습니다. 반면 다른 기록에서는 주정부를 미지급 당사자나 협상 상대방으로만 언급하고, 보증 청구 대상으로 확인하지 않습니다. 따라서 주정부 보증의 청구가 보고된 것은 확인되지만, 이를 1~2월 메일의 조치라고 단정할 수는 없습니다. [Data: Reports (2683, 2672, 2679, 433, 2738, +more)]
>
> 또한 한 보고서는 Dabhol/Trakya 미지급금 대응 전략으로 OPIC와 EXIM을 통해 **터키 재무부 보증을 청구하려는 계획**을 언급합니다. 이는 실제 청구가 확인된 내용이 아니며, 해당 전략이 질문에서 지정한 1~2월 다볼 메일에 해당하는지도 보고서만으로는 확인할 수 없습니다. [Data: Reports (2692)]
>
> 요약하면, 관련 기록에서 인도 중앙정부와 마하라슈트라 주정부의 보증 청구가 확인되고, 별도로 터키 재무부를 상대로 한 청구 계획도 언급됩니다. 다만 1~2월 메일 발신일이 없어 이들을 해당 기간의 메일에 등장한 정부로 확정하거나 완전한 목록으로 제시할 수 없으며, 이메일 보고일도 확인되지 않습니다. [Data: Reports (2737, 2699, 2675, 2692)]

**응답이 인용한 보고서** (목록 일부 생략: +more)

- 2737 · L2 · Maharashtra–Enron Dabhol Power-Payment Dispute
- 2699 · L2 · Dabhol Power Project, Indian Financial Institutions, and Tata Power
- 1159 · L2 · Enron Government Affairs and Dabhol Communications
- 2669 · L2 · Dabhol Power Company, Enron, and the Maharashtra Dispute
- 2692 · L2 · Turkey–Trakya Arrearage Response and Dogan Group
- 2683 · L2 · Enron, Dabhol Power Co. and the MSEB Dispute
- 2677 · L2 · Dabhol Power Company, Enron, and the MSEB Dispute
- 2636 · L2 · Dabhol Power Dispute and Indian Government
- 423 · L1 · Enron, Dabhol, and India’s Power-Sector Dispute
- 2696 · L2 · Enron, Dabhol, and India’s Power-Sector Dispute
- 2672 · L2 · Government of Maharashtra–Dabhol Dispute and Enron Probe
- 2679 · L2 · Enron–Dabhol–MSEB Power Dispute
- 433 · L1 · Enron–Dabhol Dispute: Maharashtra and IDBI
- 2738 · L2 · Dabhol Electricity Project, Lenders, and Government
- 2675 · L2 · Government of Maharashtra Guarantee Negotiations

## Q21 · 직접구매 중단과 기존 계약 검증

*추세 · 응답 · 56초 · 읽은 보고서 1,434개 · 묶음 125개 · 점수 붙은 핵심 문장 18개*

**질문**

> 6월 엔론 법무·규제팀은 직접구매 중단을 앞두고 기존 계약의 서비스 신청(DASR), 신규 계약의 서명과 서비스 신청에 대해 각각 무엇을 권고했나? 9월 중단 결정 뒤인 10월 초에는 기존 계약의 서비스 신청이 유효한지 어떤 방식으로 확인하려 했나?

**응답**

> ### 6월 권고
>
> 제공된 보고서로는 6월 엔론 법무·규제팀이 **기존 계약의 DASR 제출**, **신규 계약의 서명**, **신규 계약의 DASR 제출**에 대해 각각 무엇을 권고했는지 확인할 수 없습니다. 계약 제출을 둘러싼 별도 논의나 직접구매 중단 관련 제안은 기록되어 있지만, 이를 엔론 팀의 구체적인 권고로 볼 근거는 없습니다. [Data: Reports (263, 1594, 1538, 1595, 1539)]
>
> ### 9월 결정 뒤 10월 초 논의
>
> 9월 20일 CPUC는 직접구매 중단을 결정했고, 중단의 소급 적용 가능성과 기존 계약의 처리가 쟁점으로 남았습니다. 10월 2일에는 ESP, 유틸리티, CPUC 에너지국 직원들이 기존 계약과 관련한 DASR 제출을 계속할지, 고객 목록과 제출 마감일을 어떻게 다룰지 논의했습니다. 에너지국 직원들은 적절한 절차 수단을 확인하려 했고, ESP 측 변호사 작업그룹은 제출안 초안과 고객·계정 및 DASR 확인 절차를 마련하도록 구성됐습니다. [Data: Reports (263, 1594, 1543, 252, 1538)]
>
> 다만 보고서는 기존 계약 DASR의 유효성을 확인하기 위해 **어떤 구체적 절차를 채택했는지**, 실제 확인이 이뤄졌는지, 또는 논의가 어떤 결론에 이르렀는지는 밝히지 않습니다. 후속 설명에는 2001년 10월 20일 전에 서명된 계약이 적용되는 시설 추가분의 DASR은 유틸리티가 접수해야 한다는 내용이 있지만, 이는 계약 서명일에 따른 규정 설명이지 10월 초 확인 절차의 구체적 방법을 보여주는 것은 아닙니다. [Data: Reports (1543, 252, 411)]

**응답이 인용한 보고서**

- 263 · L1 · CPUC Energy Regulation and Direct Access
- 1594 · L2 · California Public Utilities Commission and Energy Regulation
- 1538 · L2 · Jeanne Bennett, Meet & Confer, and Proposed CPUC Filing
- 1595 · L2 · DA Suspension, California PUC, and Angelides Investor Memo
- 1539 · L2 · California Direct-Access Contract Dispute
- 1543 · L2 · CPUC Direct-Access Suspension Meeting
- 252 · L1 · California Direct-Access Policy Dispute: CPUC, ESPs, and Business Customers
- 411 · L1 · FERC, California Energy Regulation, and RTO Policy

## Q22 · DWR 계약 비용과 소비자 요금

*추세 · 응답 · 65초 · 읽은 보고서 1,137개 · 묶음 100개 · 점수 붙은 핵심 문장 159개*

**질문**

> 6~7월 엔론은 DWR 장기계약의 비용을 어떤 가격과 비교해 평가했나? 8~10월에는 그 비용을 소비자 요금에 반영하는 절차가 어떻게 쟁점이 됐나? PG&E의 법원 요청과 CPUC의 표결을 구별하라.

**응답**

> ### 6~7월: 엔론의 비교 기준
>
> 제공된 보고서들은 DWR 장기계약의 가치를 시장 가격곡선과 비교하는 분석을 언급한다. 구체적으로는 DWR 가격곡선을 Henwood 가격곡선과 대조해 계약 가치를 살폈고, 계약가격이 선도 가격곡선에 비해 불리한(“underwater”) 상태였다는 설명도 있다. 시장가격 하락 뒤 장기계약 비용이 현물시장 가격보다 높아졌다는 보고도 있다. 따라서 확인되는 비교 기준은 소비자 요금이 아니라 시장 가격—특히 선도 가격곡선 및 현물시장 가격—이다. 다만 이 자료만으로는 그 분석을 엔론이 6~7월에 직접 수행했다고 확정하거나, 엔론이 실제로 사용한 특정 가격·계산값을 밝힐 수 없다. [Data: Reports (272, 1732, 1615, 297, 1495)]
>
> ### 8~10월: 요금 반영 논쟁과 별개의 조치들
>
> 쟁점은 DWR의 전력구매 비용을 소비자 요금으로 회수할 수 있는지, CPUC의 심사를 거쳐야 하는지, 그리고 직접접근(DA) 고객을 포함해 비용을 어떻게 배분할지였다. DWR의 비용과 수입요건을 요금에 반영하는 합의·명령이 제안됐지만, 비용 회수 방식과 CPUC의 권한, DA 고객 부담 여부가 논란이 됐다. 이는 제안과 논의가 있었다는 뜻이지, 모든 비용 반영 방안이 최종 승인·시행됐다는 뜻은 아니다. [Data: Reports (1734, 1741, 1683, 1464, 1691)]
>
> **PG&E의 법원 요청**은 CPUC 표결과 다른 절차다. 보고서에 따르면 PG&E는 새크라멘토 고등법원에 공청회를 요청하고, 법적 요건이 충족될 때까지 DWR 수입요건 결정을 철회해 달라는 청원을 발표했다. 그러나 자료에는 법원의 판결이나 청원 결과가 나와 있지 않다. [Data: Reports (1685)]
>
> **CPUC의 2001년 10월 2일 표결**은 데이비스 주지사의 DWR 요금 제안에 관한 규제기관의 조치였다. 제안은 DWR 공급자 계약에 대한 CPUC 심사를 없애고 계약 비용을 유틸리티 요금에 반영하려는 내용이었으며, CPUC는 이를 4대 1로 부결했다. 이는 PG&E의 법원 청원에 대한 판단이 아니다. 또한 9월 20일의 신규 DA 계약 중단 표결은 별도 사안이므로 DWR 계약비용의 요금 반영이나 PG&E의 청원과 동일시할 수 없다. [Data: Reports (1667, 241, 267, 97)]

**응답이 인용한 보고서**

- 272 · L1 · California DWR Power Procurement and Regulatory Community
- 1732 · L2 · DWR and California’s Power Procurement
- 1615 · L2 · California Electricity Crisis and Enron
- 297 · L1 · California Power Contracts, Enron, and Market Oversight
- 1495 · L2 · Bryson, Edison, and California Energy Oversight
- 1734 · L2 · California PUC Direct Access Suspension
- 1741 · L2 · California PUC, Edison, and Utility Rate Proceedings
- 1683 · L2 · California AB1X, DWR Power Purchases, and Direct Access
- 1464 · L2 · CDWR California Power Procurement and Contract Community
- 1691 · L2 · California Direct Access and the PUC Energy Decisions
- 1685 · L2 · California DWR Power Procurement and Financing
- 1667 · L2 · Loretta Lynch, the CPUC, and California Energy Regulation
- 241 · L1 · CDWR, Enron, and California Power Procurement
- 267 · L1 · California Public Utilities Commission and Energy-Crisis Response
- 97 · L1 · CPUC Direct Access Suspension Vote and September 20 Email

## Q23 · PG&E 파산 절차와 사업 분리

*추세 · 응답 · 32초 · 읽은 보고서 827개 · 묶음 75개 · 점수 붙은 핵심 문장 8개*

**질문**

> 4월 PG&E의 Chapter 11 신청 직후 법원이 영업 지속을 위해 허용한 조치는 무엇이었나? 9월 제출된 재편안에서는 배전·가스 배급과 발전·전력 송전·가스 수송을 어떻게 배분했고, 캘리포니아 당국은 왜 반대했나?

**응답**

> ### 4월 신청 직후
>
> PG&E는 2001년 4월 6일 Chapter 11을 신청했다. 신청 직후 영업을 계속하기 위한 법원 절차에서는 **현금담보(cash collateral)의 임시 사용**과 **천연가스 관련 수익의 처리**가 다뤄졌다. 다만 제공된 보고서에는 법원이 실제로 허용한 조치의 구체적 범위나 조건이 나와 있지 않아, 그 내용을 더 자세히 확정할 수는 없다. [Data: Reports (1777, 238)]
>
> ### 9월 재편안과 캘리포니아 당국의 반대
>
> 9월 20일 제출된 재편안은 배전·소매 전력과 가스 배급을 PG&E에 남기고, 발전·전력 송전·가스 수송 사업을 별도 PG&E Corp. 또는 비규제 계열사 쪽에 두려는 구상이었다. 다만 일부 보고서는 가스 인프라의 규제 밖 이전을 언급하면서도 가스 배급과 수송 자산의 정확한 배분은 구분하지 않는다. 이 안은 확정된 실행 결과가 아니라 법원의 확인을 받아야 하는 제안이었으며, 법원이 최종적으로 어떻게 처리했는지는 제공된 자료에서 확인되지 않는다. [Data: Reports (1777, 1485, 1434, 1788, 1797, +more)]
>
> 캘리포니아 당국, 특히 PUC/CPUC는 발전소·송전·가스 인프라가 주 규제 밖의 회사나 계열사로 이전되면 주의 감독 권한이 약화될 수 있다고 우려했다. PUC 측은 자산 이전에 위원회 승인이 필요하다고 주장하고 자산 가치 평가에도 이의를 제기했으며, 계획에 이의를 제기하거나 저지하기 위한 법적 대응을 검토했다. [Data: Reports (1434, 1417)]

**응답이 인용한 보고서** (목록 일부 생략: +more)

- 1777 · L2 · PG&E, California’s Energy Crisis, and Chapter 11 Reorganization
- 238 · L1 · PG&E, Enron, and California’s Energy-Crisis Proceedings
- 1485 · L2 · PG&E Restructuring and Southern California Edison Bankruptcy Efforts
- 1434 · L2 · PG&E Bankruptcy and Reorganization
- 1788 · L2 · California Power Crisis: PG&E, Calpine, and Municipal Utilities
- 1797 · L2 · California Energy Disputes and Bankruptcy Proceedings
- 1417 · L2 · PG&E Bankruptcy, PUC, and Edison Settlement

## Q24 · 캘리포니아 도매전력 환급 절차

*추세 · 응답 · 42초 · 읽은 보고서 835개 · 묶음 75개 · 점수 붙은 핵심 문장 97개*

**질문**

> 캘리포니아 도매전력 환급 절차는 6월 말 합의 협상 개시 이후 7월 행정판사의 권고와 FERC의 조치를 거쳐 어떻게 바뀌었나? 10월 진행 상황 보고에 남아 있던 산정 쟁점과 자료 문제, 12월 FERC가 심리를 정지한 이유를 설명하라.

**응답**

> ### 절차의 변화
>
> 2001년 6월 25일 캘리포니아 주 에너지 당국과 공급자들은 환급액 합의를 위한 협상을 시작했다. 캘리포니아 측은 약 89억 달러를 요구했고, 공급자들은 총 7억 1,610만 달러를 제시했다. 15일간의 협상은 7월 9일 합의 없이 끝나, 환급액 산정은 합의가 아니라 후속 절차에서 다뤄지게 됐다. [Data: Reports (1632, 1873, 382, 2401)]
>
> 7월에는 행정판사들의 권고와 제안이 이어졌지만, 최종 결정과는 구별해야 한다. 수석 행정판사가 7월 5일 제안을 제출했으나 주정부는 이를 거부했다. 별도로 커티스 와그너 행정판사는 2000년 10월 2일부터 환급 산정에 2001년 6월 19일 FERC 가격완화 명령의 방법론을 소급 적용하고, 발전소 열효율·천연가스 가격·배출권 비용을 조정하는 방안을 권고했다. 그는 미해결 쟁점을 다루기 위한 60일 이하의 신속 심리도 제안했다. 또 다른 수석 행정판사 보고서는 경쟁시장을 재구성해 환급액을 계산하고 증거 심리를 열며, 85% 비상 외(non-emergency) 분류 기준에서 벗어나는 방안을 권고했다. 자료는 이 제안들이 최종 채택됐다고 확인하지 않는다. [Data: Reports (1632, 2402, 411, 382, 2623, +more)]
>
> FERC의 7월 25일 명령은 환급 책임과 발전기 비용 크레딧 처리 방식을 다뤘다. 당시 이메일 작성자는 구매전력 비용과 기회비용의 처리 등이 FERC의 기존 입장과 달라졌다고 비판했고, 재심 절차가 환급액 산정에 영향을 줄 것으로 예상했다. 다만 기록만으로는 이 명령이 앞선 권고를 어떤 방식으로 최종 채택하거나 수정했는지까지 단정할 수 없다. [Data: Reports (2529, 1459)]
>
> ### 10월 쟁점과 12월 심리 정지
>
> 제공된 보고서에는 **10월 진행 상황 보고서 자체의 구체적 내용이 없어**, 그 보고 당시 남아 있던 산정 쟁점이나 자료 문제를 특정할 수 없다. 다른 절차 기록에서는 환급액을 판매액과 구매액 상계 후 산정하는 문제, 상계(offsets), NOx 비용 및 언더스케줄링 페널티의 처리, 완화된 시장청산가격 산정 등이 쟁점으로 나타난다. 자료 결함을 바로잡느라 심리 종결이 미뤄졌고 ISO가 중립성 조정 오류를 수정하기 위해 수치를 다시 계산할 예정이었다는 기록도 있지만, 이것들이 10월 보고서에 남아 있던 항목이라고 확인되지는 않는다. [Data: Reports (944, 1461, 237, +more)]
>
> 12월 심리 정지에 관해서는, 확인되는 이유가 **재심 요청을 검토하는 동안 FERC가 환급 산정 심리를 무기한 정지하고 추가 명령이 있을 때까지 중단했다는 절차적 사유**다. 더 구체적인 실체적 이유나 자료 문제가 정지의 직접 원인이었는지는 보고서에 나와 있지 않다. 심리 재개 여부와 최종 환급액도 확인되지 않는다. [Data: Reports (944, 2378)]

**응답이 인용한 보고서** (목록 일부 생략: +more)

- 1632 · L2 · California Energy-Crisis Power Procurement and Financing
- 1873 · L2 · California Energy Investigation and Settlement Negotiations
- 382 · L1 · California Power Refunds and FERC Market Proceedings
- 2401 · L2 · California Power Refund Settlement Talks
- 2402 · L2 · June 19 Price-Mitigation Order and Retroactive Refunds
- 411 · L1 · FERC, California Energy Regulation, and RTO Policy
- 2623 · L2 · FERC, Judge Wagner, and Western Electricity Refund Proceedings
- 2529 · L2 · FERC, CAISO, and U.S. Energy Market Oversight
- 1459 · L2 · Enron-Related FERC and Energy Market Proceedings
- 944 · L2 · Enron Government Affairs, Ray Alvarez, and California Refund Proceedings
- 1461 · L2 · California Refund Proceeding and Offset Claims
- 237 · L1 · California ISO, Enron, and the California Power-Market Crisis
- 2378 · L2 · FERC Stay of the California Refund Hearing

## Q25 · 미 동북부 지역 송전기구 통합

*추세 · 응답 · 63초 · 읽은 보고서 1,805개 · 묶음 150개 · 점수 붙은 핵심 문장 64개*

**질문**

> 미 동북부 지역 송전기구(RTO)를 단일화하는 과정에서 5월 엔론의 제안, 7월 FERC의 판단과 조정 지시, 9월 조정 판사의 권고는 어떻게 달랐나? 각 단계가 다룬 통합 기반이나 시장 설계의 주체를 밝혀라.

**응답**

> ### 5월: 엔론의 제안·옹호
>
> 엔론은 뉴욕·뉴잉글랜드·PJM을 하나의 동북부 RTO로 묶어 중복과 행정비용을 줄이자는 주장을 했다. 이는 규제기관의 결정이 아니라 제안이었다. 별도 기록에서 엔론 주도의 ONE RTO Coalition은 PJM 시스템과 혼잡관리 방식을 바탕으로 한 단일 에너지 시장, 즉 Option 3-M을 지지했다. 다만 보고서들은 이 coalition의 설계를 5월 제안의 확정된 세부안으로 직접 연결하지 않으므로, 이를 엔론의 5월 제안이 채택한 통합 기반이라고 단정할 수는 없다. [Data: Reports (2483, 2463, 411, 2466, 391)]
>
> ### 7월: FERC의 규제·조정 절차
>
> FERC는 NYISO, PJM, PJM West, New England ISO가 단일 RTO를 구성하도록 지시하고, ISO들과 이해관계자가 공동 제안 및 설계 쟁점을 다루는 조정 절차를 진행하게 한 것으로 보고되어 있다. 따라서 이 단계는 엔론의 옹호안을 그대로 승인한 것이라기보다, 지역 단일화 방안을 규제 절차와 조정 과정에서 다루도록 한 조치로 구분된다. 한편 기록에는 FERC가 7월 11일 New England RTO 제안을 기각했다는 내용도 있으나, 그 기각과 단일 RTO 구성 지시가 어떤 관계였는지는 자료에서 확인되지 않는다. [Data: Reports (2462, 2464, 386, 2520)]
>
> ### 9월: 조정 판사의 권고
>
> 조정 판사는 단일 동북부 RTO 사업계획을 실행 가능한 청사진으로 보면서도, 세 ISO의 기술을 독립적으로 평가하고 시장 설계를 더 면밀히 검토하며 거버넌스와 이해관계자 절차를 보완하라고 권고한 것으로 기록되어 있다. 이는 FERC의 최종 승인이나 실제 이행을 뜻하지 않는다. 다른 기록은 판사가 NYISO와 New England ISO가 함께 지지한 Option 1-M을 권고했다고 구체적으로 서술하며, 이는 엔론 측 coalition이 지지한 PJM 기반 Option 3-M과 다르다. 다만 자료만으로 Option 1-M 관련 기록과 추가 검토 권고가 하나의 최종 선택으로 정리되었는지, 또는 FERC가 이를 채택했는지는 확인할 수 없다. [Data: Reports (2530, 2503, 2466, 391, 2464)]
>
> 요약하면, 확인되는 흐름은 **엔론의 단일화 제안·시장모델 옹호에서 FERC가 주도하는 구성·조정 절차로, 다시 조정 판사의 기술·시장설계·거버넌스 검토 권고로** 옮겨간 것이다. 다만 각 단계의 설계가 어떻게 최종 통합안으로 정리되었는지는 제공된 보고서만으로 확정할 수 없다.

**응답이 인용한 보고서**

- 2483 · L2 · RTO Formation, FERC Policy, and Regional Mediation
- 2463 · L2 · PJM, Enron, and Northeast Electricity-Market Governance
- 411 · L1 · FERC, California Energy Regulation, and RTO Policy
- 2466 · L2 · Northeast RTO Proceeding, NYISO, and PJM
- 391 · L1 · Commission, Judge, and Energy-Regulation Proceedings
- 2462 · L2 · FERC and the Northeast RTO Proposals
- 2464 · L2 · Northeast RTO: FERC, PJM, and Regional Grid Formation
- 386 · L1 · PJM, Enron, and the Northeast RTO Process
- 2520 · L2 · Southeast RTO and FERC Grid Reorganization
- 2530 · L2 · FERC, RTO Week, and Electricity Market Policy
- 2503 · L2 · ONE RTO Coalition and Northeast RTO Mediation

## Q26 · SEC 조사 대응과 정보 공개

*추세 · 응답 · 30초 · 읽은 보고서 525개 · 묶음 50개 · 점수 붙은 핵심 문장 22개*

**질문**

> 10월 엔론은 SEC의 정보 요청에 대해 공개적으로 어떤 입장을 밝혔고, 직원에게 어떻게 대응하라고 안내했나? 11월 재무제표 재작성 공지에서는 어떤 경로로 어떤 재무 정보를 추가 공개했다고 알렸나?

**응답**

> ### 10월: SEC 정보 요청과 직원 대응
>
> 2001년 10월 19일 엔론은 특정 특수관계자 거래에 관한 SEC의 자발적 정보 제출 요청을 받았고, 10월 22일 이를 공개하면서 요청을 환영하며 전적으로 협조하겠다고 밝혔다. 엔론은 관련 당사자 거래, 특히 LJM 거래에 관한 비공식 조사가 진행 중이라 공개 발언은 제한된다고 설명했다. Kenneth Lay는 문제 된 파트너십이 검토와 승인을 거쳤다고 직원들에게 알렸다. [Data: Reports (1017, 3524, 32, 1035, 3018, +more)]
>
> 직원 대응과 관련해 내부 안내는 SEC 조사에 대해 논평하지 말도록 했으며, 관련 이메일을 영향을 받는 동료에게 전달해 달라고 요청했다. 다만 이 지침이 모든 직원에게 전달됐는지, 외부 문의에 어떤 절차나 문구로 답하라고 했는지는 보고서에서 확인되지 않는다. [Data: Reports (886, 84, 3524, 609)]
>
> ### 11월: 추가 공시와 재작성 정보
>
> 2001년 11월 8일 엔론은 Form 8-K를 통해 특수관계자 거래와 대차대조표 외 거래에 관한 추가 정보를 SEC에 제출했다고 알렸다. 다만 보고서에는 그 추가 정보의 구체적인 거래 내용이나 수치가 제시되지 않는다. [Data: Reports (986)]
>
> 재작성 관련 보고서에는 대상 기간이 1997~2000년 및 2001년 1·2분기이며, 오프밸런스 거래의 연결, 전년도 감사 조정, 재분류 등이 포함됐다고 나온다. JEDI와 Chewco는 1997년 11월부터, LJM1 자회사는 1999~2000년부터 연결 대상으로 제시됐다. 그러나 이 내용이 11월 8일 Form 8-K에 포함됐는지, 재작성 공지가 어떤 경로로 발표됐는지는 확인되지 않는다. 별도 보고서들은 재작성으로 과거 공시 이익이 5억 달러 넘게 줄었고 Fastow 관련 파트너십 거래와 연계해 주주자본이 12억 달러 감소했다고 전하지만, 이 수치들이 해당 공지에서 공개됐다고 단정할 수는 없다. [Data: Reports (139, 151, 348, 2195, 364, +more)]

**응답이 인용한 보고서** (목록 일부 생략: +more)

- 1017 · L2 · Enron SEC Information Request
- 3524 · L2 · Enron SEC Inquiry and Press Release
- 32 · L0 · Enron, Luiz Maurer, and Brazil’s Energy Markets
- 1035 · L2 · Enron Communications, Regulatory Oversight, and Stakeholder Network
- 3018 · L2 · George W. Bush, Kenneth Lay, and Enron’s Energy-Policy Network
- 886 · L2 · Karen Denne, Enron Communications, and California Energy Outreach
- 84 · L1 · Enron Communications: Karen Denne, Mark Palmer, and Janel Guerrero
- 609 · L1 · SEC–Enron Inquiry and Oversight Network
- 986 · L2 · Enron Transaction Information Release and Form 8-K
- 139 · L1 · Enron Financial Restatement: JEDI, Chewco, and LJM
- 151 · L1 · Enron Financial-Statement Errors and Earnings Restatement
- 348 · L1 · Enron Corp. and Its Energy-Market Network
- 2195 · L2 · Enron Corp.: Energy Markets, Oversight, and Financial Crisis
- 364 · L1 · Enron, Andrew S. Fastow, and the Financial Crisis

## Q27 · 퇴직급여 검토와 인력 감축 후 지원

*추세 · 응답 · 52초 · 읽은 보고서 1,162개 · 묶음 100개 · 점수 붙은 핵심 문장 43개*

**질문**

> 11월 후반 엔론은 직원 감축에 대비해 퇴직급여와 안내 방식을 어떻게 검토했나? 12월 초 감축 뒤에는 남은 조직에서 HR 문의와 비상 연락을 어떻게 이어가려 했나?

**응답**

> ### 11월 후반: 퇴직급여와 직원 안내 검토
>
> 2001년 11월 20일로 예정된 Dynegy와의 회의 안건에는 인원 감축·구조조정·직원 유지와 퇴직급여가 포함됐다. HR 책임자 David Oxley는 근속연수와 급여 수준 등을 반영하고 지급액에 상·하한을 두는 절충안을 제시해 계산 확인을 요청했다. 비교 자료에는 대안별로 약 3,500만 달러와 4,500만 달러의 추정액이 있었지만, 이는 검토 단계였으며 제안이 채택되거나 회의에서 합의됐다는 기록은 없다. [Data: Reports (140, 1130)]
>
> 안내 방식과 관련해서는 표준 퇴직급여와 추가 혜택 가능성을 직원에게 설명하는 방안이 검토됐지만, 추가 혜택의 규모와 제공 방식은 최종 승인을 기다리고 있었다. 직원 변경 안내를 휴가·복리후생·조직 변경 메시지와 퇴직 결정 메시지로 나누려는 계획도 있었고, NETCO 관련 안내의 내용·정책·발표 시점을 유지 프로그램과 맞출지 논의됐다. 일부 참석자는 유지 프로그램이 마련될 때까지 안내를 미루는 쪽을 선호했다. 퇴직급여 계획 변경을 직원에게 알려야 하는지에 대한 질문도 기록돼 있으나, 최종 판단이나 실제 발송 여부는 확인되지 않는다. 따라서 이 자료들은 안내 방안의 검토·계획을 보여줄 뿐, 확정된 안내 방식이나 실행을 입증하지는 않는다. [Data: Reports (2032, 1130, 1133, 1196)]
>
> 11월 말로 확인되는 개별 행정 조치도 있다. 직원 3명의 종료일이 2002년 1월 15일에서 2001년 11월 30일로 앞당겨졌고, 존 하디 주니어와 라라 라이브먼의 퇴사 면담은 11월 26일로 예정돼 있었다. 하디·라이브먼·재넬 게레로는 퇴직 합의서에 서명한 상태였다. 다만 이 기록은 해당 직원들의 퇴사 처리에 관한 것이며, 회사 전체의 퇴직급여 기준이나 감축 안내 방식이 확정됐다는 근거는 아니다. [Data: Reports (3570, 621)]
>
> ### 12월 초 이후: HR 문의와 비상 연락
>
> 감축 후 남은 조직에서 HR 문의를 누가 처리하고 비상 연락을 어떻게 유지하려 했는지에 관한 구체적인 절차나 담당자 정보는 확인되지 않는다. 감축이 실제로 언제, 어느 범위에서 시행됐는지도 자료만으로 확정할 수 없다. eHRonline에서 직원이 개인 정보를 갱신하거나 비밀번호를 재설정하고, 사업부 관련 정보 변경은 HR Generalist에게 문의할 수 있었다는 기록은 있지만, 이 체계가 감축 후에도 유지됐거나 담당자가 배치됐다는 뜻은 아니다. [Data: Reports (697, 1197, 2087)]
>
> 시설 비상 연락망은 Randy Lord가 수정·배포하고 수신자들에게 변경 사항을 요청한 기록이 있다. 그러나 이것이 12월 초 감축 이후 남은 조직을 위한 조치였는지, 감축 후 연락 체계로 계속 운영됐는지는 명시되지 않는다. 따라서 확인 가능한 것은 별도의 시설 연락망 갱신 기록뿐이며, 감축 후 HR 문의 창구나 비상 연락 절차가 마련됐다고 단정할 수 없다. [Data: Reports (149)]

**응답이 인용한 보고서**

- 140 · L1 · Enron Human Resources and Workforce Governance
- 1130 · L2 · David Oxley, Enron HR, and Dynegy Planning
- 2032 · L2 · Ann Hill, Jo Ann, and Enron HR Restructuring
- 1133 · L2 · J. Kean and Enron-Related Email Matters
- 1196 · L2 · Enron Operations, Management Conference, and Business Reviews
- 3570 · L2 · John Hardy Jr. and Accelerated Terminations
- 621 · L1 · Enron Government Affairs: Lara Leibman and Maggy Huson
- 697 · L1 · Enron Enterprise Systems: eHRonline, SAP, iBuyit and iPayit
- 1197 · L2 · Enron Leadership, Surveys, and Employee Communications
- 2087 · L2 · Jo Ann Hill and Enron Corporate HR Operations
- 149 · L1 · Enron Facilities, Safety and Security Network

## Q28 · NEPOOL 재무보증과 선납 협상

*추세 · 응답 · 26초 · 읽은 보고서 516개 · 묶음 50개 · 점수 붙은 핵심 문장 9개*

**질문**

> 11월 말 엔론은 NEPOOL의 재무보증 요건을 어떤 방식으로 충족하고 있다고 설명했나? 12월에는 기존 보증에 어떤 문제가 생겼고, 기존 거래를 이어가기 위해 어떤 납부 방식을 협상했나?

**응답**

> ### 11월 말: 보증채권으로 요건 충족
>
> 2001년 11월 말, 엔론은 EPMI와 EES가 Enron Corp.의 보증에 의존하지 않고 6천만 달러를 초과하는 보증채권을 게시해 NEPOOL의 재무보증 요건을 충족하고 있다고 설명했다. 별도의 기록에는 ISO New England에 제출된 보증으로 EESI의 2,000만 달러와 EEMC의 14,423,297.39달러가 기재되어 있다. 다만 이 금액들의 제출일은 명시되지 않았으며, 기록만으로 이 두 금액이 6천만 달러 초과분의 전부라고 볼 수는 없다. [Data: Reports (384, 2438, 2437, 214, 1296)]
>
> ### 12월: 보증 문제와 거래 지속을 위한 납부안
>
> 2001년 12월에는 보증채권이 취소되어 NEPOOL에서 신용 경색이 생길 수 있다는 우려가 제기됐다. ISO New England은 EES에 재무보증 불이행 통지를 보내 12월 21일까지 시정하도록 요구했고, Safeco는 엔론의 파산 이후 엔론에 대한 보증신용을 연장하지 않겠다고 알렸다. EEMC의 의무를 허가를 전제로 EESI로 이전하거나, 거래·고객 의무에 필요하지 않은 EEMC 보증을 취소하는 방안도 검토됐지만, 실제 이전이나 취소가 이뤄졌다는 확인은 없다. [Data: Reports (214, 2438, 1296)]
>
> 기존의 수익권이 있는 거래를 계속하기 위해 당사자들은 ISO-NE 및 NEPOOL과 재무보증 정책을 한시적으로 완화하는 방안을 협상했다. 기록된 제안에는 EPMI·EES·EEMC가 12월 27일부터 에너지 및 기타 NEPOOL 서비스 비용을 3일 단위로 선납하는 방식이 포함됐다. NEPOOL이 비용을 추산하고 각 영업일에 송금한 뒤 월별로 정산하는 구상이었다. 이는 제안된 약정이며 실제 시행 여부는 확인되지 않는다. [Data: Reports (2438)]
>
> 관련 납부 일정에는 미지급된 파산 신청 후 발생 비용을 납부하고 에너지를 선불하는 요건도 포함됐다. 수정 일정에는 캘리포니아 가스 구매가 들어갔으며, 해당 구매는 당일 이뤄지고 대금은 다음 날 지급될 예정이었다. 다만 이 기록은 납부 방식을 설명할 뿐, 그 방식이 보증 문제에 관한 협상에서 확정·합의됐는지는 밝히지 않는다. [Data: Reports (1208)]

**응답이 인용한 보고서**

- 384 · L1 · Enron EPMI, FERC, and NEPOOL Power Markets
- 2438 · L2 · NEPOOL, ISO-NE, and FERC Market Governance
- 2437 · L2 · EPMI and FERC Energy-Market Operations
- 214 · L1 · Enron Energy Companies and ISO New England
- 1296 · L2 · Enron Energy Services and Energy Marketing
- 1208 · L2 · EEMC, Utility and California Energy-Market Matters

## Q29 · 교토의정서 이행과 배출권거래

*추세 · 응답 · 33초 · 읽은 보고서 807개 · 묶음 75개 · 점수 붙은 핵심 문장 9개*

**질문**

> 5월 덴마크 의회의 조치부터 7월 본(Bonn) 회의와 10월 유럽위원회의 배출권거래제 초안까지, 교토의정서 비준 준비와 시장 규칙은 어떻게 구체화됐나? 본 회의에서 시장 기반 수단의 사용량에 정량적 상한을 두기로 했는지와 유럽위원회 초안이 단계별로 어떤 온실가스를 다루려 했는지를 설명하라.

**응답**

> 2001년 5월 29일 덴마크 의회는 찬성 88표, 반대 9표로 덴마크가 교토의정서의 EU 공동 비준 절차에 참여할 수 있도록 하는 결의안을 승인했다. 이는 비준 절차에 참여할 권한을 부여한 조치이며, 이 자료만으로 덴마크의 실제 비준 완료까지 확인되지는 않는다. [Data: Reports (2717)]
>
> 2001년 7월 본(Bonn) 회의에서는 178개국 대표가 교토의정서 규칙에 합의한 것으로 기록되어 있다. 합의는 의정서의 정치적 쟁점과 이행 방식을 다뤘으며, 배출권거래·청정개발체제·공동이행 등 시장 기반 수단도 관련된 정책 수단으로 설명된다. 그러나 본 회의에서 이 수단들의 사용량에 정량적 상한을 두기로 합의했는지는 제공된 자료로 확인할 수 없다. [Data: Reports (3290, 2996)]
>
> 10월 유럽위원회 배출권거래제 초안은 2005~2007년을 1단계, 2008~2012년을 2단계로 구상했다. 초안에 따르면 2단계에는 할당 규칙을 조화하고 적용 대상 온실가스의 범위를 확대할 계획이었다. 다만 보고서는 각 단계에 포함할 온실가스의 구체적인 명칭을 열거하지 않아, 단계별 대상 가스는 확인할 수 없다. [Data: Reports (3365, 565)]
>
> 초안에는 1단계의 배출권 이월을 제한할 수도 있다는 내용과, EU 밖 국가의 배출권거래 프로그램과 양해각서를 통해 연계할 가능성도 제시됐다. 이는 초안의 설계 방안이며, 해당 규칙이나 연계가 실제로 채택·시행됐는지는 자료에서 확인되지 않는다. 따라서 시기별로 확인되는 변화는 덴마크의 공동 비준 절차 참여 승인, 본 회의의 이행 규칙 합의, 그리고 EU 차원의 단계별 거래제 설계 제안까지다. 시장 수단의 정량적 상한 여부와 초안의 구체적인 대상 가스는 단정할 근거가 없다. [Data: Reports (3365, 2996)]

**응답이 인용한 보고서**

- 2717 · L2 · Denmark, Wind Energy, and Kyoto Policy
- 3290 · L2 · Bonn Climate Negotiations and Kyoto Rules Agreement
- 2996 · L2 · Kyoto Protocol, Bonn Agreement, and U.S. Climate Policy
- 3365 · L2 · EU Climate Change Package and Emissions Trading Directive
- 565 · L1 · European Commission, EU Energy Markets, and EDF

## Q30 · 다볼 발전사업 협상

*추세 · 응답 · 54초 · 읽은 보고서 1,091개 · 묶음 100개 · 점수 붙은 핵심 문장 27개*

**질문**

> 4월 다볼 발전회사가 마하라슈트라 주정부에 보낸 중재 통지의 쟁점은 무엇이었나? 7월 켄 레이가 희망한 인수 주체와 11월 매각 자문보고서가 자금 조달을 검토한 후보는 각각 누구였나? 11월에 검토한 이전 통지를 보내면 어떤 절차가 시작되는지도 설명하라.

**응답**

> ### 4월 중재 통지
>
> 2001년 4월 DPC가 마하라슈트라 주정부에 보낸 두 건의 중재 통지는 주정부가 1994년 주정부 지원협약과 1996년 추가 지원협약에 따른 의무를 이행하지 않았다는 DPC의 주장을 다루었다. 이는 중재를 통해 판단을 구하려는 주장이며, 보고서는 위반이 확정됐거나 중재 결과가 나왔다고 밝히지 않는다. [Data: Reports (2680, 2672, 2669, 2736)]
>
> 관련 분쟁의 배경으로 MSEB의 미지급 전력대금과 전력구매계약(PPA) 취소 문제가 언급되며, DPC가 미지급금을 회수하려 중재·조정을 구했다는 보도도 있다. 다만 기록만으로는 이 쟁점들이 4월 통지의 구체적인 청구 내용이나 범위였다고 단정할 수 없다. [Data: Reports (2636, 2683, 413, 347, +more)]
>
> ### 인수 주체와 자금 조달 후보
>
> 켄 레이가 2001년 7월 희망한 인수 주체는 제공된 보고서에서 확인되지 않는다. 타타파워와의 예비 협상이나 Tata를 포함한 탐색적 논의가 언급되지만, 이를 레이가 희망한 인수 주체로 연결할 근거는 없다. BSES와 NTPC도 잠재적 인수자로 거론되지만 같은 한계가 있다. [Data: Reports (413, 2663, 2677, 418, 423, +more)]
>
> 2001년 11월 매각 자문보고서가 자금 조달을 검토한 후보 역시 확인되지 않는다. BSES·NTPC나 IDBI가 다른 매각·금융 관련 기록에 등장하더라도, 이들이 해당 자문보고서의 검토 후보였다고 단정할 수는 없다. [Data: Reports (2677, 433, 2738, 2640, 2706, +more)]
>
> ### 11월에 검토된 통지와 절차
>
> 11월에 검토된 DPC의 이전 통지를 실제로 발송하면 DPC의 가치평가 절차가 시작될 예정이었다. 다만 발송 여부와 시점은 논의 중이었고, 보고서는 실제 발송이나 가치평가 절차의 개시를 확인하지 않는다. [Data: Reports (2674)]
>
> 별도로, 예비 계약해지 통지는 프로젝트를 포기하기 위한 3단계 절차의 첫 단계로 설명된다. 이 통지로 당사자들이 11월까지 협상할 기회를 얻고, 그 뒤 DPC는 계약 종료 절차를 진행할 수 있었다. 이 통지의 발부가 언급되지만, 이후 단계와 최종 결과는 보고서에 제시되어 있지 않다. [Data: Reports (2684, 2699)]

**응답이 인용한 보고서** (목록 일부 생략: +more)

- 2680 · L2 · Maharashtra Government and Dabhol Power Dispute
- 2672 · L2 · Government of Maharashtra–Dabhol Dispute and Enron Probe
- 2669 · L2 · Dabhol Power Company, Enron, and the Maharashtra Dispute
- 2736 · L2 · Enron India, MSEB, and the Dabhol Dispute
- 2636 · L2 · Dabhol Power Dispute and Indian Government
- 2683 · L2 · Enron, Dabhol Power Co. and the MSEB Dispute
- 413 · L1 · Enron Corp., Enron Credit, and Dabhol
- 347 · L1 · Enron Corporation: Financial Distress, Partnerships, and Oversight
- 2663 · L2 · Tata Power: Q2 Earnings and Dabhol Stake Negotiations
- 2677 · L2 · Dabhol Power Company, Enron, and the MSEB Dispute
- 418 · L1 · Dabhol Power Project: Enron, DPC, and MSEB
- 423 · L1 · Enron, Dabhol, and India’s Power-Sector Dispute
- 433 · L1 · Enron–Dabhol Dispute: Maharashtra and IDBI
- 2738 · L2 · Dabhol Electricity Project, Lenders, and Government
- 2640 · L2 · Dabhol Power Company Buyout and IDBI-Led Lenders
- 2706 · L2 · Dabhol Power and Proposed Buyout
- 2674 · L2 · Dabhol Power Company Transfer Notice
- 2684 · L2 · Dabhol Power Dispute: DPC, MSEB and Lenders
- 2699 · L2 · Dabhol Power Project, Indian Financial Institutions, and Tata Power

