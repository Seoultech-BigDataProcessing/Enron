# 질문 응답 기록

- 실행: 2026-11-29T21:23:30+09:00 (갱신 2026-11-29T22:07:49+09:00)
- 설정: 층 2 · 동적 선택 끔 · 응답 형식 Multiple Paragraphs · 문항마다 다름 (Q01~Q30 공통 지시문 + 유형별 지시문 + 질문 전송, Q31~Q45 질문만 전송) · 모델 gpt-6-luna
- 방식: 작업 후 방식 (가지치기와 조기 멈춤, run_questions.py --pruning). 2026-11-29에 윈도우 노트북에서 전원을 연결하고 실행했다
- 진행: 45 / 45문항 기록 (응답 40, 답 없음 5)
- 추정 사용량: 입력 50,397,121 · 출력 1,739,949 토큰 ≈ $5.63 (map 단계 토큰 × 캐시 없는 단가 기준 추정이라 캐시가 적용되면 실제는 더 낮다. 정확한 금액은 OpenAI 콘솔)
- 응답의 `[Data: Reports (n)]`에서 n은 커뮤니티 보고서 번호다 (community_reports.parquet의 community 열).

| ID | 주제 | 상태 | 인용 보고서 수 |
|---|---|---|---|
| Q01 | 발전 프로젝트의 설비용량 | 응답 | 3 |
| Q02 | 주정부 현물 전력 구매의 판매자 | 응답 | 5 |
| Q03 | 캘리포니아 전력 환급 논의 금액 | 응답 | 13 |
| Q04 | 캘리포니아 천연가스 수송 계획 | 응답 | 7 |
| Q05 | 캘리포니아 전력 부족 전망 | 답 없음(정형 문장) | 0 |
| Q06 | 캘리포니아 발전소 건설 인센티브 | 답 없음(정형 문장) | 0 |
| Q07 | 다볼 발전회사 지분 | 응답 | 5 |
| Q08 | 미국 지역 송전기구의 최대부하 | 답 없음(정형 문장) | 0 |
| Q09 | 텍사스 전력시장 합병 검토 | 답 없음(정형 문장) | 0 |
| Q10 | 3분기 일회성 비용 | 답 없음(정형 문장) | 0 |
| Q11 | 직접구매 중단 기준일 | 응답 | 9 |
| Q12 | DWR 장기계약 비용 | 응답 | 5 |
| Q13 | PG&E 채권 신고와 재편안 | 응답 | 9 |
| Q14 | 미 동남부 송전기구 조정 | 응답 | 9 |
| Q15 | 9월 출장 직원 귀가 지원 | 응답 | 1 |
| Q16 | 미국 발전소 다중오염물질 규제안 | 응답 | 5 |
| Q17 | 다이너지 합병 발표의 투자 계획 | 응답 | 5 |
| Q18 | 거래상대방 담보 | 응답 | 7 |
| Q19 | 12월 추가 파산 신청 법인 | 응답 | 1 |
| Q20 | 다볼 미지급금과 지급보증 | 응답 | 10 |
| Q21 | 직접구매 중단과 기존 계약 검증 | 응답 | 8 |
| Q22 | DWR 계약 비용과 소비자 요금 | 응답 | 9 |
| Q23 | PG&E 파산 절차와 사업 분리 | 응답 | 7 |
| Q24 | 캘리포니아 도매전력 환급 절차 | 응답 | 14 |
| Q25 | 미 동북부 지역 송전기구 통합 | 응답 | 11 |
| Q26 | SEC 조사 대응과 정보 공개 | 응답 | 13 |
| Q27 | 퇴직급여 검토와 인력 감축 후 지원 | 응답 | 9 |
| Q28 | NEPOOL 재무보증과 선납 협상 | 응답 | 3 |
| Q29 | 교토의정서 이행과 배출권거래 | 응답 | 4 |
| Q30 | 다볼 발전사업 협상 | 응답 | 16 |
| Q31 | 자료의 주요 주제 | 응답 | 29 |
| Q32 | 엔론이 상대한 정부·규제기관 | 응답 | 15 |
| Q33 | 엔론과 얽힌 에너지 기업 | 응답 | 10 |
| Q34 | 엔론이 공들인 주 | 응답 | 21 |
| Q35 | 엔론 사업부의 비중 | 응답 | 20 |
| Q36 | 엔론의 사업 | 응답 | 15 |
| Q37 | 정부·규제 업무 조직의 일 | 응답 | 23 |
| Q38 | 미국 밖 사업과 규제 대응 | 응답 | 40 |
| Q39 | 엔론이 대응한 연방 정책 | 응답 | 19 |
| Q40 | 엔론이 함께한 업계 단체 | 응답 | 31 |
| Q41 | 엔론의 2001년 | 응답 | 22 |
| Q42 | 캘리포니아 전력위기 | 응답 | 25 |
| Q43 | 연방 전력시장 개편 | 응답 | 35 |
| Q44 | 재무 위기에서 파산까지 | 응답 | 20 |
| Q45 | 기후·대기 규제 논의 | 응답 | 20 |

## Q01 · 발전 프로젝트의 설비용량

*상위 몇 개 · 응답 · 28초 · 읽은 보고서 807개 · 묶음 75개 · 점수 붙은 핵심 문장 2개*

**질문**

> 10월 Project Phoenix 발전사업 검토와 같은 달 거래 심사(underwriters) 회의에 나온 신규 거래 요약들을 비교할 때, 설비용량이 가장 큰 발전사업 세 곳은 어디인가? 사업명과 MW를 적고 동률을 표시하라.

**응답**

> 제공된 자료만으로는 **두 자료군 전체에서 용량이 가장 큰 세 사업을 확정할 수 없습니다.** 2001년 10월 26일 underwriters’ meeting 자료에는 Columbia가 290 MW 복합화력 사업으로 소개되어 있지만, Project Phoenix의 설비용량과 회의에 나온 다른 신규 거래들의 용량이 확인되지 않습니다. 따라서 전체 순위와 동률 여부를 판단할 수 없습니다. [Data: Reports (907)]
>
> 현재 확인되는 용량을 큰 순서로 나열하면 FPL/Kelley 1,080 MW, NRG/Gila Bend 800 MW, FPL/Anderson 540 MW입니다. 이 세 수치 사이에는 동률이 없고, FPL/Anderson은 Project Phoenix 검토 대상 사업으로 언급됩니다. 다만 이를 두 자료군을 합친 전체 상위 3개로 단정할 수는 없습니다. [Data: Reports (734, 4009)]

**응답이 인용한 보고서**

- 907 · L2 · Columbia Deal, Jake Thomas, and Tariff Discussions
- 734 · L1 · NRG, FPL, and Regional Power Projects
- 4009 · L2 · NRG and the Gila Bend Generation Projects

## Q02 · 주정부 현물 전력 구매의 판매자

*상위 몇 개 · 응답 · 25초 · 읽은 보고서 534개 · 묶음 50개 · 점수 붙은 핵심 문장 10개*

**질문**

> 캘리포니아 주정부가 1~5월 현물시장에서 사들인 전력의 판매자 가운데 판매액이 가장 큰 두 곳은 어디이고, 각각 얼마를 받았나?

**응답**

> 2001년 1~5월 캘리포니아 주정부 현물시장 전력 판매액이 가장 큰 두 곳으로 보고된 업체는 **Sempra Companies(약 429,019,440달러)**와 **Bonneville Power(약 167,543,006달러)**입니다. [Data: Reports (3790, 676)]
>
> 다만 다른 보고서에는 Eugene Water & Electric Board와 Grant County PUD가 각각 1·2위로 기재되어 있고, 전체 판매자별 금액을 동일 기준으로 비교할 수 있는 자료는 제시되지 않았습니다. 따라서 위 두 곳은 제공된 보고서 중 상위 2곳을 직접 명시한 기록에 따른 답이며, 보고서 간 순위가 완전히 일치한다고 확인할 수는 없습니다. [Data: Reports (3791, 3793, 3794)]

**응답이 인용한 보고서**

- 3790 · L2 · California Spot Power Purchases and Market Suppliers, 2001
- 676 · L1 · California Spot Power Purchases, January–May 2001
- 3791 · L2 · Burbank, City of Burbank, and Travel Links
- 3793 · L2 · Eugene Water & Electric Board and Eugene
- 3794 · L2 · Grant County PUD and California Spot Power Sales

## Q03 · 캘리포니아 전력 환급 논의 금액

*상위 몇 개 · 응답 · 28초 · 읽은 보고서 534개 · 묶음 50개 · 점수 붙은 핵심 문장 22개*

**질문**

> 7월 CAISO의 캘리포니아 전력 환급 추정 하향 보도에서 주정부 주장, CAISO가 FERC에 제출한 수정 추정, FERC 행정판사 전망, 전력공급자 합의 제안의 금액을 비교하라. 금액이 큰 세 항목의 주체·금액·성격을 밝혀라.

**응답**

> 제공된 보고서만으로는 질문에 나온 네 금액을 같은 기준으로 비교해 큰 순서의 세 항목을 확정할 수 없습니다. 특히 CAISO가 FERC에 제출한 수정 추정액과 FERC 행정판사의 전망액은 해당 7월 보도와 연결되는 구체적인 금액이 확인되지 않습니다. [Data: Reports (1632, 385, 2461, 1400)]
>
> 확인되는 주정부 측 금액은 환급 주장 89억 달러이며, 일부 자료는 이를 약 90억 달러로 반올림해 표현합니다. 별도 보고서에는 98억 달러라는 수치도 나오지만, 자료만으로는 수치 차이가 정정이나 산정 기준의 차이 때문인지 판단할 수 없습니다. 이 금액들은 주장이지 확정된 과다 청구액이나 환급액은 아닙니다. [Data: Reports (382, 2405, 1753, 1635, 79)]
>
> CAISO의 잠재적 초과청구 추정액으로 약 63억 달러가 보도된 사례가 있으나, 이것이 질문에서 지정한 7월 FERC 제출 수정 추정액과 같은 수치인지는 확인되지 않습니다. 전력공급자들의 합의 제안액은 7억 1,610만 달러로 보고되어 있으며, 협상은 합의 없이 끝났습니다. [Data: Reports (1753, 2401, 382)]
>
> 따라서 주정부 주장액, CAISO 수정 추정액, 행정판사 전망액, 공급자 합의 제안액 중 금액이 큰 세 항목을 정확히 순위화할 근거는 부족합니다. 위 금액들은 확인되는 관련 수치일 뿐, 요청된 네 항목을 동일한 기준으로 비교한 순위가 아닙니다. [Data: Reports (1635, 79, 1879, 1457, 2598, +more)]

**응답이 인용한 보고서** (목록 일부 생략: +more)

- 1632 · L2 · California Energy-Crisis Power Procurement and Financing
- 385 · L1 · CAISO, FERC, and California Electricity Markets
- 2461 · L2 · Cal PX, FERC Proceedings, and California Electricity Refunds
- 1400 · L2 · Terry Winter, ISO Price Caps, and California Energy Investigations
- 382 · L1 · California Power Refunds and FERC Market Proceedings
- 2405 · L2 · California Power Refund Proceeding and Curtis Wagner
- 1753 · L2 · California Power Refund and PG&E Negotiations
- 1635 · L2 · California Power-Market Refunds and Federal Oversight
- 79 · L0 · California Generator Refund Hearings
- 2401 · L2 · California Power Refund Settlement Talks
- 1879 · L2 · CERA and California’s 2001 Power Shortage Forecast
- 1457 · L2 · California Power-System Operators, Generators, and Crisis Settlements
- 2598 · L2 · CAL-ISO, MSC, and California Electricity Market Oversight

## Q04 · 캘리포니아 천연가스 수송 계획

*상위 몇 개 · 응답 · 33초 · 읽은 보고서 507개 · 묶음 50개 · 점수 붙은 핵심 문장 17개*

**질문**

> 3월 말 엔론이 지지한 Kern River·El Paso 긴급 증설안과 6월 Kramer Junction 보도에 제시된 증설 용량 또는 확정 인도 용량을 비교하라. 큰 세 항목을 일일 백만 입방피트(MMcf/d)로 환산하고 시설별로 어떤 계획인지 적어라.

**응답**

> ### 큰 세 항목
>
> 제공된 보고서에서 확인되는 수치를 MMcf/d로 비교하면 다음과 같습니다.
>
> 1. **Kramer Junction 계량소 — 최대 500 MMcf/d.** 제안된 계량소의 *primary firm delivery capacity*로 제시된 값이며, 계획·제안된 용량이지 실제 가동이나 실현이 확인된 용량은 아닙니다. [Data: Reports (519, 3172)]
> 2. **El Paso 남부 시스템 긴급 증설안 — 230 MMcf/d.** 여름 시스템 시험 중 발생할 수 있는 공급 차질에 대비해 230,000 Mcf/d를 추가하려는 계획이었습니다. 8월 1일 가동이 제안됐으나, 허가와 규제 절차가 남아 있어 실행 여부는 확인되지 않습니다. [Data: Reports (3204, 523)]
> 3. **Kramer Junction 신규 수령 지점 — 200 MMcf/d.** 제안된 수령 지점 용량으로, 같은 보도에 나온 계량소의 최대 500 MMcf/d 확정 인도 용량과는 별도 수치입니다. 두 값을 합산하거나 같은 용량으로 취급해서는 안 됩니다. [Data: Reports (519, 3172, 3173)]
>
> Kern River의 California Emergency Action 긴급 증설안은 135 MMcf/d를 추가하려는 계획으로 보고되어 있어 위 세 항목보다 작습니다. 2001년 7월 1일까지 서비스 개시를 목표로 했지만, 최종 실행 여부는 자료에서 확인되지 않습니다. [Data: Reports (3166, 3172, 518)]
>
> 다만 제공된 보고서는 Enron이 Kern River 증설안을 지지했다는 점을 확인해 주지 않습니다. 따라서 위 순위는 보고서에 기재된 용량을 비교한 것이며, Enron의 지지 여부는 확인 불가합니다. [Data: Reports (3166, 3172, 3204)]

**응답이 인용한 보고서**

- 519 · L1 · Kern River, Wheeler Ridge, and California Gas Expansion
- 3172 · L2 · Kern River Gas Transmission Expansion Network
- 3204 · L2 · El Paso Expansion Proposal and Summer System Testing
- 523 · L1 · El Paso Energy: California Gas Markets and Regulatory Proceedings
- 3173 · L2 · Wheeler Ridge, Kern River, and SoCalGas
- 3166 · L2 · Williams’ California Emergency Action and Kern River Expansion Projects
- 518 · L1 · Williams and the Kern River Pipeline Expansion

## Q05 · 캘리포니아 전력 부족 전망

*상위 몇 개 · 답 없음(정형 문장) · 14초 · 읽은 보고서 528개 · 묶음 50개 · 점수 붙은 핵심 문장 0개*

**질문**

> 2월 말 보도에 인용된 캘리포니아 계통운영기관의 5~8월 전망에서 전력 부족량이 가장 큰 세 달은 언제인가? 기본 전망을 기준으로 각 달의 부족량을 MW로 적어라.

**응답**

> I am sorry but I am unable to answer this question given the provided data.

## Q06 · 캘리포니아 발전소 건설 인센티브

*상위 몇 개 · 답 없음(정형 문장) · 12초 · 읽은 보고서 516개 · 묶음 50개 · 점수 붙은 핵심 문장 0개*

**질문**

> 캘리포니아 행정명령 D-32-01의 발전소 건설 인센티브를 가동 개시일과 평균 출력 구간별로 비교하라. 여섯 조합 중 MW당 지급 단가가 가장 높은 세 조합과 금액은 무엇인가?

**응답**

> I am sorry but I am unable to answer this question given the provided data.

## Q07 · 다볼 발전회사 지분

*상위 몇 개 · 응답 · 30초 · 읽은 보고서 830개 · 묶음 75개 · 점수 붙은 핵심 문장 6개*

**질문**

> 9월과 11월에 공유된 다볼 발전회사 관련 보도에 나타난 지분 구조에서 지분율이 가장 높은 주주 두 곳은 어디인가? 지분율과 함께 큰 순서대로 적어라.

**응답**

> 제공된 보고서에 명시된 지분 구조를 기준으로 하면, 지분율이 가장 높은 주주는 **Enron(65%)**, 두 번째는 **Maharashtra State Electricity Board(MSEB, 15%)**입니다. GE와 Bechtel은 각각 10%로 기재되어 있습니다. [Data: Reports (2677, 418, 419, 2696)]
>
> 다만 별도 보고서에는 Maharashtra 주정부가 30%를 보유했다고 나와 있어 지분율이 서로 상충합니다. 9월·11월 보도의 날짜별 세부 내용이나 정정 내역은 제공된 자료에서 확인되지 않으므로, 해당 기간에 적용되는 두 번째 지분율을 확정하기는 어렵습니다. [Data: Reports (2680, 2677)]

**응답이 인용한 보고서**

- 2677 · L2 · Dabhol Power Company, Enron, and the MSEB Dispute
- 418 · L1 · Dabhol Power Project: Enron, DPC, and MSEB
- 419 · L1 · Enron–Dabhol Project and Maharashtra Payment Dispute
- 2696 · L2 · Enron, Dabhol, and India’s Power-Sector Dispute
- 2680 · L2 · Maharashtra Government and Dabhol Power Dispute

## Q08 · 미국 지역 송전기구의 최대부하

*상위 몇 개 · 답 없음(정형 문장) · 16초 · 읽은 보고서 528개 · 묶음 50개 · 점수 붙은 핵심 문장 0개*

**질문**

> 10월 바턴의 지역 송전기구(RTO) 규모 기준을 검토할 때 작성한 최대부하 목록과 보충 목록을 비교하라. 값이 큰 세 권역과 각각의 MW는 얼마인가? 권역이 겹쳐도 합산하지 말고 목록에 표기된 값을 사용하라.

**응답**

> I am sorry but I am unable to answer this question given the provided data.

## Q09 · 텍사스 전력시장 합병 검토

*상위 몇 개 · 답 없음(정형 문장) · 29초 · 읽은 보고서 496개 · 묶음 50개 · 점수 붙은 핵심 문장 0개*

**질문**

> 11월 ‘Merger Analysis - ERCOT Market Share’ 이메일 대화에서 수치로 명시된 용량이 가장 큰 시설·연계선 두 곳은 어디인가? 각각의 MW를 적고, 그 수치가 계획 규모, 시설 전체 용량, 당시 엔론의 확보·통제 용량 중 무엇을 뜻하는지 설명하라.

**응답**

> I am sorry but I am unable to answer this question given the provided data.

## Q10 · 3분기 일회성 비용

*상위 몇 개 · 답 없음(정형 문장) · 11초 · 읽은 보고서 530개 · 묶음 50개 · 점수 붙은 핵심 문장 0개*

**질문**

> 엔론이 2001년 3분기 실적에 반영한 10억 1,000만 달러의 일회성 비용 가운데 금액이 가장 큰 두 항목은 무엇이고, 각각 얼마인가?

**응답**

> I am sorry but I am unable to answer this question given the provided data.

## Q11 · 직접구매 중단 기준일

*전부 나열 · 응답 · 32초 · 읽은 보고서 550개 · 묶음 50개 · 점수 붙은 핵심 문장 10개*

**질문**

> CPUC의 8월 직접구매 중단 초안과 같은 달 수정 초안이 각각 제시한 기준일을 적어라. 이어 9월 표결이 정한 효력일과 그때도 소급 적용 대상으로 검토 중이던 날짜를 구별해 적어라.

**응답**

> 8월 초안의 기준일은 보고서 간에 일치하지 않습니다. 한 보고서는 최초 초안이 **9월 20일**, 같은 달 수정 초안이 **7월 1일**을 제시했다고 합니다. 다른 보고서는 최초 초안을 **9월 1일**, 수정 제안 내용을 **7월 1일**로 기재합니다. 따라서 수정안의 기준일은 7월 1일로 일치하지만, 최초 초안의 날짜는 제공된 보고서만으로 하나로 확정할 수 없습니다. [Data: Reports (1535, 1452, 1606, 1613)]
>
> 9월 표결이 정한 중단의 효력일은 **9월 20일**입니다. 이와 별도로 **7월 1일**까지 소급 적용하는 방안은 당시 검토 중이었으며, 채택된 조치로 확인되지는 않습니다. 캘리포니아 재무관들이 7월 1일 소급 적용을 요청했다는 기록도 있지만, 이는 요청이지 확정된 효력일은 아닙니다. [Data: Reports (1655, 2624, 97, 263, 1667)]

**응답이 인용한 보고서**

- 1535 · L2 · Commissioner Wood and California Utility Regulation
- 1452 · L2 · DA Suspension and Community Aggregation
- 1606 · L2 · Commissioner Bilas and CPUC Utility Proceedings
- 1613 · L2 · President Lynch and the Direct Access Suspension Vote
- 1655 · L2 · California Power Crisis: Angelides, Procurement and Bond Financing
- 2624 · L2 · Commission Energy Regulation and Market Proceedings
- 97 · L1 · CPUC Direct Access Suspension Vote and September 20 Email
- 263 · L1 · CPUC Energy Regulation and Direct Access
- 1667 · L2 · Loretta Lynch, the CPUC, and California Energy Regulation

## Q12 · DWR 장기계약 비용

*전부 나열 · 응답 · 24초 · 읽은 보고서 780개 · 묶음 75개 · 점수 붙은 핵심 문장 7개*

**질문**

> SP15 피크시간대 선도가격을 기준으로 한 6월 평가와 West Trading 리스크 분석팀의 7월 재평가에서 엔론이 추정한 DWR 계약의 시장가격 초과비용을 모두 적어라. 각 금액의 할인 여부·할인율과 7월 분석의 계약 범위도 밝혀라.

**응답**

> 제공된 보고서만으로는 **6월 SP15 피크시간대 선도가격 기준 평가액**과 **West Trading 리스크 분석팀의 7월 재평가액**을 확인할 수 없습니다. 따라서 두 평가에서 엔론이 추정한 DWR 계약의 시장가격 초과비용을 각각 특정할 수 없으며, 할인 여부나 할인율, 7월 분석의 계약 범위도 알 수 없습니다. [Data: Reports (243, 83, 1487, 1892, 1773)]
>
> 보고서 243에는 7월 인도분 SP15 전력의 선도가격이 5년물 기준 5월 9일 $75/MWh, 6월 28일 $42/MWh였고, 10년물 기준으로는 같은 날짜에 각각 $63/MWh, $41/MWh였다고 나옵니다. 하지만 이는 가격 호가 비교이지, 요청한 초과비용 평가액이나 할인 조건을 제시한 것이 아닙니다. [Data: Reports (243)]

**응답이 인용한 보고서**

- 243 · L1 · California Electricity Policy, the State, and Market Oversight
- 83 · L1 · Enron California Energy Policy and Regulatory Network
- 1487 · L2 · Southern California Edison, Enron, and California’s Energy-Crisis Negotiations
- 1892 · L2 · Calpine and California Power-Supply Contracts
- 1773 · L2 · Davis Administration and California’s Power Crisis

## Q13 · PG&E 채권 신고와 재편안

*전부 나열 · 응답 · 33초 · 읽은 보고서 818개 · 묶음 75개 · 점수 붙은 핵심 문장 8개*

**질문**

> 5월 PG&E의 Schedule F에서 분쟁 중이라고 기재된 PX 크레딧 가운데 개별 엔론 법인의 금액이 명시된 항목을 모두 적어라. 금액은 가장 가까운 백만 달러로 반올림하라. 이어 9월 법원에 제출된 재편안에서 변제 방식이 명시된 채권자 범주와 범주별 현금·장기어음 비율을 모두 적어라.

**응답**

> ### 5월 PG&E Schedule F의 분쟁 중 PX 크레딧
>
> 금액이 명시된 개별 엔론 법인은 두 곳입니다. Enron Energy Marketing의 크레딧은 $201,964,905.64로, 가장 가까운 백만 달러로 반올림하면 **약 2억 2백만 달러**입니다. [Data: Reports (1439)]
>
> Enron Energy Services(EES)의 크레딧은 $19,737,979.97로, 반올림하면 **약 2천만 달러**입니다. [Data: Reports (1260, 209)] 제공된 보고서에서는 그 밖의 개별 엔론 법인의 금액을 확인할 수 없습니다. [Data: Reports (1778)]
>
> ### 9월 법원 제출 재편안의 변제 방식
>
> 청구액이 **10만 달러를 초과하는 채권자 범주**에는 현금 60%, 채권(bonds) 40%를 지급하는 안이 제시되었습니다. 보고서에는 해당 채권의 만기가 명시되어 있지 않으므로, 이를 장기어음이라고 단정할 수는 없습니다. [Data: Reports (1434)]
>
> 또한 재편안은 **대부분의 담보채권자**가 허용된 청구액 전액을 현금으로 받도록 제시했습니다. 이 범주에는 별도의 장기채권 비율이 기재되어 있지 않습니다. [Data: Reports (1797)] 그 밖의 채권자 범주별 현금·장기어음 비율은 제공된 보고서에서 확인되지 않습니다. [Data: Reports (1488, 1778, 238, 1415)]

**응답이 인용한 보고서**

- 1439 · L2 · PG&E Bankruptcy, Creditors, and California Restructuring
- 1260 · L2 · Enron Energy Services: Energy Markets, Customers, and Oversight
- 209 · L1 · Enron Environmental Strategies and Energy Services Network
- 1778 · L2 · California Power Exchange and Its Market Legacy
- 1434 · L2 · PG&E Bankruptcy and Reorganization
- 1797 · L2 · California Energy Disputes and Bankruptcy Proceedings
- 1488 · L2 · PUC and California Energy Regulation Disputes
- 238 · L1 · PG&E, Enron, and California’s Energy-Crisis Proceedings
- 1415 · L2 · PG&E Bankruptcy, Reorganization, and Energy-Market Disputes

## Q14 · 미 동남부 송전기구 조정

*전부 나열 · 응답 · 37초 · 읽은 보고서 552개 · 묶음 50개 · 점수 붙은 핵심 문장 17개*

**질문**

> 3월 말 FERC가 조건부 승인하거나 거절한 동남부 지역 송전기구(RTO)의 전체 구성안을 나열하고 각각 어떤 결정을 내렸는지 적어라. 7월의 동남부 단일 RTO 조정에서는 이름이 명시된 RTO들을 참여 의무와 권고로 구분하라.

**응답**

> ### 3월 말 FERC 결정
>
> - **GridSouth**: 회원을 확대하고 독립 이사회 및 이사회 후보 선정 절차 등을 갖추는 조건으로 RTO 지위를 조건부 승인했다. [Data: Reports (399, 2558, 2428, 2557)]
> - **SPP 하이브리드 RTO안**: 지역 범위·구성 문제와 필수 보고서 누락을 이유로 거부됐다. [Data: Reports (399, 2558)]
> - **SPP–Entergy 공동 RTO안**: Order No. 2000의 범위·구성 요건을 충족하지 못해 거부됐다. 다만 제안의 일부 거버넌스는 승인됐고, RTO 범위에 관한 보고서 제출이 요구됐다. [Data: Reports (399, 2383, 2352, 2555)]
> - **Southern Company RTO안**: 범위가 불충분하다고 판단돼 거부됐다. 별도 기록에는 Southern Company Services 안의 핵심 요소 두 가지를 거부하고 인근 유틸리티와의 RTO 참여를 검토하도록 요청한 내용도 있지만, 이는 해당 제안 전체를 거부했다는 뜻으로 기록된 것은 아니다. [Data: Reports (399, 2557, 2413, 410)]
>
> ### 7월 동남부 단일 RTO 조정
>
> 조정 과정에서 **중재 참여가 요구된 것으로 기록된 명칭**은 Grid South, SE Trans, SETrans다. **Grid Florida**는 중재 참여를 권고받았다. 이 구분은 중재 참여에 관한 것이며, 단일 RTO의 최종 구성원이나 가입 의무를 확정한 것으로 볼 수는 없다. [Data: Reports (2557)]
>
> 별도로, SPP·Entergy 제안 참여자와 Southern Company, GridSouth 참여자도 FERC 행정법 판사 앞의 합의 논의에 참여하도록 지시됐고, 회의는 7월 17일 시작될 예정이었다. 이 절차상 지시를 특정 RTO 가입 의무와 동일시해서는 안 된다. [Data: Reports (2383)]

**응답이 인용한 보고서**

- 399 · L1 · SPP, Enron, and Southeast RTO Regulatory Community
- 2558 · L2 · GridSouth and Southeast RTO Proposals
- 2428 · L2 · FERC Market, RTO, and Pipeline Regulation
- 2557 · L2 · Southeast RTO Mediation: Bobbie McCartney and Grid South
- 2383 · L2 · FERC Review of SPP, Entergy, and Southern Company RTO Proposals
- 2352 · L2 · FERC, Enron, and U.S. Energy Regulation
- 2555 · L2 · Entergy, SPP, and Regional Transmission Organization Proceedings
- 2413 · L2 · Southeast RTO Orders and Southern Company
- 410 · L1 · Southern Company Services, FERC, and Gulf Power Interconnection

## Q15 · 9월 출장 직원 귀가 지원

*전부 나열 · 응답 · 17초 · 읽은 보고서 548개 · 묶음 50개 · 점수 붙은 핵심 문장 3개*

**질문**

> 9·11 이후 귀가가 어려워진 출장 직원에게 엔론은 어디에서 정보를 구하라고 했고, 이동 비용과 체류 연장에 관해 어떤 지원을 안내했나? 후속 여행 지원 현황에서 보고한 예약과 주말 운영 조치도 모두 적어라.

**응답**

> 출장 직원은 **Travel Agency in the Park**를 통해 항공편과 숙박을 예약하고 전화 지원을 받을 수 있었습니다. 여행 담당 직원들은 여행사와 협력해 직원들의 안전한 귀가를 돕겠다고 안내했습니다. 다만 직원들에게 정보를 구하라고 별도로 지정한 장소나 연락처는 보고서에서 확인되지 않습니다. [Data: Reports (1144)]
>
> 이동 비용을 누가 부담하거나 어떤 방식으로 지원하는지, 체류 연장을 지원하는지에 관한 구체적인 안내도 없습니다. [Data: Reports (1144)]
>
> 후속 여행 지원의 예약 건수나 예약 내역은 확인되지 않습니다. 주말 운영에 관한 별도 조치도 보고되지 않았으며, 확인되는 운영 안내는 여행사가 전담 비상 인력을 두고 **24시간 운영하겠다는 것**입니다. [Data: Reports (1144)]

**응답이 인용한 보고서**

- 1144 · L2 · Amy Kim, Tracy Ramsey, and Enron Coordination

## Q16 · 미국 발전소 다중오염물질 규제안

*전부 나열 · 응답 · 24초 · 읽은 보고서 522개 · 묶음 50개 · 점수 붙은 핵심 문장 4개*

**질문**

> 8월에 공유된 Clean Power Group의 발전소 규제안에서 의무 배출 상한과 전국 배출권거래를 적용하자고 제안한 오염물질을 모두 나열하라. CO₂ 감축의 성격과 배출권 가격이 기준을 넘을 때 적용하는 조치도 밝혀라.

**응답**

> 2001년 8월 공유된 제안안에서 **의무 감축 대상**으로 제시된 오염물질은 SO₂(이산화황), NOₓ(질소산화물), 수은입니다. 전국 단위 배출권거래도 제안의 한 요소였지만, 자료는 이를 가능한 요소로 설명하며 각 오염물질에 개별적으로 어떤 상한이 적용되는지는 별도로 확정하지 않습니다. [Data: Reports (3032, 3033, 1192, 183)]
>
> **CO₂ 감축은 의무 사항이 아니었습니다.** EPA가 CO₂를 규제하기로 선택할 경우 감축을 포함할 수 있는 선택 사항이었으며, 의무적 CO₂ 상한을 이 다중오염물질 접근법에 포함하지 않는다는 입장도 보고되어 있습니다. [Data: Reports (3032, 3033, 3028)]
>
> 배출권 가격이 정해진 기준, 즉 ‘회로차단기’ 수준을 넘으면 감축을 일시 중단하는 조치가 제안되었습니다. 이는 제안 내용이며 실제 시행을 뜻하지 않습니다. [Data: Reports (3032)]

**응답이 인용한 보고서**

- 3032 · L2 · Clean Energy Group and Power-Plant Emissions Proposals
- 3033 · L2 · Enron and the Clean Power Group Multipollutant Initiative
- 1192 · L2 · Enron Environmental Strategies and Lisa Jacobson
- 183 · L1 · Enron: Environmental Strategy, Operations, and Restructuring
- 3028 · L2 · Enron Environmental Policy and Jeff Keeler

## Q17 · 다이너지 합병 발표의 투자 계획

*전부 나열 · 응답 · 27초 · 읽은 보고서 535개 · 묶음 50개 · 점수 붙은 핵심 문장 4개*

**질문**

> 11월 엔론과 다이너지의 합병 발표에 명시된 신규 투자 약정을 모두 적어라. 각 투자 약정의 투자자·대상·금액·시점과 우선주 조건을 구별하라.

**응답**

> 11월 9일 합병 발표와 관련해 확인되는 투자 약정은 다음과 같습니다.
>
> Dynegy는 Enron의 자회사인 Northern Natural Gas에 15억 달러를 투자하고, 그 대가로 우선주를 받을 계획이었다. 투자 실행 시점은 자료에 구체적으로 제시되지 않았다. 우선주에는 해당 파이프라인을 소유한 Enron 계열사에 대한 권리가 포함됐다. 합병이 무산될 경우 Dynegy는 그 계열사를 인수할 수 있는 옵션을 가지며, 추가 대가 없이 우선주를 해당 계열사 주식 또는 Enron 주식으로 전환할 권리도 가진 것으로 기록돼 있다. [Data: Reports (176, 2217, 2206)]
>
> 별도 기록에는 Dynegy가 합병 계약에 따라 Enron에 15억 달러의 현금 유동성을 제공한다고 나온다. 다만 이것이 Northern Natural Gas 투자와 별개의 약정인지는 자료만으로 확인되지 않으므로, 두 금액을 별도 투자로 합산할 수는 없다. [Data: Reports (1186, 2206)]
>
> ChevronTexaco는 인수 거래의 일부로 현금 25억 달러를 제공한 것으로 기록돼 있다. 구체적인 지급 시점과 상세 조건은 제시되지 않았다. 또한 거래가 성사될 경우 Dynegy에 추가 투자할 계획이었고, 거래 종결 후 Dynegy 주식을 더 매입할 수 있는 옵션도 보유한 것으로 기록돼 있다. 추가 투자액은 명시되지 않았으며, 이 계획과 옵션은 거래 종결을 조건으로 한다. [Data: Reports (2217, 1180)]

**응답이 인용한 보고서**

- 176 · L1 · Enron–Dynegy Merger and Energy Trading Community
- 2217 · L2 · Dynegy, Enron, and California Power-Market Controversies
- 2206 · L2 · Enron's Conference Calls and Dynegy Cash Infusion
- 1186 · L2 · Northern Natural Gas, Dynegy Investment, and OFO
- 1180 · L2 · Dynegy–Enron Merger and Energy-Regulatory Community

## Q18 · 거래상대방 담보

*전부 나열 · 응답 · 25초 · 읽은 보고서 536개 · 묶음 50개 · 점수 붙은 핵심 문장 6개*

**질문**

> 11월 말 EES의 담보 요구 현황에서 신용관리팀(Credit)에 최근 2주간 증거금 문제로 연락한 사업자와, Risk Desk의 ISO 담보 지원 안내에서 담당자를 지정한 시장을 각각 모두 나열하라.

**응답**

> ### 신용관리팀에 최근 2주간 연락한 사업자
>
> 제공된 보고서만으로는 11월 말 기준 최근 2주 동안 증거금 문제로 Credit에 연락한 사업자 전체 목록을 확인할 수 없습니다. Niagara Mohawk는 2001년 11월 19일 EES에 Supplier Select Program 관련 430만 달러의 증거금 요구를 했지만, 이 자료만으로는 Niagara Mohawk가 해당 기간에 Credit에 연락했다고 단정할 수 없습니다. [Data: Reports (226, 1006, 1366)]
>
> NIMO도 EES의 담보 요구 및 증거금 검토와 관련된 상대방으로 언급되지만, 최근 2주 동안 Credit에 연락했다는 근거는 확인되지 않습니다. [Data: Reports (1073, 113, 203)]
>
> ### Risk Desk의 ISO 담보 지원 안내에서 담당자를 지정한 시장
>
> 안내에서 담당자를 지정한 시장은 ERCOT(Sanjay Hemani), PJM(Michelle Raque), NYISO(Juan Padron)입니다. [Data: Reports (1079)]

**응답이 인용한 보고서**

- 226 · L1 · Niagara Mohawk, Andersen, and Energy-Industry Policy
- 1006 · L2 · Enron Regulatory and Energy-Market Network
- 1366 · L2 · Niagara Mohawk, EES Margin Call, and Tractabel Power-Supply Deal
- 1073 · L2 · NIMO–EES Collateral and Margin Calls
- 113 · L1 · Enron Regulatory, Energy Operations, and Financial Assurance Network
- 203 · L1 · Enron Energy Services and Stacey Bolton
- 1079 · L2 · Enron Risk Group, Juan Padron, and NYISO Credit

## Q19 · 12월 추가 파산 신청 법인

*전부 나열 · 응답 · 14초 · 읽은 보고서 534개 · 묶음 50개 · 점수 붙은 핵심 문장 1개*

**질문**

> 12월 엔론의 추가 파산 신청 안내와 같은 날 보낸 법인명 정정 메일을 종합하면, 안내에 적힌 신청 법인들의 최종 명칭은 무엇인가? 모두 적어라.

**응답**

> 안내에 적힌 신청 법인들의 최종 명칭은 **Enron Energy Information Solutions, Inc.**(정정 전: Enron Energy Solutions, Inc.), **Enron Merchant Investments, Inc.**, **Tenant Services, Inc.**, **Enron Federal Solutions, Inc.**입니다. [Data: Reports (36)]

**응답이 인용한 보고서**

- 36 · L0 · Enron-Affiliated Bankruptcy Filings and Name Correction

## Q20 · 다볼 미지급금과 지급보증

*전부 나열 · 응답 · 26초 · 읽은 보고서 499개 · 묶음 50개 · 점수 붙은 핵심 문장 17개*

**질문**

> 1~2월 다볼 발전사업 메일에서 미지급 전력 대금의 보증 청구 대상으로 등장한 정부를 모두 적어라. 각 상대에게 취한 조치와 원문에서 확인할 수 있는 날짜를 밝히고, 실제 청구일과 이메일 보고일이 다르면 구별하라.

**응답**

> ### 확인되는 정부와 조치
>
> 보고서에는 미지급 전력 대금의 보증 청구와 관련해 **마하라슈트라 주정부**와 **인도 중앙정부**가 등장합니다. 다만 1~2월 이메일의 발신일은 제공된 자료에 나와 있지 않아, 각 조치가 해당 기간의 어느 날짜에 보고되었는지는 특정할 수 없습니다. [Data: Reports (2672, 2677, 2679, 2737, 434)]
>
> - **마하라슈트라 주정부:** DPC는 미지급된 11월분 대금 약 89 crore를 충당하기 위해 주정부 보증을 청구하겠다고 통지했습니다. 별도 기록에는 마하라슈트라 보증을 **2001년 8월 29일 실제 청구했다**고 적혀 있습니다. 이는 청구 의사 통지와 실제 청구를 구분해 보여 주지만, 1~2월 이메일의 발신일은 확인되지 않습니다. [Data: Reports (2672, 2683)]
>
> - **인도 중앙정부:** DPC 측은 주정부의 미지급 뒤 중앙정부에 연방 반대보증(counter-guarantee)의 이행을 요청했으며, 관련 기록에는 23억1천만 루피에 대한 요청이 언급됩니다. 별도 기록에는 연방정부 보증을 **2001년 9월 7일 실제 청구했다**고 되어 있습니다. 또 다른 이메일 기록은 중앙정부 보증이 “전날” 청구됐다고 보고하지만, 그 이메일의 발신일은 제공되지 않아 해당 문구만으로 구체적인 날짜를 정할 수 없습니다. [Data: Reports (2679, 2696, 2736, 2740)]
>
> 따라서 보고서에서 확인되는 실제 청구일은 마하라슈트라 주정부 **2001년 8월 29일**, 인도 중앙정부 **2001년 9월 7일**입니다. 그러나 이 날짜들은 1~2월 이메일의 발신일이 아니며, 이메일 보고일과 실제 청구일의 차이도 날짜가 확인되는 범위에서는 계산할 수 없습니다. [Data: Reports (2672, 2683, 2736, 2737, 436)]

**응답이 인용한 보고서**

- 2672 · L2 · Government of Maharashtra–Dabhol Dispute and Enron Probe
- 2677 · L2 · Dabhol Power Company, Enron, and the MSEB Dispute
- 2679 · L2 · Enron–Dabhol–MSEB Power Dispute
- 2737 · L2 · Maharashtra–Enron Dabhol Power-Payment Dispute
- 434 · L1 · CMS, Ennore LNG and Indian Utility Reform
- 2683 · L2 · Enron, Dabhol Power Co. and the MSEB Dispute
- 2696 · L2 · Enron, Dabhol, and India’s Power-Sector Dispute
- 2736 · L2 · Enron India, MSEB, and the Dabhol Dispute
- 2740 · L2 · India's Federal and State Electricity Finance
- 436 · L1 · DPC Power Interest and Karnataka Deal Review

## Q21 · 직접구매 중단과 기존 계약 검증

*추세 · 응답 · 50초 · 읽은 보고서 1,436개 · 묶음 125개 · 점수 붙은 핵심 문장 30개*

**질문**

> 6월 엔론 법무·규제팀은 직접구매 중단을 앞두고 기존 계약의 서비스 신청(DASR), 신규 계약의 서명과 서비스 신청에 대해 각각 무엇을 권고했나? 9월 중단 결정 뒤인 10월 초에는 기존 계약의 서비스 신청이 유효한지 어떤 방식으로 확인하려 했나?

**응답**

> ### 6월 권고
>
> 제공된 보고서로는 엔론 법무·규제팀이 **기존 계약의 DASR 제출**, **신규 계약의 서명**, **신규 계약의 DASR 제출**에 대해 각각 무엇을 권고했는지 확인할 수 없습니다. 6월 기록은 Jeff Dasovich가 대형 고객단체와 직접구매 계약 제출 문제를 논의하고 core/noncore 제안을 설명했다고만 전하며, 계약 유형별 권고는 제시하지 않습니다. [Data: Reports (690)]
>
> ### 9월 결정 이후, 10월 초의 확인 구상
>
> CPUC는 9월 20일 직접구매 중단을 결정했고, 그 날짜 이후 신규 직접구매 계약을 체결하지 못하도록 했습니다. [Data: Reports (97, 263, 1594)] 10월 2일에는 ESP, 유틸리티, CPUC 에너지부서 직원들이 중단 명령의 이행과 DASR 제출 지속 문제를 논의했습니다. ESP 측 변호사 작업반은 공동 제출문 초안을 마련하고 **계정을 추가할 때 적용할 확인 절차**를 만들려 했습니다. 고객 명단과 기준일(cutoff date)도 논의돼, 기존 계약과 관련한 신청의 유효성을 확인하려는 구상으로 볼 수 있습니다. [Data: Reports (252, 1543)]
>
> 다만 보고서는 구체적으로 어떤 서류나 기준으로 유효성을 판정하려 했는지, 이 절차가 실제로 시행됐는지 또는 어떤 결과를 냈는지 밝히지 않습니다. 관련 계약·합의서를 CPUC 절차에 제출하도록 한 결정과, 2001년 10월 20일 전에 서명된 계약이 포괄하는 시설 추가분의 DASR을 유틸리티가 접수하도록 한 후속 명확화도 기록돼 있지만, 이것이 10월 초에 사용한 확인 방법이었다고 단정할 수는 없습니다. [Data: Reports (411, 1743)]

**응답이 인용한 보고서**

- 690 · L1 · Texas Market Opening, RMS Conversion, and Electricity-Market Coordination
- 97 · L1 · CPUC Direct Access Suspension Vote and September 20 Email
- 263 · L1 · CPUC Energy Regulation and Direct Access
- 1594 · L2 · California Public Utilities Commission and Energy Regulation
- 252 · L1 · California Direct-Access Policy Dispute: CPUC, ESPs, and Business Customers
- 1543 · L2 · CPUC Direct-Access Suspension Meeting
- 411 · L1 · FERC, California Energy Regulation, and RTO Policy
- 1743 · L2 · California Commission, Direct Access Suspension, and License Transfer

## Q22 · DWR 계약 비용과 소비자 요금

*추세 · 응답 · 72초 · 읽은 보고서 1,140개 · 묶음 100개 · 점수 붙은 핵심 문장 161개*

**질문**

> 6~7월 엔론은 DWR 장기계약의 비용을 어떤 가격과 비교해 평가했나? 8~10월에는 그 비용을 소비자 요금에 반영하는 절차가 어떻게 쟁점이 됐나? PG&E의 법원 요청과 CPUC의 표결을 구별하라.

**응답**

> ### 6~7월: 엔론의 계약 비용 평가
>
> 엔론은 DWR 장기 전력계약의 비용을 당시 전력시장의 **선도가격곡선(forward price curves)**과 비교했다. 보고서는 계약이 해당 시장가격 기준으로 “상당히 underwater”였다고 설명한다. 다만 구체적인 가격 수치나 계약별 비용 차이는 확인되지 않는다. [Data: Reports (1615)]
>
> ### 8~10월: 비용의 요금 반영과 부담 배분
>
> 이후 쟁점은 DWR의 전력구매·계약 비용을 소비자 요금으로 회수하는 방식과 절차로 옮겨갔다. DWR의 수입요건과 요금 합의가 논의됐고, 비용을 직접접속(DA) 고객에게도 부과할지, 고객별 부담을 어떻게 나눌지, 계약 비용을 요금에 반영하기 전에 CPUC가 심사해야 하는지가 쟁점이었다. 이 내용은 논의·제안된 절차와 쟁점을 보여 주며, 모든 비용 회수 방안이 확정됐다는 뜻은 아니다. [Data: Reports (1594, 1691, 1683, 291, 1531, +more)]
>
> 보고서가 날짜와 결과를 명시하는 CPUC 조치는 **2001년 10월 2일 표결**이다. 그레이 데이비스 주지사의 합의안은 DWR 공급자 계약에 대한 CPUC 심사를 없애고 계약 비용을 전력요금에 반영하도록 하는 내용이었으나, CPUC는 이를 **4대 1로 부결**했다. 따라서 이 표결은 비용의 요금 전가뿐 아니라 그에 앞선 위원회의 심사 권한에 관한 결정이었다. [Data: Reports (1667)]
>
> ### PG&E의 법원 요청과 CPUC 표결은 별개
>
> 보고서에는 PG&E가 새크라멘토 상급법원에 공청회를 요구하고, 법적 요건이 충족될 때까지 DWR의 수익요건 결정을 철회해 달라고 청원한 것으로 기재돼 있다. 이는 법원에 대한 요청이지, 법원이 이를 받아들였다는 기록은 아니다. 또한 보고서들은 요청 날짜나 법원의 처분을 확인해 주지 않는다. [Data: Reports (1685, 267)]
>
> 따라서 PG&E의 법원 청원과 10월 2일 CPUC 표결은 서로 다른 절차다. 전자는 법원에 한 청원이고, 후자는 데이비스 합의안에 대한 CPUC의 규제 결정이었다. 두 절차를 같은 조치로 보거나 CPUC의 표결 결과를 법원의 판단으로 해석할 근거는 없다. [Data: Reports (1685, 267, 1667)]

**응답이 인용한 보고서** (목록 일부 생략: +more)

- 1615 · L2 · California Electricity Crisis and Enron
- 1594 · L2 · California Public Utilities Commission and Energy Regulation
- 1691 · L2 · California Direct Access and the PUC Energy Decisions
- 1683 · L2 · California AB1X, DWR Power Purchases, and Direct Access
- 291 · L1 · California Electricity Crisis, PUC, and Consumer Advocates
- 1531 · L2 · California Public Utilities Commission and Direct-Access Decisions
- 1667 · L2 · Loretta Lynch, the CPUC, and California Energy Regulation
- 1685 · L2 · California DWR Power Procurement and Financing
- 267 · L1 · California Public Utilities Commission and Energy-Crisis Response

## Q23 · PG&E 파산 절차와 사업 분리

*추세 · 응답 · 28초 · 읽은 보고서 522개 · 묶음 50개 · 점수 붙은 핵심 문장 9개*

**질문**

> 4월 PG&E의 Chapter 11 신청 직후 법원이 영업 지속을 위해 허용한 조치는 무엇이었나? 9월 제출된 재편안에서는 배전·가스 배급과 발전·전력 송전·가스 수송을 어떻게 배분했고, 캘리포니아 당국은 왜 반대했나?

**응답**

> ### 4월 Chapter 11 신청 직후
>
> PG&E는 2001년 4월 6일 Chapter 11을 신청했다. 신청 직후 파산법원에서는 영업을 계속하기 위한 임시 현금담보(interim cash collateral) 사용 문제가 다뤄졌지만, 보고서에는 법원이 이를 실제로 허가했는지는 나와 있지 않다. 따라서 허가된 구체적 조치가 무엇이었는지는 확인할 수 없다. [Data: Reports (1777, 1439, 1784)]
>
> ### 9월 재편안과 캘리포니아 당국의 반대
>
> PG&E와 PG&E Corporation은 2001년 9월 20일 재편안을 공동 제출했다. 제안된 배분은 배전 사업을 캘리포니아 공공요금위원회(CPUC)의 규제를 받는 별도 유틸리티에 남기고, 발전·전력 송전·가스 수송 사업은 PG&E Corporation 또는 비규제 계열사 쪽으로 분리하는 것이었다. 이는 제출된 재편안의 구상이었으며, 자료는 최종 승인이나 시행을 확인하지 않는다. [Data: Reports (1777, 1434, 1485, 1797)]
>
> 캘리포니아 당국, 특히 PUC는 자산이 비규제 계열사로 옮겨지면 주의 규제 권한과 감독이 약화될 수 있다고 우려해 반대했다. PUC 측은 자산 이전에 PUC 승인이 필요하다고 주장했고, 자산 가치 평가에도 문제를 제기했으며, 법적 이의를 제기할 가능성도 거론했다. 이는 당시의 반대와 우려를 설명하는 것이며, 법원이 재편안의 위법성을 확정했다는 뜻은 아니다. [Data: Reports (1417, 1485)]

**응답이 인용한 보고서**

- 1777 · L2 · PG&E, California’s Energy Crisis, and Chapter 11 Reorganization
- 1439 · L2 · PG&E Bankruptcy, Creditors, and California Restructuring
- 1784 · L2 · PG&E, California’s Power Crisis, and Grid Intervention
- 1434 · L2 · PG&E Bankruptcy and Reorganization
- 1485 · L2 · PG&E Restructuring and Southern California Edison Bankruptcy Efforts
- 1797 · L2 · California Energy Disputes and Bankruptcy Proceedings
- 1417 · L2 · PG&E Bankruptcy, PUC, and Edison Settlement

## Q24 · 캘리포니아 도매전력 환급 절차

*추세 · 응답 · 49초 · 읽은 보고서 1,155개 · 묶음 100개 · 점수 붙은 핵심 문장 104개*

**질문**

> 캘리포니아 도매전력 환급 절차는 6월 말 합의 협상 개시 이후 7월 행정판사의 권고와 FERC의 조치를 거쳐 어떻게 바뀌었나? 10월 진행 상황 보고에 남아 있던 산정 쟁점과 자료 문제, 12월 FERC가 심리를 정지한 이유를 설명하라.

**응답**

> 6월 25일 캘리포니아 주 에너지 당국과 전력 공급자들이 환급 협상을 시작했다. 15일간의 협상은 7월 9일 합의 없이 끝났으며, 캘리포니아가 요구한 89억 달러와 공급자들이 제시한 7억 1,610만 달러는 당시 협상안이지 확정 환급액은 아니었다. [Data: Reports (1873, 1632, 2623, 382, 2401)]
>
> 협상 결렬 뒤 절차는 합의 모색에서 환급 산정 방법과 미해결 쟁점을 심리하는 방향으로 옮겨갔다. 7월 행정판사 Curtis Wagner는 FERC의 6월 19일 가격완화 방법론을 2000년 10월 2일부터의 거래에 소급 적용하고, 발전소 열효율·천연가스 가격·배출권 비용 등을 조정하자고 권고했다. 미해결 사안은 60일 이내의 신속 심리에서 다루자는 제안도 포함됐다. 별도로 수석행정판사의 7월 12일 보고서는 경쟁시장을 재구성해 환급액을 계산하고 증거 심리를 열며, 비상 상황이 아닌 판매를 85%로 분류하는 기준에서 벗어나는 방안을 권고했다. 이는 권고였으며, 제공된 자료는 FERC가 이 권고들을 최종 채택했거나 환급액을 확정했다고 보여주지 않는다. [Data: Reports (382, 2623, 2406, 2402, 411)]
>
> FERC 절차상으로는 환급 명령과 함께 사실관계·계산 쟁점을 심리에서 다루도록 했고, 환급액을 판매와 구매를 상계한 뒤 산정하는 방안이 기록돼 있다. 따라서 절차는 협상만으로 액수를 정하는 단계에서 계산 방법과 증거를 검토하는 단계로 바뀌었지만, 최종 결정은 확인되지 않는다. [Data: Reports (2403, 2401, 2623, 944, 90)]
>
> 10월 진행 상황과 관련해 남은 산정 쟁점으로 기록된 것은 완화된 시장청산가격을 계산하는 방법, 구매액과 판매액을 순계하는 방법, Enron의 미수금 등을 환급 채무와 상계할 수 있는지였다. ISO 거래 코드의 처리와 상계·미수금 주장을 뒷받침할 증거, 증인 및 진술서 준비도 과제로 언급됐다. 자료 결함을 바로잡기 위해 절차가 단계별로 나뉘고 일정이 연장됐다는 기록이 있으나, 결함의 구체적 내용이나 최종 산정 결과는 제시되지 않는다. CRA 계산과 5,700만 달러 추산도 언급되지만, 이는 내부 재계산 추정치이지 확정 책임액이 아니다. 다만 제공된 자료만으로 이 항목들이 모두 10월 진행 상황 보고서에 명시된 내용인지까지는 확인하기 어렵다. [Data: Reports (944, 90, 411, 1409, 237)]
>
> 12월에는 FERC가 재심 요청들을 검토하는 동안 환급 산정 심리를 무기한 정지하고 추가 명령이 있을 때까지 절차를 멈춘 것으로 보고됐다. 따라서 증거 심리와 환급액 계산은 재심 요청 검토를 기다리는 상태로 바뀌었다. 제공된 자료가 밝히는 정지 사유는 재심 요청이 계류 중이었다는 점이며, 이후 심리 재개 여부나 최종 환급액은 확인되지 않는다. [Data: Reports (944, 2378)]

**응답이 인용한 보고서**

- 1873 · L2 · California Energy Investigation and Settlement Negotiations
- 1632 · L2 · California Energy-Crisis Power Procurement and Financing
- 2623 · L2 · FERC, Judge Wagner, and Western Electricity Refund Proceedings
- 382 · L1 · California Power Refunds and FERC Market Proceedings
- 2401 · L2 · California Power Refund Settlement Talks
- 2406 · L2 · FERC and California Energy-Market Oversight
- 2402 · L2 · June 19 Price-Mitigation Order and Retroactive Refunds
- 411 · L1 · FERC, California Energy Regulation, and RTO Policy
- 2403 · L2 · FERC, California Market-Manipulation Complaint and Western Price Controls
- 944 · L2 · Enron Government Affairs, Ray Alvarez, and California Refund Proceedings
- 90 · L1 · Enron Western Energy Regulatory Affairs Network
- 1409 · L2 · California Refund Proceeding and Judge Birchman
- 237 · L1 · California ISO, Enron, and the California Power-Market Crisis
- 2378 · L2 · FERC Stay of the California Refund Hearing

## Q25 · 미 동북부 지역 송전기구 통합

*추세 · 응답 · 58초 · 읽은 보고서 1,457개 · 묶음 125개 · 점수 붙은 핵심 문장 73개*

**질문**

> 미 동북부 지역 송전기구(RTO)를 단일화하는 과정에서 5월 엔론의 제안, 7월 FERC의 판단과 조정 지시, 9월 조정 판사의 권고는 어떻게 달랐나? 각 단계가 다룬 통합 기반이나 시장 설계의 주체를 밝혀라.

**응답**

> ### 5월 2001년: 엔론의 제안
>
> 엔론은 뉴욕·뉴잉글랜드·PJM을 하나의 동북부 RTO로 묶고, 시장 설계의 기준으로 PJM의 혼잡관리 체계를 삼자는 방안을 제시했다. 관련된 엔론 주도의 ONE RTO Coalition은 PJM 기반 단일 에너지 시장과 Option 3-M을 지지했다. 자료에는 출범 목표가 2002년 12월 15일로 제시된 기록과, 2002년 12월 또는 늦어도 2003년 5월이라는 일정이 제시된 기록이 있다. 다만 후자의 일정과 연합 활동이 5월 제안 자체와 같은 시점인지는 명시되어 있지 않다. [Data: Reports (2466, 2521, 391)]
>
> ### 7월 2001년: FERC의 판단과 조정 지시
>
> FERC는 뉴욕 ISO, PJM, PJM West, 뉴잉글랜드 ISO를 포함하는 단일 RTO 구성을 지시하고, ISO들과 이해관계자들이 조정 절차를 통해 공동 제안과 이행 일정·단계를 마련하도록 했다. 따라서 이 단계의 핵심은 엔론이 지지한 PJM 기반 설계를 확정하는 것이 아니라, 단일 RTO 형성과 조정을 추진하는 것이었다. 자료는 FERC가 이때 특정 시장 설계를 최종 선택했다고 밝히지 않는다. [Data: Reports (2462, 2464, 2472, 2483, 2520)]
>
> 한편 7월 11일 FERC가 RTO 제안을 기각했다는 별도 기록도 있다. 다만 자료에 따라 그 대상이 뉴욕 RTO 또는 뉴잉글랜드 RTO로 다르게 기재되어 있고, 이 기각과 단일 RTO 구성 지시가 어떤 절차적 관계였는지는 확인되지 않는다. [Data: Reports (2464, 298)]
>
> ### 9월 2001년: 조정 판사의 권고
>
> 45일간의 조정 뒤 Peter Young 조정 판사는 9월 17일 위원회에 보고서를 제출했다. 자료에 따르면 그는 엔론 측이 지지한 PJM 기반 Option 3-M과 달리 Option 1-M을 지지했고, 뉴욕 ISO와 뉴잉글랜드 ISO도 PJM의 ‘모범 관행’ 판단에는 동의하지 않았다. 권고는 세 ISO의 기술에 대한 독립적 평가와 시장 설계·거버넌스에 대한 추가 검토도 제안했다. 따라서 이 단계에서는 통합의 방향만 정한 것이 아니라, 조정 과정에서 나온 대안 중 어느 시장설계안을 지지할지와 남은 검토 과제를 다뤘다. 다만 Option 1-M의 구체적 설계 내용과 FERC의 최종 채택 여부는 자료에서 확인되지 않는다. [Data: Reports (391, 2530, 2503, 2464, 2466)]

**응답이 인용한 보고서**

- 2466 · L2 · Northeast RTO Proceeding, NYISO, and PJM
- 2521 · L2 · Southeast RTO Proceeding and Mediation
- 391 · L1 · Commission, Judge, and Energy-Regulation Proceedings
- 2462 · L2 · FERC and the Northeast RTO Proposals
- 2464 · L2 · Northeast RTO: FERC, PJM, and Regional Grid Formation
- 2472 · L2 · Peter Young and the Northeast RTO Establishment Plan
- 2483 · L2 · RTO Formation, FERC Policy, and Regional Mediation
- 2520 · L2 · Southeast RTO and FERC Grid Reorganization
- 298 · L1 · New York Energy Policy, Infrastructure, and Enron Activity
- 2530 · L2 · FERC, RTO Week, and Electricity Market Policy
- 2503 · L2 · ONE RTO Coalition and Northeast RTO Mediation

## Q26 · SEC 조사 대응과 정보 공개

*추세 · 응답 · 31초 · 읽은 보고서 524개 · 묶음 50개 · 점수 붙은 핵심 문장 20개*

**질문**

> 10월 엔론은 SEC의 정보 요청에 대해 공개적으로 어떤 입장을 밝혔고, 직원에게 어떻게 대응하라고 안내했나? 11월 재무제표 재작성 공지에서는 어떤 경로로 어떤 재무 정보를 추가 공개했다고 알렸나?

**응답**

> ### 10월: SEC 요청에 대한 입장과 직원 대응
>
> 엔론은 SEC의 관련자 거래 관련 정보 요청을 자발적인 요청으로 설명하고, 협조하겠다고 공개적으로 밝혔다. 이사회는 요청 사실을 2001년 10월 22일 시장 개장 전에 알리기로 결정했고, 케네스 레이도 요청을 환영하며 전적으로 협조하겠다고 말했다. 다만 조사와 관련된 사안이므로 공개 발언은 제한하겠다는 입장이었다. 레이는 직원들에게 문제가 된 파트너십이 검토와 승인을 거쳤다고도 설명했다. [Data: Reports (1017, 1007, 609, 484, 3018, +more)]
>
> 직원 대응과 관련해서는 10월 29일 이메일이 조사에 대해 언급하지 말고, 영향을 받을 수 있는 동료들에게도 그 안내를 전달하라고 요청했다. 또 카렌 데니가 동료들에게 SEC 조사에 관해 논평하지 말라고 안내한 기록이 있다. 이는 내부 대응 안내가 있었다는 근거지만, 전 직원에게 적용되는 공식 절차나 구체적인 언론·문의 대응 문구까지 확인해 주지는 않는다. [Data: Reports (886, 1045, 84)]
>
> ### 11월: 재무제표 재작성 및 추가 공개
>
> 엔론은 11월 8일 특수관계자 및 부외거래에 관한 추가 정보를 SEC에 제출한 Form 8-K를 통해 제공했다고 밝혔다. 그러나 자료는 재무제표 재작성 공지 자체가 어떤 경로로 전달됐는지, 또는 그 공지에서 말한 추가 정보가 Form 8-K의 내용과 정확히 어떻게 연결되는지는 분명히 밝히지 않는다. 따라서 Form 8-K를 재작성 공지의 전달 경로라고 단정할 수는 없고, 추가 공개의 구체적인 거래 내용이나 수치도 확인되지 않는다. [Data: Reports (986, 105)]
>
> 재작성 대상은 1997~2000년과 2001년 상반기 재무제표였다. 수정에는 JEDI와 Chewco 등 일부 항목의 연결 편입, 전년도 감사 조정 및 재분류가 포함됐다. 보고된 기존 이익을 5억 달러 넘게 낮추고, 3분기 손실과 주주자본 12억 달러 감소를 반영한다는 내용도 기록돼 있다. 다만 이 수치들이 11월 8일 Form 8-K에서 공개된 정보였다고 자료만으로 단정할 수는 없다. [Data: Reports (139, 151, 2195)]

**응답이 인용한 보고서** (목록 일부 생략: +more)

- 1017 · L2 · Enron SEC Information Request
- 1007 · L2 · Enron Board Meeting and SEC Request Announcement
- 609 · L1 · SEC–Enron Inquiry and Oversight Network
- 484 · L1 · Enron, Kenneth Lay, and the Bush Administration
- 3018 · L2 · George W. Bush, Kenneth Lay, and Enron’s Energy-Policy Network
- 886 · L2 · Karen Denne, Enron Communications, and California Energy Outreach
- 1045 · L2 · Enron Internal Communications, Public Relations, and Employee Operations
- 84 · L1 · Enron Communications: Karen Denne, Mark Palmer, and Janel Guerrero
- 986 · L2 · Enron Transaction Information Release and Form 8-K
- 105 · L1 · Enron and Its Government Affairs Network
- 139 · L1 · Enron Financial Restatement: JEDI, Chewco, and LJM
- 151 · L1 · Enron Financial-Statement Errors and Earnings Restatement
- 2195 · L2 · Enron Corp.: Energy Markets, Oversight, and Financial Crisis

## Q27 · 퇴직급여 검토와 인력 감축 후 지원

*추세 · 응답 · 42초 · 읽은 보고서 1,158개 · 묶음 100개 · 점수 붙은 핵심 문장 51개*

**질문**

> 11월 후반 엔론은 직원 감축에 대비해 퇴직급여와 안내 방식을 어떻게 검토했나? 12월 초 감축 뒤에는 남은 조직에서 HR 문의와 비상 연락을 어떻게 이어가려 했나?

**응답**

> ### 11월 후반: 감축 대비와 퇴직급여·직원 안내 검토
>
> 11월 20일로 계획된 Dynegy 회의의 안건에는 감축·구조조정, 직원 유지, 퇴직급여가 포함됐다. David Oxley는 기존안과 수정안을 비교하고, 근속연수에 따른 기본 급여와 급여 수준에 따른 추가 지급 주수, 최저·최고 한도를 두는 절충안의 산출을 확인해 달라고 요청했다. 검토 자료에는 약 3,500만 달러와 4,500만 달러로 추산된 대안도 있었으며, NETCO 관련 직원 안내 시점은 유지 프로그램과 함께 검토됐다. 일부 참석자는 그 프로그램이 마련될 때까지 안내를 미루는 방안을 선호했다. 다만 회의가 실제 열렸는지, 어느 안이 채택됐는지, 안내가 실제 발송됐는지는 확인되지 않는다. [Data: Reports (140, 1130)]
>
> 실제 감축·퇴직 기록도 있지만, 퇴직급여나 전사 안내 방식을 확정했다는 증거는 아니다. 상파울루 사무소는 11월 27일 인원 감축을 시작했고, Richard Shapiro 그룹의 직원 3명은 퇴직일을 11월 30일로 앞당겨 분리합의서에 서명하고 면담을 예정했다. 이 기록들은 감축 일정과 개별 퇴직 절차를 보여줄 뿐, 구체적인 퇴직급여 조건이나 공지 방식을 밝히지 않는다. [Data: Reports (1105, 3570)]
>
> 별도의 2002년 예산 감축 계획에는 표준 퇴직급여 적용과 추가 급여 가능성 검토, 직원 안내에 대한 Sheila Walton의 조언이 기록돼 있다. 그러나 추가 급여는 최종 승인 전 미정이었고, 이 자료만으로 해당 검토를 11월 후반의 조치로 특정할 수는 없다. [Data: Reports (2032)]
>
> ### 12월 초 이후: 남은 조직의 HR 문의와 비상 연락
>
> 감축 이후 남은 조직에서 HR 문의를 누가 맡고 어떤 절차로 처리할지, 비상 연락망을 어떻게 유지할지에 관한 구체적인 계획이나 시행 결과는 확인되지 않는다. 관련 자료에는 최근 이틀간 감축이 있었고 운영 축소로 HR 인력 추가 감축이 예상됐다는 내용이 있지만, 그 뒤의 문의·연락 체계는 설명하지 않는다. [Data: Reports (1197, 2141)]
>
> 제한적으로, 상파울루 관련 기록에서는 교육지원 신청이 사업 진행에 대한 추가 지침을 기다리며 보류됐고, 신청 절차 질문은 HR Service Connection으로 안내됐다. 하지만 이것이 12월 초 감축 뒤 모든 직원의 HR 문의 창구로 지정됐다는 근거는 아니다. [Data: Reports (98, 1105)] Randy Lord가 시설 비상 연락 목록을 수정·배포하고 수신자에게 변경 사항을 요청한 기록도 있으나, 그 조치의 시점이나 감축 후 체계와의 관련성은 확인되지 않는다. [Data: Reports (149)]

**응답이 인용한 보고서**

- 140 · L1 · Enron Human Resources and Workforce Governance
- 1130 · L2 · David Oxley, Enron HR, and Dynegy Planning
- 1105 · L2 · Enron’s Brazil Regulatory Affairs Network
- 3570 · L2 · John Hardy Jr. and Accelerated Terminations
- 2032 · L2 · Ann Hill, Jo Ann, and Enron HR Restructuring
- 1197 · L2 · Enron Leadership, Surveys, and Employee Communications
- 2141 · L2 · Enron Involuntary Termination and Stock Options
- 98 · L1 · Enron Educational Assistance Request Update
- 149 · L1 · Enron Facilities, Safety and Security Network

## Q28 · NEPOOL 재무보증과 선납 협상

*추세 · 응답 · 29초 · 읽은 보고서 522개 · 묶음 50개 · 점수 붙은 핵심 문장 15개*

**질문**

> 11월 말 엔론은 NEPOOL의 재무보증 요건을 어떤 방식으로 충족하고 있다고 설명했나? 12월에는 기존 보증에 어떤 문제가 생겼고, 기존 거래를 이어가기 위해 어떤 납부 방식을 협상했나?

**응답**

> 11월 말(2001년) 엔론은 EPMI와 EES가 Enron Corp.의 보증에 기대지 않고 보증채권을 게시해 NEPOOL 재무보증 요건을 충족하고 있다고 설명했다. 기록에는 EESI의 2,000만 달러와 EEMC의 14,423,297.39달러 보증채권이 구체적으로 제시되어 있다. [Data: Reports (384, 2438, 214)]
>
> 12월에는 Safeco가 Enron에 대한 보증신용을 더는 연장하지 않겠다고 통보했고, ISO New England는 EES의 재무보증 미이행을 지적하며 12월 21일까지 시정하도록 요구했다. 따라서 기존 보증을 계속 이용할 수 있는지가 문제가 됐다. [Data: Reports (214)]
>
> 기존 거래를 이어가기 위해 EPMI·EES 등은 NEPOOL 재무보증 정책을 한시적으로 유예하는 방안을 협의했다. 별도로 12월 27일부터 에너지와 기타 NEPOOL 서비스 비용을 3일 단위로 선납하는 안도 제안됐다. 제안된 방식에서는 NEPOOL이 비용을 추산하고 매 영업일 송금한 뒤 매월 정산하도록 되어 있었다. 이는 협의·제안으로 기록되어 있으며, 실제 시행이나 최종 합의가 확인된 것은 아니다. [Data: Reports (384, 2438)]
>
> 또한 EEMC의 의무를 허가를 전제로 EESI로 이전하고, EEMC의 거래나 고객 의무에 보증이 더 이상 필요하지 않다면 EEMC의 보증채권을 취소하는 방안도 검토됐다. 이 이전이나 취소가 실제로 실행됐다는 기록은 없다. [Data: Reports (214)]

**응답이 인용한 보고서**

- 384 · L1 · Enron EPMI, FERC, and NEPOOL Power Markets
- 2438 · L2 · NEPOOL, ISO-NE, and FERC Market Governance
- 214 · L1 · Enron Energy Companies and ISO New England

## Q29 · 교토의정서 이행과 배출권거래

*추세 · 응답 · 26초 · 읽은 보고서 810개 · 묶음 75개 · 점수 붙은 핵심 문장 14개*

**질문**

> 5월 덴마크 의회의 조치부터 7월 본(Bonn) 회의와 10월 유럽위원회의 배출권거래제 초안까지, 교토의정서 비준 준비와 시장 규칙은 어떻게 구체화됐나? 본 회의에서 시장 기반 수단의 사용량에 정량적 상한을 두기로 했는지와 유럽위원회 초안이 단계별로 어떤 온실가스를 다루려 했는지를 설명하라.

**응답**

> ### 5월: 덴마크의 비준 참여 준비
>
> 2001년 5월 29일 덴마크 의회는 88대 9로, 덴마크가 교토의정서의 EU 공동 비준 절차에 참여할 수 있도록 하는 결의안을 승인했다. 에너지 장관 Svend Auken도 의정서와 협상 지속을 지지했다. 이는 덴마크 차원에서 비준 참여를 준비한 조치였다. [Data: Reports (2717)]
>
> ### 7월: 교토의정서 이행 규칙 합의
>
> 7월 본(Bonn) 협상에서는 178개국 대표가 교토의정서 규칙에 합의하고, 의정서의 정치적 쟁점과 이행 방법을 다뤘다. 시장 기반 수단으로 배출권거래, 개발도상국의 적격 사업을 다루는 청정개발체제(CDM), 다른 선진국의 사업을 다루는 공동이행(JI)이 제시됐다. 다만 제공된 보고서는 이 수단의 사용량에 정량적 상한을 두기로 합의했는지 밝히지 않으므로, 상한의 유무는 확인할 수 없다. [Data: Reports (3290, 2996)]
>
> ### 10월: 유럽위원회 배출권거래제 초안
>
> 유럽위원회 초안은 1단계(2005~2007년)와 2단계(2008~2012년)를 계획했다. 2단계에는 조화된 할당 규칙과 온실가스 적용 범위 확대가 포함될 예정이었다. 이는 초안의 설계에 관한 설명이며 실제 시행 결과를 뜻하지 않는다. 보고서는 확대 대상 온실가스의 구체적인 명칭이나 단계별 가스 목록을 제시하지 않아, 어떤 가스를 다루려 했는지는 특정할 수 없다. [Data: Reports (3365)]

**응답이 인용한 보고서**

- 2717 · L2 · Denmark, Wind Energy, and Kyoto Policy
- 3290 · L2 · Bonn Climate Negotiations and Kyoto Rules Agreement
- 2996 · L2 · Kyoto Protocol, Bonn Agreement, and U.S. Climate Policy
- 3365 · L2 · EU Climate Change Package and Emissions Trading Directive

## Q30 · 다볼 발전사업 협상

*추세 · 응답 · 44초 · 읽은 보고서 790개 · 묶음 75개 · 점수 붙은 핵심 문장 34개*

**질문**

> 4월 다볼 발전회사가 마하라슈트라 주정부에 보낸 중재 통지의 쟁점은 무엇이었나? 7월 켄 레이가 희망한 인수 주체와 11월 매각 자문보고서가 자금 조달을 검토한 후보는 각각 누구였나? 11월에 검토한 이전 통지를 보내면 어떤 절차가 시작되는지도 설명하라.

**응답**

> 4월 18일 다볼 발전회사(DPC)는 마하라슈트라 주정부에 중재 통지 두 건을 보냈다. 쟁점은 주정부가 1994년 주정부 지원협정과 1996년 보충 협정에 따른 의무를 이행하지 않았다는 DPC의 주장이었다. 관련 보고서는 이를 MSEB의 미지급 전력대금 회수와 전력구매계약 취소를 둘러싼 분쟁으로도 설명한다. 이는 DPC의 주장과 분쟁 내용이지, 주정부의 위반이나 청구의 타당성이 확정됐다는 뜻은 아니다. [Data: Reports (2680, 2672, 2636, 347)]
>
> 7월 켄 레이가 희망한 인수 주체는 제공된 보고서에서 확인할 수 없다. 타타파워와의 예비 협의 등 다른 인수 논의는 언급되지만, 이를 켄 레이가 희망한 인수자로 특정할 근거는 없다. 엔론이 다볼 지분 65%를 원가에 인도 정부가 인수하도록 제안했다는 기록도 있으나, 이를 켄 레이의 7월 의사와 동일시할 수 없다. [Data: Reports (2631, 2669, 2699, 2636, 418)]
>
> 11월 매각 자문보고서가 자금 조달 후보로 검토한 주체도 확인되지 않는다. IDBI 등 인도 금융기관이 다른 맥락에서 해결책이나 인수 협의에 관여한 기록은 있지만, 이들이 해당 자문보고서의 후보였다고 단정할 수는 없다. [Data: Reports (2631, 2643, 414, 2640)]
>
> 이전 통지가 다볼 지분 이전을 위한 제안된 통지를 뜻한다면, 이를 보내면 가치평가 절차가 시작될 예정이었다. 다만 통지가 실제 발송됐거나 평가가 시작됐다는 사실은 확인되지 않으며, 그 통지가 중재 절차를 개시한다고도 자료만으로 판단할 수 없다. [Data: Reports (2674, 418, 2685, 422, 348)]
>
> 이와 별개로, DPC가 MSEB에 보낸 예비 계약해지 통지는 프로젝트 포기를 향한 3단계 절차의 첫 단계로 설명된다. 이 통지는 11월까지 협상할 시간을 주고, 협상이 결렬되면 DPC가 계약을 해지할 수 있도록 한 조치였으므로, 이를 지분 이전 통지의 효력과 혼동해서는 안 된다. [Data: Reports (2684)]

**응답이 인용한 보고서**

- 2680 · L2 · Maharashtra Government and Dabhol Power Dispute
- 2672 · L2 · Government of Maharashtra–Dabhol Dispute and Enron Probe
- 2636 · L2 · Dabhol Power Dispute and Indian Government
- 347 · L1 · Enron Corporation: Financial Distress, Partnerships, and Oversight
- 2631 · L2 · Enron Corp. and Its Energy, Trading, and Regulatory Network
- 2669 · L2 · Dabhol Power Company, Enron, and the Maharashtra Dispute
- 2699 · L2 · Dabhol Power Project, Indian Financial Institutions, and Tata Power
- 418 · L1 · Dabhol Power Project: Enron, DPC, and MSEB
- 2643 · L2 · Enron India Unit: Arbitration and Court Ruling
- 414 · L1 · Enron India, Dabhol and the Lender Dispute
- 2640 · L2 · Dabhol Power Company Buyout and IDBI-Led Lenders
- 2674 · L2 · Dabhol Power Company Transfer Notice
- 2685 · L2 · Dabhol Phase II and Phase I Arbitration Risk
- 422 · L1 · Enron, OPIC, and Turkey Energy Affairs
- 348 · L1 · Enron Corp. and Its Energy-Market Network
- 2684 · L2 · Dabhol Power Dispute: DPC, MSEB and Lenders

## Q31 · 자료의 주요 주제

*상위 몇 개 (포괄) · 응답 · 49초 · 읽은 보고서 1,094개 · 묶음 100개 · 점수 붙은 핵심 문장 300개*

**질문**

> 자료 전체에서 가장 중요한 주제 세 가지는 무엇인가?

**응답**

> ## 자료 전체의 핵심 주제 세 가지
>
> 1. **2000~2001년 캘리포니아 전력 위기와 대응**  
>    전력 공급 부족과 도매가격 급등, 정전 우려, 유틸리티의 재정 압박이 중심적으로 다뤄집니다. 주 정부는 수자원부(DWR)를 통한 전력 조달과 장기 계약, 발전 설비 확충, 재정 지원 및 비용 회수 방안을 추진하거나 검토했습니다. 계약 비용과 요금 부담, 비용을 주주·소비자 중 누가 부담할지, 공급업체의 행위와 환급 문제도 논쟁거리였습니다. 다만 기록에는 제안·조사 단계의 사안도 있어 모든 조치의 결과나 위법성이 확정된 것은 아닙니다. [Data: Reports (1701, 1680, 1683, 924, 274, +more)] [Data: Reports (261, 1826, 245, 1654)]
>
> 2. **Enron의 정부 관계 및 정책·규제 대응**  
>    Enron 관계자와 Government Affairs 조직은 FERC 등 규제기관, 의회, 주정부와 관련해 의견서·신고·브리핑·면담을 준비하고, 전력시장 규칙과 입법안에 대한 회사의 입장을 조율했습니다. 캘리포니아 전력위기 대응, 직접접속, 가격·요금, RTO 설계와 같은 사안에서 내부 분석을 외부 이해관계자와의 소통으로 연결한 활동도 나타납니다. 이러한 기록은 정책 관여의 범위를 보여주지만, 그 자체로 위법 행위나 부당한 영향력 행사를 입증하지는 않습니다. [Data: Reports (1, 0, 80, 15, 10, +more)] [Data: Reports (743, 83, 84, 5, 324, +more)]
>
> 3. **전력시장 규제와 시장 설계**  
>    캘리포니아를 넘어 FERC·주 규제기관의 시장 감독, RTO와 송전망 접근 규칙, 도매시장 환급·가격 완화, 신뢰도 기준, 직접접속 및 소매시장 개방이 폭넓게 다뤄집니다. 텍사스, 영국, 브라질, 유럽 등 여러 지역의 시장 개혁과 정책 논의도 포함됩니다. 자료는 규제 참여와 제안, 진행 중인 절차를 설명하지만, 모든 제안이 채택되었거나 절차의 최종 결과가 확정되었다고 보기는 어렵습니다. [Data: Reports (381, 837, 411, 2495, 143, +more)] [Data: Reports (59, 263, 559, 605, 87, +more)]

**응답이 인용한 보고서** (목록 일부 생략: +more)

- 1701 · L2 · Gray Davis and California’s Electricity Crisis
- 1680 · L2 · California Power Purchases and Long-Term Supply Negotiations
- 1683 · L2 · California AB1X, DWR Power Purchases, and Direct Access
- 924 · L2 · California Energy Shortfall and Procurement Plans
- 274 · L1 · Gray Davis and California’s Electricity Crisis
- 261 · L1 · SCE, Enron, and California Energy Restructuring
- 1826 · L2 · California Legislature, Governor, and Edison Energy Crisis Response
- 245 · L1 · Enron, Edison, and California’s Energy-Crisis Disputes
- 1654 · L2 · California Public Utilities Commission and the Energy Crisis
- 1 · L0 · Enron Government Affairs and Regulatory Network
- 0 · L0 · Enron Government Affairs and Western Energy Network
- 80 · L1 · Enron California Energy Policy Network
- 15 · L0 · Enron, Federal Energy Policy, and California
- 10 · L0 · PJM, Enron, and Western Electricity Markets
- 743 · L2 · Enron’s California Policy Network: Jeff Dasovich and Colleagues
- 83 · L1 · Enron California Energy Policy and Regulatory Network
- 84 · L1 · Enron Communications: Karen Denne, Mark Palmer, and Janel Guerrero
- 5 · L0 · California Energy Crisis: Enron, Calpine and State Regulators
- 324 · L1 · Steven Kean and Enron’s Policy and Operations Network
- 381 · L1 · FERC, Enron, and Energy-Market Regulation
- 837 · L2 · Enron Regulatory and Commercial Network
- 411 · L1 · FERC, California Energy Regulation, and RTO Policy
- 2495 · L2 · FERC Interconnection and Marketing Affiliate Regulation
- 143 · L1 · CPUC Rate Design Case and Proposed Testimony
- 59 · L0 · Enron, ERCOT, and Texas Electricity Market Reform
- 263 · L1 · CPUC Energy Regulation and Direct Access
- 559 · L1 · UK Electricity Market, NETA and Ofgem
- 605 · L1 · Luiz Maurer, Enron, and Energy-Market Policy
- 87 · L1 · Enron, Sue Mara, AReM and California Energy Advocacy

## Q32 · 엔론이 상대한 정부·규제기관

*상위 몇 개 (포괄) · 응답 · 76초 · 읽은 보고서 1,431개 · 묶음 125개 · 점수 붙은 핵심 문장 260개*

**질문**

> 엔론이 가장 자주 상대한 정부·규제기관 세 곳은 어디인가?

**응답**

> 자료에는 기관별 접촉 횟수가 집계되어 있지 않아, 엔론이 **가장 자주 상대했던 세 곳을 빈도순으로 확정할 수는 없습니다**.
>
> 다만 반복적으로 등장하는 기관을 기준으로 보면 **FERC(미국 연방에너지규제위원회)**와 **캘리포니아 공공사업위원회(CPUC/PUC)**가 특히 두드러집니다. 엔론은 FERC의 시장·규제 절차와 제출·요청 대응에 관여했고, CPUC와는 캘리포니아의 전력·가스 규제 및 관련 절차에서 접점이 있었습니다. [Data: Reports (941, 2493, 2407, 2561, 2196, +more)] [Data: Reports (873, 239, 88, 80, 743)]
>
> 세 번째로는 **캘리포니아 수자원부(DWR/CDWR)**가 주요 기관으로 반복 언급됩니다. 다만 이는 자료상 두드러지는 기관을 요약한 것이며, 세 기관이 실제 접촉 빈도 기준 상위 3곳이라는 뜻은 아닙니다. [Data: Reports (326, 1654, 268, 1111, 1464, +more)]

**응답이 인용한 보고서** (목록 일부 생략: +more)

- 941 · L2 · Enron Gas Regulation: Rebecca Cantrell and Leslie Lawner
- 2493 · L2 · Energy Infrastructure, FERC, and Enron-Related Market Activity
- 2407 · L2 · FERC Electricity Policy: Tauzin, Brownell, and Regional Markets
- 2561 · L2 · Southwest Power Pool and Regional Electricity Markets
- 2196 · L2 · Enron Document Submissions and California Senate Investigation
- 873 · L2 · Susan Mara and Enron’s California Regulatory Affairs
- 239 · L1 · California Utilities and Electricity Regulation
- 88 · L1 · Enron’s California Energy Policy Network
- 80 · L1 · Enron California Energy Policy Network
- 743 · L2 · Enron’s California Policy Network: Jeff Dasovich and Colleagues
- 326 · L1 · Enron Washington Affairs: Linda Robertson and Steve Kean
- 1654 · L2 · California Public Utilities Commission and the Energy Crisis
- 268 · L1 · California DWR Power Procurement and Enron
- 1111 · L2 · Enron Regulatory and Utility Risk Management Network
- 1464 · L2 · CDWR California Power Procurement and Contract Community

## Q33 · 엔론과 얽힌 에너지 기업

*상위 몇 개 (포괄) · 응답 · 64초 · 읽은 보고서 1,119개 · 묶음 100개 · 점수 붙은 핵심 문장 103개*

**질문**

> 엔론과 그 자회사를 빼면 가장 자주 등장하는 에너지 기업 세 곳은 어디인가?

**응답**

> 제공된 요약에는 기업별 전체 등장 횟수가 집계되어 있지 않아, 엔론과 자회사를 제외한 상위 세 곳을 정확히 순위화하기는 어렵습니다.
>
> 반복적으로 확인되는 기업으로는 **Southern California Edison(SCE)**과 **PG&E**가 가장 뚜렷합니다. SCE는 캘리포니아 전력 위기와 규제·요금 사안 등 여러 맥락에서 언급되며 [Data: Reports (81, 238, 457, 2853, 3784, +more)], PG&E도 파산·재편, 규제 분쟁, 전력시장 관련 내용에서 반복해서 등장합니다 [Data: Reports (1415, 1654, 252, 2415, 528)].
>
> 다만 세 번째 기업은 요약에서 제시되는 후보가 서로 달라 신뢰성 있게 특정할 수 없습니다. 따라서 자료만으로는 **SCE와 PG&E를 주요 반복 등장 기업으로 꼽을 수 있지만, 세 번째와 정확한 순위는 확정할 수 없습니다.**

**응답이 인용한 보고서** (목록 일부 생략: +more)

- 81 · L1 · Enron Energy, Regulatory, and Legal Correspondence Network
- 238 · L1 · PG&E, Enron, and California’s Energy-Crisis Proceedings
- 457 · L1 · Los Angeles, LADWP, and California’s Energy Crisis
- 2853 · L2 · Los Angeles, LADWP, and California Energy Policy
- 3784 · L2 · Puget Sound Energy and Regional Utility Matters
- 1415 · L2 · PG&E Bankruptcy, Reorganization, and Energy-Market Disputes
- 1654 · L2 · California Public Utilities Commission and the Energy Crisis
- 252 · L1 · California Direct-Access Policy Dispute: CPUC, ESPs, and Business Customers
- 2415 · L2 · NRG Energy and Minneapolis FERC Complaint
- 528 · L1 · Energy Policy, Edison Contracts, and Legislative Advocacy

## Q34 · 엔론이 공들인 주

*상위 몇 개 (포괄) · 응답 · 41초 · 읽은 보고서 792개 · 묶음 75개 · 점수 붙은 핵심 문장 113개*

**질문**

> 엔론의 정부·규제 업무에서 비중이 가장 큰 미국의 주 세 곳은 어디인가?

**응답**

> 자료에는 주별 정부·규제 업무량을 정량 비교하거나 순위를 매긴 정보가 없어, **비중이 가장 큰 세 주를 확정할 수는 없습니다** [Data: Reports (75, 266, 383, +more)].
>
> 그중 **캘리포니아는 가장 두드러집니다**. 전력 위기 대응, 전력시장 정책, CPUC 관련 규제 절차와 요금·전력 조달 문제가 여러 기록에 반복해서 나타납니다 [Data: Reports (2029, 90, 1654, 2945, 2948)]. **텍사스**도 ERCOT·PUCT 및 전력시장 개방 관련 업무가 확인되지만, 캘리포니아 다음 순위라고 단정할 비교 근거는 없습니다 [Data: Reports (1615, 267, 1617, 59, 326)].
>
> 세 번째 주는 자료만으로 특정하기 어렵습니다. 일리노이, 오리건, 펜실베이니아 등도 관련 기록에 등장하지만, 이들 주의 업무 비중을 서로 비교할 수 있는 근거는 제시되어 있지 않습니다 [Data: Reports (113, 110, 297, 1907); Reports (2217, 1842, 349, 235)].

**응답이 인용한 보고서** (목록 일부 생략: +more)

- 75 · L0 · Enron Government Affairs and Risk Operations
- 266 · L1 · Enron and California’s Electricity Crisis
- 383 · L1 · FERC, the California Energy Crisis, and Enron
- 2029 · L2 · Richard Shapiro and Enron Government Affairs
- 90 · L1 · Enron Western Energy Regulatory Affairs Network
- 1654 · L2 · California Public Utilities Commission and the Energy Crisis
- 2945 · L2 · Ken Lay, Enron, and California Energy Outreach
- 2948 · L2 · Enron/Ken Lay Letter on California Gas Market Events
- 1615 · L2 · California Electricity Crisis and Enron
- 267 · L1 · California Public Utilities Commission and Energy-Crisis Response
- 1617 · L2 · California Energy Crisis, Deregulation and Power Response
- 59 · L0 · Enron, ERCOT, and Texas Electricity Market Reform
- 326 · L1 · Enron Washington Affairs: Linda Robertson and Steve Kean
- 113 · L1 · Enron Regulatory, Energy Operations, and Financial Assurance Network
- 110 · L1 · Enron Regulatory Affairs, Market Planning, and Power Projects
- 297 · L1 · California Power Contracts, Enron, and Market Oversight
- 1907 · L2 · California Senate Market-Manipulation Investigation and Enron
- 2217 · L2 · Dynegy, Enron, and California Power-Market Controversies
- 1842 · L2 · California Electricity Probe: Senate, Enron and Reliant
- 349 · L1 · Oregon Energy Policy and Portland-Enron Network
- 235 · L1 · Pennsylvania Energy Market, PA PUC, and Enron

## Q35 · 엔론 사업부의 비중

*상위 몇 개 (포괄) · 응답 · 55초 · 읽은 보고서 827개 · 묶음 75개 · 점수 붙은 핵심 문장 172개*

**질문**

> 가장 자주 다뤄진 엔론의 사업부나 자회사 세 곳은 어디인가?

**응답**

> 자료에는 사업부·자회사별 언급 횟수가 집계되어 있지 않아 **정확한 상위 세 곳이나 순위는 확정할 수 없습니다.** 다만 반복적으로 다뤄진 정도를 기준으로 보면 다음 세 곳이 두드러집니다.
>
> 1. **Enron Energy Services (EES)** — 규제·면허, 소매 에너지 사업, 고객 계약, 공급 및 금융보증 관련 내용에서 가장 꾸준히 등장합니다. [Data: Reports (1, 3, 203, 1044, 1203, +more)]
> 2. **Enron Broadband Services (EBS)** — 광대역 사업과 제휴, 영업 손실, 인력 감축 및 구조조정 등이 여러 자료에서 다뤄집니다. [Data: Reports (626, 1199, 1194, 3605, 2637, +more)]
> 3. **Dabhol Power Company** — 발전 프로젝트와 전력대금·계약 분쟁, 자금조달 및 법적 대응이 반복적으로 언급됩니다. [Data: Reports (12, 980, 2195, 413, 2188, +more)]
>
> EnronOnline도 운영·거래·위험관리·규제 관련 보고서에서 자주 등장하지만, 사업부나 자회사라기보다는 거래 플랫폼으로 설명됩니다. 따라서 위 세 곳은 **정량 순위가 아니라 자료에서 반복적으로 확인되는 주요 후보**로 보는 것이 적절합니다. [Data: Reports (1048, 417, 2660, 108, 176, +more)]

**응답이 인용한 보고서** (목록 일부 생략: +more)

- 1 · L0 · Enron Government Affairs and Regulatory Network
- 3 · L0 · Enron Energy Markets, Regulation, and Environmental Strategy
- 203 · L1 · Enron Energy Services and Stacey Bolton
- 1044 · L2 · Enron Net Works and Enron Technology Leadership
- 1203 · L2 · Enron Energy Services (EES) and Its Energy Markets
- 626 · L1 · Enron Broadband Services, Microsoft, and Blockbuster
- 1199 · L2 · Enron Networks and EWS Operations
- 1194 · L2 · Enron Management, Global Services, and Key Executives
- 3605 · L2 · Enron Broadband Services (EBS)
- 2637 · L2 · Enron Broadband Layoff Rumors and Stock Decline
- 12 · L0 · Enron India, Dabhol and Global Assets
- 980 · L2 · Enron Government Affairs, Regulatory Network, and Leadership
- 2195 · L2 · Enron Corp.: Energy Markets, Oversight, and Financial Crisis
- 413 · L1 · Enron Corp., Enron Credit, and Dabhol
- 2188 · L2 · Enron Corporation: Financial, Operational, and Regulatory Community
- 1048 · L2 · EnronOnline and Enron’s Trading Operations
- 417 · L1 · Reuters, Enron, and Energy-Market Reporting
- 2660 · L2 · Enron and Reuters Energy-Market Coverage
- 108 · L1 · Enron Leadership, Communications, and Operations Network
- 176 · L1 · Enron–Dynegy Merger and Energy Trading Community

## Q36 · 엔론의 사업

*전부 나열 (포괄) · 응답 · 35초 · 읽은 보고서 1,159개 · 묶음 100개 · 점수 붙은 핵심 문장 275개*

**질문**

> 엔론은 무슨 일을 하는 회사인가?

**응답**

> 엔론은 주로 **전력과 천연가스를 거래·마케팅하고 공급하던 에너지 회사**였습니다. 도매시장에서 에너지 상품을 사고팔고, 전력시장 거래와 공급 계약을 수행했으며, EnronOnline 같은 온라인 거래 플랫폼도 운영했습니다. [Data: Reports (2195, 2631, 2188, 2206, 266)]
>
> 사업에는 기업·소매 고객에게 전력과 가스를 공급하고 에너지 서비스를 제공하는 일도 포함됐습니다. 또한 천연가스 파이프라인과 운송, 발전소 및 에너지 프로젝트에도 관여했습니다. [Data: Reports (203, 3378, 19, 183, 108, +more)]
>
> 따라서 엔론은 단순한 발전업체라기보다 **에너지 거래와 공급을 중심으로, 관련 인프라와 프로젝트까지 사업을 넓힌 회사**로 설명할 수 있습니다. 다만 제공된 자료만으로는 엔론의 전체 사업 부문을 빠짐없이 확정하기 어렵습니다. [Data: Reports (84, 1, 105, 324, 1091, +more)]

**응답이 인용한 보고서** (목록 일부 생략: +more)

- 2195 · L2 · Enron Corp.: Energy Markets, Oversight, and Financial Crisis
- 2631 · L2 · Enron Corp. and Its Energy, Trading, and Regulatory Network
- 2188 · L2 · Enron Corporation: Financial, Operational, and Regulatory Community
- 2206 · L2 · Enron's Conference Calls and Dynegy Cash Infusion
- 266 · L1 · Enron and California’s Electricity Crisis
- 203 · L1 · Enron Energy Services and Stacey Bolton
- 3378 · L2 · Paul Hennemeyer and Enron’s European Regulatory Affairs
- 19 · L0 · El Paso and California Gas Pipeline Regulation
- 183 · L1 · Enron: Environmental Strategy, Operations, and Restructuring
- 108 · L1 · Enron Leadership, Communications, and Operations Network
- 84 · L1 · Enron Communications: Karen Denne, Mark Palmer, and Janel Guerrero
- 1 · L0 · Enron Government Affairs and Regulatory Network
- 105 · L1 · Enron and Its Government Affairs Network
- 324 · L1 · Steven Kean and Enron’s Policy and Operations Network
- 1091 · L2 · Enron and European Energy, Trading, and Regulation

## Q37 · 정부·규제 업무 조직의 일

*전부 나열 (포괄) · 응답 · 122초 · 읽은 보고서 3,495개 · 묶음 250개 · 점수 붙은 핵심 문장 967개*

**질문**

> 엔론의 정부·규제 업무 조직은 어떤 일들을 했나?

**응답**

> 자료에는 엔론 정부·규제 업무 조직의 공식 명칭·조직도나 전체 직무 범위가 완전하게 정리되어 있지는 않습니다. 다만 한 기록은 Sue Nord가 이끄는 Government Affairs 팀을 언급하고, 여러 기록에서 정부·규제 관련 활동을 확인할 수 있습니다. 따라서 아래는 문서에 나타난 업무 사례이지, 모두 한 부서의 공식 업무였다고 단정할 수는 없습니다. [Data: Reports (3577, 837, 971)]
>
> 주요 업무는 **규제 동향을 추적하고 엔론의 대응을 조율하는 것**이었습니다. FERC와 주 규제기관, CAISO·CalPX 등의 절차를 살피고, 의견서·신청서·답변서·증언 자료를 작성하거나 검토했습니다. 제출 기한을 관리하고 동료 및 법률팀과 협의했으며, FERC의 명령·질의에 대한 대응도 조율했습니다. [Data: Reports (837, 110, 2020, 83, 942)]
>
> 또한 **에너지 정책과 입법 사안에 대한 회사 입장을 마련하고 전달**했습니다. 전력시장 규칙, 지역송전기구(RTO), 연방 전력 법안과 신뢰도 기준, 캘리포니아 에너지 위기와 Direct Access, 전력요금·조달 문제 등을 다뤘습니다. 일부 기록에는 LNG, 텍사스 전력 입찰, 온타리오·일본 시장 이슈도 등장합니다. [Data: Reports (2029, 2025, 80, 920, 15)]
>
> **정부 관계자·정책결정자 및 업계와의 소통**도 업무 사례로 확인됩니다. 의회·행정부·주정부 관계자와의 회의나 통화를 조율하고, 브리핑 자료와 발언 요점을 준비하거나 후속 연락을 맡았습니다. 업계 단체 및 로비스트와 의견서와 대응 문안을 조정한 기록도 있습니다. [Data: Reports (326, 1105, 627, 898, 920)]
>
> 이런 정책·규제 대응은 사업부의 규제 승인과 사업 기회를 지원하고, 규제 위험을 관리하는 데 연결되어 있었습니다. 에너지 외에 통신 규제도 다뤄 FCC 절차, 통신 경쟁과 주 입법, CLEC 인허가·요금표·상호접속 관련 업무가 기록되어 있습니다. 다만 해당 인허가의 결과나 위반 여부까지 자료가 밝히지는 않습니다. [Data: Reports (738, 75, 983, 899, 3569)]
>
> 일부 기록에는 NERC 관련 입법·전력망 신뢰도 및 보안 기준, 준법 조정과 위험관리 지원도 나타납니다. [Data: Reports (113, 2776, 2025)]

**응답이 인용한 보고서**

- 3577 · L2 · Sue Nord and Enron Government Affairs
- 837 · L2 · Enron Regulatory and Commercial Network
- 971 · L2 · AReM/ARM and Direct Access Advocacy
- 110 · L1 · Enron Regulatory Affairs, Market Planning, and Power Projects
- 2020 · L2 · Sarah Novosel and Enron Regulatory Affairs
- 83 · L1 · Enron California Energy Policy and Regulatory Network
- 942 · L2 · Steve Walton, Christi Nicolay, and Enron Energy Policy
- 2029 · L2 · Richard Shapiro and Enron Government Affairs
- 2025 · L2 · John Shelk, Enron, and Federal Electricity Policy
- 80 · L1 · Enron California Energy Policy Network
- 920 · L2 · Enron California Policy Advocacy: Direct Access, DWR and Tax
- 15 · L0 · Enron, Federal Energy Policy, and California
- 326 · L1 · Enron Washington Affairs: Linda Robertson and Steve Kean
- 1105 · L2 · Enron’s Brazil Regulatory Affairs Network
- 627 · L1 · Enron Japan, METI, and Japanese Energy Reform
- 898 · L2 · Enron Government Affairs and Regulatory Network
- 738 · L1 · Enron Government Affairs and Project Tracking
- 75 · L0 · Enron Government Affairs and Risk Operations
- 983 · L2 · Lisa Yoho and Enron Government Affairs
- 899 · L2 · Mona Petrochko, Joseph Alamo & Enron Government Affairs
- 3569 · L2 · Lara Leibman and Enron Government Affairs
- 113 · L1 · Enron Regulatory, Energy Operations, and Financial Assurance Network
- 2776 · L2 · Jose Bestard, Enron and Energy-Sector Affairs

## Q38 · 미국 밖 사업과 규제 대응

*전부 나열 (포괄) · 응답 · 47초 · 읽은 보고서 816개 · 묶음 75개 · 점수 붙은 핵심 문장 319개*

**질문**

> 엔론은 미국 밖에서 어떤 사업과 규제 대응을 했나?

**응답**

> ## 주요 해외 사업: 인도 다브홀
>
> 미국 밖에서 가장 두드러진 사업은 인도 마하라슈트라주의 다브홀 발전사업이었다. 엔론은 Dabhol Power Company(DPC)의 지분 65%를 보유했고, 발전소의 계획 용량은 총 2,184MW였다. 740MW 규모 1단계는 가동됐지만, 유일한 전력 구매자인 Maharashtra State Electricity Board(MSEB)가 전력 구매를 중단하고 미지급 요금과 계약 조건을 둘러싼 분쟁이 이어지면서 운영과 2단계 공사가 차질을 빚었다. [Data: Reports (2677, 2679, 419, 9, 435)]
>
> 엔론과 DPC는 미수금 회수를 위해 지급 통지, 정부 보증 청구, 재협상과 국제중재를 추진하거나 검토했다. 런던 법원 판결도 분쟁 대응의 일부였으며, 인도 금융기관에 지분을 매각하는 방안도 협상됐다. 다만 매각은 협상 단계로 기록돼 있고, 분쟁의 최종 해결이나 소유권 이전은 확인되지 않는다. [Data: Reports (414, 168, 433, 2736, 2640, +more)]
>
> ## 에너지·수자원 사업과 시장 진출
>
> 아르헨티나에서는 계열사 Azurix가 부에노스아이레스주에서 약 250만 명을 대상으로 장기 상하수도 양허사업을 운영했다. 서비스 품질, 기반시설 의무, 요금과 계약 조건을 두고 주정부와 다퉜고, Azurix는 시정요구서를 보낸 뒤 2001년 양허에서 철수했다. 엔론은 별도로 TGS의 면허 분쟁에도 규제 대응을 했지만, 자료는 어느 쪽의 법적 책임이 인정됐는지 확인하지 않는다. [Data: Reports (651, 3701, 3702, 643, 3656)]
>
> 브라질에서는 전력·가스 사업과 발전 투자에 참여하고, Elektro와 Cuiabá 프로젝트 및 볼리비아–브라질 가스 파이프라인 이용 문제 등이 기록돼 있다. 엔론은 ANEEL, MAE 등과 관련한 전력시장 규제, 요금·계약, 가격 상한과 전력 위기 대응에 의견을 냈으며, 규제기관의 수송용량 배분 결정도 사업 환경에 영향을 줬다. 이 기록은 사업·정책 활동을 보여주지만 모든 프로젝트의 최종 성과를 입증하지는 않는다. [Data: Reports (32, 605, 607, 1105, 3494, +more)]
>
> 터키에서는 478MW 규모 트라키아 발전사업이 체납금과 외환 문제를 겪었다. 엔론은 OPIC·EXIM 관련 보증 절차와 미국 정부의 외교적 관여를 활용해 지급을 추진했으며, 약 6천만 달러가 지급되고 추가 지급이 예상된다는 기록이 있다. 최종 해결 여부는 확인되지 않는다. 베네수엘라에서는 PDVSA와 Jose LNG 사업을 제안하고 정부 승인을 모색했으나, 자료는 사업이 승인되거나 운영에 들어갔다고 확인하지 않는다. [Data: Reports (2687, 422, 724, 3948, 3951)]
>
> ## 규제 대응과 시장 개방 활동
>
> 유럽에서는 Enron Europe이 시장 자유화와 사업 접근성 확보를 위해 정부·규제기관과 접촉했다. 주요 쟁점은 가스·전력망의 비차별적 제3자 접근, 네트워크와 공급·거래 사업의 분리, 국경 간 거래 확대와 영국·독일 등의 전력·가스 규칙이었다. 스페인에서는 Arcos 발전사업을 위한 가스 수송·재기화 시설 접근이 중요했고, 규제기관 판정은 Enagás가 시설을 건설하고 엔론에 지속적이고 확정적인 접근을 제공하도록 했다. 프랑스에서는 전력 거래와 가스 공급 실적도 기록돼 있다. [Data: Reports (115, 1080, 1084, 569, 564, +more)]
>
> 캐나다에서는 온타리오 전력시장 개방을 지지하는 홍보·정책 활동을 하고, 뉴욕에서 온타리오로 500MW를 공급하는 방안을 제안했다. 앨버타에서는 전력 구매자 연합을 통해 송전요금 문제에 대응했다. 또한 Daishowa의 캐나다 제지·임야 자산 인수 합의가 발표됐으나, 자료는 정부 승인이나 거래 완료를 확인하지 않는다. [Data: Reports (726, 3967, 3993, 3110, 503)]
>
> 그 밖에도 루마니아에서는 국영 Petrom과 50대 50 가스 합작사업을 추진했으나, 수입 가스 운송망에 접근할 수 없다고 밝힌 뒤 2001년 지분을 넘기고 철수했다. 오스트리아를 거쳐 이탈리아로 이어지는 가스 파이프라인 접근 문제에 대해서는 정식 절차를 시작했고, 관련 부처가 엔론의 민원을 받아들였지만 합의가 없으면 절차가 재개될 수 있다는 단계였다. 일본·아시아에서는 전력시장 개혁 및 통신·브로드밴드 인허가 관련 정책·규제 대응을 했으나, 일부는 신청·검토 단계이며 최종 승인이나 성과가 확인되지 않는다. [Data: Reports (370, 555, 1107, 3585, 3643)]

**응답이 인용한 보고서** (목록 일부 생략: +more)

- 2677 · L2 · Dabhol Power Company, Enron, and the MSEB Dispute
- 2679 · L2 · Enron–Dabhol–MSEB Power Dispute
- 419 · L1 · Enron–Dabhol Project and Maharashtra Payment Dispute
- 9 · L0 · Enron, Andrew Fastow, and the 2001 Financial Crisis
- 435 · L1 · Enron’s Dabhol Power Project and Mumbai Network
- 414 · L1 · Enron India, Dabhol and the Lender Dispute
- 168 · L1 · Enron Government Affairs, Dabhol PR, and South America
- 433 · L1 · Enron–Dabhol Dispute: Maharashtra and IDBI
- 2736 · L2 · Enron India, MSEB, and the Dabhol Dispute
- 2640 · L2 · Dabhol Power Company Buyout and IDBI-Led Lenders
- 651 · L1 · Azurix, Enron, and the Buenos Aires Water Concession
- 3701 · L2 · Azurix and the Buenos Aires Water Concession
- 3702 · L2 · Azurix, Enron, and the Buenos Aires Water Concession
- 643 · L1 · Enron, TGS, and Argentina’s Energy Sector
- 3656 · L2 · Argentina Energy, Regulation, and Emissions Initiatives
- 32 · L0 · Enron, Luiz Maurer, and Brazil’s Energy Markets
- 605 · L1 · Luiz Maurer, Enron, and Energy-Market Policy
- 607 · L1 · BG Group, Petrobras, and Cross-Border Gas Infrastructure
- 1105 · L2 · Enron’s Brazil Regulatory Affairs Network
- 3494 · L2 · Brazil Energy Market, Reform, and Enron
- 2687 · L2 · Trakya, U.S. Government and Turkey
- 422 · L1 · Enron, OPIC, and Turkey Energy Affairs
- 724 · L1 · Jose LNG Project, Enron, PDVSA, and Venezuela
- 3948 · L2 · Venezuela, PDVSA, and Enron’s Jose LNG Proposal
- 3951 · L2 · Jose LNG Project, Emilio Vicens, and Enron
- 115 · L1 · Enron Europe and Government Affairs Network
- 1080 · L2 · Enron Europe Leadership, Regulatory Affairs, and Communications
- 1084 · L2 · Enron Europe and Its Regulatory Affairs Network
- 569 · L1 · Paul Hennemeyer’s Enron Regulatory and Market Operations
- 564 · L1 · Spain’s Energy Market, Enron Projects, and Regulation
- 726 · L1 · Ontario Energy Market: Enron and Aleck Dadson
- 3967 · L2 · Ontario Electricity Market Opening and Enron Advocacy
- 3993 · L2 · Alberta PPA Transmission Rate Dispute
- 3110 · L2 · Daishowa–Enron Paper Mill Sale
- 503 · L1 · Canada Cross-Border Energy, Lumber, and Industrial Network
- 370 · L1 · Romania’s Petrom–Enron Gas Venture
- 555 · L1 · Italy’s Electricity Market and Energy Regulation
- 1107 · L2 · Enron Japan: Nicholas O’Day and U.S.–Japan Engagement
- 3585 · L2 · Enron Broadband Services and Its Regulatory and Commercial Network
- 3643 · L2 · Japanese Government, Koizumi and Electricity Reform

## Q39 · 엔론이 대응한 연방 정책

*전부 나열 (포괄) · 응답 · 100초 · 읽은 보고서 1,786개 · 묶음 150개 · 점수 붙은 핵심 문장 648개*

**질문**

> 엔론은 연방 차원의 어떤 에너지·환경 정책과 규제 절차에 대응했나?

**응답**

> 자료상 엔론의 연방 차원 대응은 주로 **FERC의 전력시장·송전·보고 규제**, 캘리포니아 전력위기 관련 조치, 의회·행정부의 에너지 정책 논의에 집중되어 있습니다. 다만 일부 기록은 실제 제출·개입을 확인하지만, 다른 기록은 내부 검토나 제출 계획만 보여줍니다. 따라서 모든 언급을 완료된 조치로 볼 수 없으며, 정책이나 절차의 최종 결과도 대체로 확인되지 않습니다.
>
> **FERC 규제와 전력시장·송전 정책:** 엔론은 지역송전기구(RTO)의 구성과 운영, 시장 설계, 송전 접근·혼잡 관리 및 신뢰도 기준에 관한 정책과 절차에 참여했습니다. 관련 기록에는 의견서·항의서 제출 또는 검토, FERC 명령에 대한 답변과 재심 대응이 포함됩니다. 예를 들어, FERC의 공공사업자 보고 요건 개정안에 대해 엔론은 2001년 의견서에서 추가 보고에 따른 행정 부담과 상업적으로 민감한 정보의 공개 가능성을 우려했습니다. ICAP 제도에 반대하는 입장과 Alliance의 시장감시계획에 대한 공식 항의도 기록되어 있습니다. 다만 RTO 관련 일부 활동은 준비·검토 단계였고, 각 제안이나 이의의 결과는 자료로 확인되지 않습니다. [Data: Reports (1064, 396, 2484, 13, 2029, +more)]
>
> 캘리포니아 전력위기와 관련해서는 연방 에너지부(DOE)의 비상 판매 명령에 강하게 반대하면서도 해당 기록상 명령에는 전적으로 협조했습니다. DOE 장관은 명령을 예정된 만료 이후 연장하지 않았습니다. FERC가 캘리포니아 판매·가스 거래에 부과한 보고 의무에 대해서는 엔론 계열사들이 재심을 청구하거나 청구 초안을 준비한 기록이 있습니다. FERC의 캘리포니아 전력 환급 절차에서도 환급액 산정과 상계 가능성을 검토했으며, 별도의 항소에서는 법원이 엔론 등의 항소를 기각하고 FERC의 환급 결정을 유지했습니다. 다만 다른 기록에 나타난 환급액 산정이나 재심 절차의 최종 결과까지 모두 확정된 것은 아닙니다. [Data: Reports (3040, 488, 407, 967, 944, +more)]
>
> **연방 정책·입법 옹호:** 엔론 관계자들은 RTO와 전력시장 관련 법안, FERC와 의회의 역할, 송전 정책 등을 의회 관계자들과 논의하고 내부 검토·브리핑 자료를 준비했습니다. 국가에너지정책개발그룹(NEPDG) 과정에서는 케네스 레이가 전력시스템 개방에 관한 엔론의 의제를 설명했습니다. 자료는 엔론이 관련 정책을 옹호했음을 보여주지만, 보고서의 권고를 엔론이 작성했거나 채택을 결정했다고 입증하지는 않습니다. 엔론은 풍력발전 생산세액공제의 다년 연장도 추진했으나, 최종 입법 결과는 자료에 나타나지 않습니다. [Data: Reports (3020, 322, 2108, 2025)]
>
> **환경·기타 연방 절차:** 환경 분야에서는 엔론이 전력 부문의 NOx, SO₂, 수은 배출을 국가 차원의 배출권 거래제로 규제하는 다오염물질 제안을 추진했습니다. 이 구상은 점진적 감축과 청정대기법·신설원 검토(NSR) 규정 변경을 연계했으며, 탄소 배출 상한을 지지하는 제안으로 설명되지는 않습니다. 엔론은 INGAA와 함께 NSR 관련 서면 의견도 제출했지만, 그 구체적 내용이나 당국의 처리 결과는 확인되지 않습니다. [Data: Reports (3033, 2621)]
>
> 그 밖에 ENA는 FERC의 천연가스 보고 의무에 대해 재심을 요청했으며, 당시 FERC의 결정은 계류 중이었습니다. 엔론의 에너지 거래와 관련해서는 CFTC의 관할권·에너지 면제·EnronOnline 감독 권한을 둘러싼 정책 논의가 기록되어 있지만, 이는 위법성이나 준법 여부에 대한 판정은 아닙니다. 또한 엔론은 Brownsville 지역의 ERCOT-멕시코 간 300MW 직류 송전연계 사업을 위해 대통령 허가를 신청했으나, 기록 당시 허가는 발급되지 않았고 이후 승인이나 착공 여부도 확인되지 않습니다. [Data: Reports (1332, 318, 3920)]

**응답이 인용한 보고서** (목록 일부 생략: +more)

- 1064 · L2 · Susan Lindberg and Enron Regulatory Affairs
- 396 · L1 · FERC, RTO Policy, and Electricity Market Oversight
- 2484 · L2 · Alliance, RTO Policy, and Electricity-Market Governance
- 13 · L0 · Enron Regulatory Affairs, NERC, and Electricity Standards
- 2029 · L2 · Richard Shapiro and Enron Government Affairs
- 3040 · L2 · U.S. Department of Energy and California Energy Orders
- 488 · L1 · U.S. Department of Energy, Spencer Abraham, and California’s Energy Crisis
- 407 · L1 · FERC’s California Gas Reporting Order and El Paso Proceedings
- 967 · L2 · Enron California Reporting Order and Rehearing
- 944 · L2 · Enron Government Affairs, Ray Alvarez, and California Refund Proceedings
- 3020 · L2 · Cheney Energy Policy Group, Andrew Lundquist, and Enron
- 322 · L1 · Enron Government Affairs: John Shelk, Sarah Novosel, and FERC Policy
- 2108 · L2 · Chris Long, Enron Policy and Regulatory Affairs
- 2025 · L2 · John Shelk, Enron, and Federal Electricity Policy
- 3033 · L2 · Enron and the Clean Power Group Multipollutant Initiative
- 2621 · L2 · INGAA and Natural Gas Policy Activities
- 1332 · L2 · FERC Rehearing Proceeding and Tolling Order
- 318 · L1 · Lee Sachs, Jeff Girth, and Enron Energy Policy
- 3920 · L2 · Brownsville Energy Projects: ERCOT–Mexico Tie and Coal Development

## Q40 · 엔론이 함께한 업계 단체

*전부 나열 (포괄) · 응답 · 73초 · 읽은 보고서 1,467개 · 묶음 125개 · 점수 붙은 핵심 문장 356개*

**질문**

> 엔론은 어떤 업계 단체·연합과 함께 움직였나?

**응답**

> 엔론은 여러 전력시장·규제 현안에서 업계 단체 및 연합과 함께 움직였습니다. 다만 자료에 나오는 관계는 연합 주도, 공동 의견서·로비, 위원회 참여, 또는 협력 계획 등으로 다양하며, 모두가 정식 회원 관계나 성사된 공동 행동을 뜻하지는 않습니다.
>
> 가장 분명한 사례로, 엔론은 Calpine, NiSource, Trigen Energy, El Paso 등이 참여한 임시 **Clean Power Group**을 이끌며 발전 부문 배출 규제안을 마련하고 정부·의회에 제안했습니다 [Data: Reports (485, 3033)]. 또 엔론 주도의 **ONE RTO Coalition**은 PJM 체계에 기반한 단일 에너지 시장과 PJM의 Option 3-M을 지지했습니다 [Data: Reports (2503, 391)]. 캘리포니아에서는 **Direct Access Coalition** 및 **AReM/ARM** 등과 직접접속 유지·확대를 위한 정책·입법·홍보 활동을 했고, AReM·WPTF와 규제 제출자료와 의견서를 조율한 기록도 있습니다. 기록은 협력 활동을 뒷받침하지만 모든 제안의 결과까지 보여주지는 않습니다 [Data: Reports (1691, 88, 873, 87, 971, +more)].
>
> 전력 업계 단체와의 연결도 확인됩니다. 엔론은 **WPTF** 회원으로 기록되어 있으며, WPTF와 PJM 절차에서 PX Credit 한도 폐지를 주장한 사례가 있습니다 [Data: Reports (1843, 911)]. **EPSA**와는 전력·RTO 입법 및 규제 대응을 조율하고, 회의 참석과 홍보 활동 지원 등으로 협력했습니다 [Data: Reports (2025, 2792, 444, 2804, 322, +more)]. **NERC** 관련해서는 엔론 직원들이 위원회·작업그룹에 참여하고 신뢰도 규칙을 논의했습니다. NERC가 이끄는 신뢰도 법안 연합은 엔론의 지지를 구하고 입장을 논의하려 했지만, 자료는 엔론이 실제 지지했는지 확정하지 않습니다 [Data: Reports (441, 2780, 2832, 2785, 442, +more)].
>
> 그 밖에 엔론은 북서부 전력 환급 청구와 관련해 **Power Sellers’ Group**과 함께 FERC 판사에게 구매자들의 청구를 기각해 달라고 요청했고, 캐나다에서는 **PPA Buyer Coalition**을 이끌어 제안된 송전요금 체계에 이의를 제기했습니다 [Data: Reports (3826, 681, 3993)]. 국제적으로는 브라질의 **ABRACEEL** 및 Free Trading Association, 아르헨티나의 **ACEERA**, 유럽의 **EFET**와 정책·시장 관련 협력 또는 공동 대응을 추진한 기록이 있습니다. 이 중 일부는 계획이나 정보 제공에 관한 기록이며 실제 실행 여부는 확인되지 않습니다 [Data: Reports (605, 3514, 3655, 3337)].
>
> 자료에는 **INGAA**와의 New Source Review 공동 의견 제출, **Energy Services Coalition**의 설립 지원 및 무역 협상 참여, 뉴욕의 **Eight-Energy-Marketer Coalition** 결성 등도 나타납니다 [Data: Reports (2621, 3160, 1914)]. 따라서 엔론은 여러 단체·연합과 정책 옹호 및 시장 규칙 논의에서 협력했지만, 각 사례의 참여 수준과 결과는 서로 다르며 공식 가입이나 최종 성과가 확인되지 않는 경우도 있습니다.

**응답이 인용한 보고서** (목록 일부 생략: +more)

- 485 · L1 · Enron, Jeff Keeler, and Multipollutant Policy
- 3033 · L2 · Enron and the Clean Power Group Multipollutant Initiative
- 2503 · L2 · ONE RTO Coalition and Northeast RTO Mediation
- 391 · L1 · Commission, Judge, and Energy-Regulation Proceedings
- 1691 · L2 · California Direct Access and the PUC Energy Decisions
- 88 · L1 · Enron’s California Energy Policy Network
- 873 · L2 · Susan Mara and Enron’s California Regulatory Affairs
- 87 · L1 · Enron, Sue Mara, AReM and California Energy Advocacy
- 971 · L2 · AReM/ARM and Direct Access Advocacy
- 1843 · L2 · Western Power Trading Forum and Menlo Park
- 911 · L2 · WPTF and California Utility Proceedings
- 2025 · L2 · John Shelk, Enron, and Federal Electricity Policy
- 2792 · L2 · EPSA and Its Energy-Policy Network
- 444 · L1 · EPSA and Its Regulatory Advocacy Network
- 2804 · L2 · EPSA Regulatory Affairs Group and FERC Outreach
- 322 · L1 · Enron Government Affairs: John Shelk, Sarah Novosel, and FERC Policy
- 441 · L1 · Enron Regulatory Affairs and NERC Network
- 2780 · L2 · Charles Yeung, Enron, and NERC Policy
- 2832 · L2 · NERC Reliability Standards and Governance
- 2785 · L2 · ELCON and the Reliability Legislation Effort
- 442 · L1 · Electric Reliability and Industry Coordination
- 3826 · L2 · Kaiser Aluminum and Northwest Power Refund Claims
- 681 · L1 · Kaiser Aluminum and Northwest Power Refund Dispute
- 3993 · L2 · Alberta PPA Transmission Rate Dispute
- 605 · L1 · Luiz Maurer, Enron, and Energy-Market Policy
- 3514 · L2 · COMAE and MAE Market Governance
- 3655 · L2 · ACEERA, Enron, and Argentina’s Energy Rules
- 3337 · L2 · EFET and European Energy-Market Policy
- 2621 · L2 · INGAA and Natural Gas Policy Activities
- 3160 · L2 · USTR, Energy Services Coalition, and GATS Negotiations
- 1914 · L2 · Enron and the Eight-Energy-Marketer Coalition

## Q41 · 엔론의 2001년

*추세 (포괄) · 응답 · 150초 · 읽은 보고서 4,036개 · 묶음 275개 · 점수 붙은 핵심 문장 1006개*

**질문**

> 2001년 한 해 동안 엔론의 상황은 어떻게 바뀌었나?

**응답**

> ## 2001년 엔론의 상황 변화
>
> 제공된 기록은 엔론의 한 해 전체를 연속적으로 보여주지는 않지만, 에너지 사업과 정책·규제 관련 활동이 이어지는 가운데 가을에 재무·공시 우려가 급격히 부각되는 흐름을 보여줍니다. 따라서 이를 회사 전체의 연간 경영 상황에 대한 완전한 설명으로 보기는 어렵습니다. [Data: Reports (383, 477, 356, 414, 1046)]
>
> 가을에는 재무 문제가 구체적으로 드러났습니다. 엔론은 10월 파트너십 관련 손실과 주주자본 12억 달러 감소를 공개했고, 이후 과거 실적을 수정해 1997년부터 4년 반 동안의 이익을 5억 달러 넘게 낮출 계획을 밝혔습니다. 3분기에는 비용 반영 후 6억 1,800만 달러 손실을 기록했으며, 비용을 제외하면 3억 9,300만 달러의 이익을 보고했습니다. 손실 및 자본 감소 공개 뒤 주가는 3거래일 동안 20% 넘게 하락한 것으로 기록돼 있습니다. [Data: Reports (2208, 2195, 364, 139, 995, +more)]
>
> 재무 불확실성은 신용과 규제 문제에도 이어졌습니다. S&P가 엔론의 신용등급을 BBB-로 낮췄고, 관련 계약 조항에 따라 6억 9,000만 달러의 담보 제공이나 상환 의무가 발생할 수 있었습니다. SEC는 특수관계자 거래에 관한 정보를 요청했고, 엔론은 협조 의사를 밝혔으며 11월에는 관련 거래 정보를 추가 공개했습니다. 다만 기록은 조사 결과나 위법 판단을 확정하지 않습니다. [Data: Reports (417, 2189, 1017, 986)]
>
> 사업·규제 환경에서도 위험이 나타났습니다. 캘리포니아 전력 위기 속에서 공급 부족과 순환정전 우려가 커졌고, 당국은 전력 공급 축소와 가격 조작 등의 의혹을 조사했습니다. CAISO 관련 기록에는 요청된 담보를 내지 않을 경우 엔론이 스케줄링 코디네이터 자격을 잃을 가능성과 지급·환급 관련 우려가 나오지만, 실제 자격 박탈이나 최종 지급 결과까지 확인되지는 않습니다. 의혹과 위험 기록을 확정된 위법 사실로 해석해서는 안 됩니다. [Data: Reports (1641, 2576)]
>
> 해외 사업에서도 계약 갈등이 심화된 사례가 있습니다. 인도 다브홀 발전사업은 미지급금 문제 속에 5월 전력 공급과 구매가 중단되고, 마하라슈트라주 전력위원회가 계약 취소를 통보하는 등 운영·계약 위기를 겪었습니다. 그러나 발전 중단 여부에 당사자 간 이견이 있었고, 최종 법적 결론은 자료에 제시되어 있지 않습니다. [Data: Reports (2684)]
>
> 종합하면, 기록상 2001년 엔론은 사업 및 정책 활동을 계속하는 한편, 특히 하반기에는 재무보고의 불확실성, 신용·담보 부담 가능성, 규제기관의 관심과 사업상 분쟁이 두드러졌습니다. 다만 자료만으로 연초와 연말의 회사 전체 재무 상태를 비교하거나, 엔론의 파산 여부와 최종 사업·법적 결과를 확정할 수는 없습니다. [Data: Reports (90, 1415, 371, 2463, 942)]

**응답이 인용한 보고서** (목록 일부 생략: +more)

- 383 · L1 · FERC, the California Energy Crisis, and Enron
- 477 · L1 · Enron and Ken Lay’s Energy, Government, and Business Outreach
- 356 · L1 · Merrill Lynch, Enron Ratings, and Airline Fuel Hedging
- 414 · L1 · Enron India, Dabhol and the Lender Dispute
- 1046 · L2 · Enron Employee Communications and Visitor Procedures
- 2208 · L2 · Enron Financial Crisis and Dynegy Merger
- 2195 · L2 · Enron Corp.: Energy Markets, Oversight, and Financial Crisis
- 364 · L1 · Enron, Andrew S. Fastow, and the Financial Crisis
- 139 · L1 · Enron Financial Restatement: JEDI, Chewco, and LJM
- 995 · L2 · Enron Equity Reduction and SEC Investigation
- 417 · L1 · Reuters, Enron, and Energy-Market Reporting
- 2189 · L2 · S&P, Enron, and Utility Credit Risk
- 1017 · L2 · Enron SEC Information Request
- 986 · L2 · Enron Transaction Information Release and Form 8-K
- 1641 · L2 · California Electricity Crisis: Sellers, Generators, and Investigations
- 2576 · L2 · California ISO, FERC Oversight, and Enron-Related Matters
- 2684 · L2 · Dabhol Power Dispute: DPC, MSEB and Lenders
- 90 · L1 · Enron Western Energy Regulatory Affairs Network
- 1415 · L2 · PG&E Bankruptcy, Reorganization, and Energy-Market Disputes
- 371 · L1 · ENBRAS, Energia Ltd, and Share Pledge
- 2463 · L2 · PJM, Enron, and Northeast Electricity-Market Governance
- 942 · L2 · Steve Walton, Christi Nicolay, and Enron Energy Policy

## Q42 · 캘리포니아 전력위기

*추세 (포괄) · 응답 · 147초 · 읽은 보고서 4,018개 · 묶음 275개 · 점수 붙은 핵심 문장 872개*

**질문**

> 캘리포니아 전력위기는 2001년 동안 어떻게 전개됐나?

**응답**

> 2001년 캘리포니아 전력위기의 전체 월별 연표나 위기의 최종 해결 과정을 자료만으로 완전히 재구성하기는 어렵다. 다만 기록상 위기는 전력 부족과 도매가격 급등, 유틸리티의 재정난이 맞물리면서 전개됐다. 요금 동결로 전력회사들이 급등한 구매비용을 고객에게 즉시 전가하기 어려웠고, 공급업체들도 신용이 불안한 회사들에 전력을 외상으로 공급하기를 꺼렸다. 천연가스 가격 상승도 전력가격 급등에 기여한 요인으로 언급된다. [Data: Reports (1773, 1777, 1784, 1839, 268)]
>
> 2001년 1월에는 공급 불안과 정전 위험에 대응해 주정부가 전력 조달에 직접 나섰다. 1월 17일 비상사태 선포 뒤 수자원부(DWR)가 유틸리티 고객을 위해 전력을 구매하기 시작했으며, 현물시장 조달과 장기 계약을 병행했다. 기록에 따라 구매액은 1월 17일부터 3월 11일까지 27억 달러, 5월 말까지 72억 달러로 집계되며, 다른 자료에는 주정부 구매 총액 104억 달러가 나온다. 기간과 집계 기준이 다를 수 있으므로 이 수치를 동일한 시점의 총액으로 보기는 어렵다. [Data: Reports (266, 1701, 1681, 1680, 1616, +more)]
>
> 2월 6일 주지사 측은 5,000MW 규모의 전력 계약을 발표했다. 그러나 봄에도 재정 부담은 계속됐다. 한 추산은 3월 31일까지 에너지 관련 부족액을 32억 달러로 보았고, 4월 말까지 35억 달러가 필요할 수 있다고 했다. 단기 조달을 임시방편으로 활용하고 장기 계약을 추진하는 방안 등이 논의됐지만, 일부 기록은 이를 제안으로만 다루며 실제 집행 여부를 확인해 주지 않는다. [Data: Reports (1828, 88, 924)]
>
> 공급 압박은 정전과 파산 위험으로도 나타났다. 3월 21일자 보도 전 며칠간 정전이 발생했고, CAISO는 대체에너지 발전업체의 발전량 약 3,000MW 감소가 정전에 기여했다고 밝혔다. 여름을 앞두고 공급 부족과 순환정전 가능성도 우려됐다. PG&E는 4월 6일 Chapter 11 파산보호를 신청했으며, 기록은 수십억 달러의 미지급 도매 전력대금과 구매 부채를 배경으로 언급한다. 이는 자료에 제시된 맥락이며, 책임 소재에 대한 공식 판단은 아니다. [Data: Reports (1785, 1856, 1798, 1439)]
>
> 여름에도 수급 불안이 이어졌다. 7월 4일 캘리포니아는 예비전력이 위험할 정도로 낮아 순환정전 직전까지 갔다고 기록돼 있으며, 당시 에너지부 장관은 순환정전이 20~200시간 발생할 수 있다고 전망했다. 7월에는 전력 구매 비용을 충당하기 위해 최대 134억 달러 규모의 채권을 발행하고 고객이 15년에 걸쳐 상환하는 계획도 추진됐다. [Data: Reports (3037, 280, 1900)]
>
> 이 자료는 위기의 원인과 대응의 일부는 보여주지만, 연중 전력가격·공급 상황의 변화, 정책 조치의 전체 순서와 결과, 위기가 언제 어떻게 종결됐는지를 연속적으로 설명하지는 않는다. [Data: Reports (2444, 3059, 1549, 912, 816)]

**응답이 인용한 보고서** (목록 일부 생략: +more)

- 1773 · L2 · Davis Administration and California’s Power Crisis
- 1777 · L2 · PG&E, California’s Energy Crisis, and Chapter 11 Reorganization
- 1784 · L2 · PG&E, California’s Power Crisis, and Grid Intervention
- 1839 · L2 · Powerex, BC Hydro, and California Electricity Trading
- 268 · L1 · California DWR Power Procurement and Enron
- 266 · L1 · Enron and California’s Electricity Crisis
- 1701 · L2 · Gray Davis and California’s Electricity Crisis
- 1681 · L2 · California DWR Power Procurement and Enron Deal Discussions
- 1680 · L2 · California Power Purchases and Long-Term Supply Negotiations
- 1616 · L2 · California Power Crisis, State Purchases, and Market Response
- 1828 · L2 · Governor Gray Davis and California’s Energy Crisis
- 88 · L1 · Enron’s California Energy Policy Network
- 924 · L2 · California Energy Shortfall and Procurement Plans
- 1785 · L2 · California’s 2001 Electricity Crisis: PG&E, Edison, and Power Producers
- 1856 · L2 · California Energy Commission and Summer 2001 Supply Planning
- 1798 · L2 · California Electricity Crisis, CAISO and Supplier Disputes
- 1439 · L2 · PG&E Bankruptcy, Creditors, and California Restructuring
- 3037 · L2 · Spencer Abraham, DOE, and the California Electricity Crisis
- 280 · L1 · Western Power Trading Forum, Gary Ackerman, and California’s Electricity Crisis
- 1900 · L2 · California Utilities and the Electricity Crisis
- 2444 · L2 · Cal ISO, FERC Congestion Management, and Order 888
- 3059 · L2 · Democratic Senate Influence, Jeffords, and Energy Policy
- 1549 · L2 · Rate Stabilization Proceeding and PX Credit Dispute
- 912 · L2 · AReM and California Direct Access Proceedings
- 816 · L2 · Commissioner, Complaint, and Alleged Pool-Fixing Attempt

## Q43 · 연방 전력시장 개편

*추세 (포괄) · 응답 · 85초 · 읽은 보고서 1,459개 · 묶음 125개 · 점수 붙은 핵심 문장 590개*

**질문**

> 연방 차원의 전력시장 개편은 2001년 동안 어떻게 진행됐나?

**응답**

> ### 개요
>
> 2001년 연방 차원의 전력시장 개편은 하나의 포괄적 법률이나 확정된 전국 시행 일정에 따라 완결된 개혁이라기보다, 서부 전력위기 대응과 FERC의 시장 규제, 지역송전기구(RTO) 추진, 의회의 입법 논의가 병행된 과정이었다. 제공된 기록만으로는 그해 연방 차원의 종합 개편안이 최종 채택·시행됐는지, 또는 전체 진행 일정을 재구성할 수 없다. [Data: Reports (2302, 1792, 3236, 176, 1006, +more)]
>
> ### 서부 전력위기와 가격·시장 개입
>
> 가장 즉각적인 조치는 캘리포니아와 서부 도매전력시장에 대한 FERC의 가격 완화 및 시장감시였다. FERC는 4월 25~26일 캘리포니아 시장의 선제적 완화·감시 계획을 마련했고, 시행은 5월 29일로 예정됐다. 이후 조치는 서부 전역과 더 넓은 시간대의 거래로 확대됐으며, 6월 18~19일의 조치에는 서부 시장의 가격 제한이 포함됐다. 한 기록은 최대 가격을 MWh당 91.87달러로 제시하고, 별도 명령은 환급 검토에 쓰이는 MWh당 150달러 기준을 설정했다고 설명한다. 가격 제한을 넘는 거래가 보고되기도 했지만, 기록에는 그 원인이나 위법성에 대한 최종 판단이 없다. [Data: Reports (2423, 2407, 2529, 2623, +more)]
>
> FERC는 가격 완화와 함께 발전기 입찰·시장감시, 정전 보고, 환급 및 장기 전력계약 전환 등을 다뤘다. 캘리포니아 ISO의 시장안정화 계획을 거부하거나 시장 구조 조정을 지시한 조치도 기록돼 있으며, 12월 명령에는 언더스케줄링 페널티가 포함됐다. 다만 이러한 개별 조치의 시행 성과나 최종 효과까지 자료가 확인해 주지는 않는다. [Data: Reports (243, 1474, 2581, 401, 2459, +more)]
>
> 연방정부의 위기 대응은 시장 규제에만 한정되지 않았다. DOE는 공급업체에 캘리포니아로 전력과 천연가스를 공급하도록 하는 긴급명령을 내렸지만, 명령은 예정된 만료 시점에 연장되지 않았다. [Data: Reports (488, 3040)]
>
> ### 송전망과 RTO 구상
>
> 장기적인 시장구조 논의의 중심에는 FERC의 Order No. 2000에 따른 RTO 추진이 있었다. 관련 전력회사와 기관의 송전 자산을 지역 단위로 조정·운영하려는 구상이었고, FERC는 캘리포니아 ISO와 두 유틸리티에 RTO 관련 제출을 요구하는 등 개별 절차를 진행했다. RTO의 설계, 권한, 송전요금 표준화, 혼잡 관리와 주 규제기관의 참여를 두고 논의가 이어졌으며, 주 규제기관들은 협의 부족과 경제적 위험을 우려했다. [Data: Reports (2490, 2581, 396, 2431, 2813, +more)]
>
> 각 지역의 제안이 모두 수용된 것은 아니다. FERC는 SPP와 Entergy의 공동 RTO 제안을 요건을 충족하지 못한다며 기각했다. MISO는 10월 2일 RTO 구성을 위한 관세 제출을 시작했고 10월 15일 출범이 언급됐지만, 실제 출범 여부는 기록으로 확인되지 않는다. [Data: Reports (2383, 2487)]
>
> ### 의회 논의와 남은 쟁점
>
> 의회에서는 전력 신뢰도 기준, FERC의 권한, 가격상한, 송전망 연계, PUHCA 폐지와 PURPA 개정 등을 포함한 에너지 법안이 논의됐다. 하원이 H.R. 4를 수정안과 함께 240 대 189로 통과시킨 기록은 있지만, 제공된 자료는 이를 포함한 논의가 최종 연방법으로 제정됐는지 보여주지 않는다. 신뢰도 입법안과 비용기반 가격상한안 등도 제안·검토 단계로 나타난다. [Data: Reports (479, 2966, 2999, 2832, 2404, +more)]
>
> 전력시장 관할은 연방과 주 사이에 나뉘어 있었다. FERC는 도매 판매·요금과 주간 송전을 다뤘지만 소매 판매 등은 주 규제 영역과 맞물렸고, RTO 추진에서도 주정부의 의견 반영과 권한 문제가 논쟁이 됐다. FTC는 소매 경쟁, 도매시장과 RTO 정책을 검토했지만, 자료에는 그 분석이 구체적인 최종 정책으로 이어졌다는 내용은 없다. [Data: Reports (383, 396, 3104, 501)]
>
> 따라서 2001년의 개편은 **위기 대응을 위한 가격·시장 개입과 지역 송전시장 재편 추진, 입법 검토가 동시에 진행된 과정**으로 요약할 수 있다. 그러나 이 흐름들이 하나의 전국적 개편으로 통합·완료됐다는 근거는 제공된 자료에 없다. [Data: Reports (2469, 2807, 3044, 1772, 2402, +more)]

**응답이 인용한 보고서** (목록 일부 생략: +more)

- 2302 · L2 · Nevada Power Emergency and Public Utilities Commission
- 1792 · L2 · Path 15 and California Transmission Expansion
- 3236 · L2 · El Paso Merchant and California Pipeline Capacity
- 176 · L1 · Enron–Dynegy Merger and Energy Trading Community
- 1006 · L2 · Enron Regulatory and Energy-Market Network
- 2423 · L2 · Western Electricity Crisis and FERC Price Controls
- 2407 · L2 · FERC Electricity Policy: Tauzin, Brownell, and Regional Markets
- 2529 · L2 · FERC, CAISO, and U.S. Energy Market Oversight
- 2623 · L2 · FERC, Judge Wagner, and Western Electricity Refund Proceedings
- 243 · L1 · California Electricity Policy, the State, and Market Oversight
- 1474 · L2 · FERC California Market Mitigation and SRAC Gas Pricing
- 2581 · L2 · California Power Generation and Market Orders
- 401 · L1 · California ISO, FERC, and California Electricity Markets
- 2459 · L2 · FERC December 15 and Underscheduling Orders
- 488 · L1 · U.S. Department of Energy, Spencer Abraham, and California’s Energy Crisis
- 3040 · L2 · U.S. Department of Energy and California Energy Orders
- 2490 · L2 · Regional Transmission Organizations and FERC Policy
- 396 · L1 · FERC, RTO Policy, and Electricity Market Oversight
- 2431 · L2 · FERC RTO Advocacy, Governors, and the WGA Conference
- 2813 · L2 · Regional Transmission Organizations and Western Power Markets
- 2383 · L2 · FERC Review of SPP, Entergy, and Southern Company RTO Proposals
- 2487 · L2 · MISO, Enron, and Midwest RTO Market Development
- 479 · L1 · Congress, Electricity Policy, and Legislative Advocacy
- 2966 · L2 · Tom DeLay and the Electricity Legislation Effort
- 2999 · L2 · U.S. House Energy Policy and Drilling Votes
- 2832 · L2 · NERC Reliability Standards and Governance
- 2404 · L2 · House Democrats, Richard Gephardt, and Western Electricity Price Caps
- 383 · L1 · FERC, the California Energy Crisis, and Enron
- 3104 · L2 · Federal Trade Commission and Electricity Restructuring
- 501 · L1 · FTC Electricity Competition and Restructuring
- 2469 · L2 · FERC Market Monitoring Session and Consumer Advocacy
- 2807 · L2 · GISB, Rae McQuade, and Energy Standards Coordination
- 3044 · L2 · U.S. Supreme Court, EPA Air-Quality Rules, and Related Cases
- 1772 · L2 · FERC Refund Proceedings and California Power Records
- 2402 · L2 · June 19 Price-Mitigation Order and Retroactive Refunds

## Q44 · 재무 위기에서 파산까지

*추세 (포괄) · 응답 · 86초 · 읽은 보고서 2,196개 · 묶음 175개 · 점수 붙은 핵심 문장 334개*

**질문**

> 엔론은 2001년 동안 어떻게 파산에 이르렀나?

**응답**

> 제공된 자료만으로는 엔론이 2001년에 파산에 이른 전체 경로나 파산의 직접 원인을 확정할 수 없습니다. 특히 엔론 본사의 파산 신청 시점과 절차, 부채·현금흐름 악화의 전 과정은 제시되어 있지 않습니다. 따라서 아래 내용은 파산의 확정된 원인이라기보다 당시 누적된 압박과 위험 신호로 보는 것이 적절합니다. [Data: Reports (3, 3605, 2298, 1017, +more)]
>
> 2001년 초부터 투자자 신뢰가 약해지는 조짐이 있었습니다. 3월 주가 하락에 대응해 회사가 긴급 투자자 전화회의를 열었고, 경영진은 유동성·자금 조달·파트너십 재정에 관한 질문을 받았습니다. [Data: Reports (380)] 이후 재무보고와 파트너십 거래에 관한 우려가 커졌습니다. 엔론은 과거 실적을 재작성해 기존에 보고한 이익을 5억 달러 넘게 줄였고, LJM 등 파트너십 거래를 둘러싼 이해상충 우려와 공시 문제가 조사 대상이 됐습니다. 관련 거래와 정리 과정에는 주주자본 12억 달러 감소가 연결됐지만, 자료만으로 위법성이나 거래의 전체 회계적 인과관계를 확정할 수는 없습니다. [Data: Reports (2195, 139, 9, 347, 351, +more)]
>
> 가을에는 재무 압박과 시장 불신이 더 뚜렷해졌습니다. 엔론은 3분기에 10억 1,000만 달러의 비용과 6억 1,800만 달러의 손실을 보고했으며, 관련 공개 뒤 주가가 큰 폭으로 하락했다는 기록이 있습니다. SEC는 재무 관행과 오프밸런스 거래 등을 조사했습니다. 자료는 조사 소식이 주가 하락을 가속하는 데 연결됐다고 설명하지만, 조사 자체가 주가 하락의 유일한 원인이었다거나 최종 조사 결과가 무엇인지는 확인해 주지 않습니다. [Data: Reports (348, 347, 2188, 2208, 364, +more)]
>
> 신용등급 하락도 유동성 부담을 키울 수 있었습니다. 무디스는 엔론의 장기채 등급을 낮췄고, 회사는 추가 강등 시 39억 달러의 부채 상환 요구가 발생할 수 있다고 경고했습니다. 은행 한도를 대부분 인출하고 기업어음을 상환한 뒤 운영에 쓸 현금이 약 10억 달러 남았다는 기록도 있습니다. 다만 등급 강등에 따른 잠재적 상환 요구가 실제로 전액 발생했는지, 이런 압박이 파산에 미친 정도는 자료에 제시되어 있지 않습니다. [Data: Reports (2207, 348, 347, 2188, 364, +more)]
>
> 자료에는 Dynegy와 현금 지원 또는 합병 가능성을 논의한 정황도 있지만, 거래가 완료됐다고 확인되지는 않습니다. 12월에는 일부 계열사의 파산 신청이 보고되어 있으나, 이를 엔론 본사의 신청과 동일시할 수는 없습니다. 결국 자료가 뒷받침하는 것은 재무보고 문제, 투자자 신뢰 저하, 신용·유동성 압박과 사업상 문제들이 겹쳤다는 점이며, 이것들이 파산을 직접 초래한 순서와 상대적 기여도는 확인할 수 없습니다. [Data: Reports (413, 36, 355, 3455, 360)]

**응답이 인용한 보고서** (목록 일부 생략: +more)

- 3 · L0 · Enron Energy Markets, Regulation, and Environmental Strategy
- 3605 · L2 · Enron Broadband Services (EBS)
- 2298 · L2 · Enron Facility and Pipeline Subsidiary Downgrade
- 1017 · L2 · Enron SEC Information Request
- 380 · L1 · Enron Investor Call, Kenneth Lay, and Jeff Skilling
- 2195 · L2 · Enron Corp.: Energy Markets, Oversight, and Financial Crisis
- 139 · L1 · Enron Financial Restatement: JEDI, Chewco, and LJM
- 9 · L0 · Enron, Andrew Fastow, and the 2001 Financial Crisis
- 347 · L1 · Enron Corporation: Financial Distress, Partnerships, and Oversight
- 351 · L1 · SEC Oversight of Enron, Arthur Andersen, and Corporate Accounting
- 348 · L1 · Enron Corp. and Its Energy-Market Network
- 2188 · L2 · Enron Corporation: Financial, Operational, and Regulatory Community
- 2208 · L2 · Enron Financial Crisis and Dynegy Merger
- 364 · L1 · Enron, Andrew S. Fastow, and the Financial Crisis
- 2207 · L2 · Moody’s and Enron Credit-Rating Community
- 413 · L1 · Enron Corp., Enron Credit, and Dabhol
- 36 · L0 · Enron-Affiliated Bankruptcy Filings and Name Correction
- 355 · L1 · Andrew Fastow, Enron Partnerships, and Wall Street Journal Coverage
- 3455 · L2 · Jeff Skilling and Enron’s Executive Network
- 360 · L1 · Enron Pipeline Subsidiaries and Fitch Ratings

## Q45 · 기후·대기 규제 논의

*추세 (포괄) · 응답 · 64초 · 읽은 보고서 1,112개 · 묶음 100개 · 점수 붙은 핵심 문장 332개*

**질문**

> 기후·대기 규제를 둘러싼 논의는 2001년 동안 어떻게 전개됐나?

**응답**

> 자료만으로는 2001년 한 해의 기후·대기 규제 논의를 완전한 연표로 재구성하기 어렵습니다. 다만 기록에는 몇 가지 흐름이 확인됩니다. 대기오염 규제에서는 전력 공급 부족에 대응해 규제를 조정하려는 움직임과 배출을 관리·감축하려는 정책이 함께 나타났고, 기후정책은 국제 협상과 정부·기업의 검토 및 의견 교환을 통해 논의됐습니다. 이는 논의와 제안의 흐름을 보여주지만, 모든 조치의 최종 결과나 환경적 효과를 입증하지는 않습니다.
>
> 연초에는 전력 공급 대응과 대기 규제의 조정이 두드러졌습니다. 워싱턴주는 1~3월 임시 발전기 설치·운영 요건을 한시적으로 완화했지만, 배출 상쇄를 확보했거나 확보 계획을 세웠다는 내용을 제출하도록 했습니다 [Data: Reports (3769)]. 캘리포니아에서는 2월 9일 주지사 행정명령이 발전소의 입지·출력과 배출 규정을 함께 다뤘습니다. 일부 배출 한도와 완화 요건을 조정하고, 여름철 피크 수요 대응을 위한 발전 용량에 배출저감 크레딧을 제공하는 내용도 포함됐습니다 [Data: Reports (1832, 278)]. 이후 6월에도 정전 방지와 전력 공급 확대를 위해 일부 발전소의 배출 제한을 완화하는 조치가 이어졌습니다. 이는 공급 안정성과 대기질 보호 사이의 절충이었으며, 실제 배출량이나 건강 영향의 변화는 자료에 제시되지 않습니다 [Data: Reports (470)].
>
> 봄과 여름에는 대기 규제의 개편·집행을 둘러싼 논의가 이어졌습니다. SCAQMD는 5월 11일 RECLAIM 개정을 승인해 배출권 시장 안정화와 완화·상쇄 수단 등을 다뤘습니다 [Data: Reports (62, 2919)]. 연방 차원에서는 EPA가 New Source Review(NSR)를 검토하고 공청회와 이해관계자 회의를 진행했으며, 8월 17일까지 대통령에게 보고서를 제출할 예정이었습니다. 발전업계는 NSR이 신규 발전 개발에 미칠 영향을 제기했고, 다오염물질 규제 대안도 논의됐습니다 [Data: Reports (485, 3027, 15)]. 발전소 NSR 집행 소송과 규정 변경 로비도 병행됐지만, 자료는 예상된 검토·결정의 최종 결과를 확인해주지 않습니다 [Data: Reports (1374, 229)]. 캘리포니아 전력위기에서는 청정공기 규제가 전력 부족의 원인인지 논쟁이 있었으나, 규제가 정전 위협을 초래했다고 입증된 것은 아닙니다 [Data: Reports (278, 1833)].
>
> 기후정책 논의는 구체적인 국내 온실가스 규제의 시행보다는 국제 협상, 정치적 소통, 기업의 정책 검토에 집중됐습니다. 덴마크 의회는 5월 29일 교토의정서의 EU 공동 비준 절차에 참여하는 결의안을 승인했고, COP-7은 10월 말 모로코에서 열릴 예정이었습니다. 자료에는 이후 협상 결과나 이행 효과가 충분히 제시되어 있지 않습니다 [Data: Reports (2717, 2984)]. 미국에서는 부시 행정부의 CO₂ 정책과 다오염물질 접근이 논의됐습니다. Enron은 NOx·SO₂·수은 배출 규제와 NSR 변경을 검토하고 자사의 방안을 정책에 반영하려 했지만, 의무적 CO₂ 상한은 지지하지 않았습니다. 이는 정책 제안과 기업 대응을 보여줄 뿐, 제안의 채택이나 시행을 뜻하지 않습니다 [Data: Reports (3033, 3027, 15, 1192, +more)]. Enron 내부의 배출전략 회의와 Greenpeace와의 서신 교환에서도 기후정책과 규제 대응이 다뤄졌습니다 [Data: Reports (1192, 173, 2178)].
>
> 가을에는 지역 배출권 제도에 보다 구체적인 진전이 있었습니다. 온타리오주는 10월 24일 NOx 배출 상한·할당량·크레딧 거래를 결합한 최종 규정을 발표했습니다. 그해 10월 초에는 규정안에 대한 업계 의견 제출도 진행됐습니다 [Data: Reports (729, 3967)]. 종합하면 2001년의 논의는 대기질 보호와 배출 감축을 위한 규제·시장 개편, 전력 공급을 위해 일부 요건을 완화하려는 조치, 그리고 기후정책에 대한 국제·정치·기업 차원의 검토가 병행된 양상이었습니다. 자료만으로는 이를 하나의 연속된 정책 과정으로 묶거나 기후 규제의 구체적인 시행·성과를 단정할 수 없습니다.

**응답이 인용한 보고서** (목록 일부 생략: +more)

- 3769 · L2 · Washington Energy Supply Orders and Governor Gary Locke
- 1832 · L2 · California 2001 Electricity and Emissions Orders
- 278 · L1 · California Energy Crisis and Governor Davis’s Response
- 470 · L1 · Gray Davis Power-Plant Pollution Order and County Air Districts
- 62 · L0 · SCAQMD RECLAIM Program and Emissions-Credit Reforms
- 2919 · L2 · Gray Davis Power Plant Pollution Order
- 485 · L1 · Enron, Jeff Keeler, and Multipollutant Policy
- 3027 · L2 · EPA, New Source Review, and Enron
- 15 · L0 · Enron, Federal Energy Policy, and California
- 1374 · L2 · New Source Review Enforcement and Reform
- 229 · L1 · DOJ, New Source Review, and the ORR–EWS Investigation
- 1833 · L2 · California Air Resources Board, Power Shortages, and Energy Policy
- 2717 · L2 · Denmark, Wind Energy, and Kyoto Policy
- 2984 · L2 · COP-7, Morocco, and U.S. State Department
- 3033 · L2 · Enron and the Clean Power Group Multipollutant Initiative
- 1192 · L2 · Enron Environmental Strategies and Lisa Jacobson
- 173 · L1 · Enron Corporate Responsibility, HR, and Stakeholder Network
- 2178 · L2 · Jeffrey Keeler and Enron Environmental Strategy
- 729 · L1 · Ontario Electricity: Hydro One, OPG and Government Reform
- 3967 · L2 · Ontario Electricity Market Opening and Enron Advocacy

