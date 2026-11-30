# 질문 응답 기록

- 실행: 2026-11-30T21:21:35+09:00 (갱신 2026-11-30T21:44:19+09:00)
- 설정: 층 2 · 동적 선택 끔 · 응답 형식 Multiple Paragraphs · 공통 지시문 + 유형별 지시문 + 질문 전송 · 모델 gpt-6-luna
- 맵리듀스 작업: Map 지시문 `prompts/global_search_map_system_prompt_mr.txt` · 묶음 글의 엔티티·관계 인용 지움 (docs/mapreduce.md)
- 진행: 28 / 28문항 기록 (응답 25, 답 없음 3)
- 추정 사용량: 입력 77,410,928 · 출력 416,425 토큰 ≈ $8.41 (map 단계 토큰 × 캐시 없는 단가 기준 추정이라 캐시가 적용되면 실제는 더 낮다. 정확한 금액은 OpenAI 콘솔)
- 응답의 `[Data: Reports (n)]`에서 n은 커뮤니티 보고서 번호다 (community_reports.parquet의 community 열).

| ID | 주제 | 상태 | 인용 보고서 수 |
|---|---|---|---|
| Q01 | 발전 프로젝트의 설비용량 | 응답 | 4 |
| Q03 | 캘리포니아 전력 환급 논의 금액 | 응답 | 10 |
| Q04 | 캘리포니아 천연가스 수송 계획 | 응답 | 5 |
| Q05 | 캘리포니아 전력 부족 전망 | 답 없음(정형 문장) | 0 |
| Q06 | 캘리포니아 발전소 건설 인센티브 | 답 없음(정형 문장) | 0 |
| Q07 | 다볼 발전회사 지분 | 응답 | 3 |
| Q08 | 미국 지역 송전기구의 최대부하 | 답 없음(정형 문장) | 0 |
| Q09 | 텍사스 전력시장 합병 검토 | 응답 | 4 |
| Q11 | 직접구매 중단 기준일 | 응답 | 8 |
| Q12 | DWR 장기계약 비용 | 응답 | 2 |
| Q13 | PG&E 채권 신고와 재편안 | 응답 | 5 |
| Q14 | 미 동남부 송전기구 조정 | 응답 | 12 |
| Q15 | 9월 출장 직원 귀가 지원 | 응답 | 1 |
| Q16 | 미국 발전소 다중오염물질 규제안 | 응답 | 3 |
| Q17 | 다이너지 합병 발표의 투자 계획 | 응답 | 8 |
| Q18 | 거래상대방 담보 | 응답 | 5 |
| Q19 | 12월 추가 파산 신청 법인 | 응답 | 1 |
| Q20 | 다볼 미지급금과 지급보증 | 응답 | 7 |
| Q21 | 직접구매 중단과 기존 계약 검증 | 응답 | 10 |
| Q22 | DWR 계약 비용과 소비자 요금 | 응답 | 11 |
| Q23 | PG&E 파산 절차와 사업 분리 | 응답 | 4 |
| Q24 | 캘리포니아 도매전력 환급 절차 | 응답 | 11 |
| Q25 | 미 동북부 지역 송전기구 통합 | 응답 | 10 |
| Q26 | SEC 조사 대응과 정보 공개 | 응답 | 10 |
| Q27 | 퇴직급여 검토와 인력 감축 후 지원 | 응답 | 6 |
| Q28 | NEPOOL 재무보증과 선납 협상 | 응답 | 3 |
| Q29 | 교토의정서 이행과 배출권거래 | 응답 | 7 |
| Q30 | 다볼 발전사업 협상 | 응답 | 11 |

## Q01 · 발전 프로젝트의 설비용량

*상위 몇 개 · 응답 · 43초 · 읽은 보고서 4,036개 · 묶음 276개 · 점수 붙은 핵심 문장 8개*

**질문**

> 10월 Project Phoenix 발전사업 검토와 같은 달 거래 심사(underwriters) 회의에 나온 신규 거래 요약들을 비교할 때, 설비용량이 가장 큰 발전사업 세 곳은 어디인가? 사업명과 MW를 적고 동률을 표시하라.

**응답**

> ## 확인 가능한 내용과 한계
>
> 보고서 734에는 설비용량 순으로 FPL/Kelley 복합화력발전사업(1,080 MW), NRG Gila Bend 복합화력발전사업(800 MW), FPL/Anderson 복합화력발전사업(540 MW)이 제시되어 있으며, 이 세 사업 사이에는 동률이 없습니다. 다만 Anderson만 2001년 10월 31일까지 검토 정보가 요청된 Project Phoenix 사업 중 하나라고 명시되어 있습니다. [Data: Reports (734)]
>
> 이 목록을 **10월 Project Phoenix 검토와 같은 달 underwriters 회의의 신규 거래를 합친 비교 결과**라고 확정할 근거는 부족합니다. 회의 거래로 확인된 사업은 자료마다 Columbia(290 MW)와 Allegheny/La Paz(1,080 MW)로 다르게 제시되고, 다른 신규 거래의 사업명·용량이나 두 자료 간 비교 근거도 충분하지 않습니다. [Data: Reports (907, 3926, 4008)]
>
> 따라서 보고서 734의 세 사업은 별도 자료에서 확인되는 상위 용량 목록으로는 제시할 수 있지만, 질문에서 지정한 두 자료를 기준으로 한 **상위 세 곳과 순위는 확정할 수 없습니다**. [Data: Reports (734, 907, 3926, 4008)]

**응답이 인용한 보고서**

- 734 · L1 · NRG, FPL, and Regional Power Projects
- 907 · L2 · Columbia Deal, Jake Thomas, and Tariff Discussions
- 3926 · L2 · Steve Montovano and Enron’s Eastern Seaboard Operations
- 4008 · L2 · Kelley AB2x42 and FPL/Kelley Plant

## Q03 · 캘리포니아 전력 환급 논의 금액

*상위 몇 개 · 응답 · 64초 · 읽은 보고서 4,036개 · 묶음 276개 · 점수 붙은 핵심 문장 43개*

**질문**

> 7월 CAISO의 캘리포니아 전력 환급 추정 하향 보도에서 주정부 주장, CAISO가 FERC에 제출한 수정 추정, FERC 행정판사 전망, 전력공급자 합의 제안의 금액을 비교하라. 금액이 큰 세 항목의 주체·금액·성격을 밝혀라.

**응답**

> 제공된 자료로는 **요청한 네 금액 가운데 세 항목을 큰 순서로 확정할 수 없습니다.** 확인되는 주정부 환급 주장은 대체로 **89억 달러(약 90억 달러)**로 기록되어 있지만, 한 보고서는 **98억 달러**로 적고 있어 자료 간 수치도 일치하지 않습니다. 어느 경우든 이는 주정부가 요구한 금액이지 확정된 환급액은 아닙니다. [Data: Reports (1632, 2401, 79, 1635, 2405)]
>
> 전력공급자들이 제시한 합의 제안액은 **7억 1,610만 달러**입니다. 이는 협상 제안액이며 확정·지급된 금액이 아니고, 2001년 7월 9일 협상은 합의 없이 끝난 것으로 보고됩니다. [Data: Reports (2401, 382, 2757)]
>
> 반면 **CAISO가 FERC에 제출한 수정 추정액**과 **FERC 행정판사의 전망액**은 제공된 보고서에서 확인되지 않아, 이 둘을 포함한 상위 세 항목을 순위화할 수 없습니다. 별도로 언급된 약 62억~63억 달러의 시장가격 초과 추정치는 초과청구액이나 환급액과 동일한 수치라고 확인되지 않으므로 해당 비교에 포함할 수 없습니다. [Data: Reports (382, 1753, 1772, 1403, 2401)]

**응답이 인용한 보고서**

- 1632 · L2 · California Energy-Crisis Power Procurement and Financing
- 2401 · L2 · California Power Refund Settlement Talks
- 79 · L0 · California Generator Refund Hearings
- 1635 · L2 · California Power-Market Refunds and Federal Oversight
- 2405 · L2 · California Power Refund Proceeding and Curtis Wagner
- 382 · L1 · California Power Refunds and FERC Market Proceedings
- 2757 · L2 · Enron Settlement Process and Supplier Offer
- 1753 · L2 · California Power Refund and PG&E Negotiations
- 1772 · L2 · FERC Refund Proceedings and California Power Records
- 1403 · L2 · ISO, Enron, and California Electricity-Market Oversight

## Q04 · 캘리포니아 천연가스 수송 계획

*상위 몇 개 · 응답 · 50초 · 읽은 보고서 4,036개 · 묶음 276개 · 점수 붙은 핵심 문장 43개*

**질문**

> 3월 말 엔론이 지지한 Kern River·El Paso 긴급 증설안과 6월 Kramer Junction 보도에 제시된 증설 용량 또는 확정 인도 용량을 비교하라. 큰 세 항목을 일일 백만 입방피트(MMcf/d)로 환산하고 시설별로 어떤 계획인지 적어라.

**응답**

> ### 비교 가능한 수치와 한계
>
> 제공된 보고서만으로는 질문에 지정된 3월 말 엔론 지지 긴급 증설안과 6월 Kramer Junction 보도의 용량을 동일 기준으로 확정해 큰 세 항목의 순위를 매길 수 없습니다. 일부 수치는 확인되지만, 보고서가 해당 날짜·사건과의 연결이나 용량의 기준을 모두 확인해 주지는 않습니다.
>
> 확인되는 증설 제안은 El Paso 남부 시스템의 약 **230 MMcf/d**와 Kern River의 **135 MMcf/d**입니다. El Paso 수치는 제안된 증설량이며, Kern River 수치도 임시 압축기 설치를 통한 제안 용량으로 허가·규제 절차를 전제로 합니다. 보고서만으로는 두 수치가 각각 질문의 3월 말 계획과 일치하는지, 또는 엔론이 해당 계획을 지지했는지 확정할 수 없습니다. [Data: Reports (3204, 3198, 3161, 517)]
>
> Kramer Junction과 관련해서는 계량소가 **최대 500 MMcf/d**의 우선 확정 인도 용량을 제안했다는 보고가 있습니다. 이는 제안된 상한이지 실제 확정·가동 용량으로 확인된 값은 아닙니다. 같은 자료에는 신규 인수 지점의 제안 용량 **200 MMcf/d**도 별도로 나옵니다. 또 다른 보고서는 ENA에 배정된 약 **3,700 Dth/d**를 언급하는데, 이를 1 Dth≈1 Mcf로 근사하면 약 **3.7 MMcf/d**입니다. 이는 증설 총량이 아니라 배정된 일일 용량입니다. [Data: Reports (3172, 517)]
>
> 따라서 이 수치들을 한 순위표로 제시하면 제안 용량, 인수 지점 용량, 최대 확정 인도 용량, 개별 배정량을 섞게 됩니다. 특히 500 MMcf/d는 제안 상한이고 3.7 MMcf/d는 개별 배정량이므로, 요청한 자료에서 비교 가능한 ‘큰 세 항목’이라고 단정할 근거가 부족합니다. [Data: Reports (3172, 517, 3204, 3161)]

**응답이 인용한 보고서**

- 3204 · L2 · El Paso Expansion Proposal and Summer System Testing
- 3198 · L2 · El Paso and California Gas Market Proceedings
- 3161 · L2 · Kern River Pipeline Expansion and SoCal Gas Rights
- 517 · L1 · Kern River Pipeline Expansions and Capacity Rights
- 3172 · L2 · Kern River Gas Transmission Expansion Network

## Q05 · 캘리포니아 전력 부족 전망

*상위 몇 개 · 답 없음(정형 문장) · 32초 · 읽은 보고서 4,036개 · 묶음 276개 · 점수 붙은 핵심 문장 0개*

**질문**

> 2월 말 보도에 인용된 캘리포니아 계통운영기관의 5~8월 전망에서 전력 부족량이 가장 큰 세 달은 언제인가? 기본 전망을 기준으로 각 달의 부족량을 MW로 적어라.

**응답**

> I am sorry but I am unable to answer this question given the provided data.

## Q06 · 캘리포니아 발전소 건설 인센티브

*상위 몇 개 · 답 없음(정형 문장) · 32초 · 읽은 보고서 4,036개 · 묶음 276개 · 점수 붙은 핵심 문장 0개*

**질문**

> 캘리포니아 행정명령 D-32-01의 발전소 건설 인센티브를 가동 개시일과 평균 출력 구간별로 비교하라. 여섯 조합 중 MW당 지급 단가가 가장 높은 세 조합과 금액은 무엇인가?

**응답**

> I am sorry but I am unable to answer this question given the provided data.

## Q07 · 다볼 발전회사 지분

*상위 몇 개 · 응답 · 44초 · 읽은 보고서 4,036개 · 묶음 276개 · 점수 붙은 핵심 문장 19개*

**질문**

> 9월과 11월에 공유된 다볼 발전회사 관련 보도에 나타난 지분 구조에서 지분율이 가장 높은 주주 두 곳은 어디인가? 지분율과 함께 큰 순서대로 적어라.

**응답**

> 9월·11월에 공유된 보도에서는 확인 가능한 다볼 발전회사(DPC) 지분율로 GE의 10%만 제시되어 있습니다. 따라서 해당 보도만으로 지분율이 가장 높은 주주 두 곳을 큰 순서대로 확정할 수 없습니다. [Data: Reports (1682)]
>
> 다른 보고서에는 Enron 65%, Maharashtra 주 전력위원회(MSEB) 15%라는 지분율이 나와 있지만, 이 수치가 질문에서 지정한 9월·11월 보도에 포함된 것인지는 확인되지 않습니다. [Data: Reports (419, 418)]

**응답이 인용한 보고서**

- 1682 · L2 · Ron Nichols, Navigant Consulting, and Energy-Sector Links
- 419 · L1 · Enron–Dabhol Project and Maharashtra Payment Dispute
- 418 · L1 · Dabhol Power Project: Enron, DPC, and MSEB

## Q08 · 미국 지역 송전기구의 최대부하

*상위 몇 개 · 답 없음(정형 문장) · 25초 · 읽은 보고서 4,036개 · 묶음 276개 · 점수 붙은 핵심 문장 0개*

**질문**

> 10월 바턴의 지역 송전기구(RTO) 규모 기준을 검토할 때 작성한 최대부하 목록과 보충 목록을 비교하라. 값이 큰 세 권역과 각각의 MW는 얼마인가? 권역이 겹쳐도 합산하지 말고 목록에 표기된 값을 사용하라.

**응답**

> I am sorry but I am unable to answer this question given the provided data.

## Q09 · 텍사스 전력시장 합병 검토

*상위 몇 개 · 응답 · 36초 · 읽은 보고서 4,036개 · 묶음 276개 · 점수 붙은 핵심 문장 3개*

**질문**

> 11월 ‘Merger Analysis - ERCOT Market Share’ 이메일 대화에서 수치로 명시된 용량이 가장 큰 시설·연계선 두 곳은 어디인가? 각각의 MW를 적고, 그 수치가 계획 규모, 시설 전체 용량, 당시 엔론의 확보·통제 용량 중 무엇을 뜻하는지 설명하라.

**응답**

> 11월 ‘Merger Analysis - ERCOT Market Share’ 이메일 대화의 시설·연계선 목록과 용량이 제공된 보고서에 없어, 그 대화에서 용량이 가장 큰 두 곳이나 각 수치의 의미를 확정할 수 없습니다.
>
> 별도로 확인되는 수치들은 서로 다른 기준입니다. Comanche Peak 2는 발전기 한 기의 용량으로 1,150 MW라고 기재되어 있지만, 이메일 대화에 포함됐는지 또는 당시 엔론이 확보·통제한 용량인지는 확인되지 않습니다 [Data: Reports (688, 3920)]. 브라운즈빌 지역의 ERCOT–멕시코 HVDC 연계선은 계획 규모가 300 MW이며, 당시 대통령 허가 신청이 처리 중이었고 허가는 발급되지 않았습니다. 따라서 이는 계획 용량이지 엔론의 확보·통제 용량으로 확인된 값은 아닙니다 [Data: Reports (707)]. Ponderosa Pine Energy Partners Ltd의 263 MW는 ERCOT 시장의 엔론 관련 발전 자산 용량으로 설명되지만, 시설 전체 용량인지 엔론의 확보·통제 용량인지는 보고서만으로 판별할 수 없습니다 [Data: Reports (3842)].
>
> 이 수치들이 해당 이메일 대화의 항목인지, 같은 기준으로 비교할 수 있는지, 또는 대화 속 상위 두 곳인지 확인할 근거가 없으므로 요청한 두 시설·연계선과 순위는 제시할 수 없습니다.

**응답이 인용한 보고서**

- 688 · L1 · ERCOT and Texas Electricity Market Transition
- 3920 · L2 · Brownsville Energy Projects: ERCOT–Mexico Tie and Coal Development
- 707 · L1 · Mario Max Yzaguirre, Enron, and Brownsville Energy Projects
- 3842 · L2 · ERCOT, Sam Jones, and Texas Electricity Market Operations

## Q11 · 직접구매 중단 기준일

*전부 나열 · 응답 · 45초 · 읽은 보고서 4,036개 · 묶음 276개 · 점수 붙은 핵심 문장 32개*

**질문**

> CPUC의 8월 직접구매 중단 초안과 같은 달 수정 초안이 각각 제시한 기준일을 적어라. 이어 9월 표결이 정한 효력일과 그때도 소급 적용 대상으로 검토 중이던 날짜를 구별해 적어라.

**응답**

> 제공된 보고서만으로는 CPUC가 8월에 낸 직접구매 중단 초안과 같은 달 수정 초안이 각각 어떤 기준일을 제시했는지 확인할 수 없습니다. 따라서 두 초안의 날짜를 서로 구분해 특정할 수 없습니다. [Data: Reports (1488, 1740, 1884, 1594, 277, +more)]
>
> 이와 별도로, 9월 20일 표결은 직접구매 중단을 즉시 시행하도록 했으므로 확인되는 효력일은 **2001년 9월 20일**입니다. 당시 소급 적용 대상으로 검토 중이던 날짜는 **2001년 7월 1일**이었으며, 이는 표결로 확정된 효력일과 구별해야 합니다. [Data: Reports (1488, 263, 97, 1655)]

**응답이 인용한 보고서** (목록 일부 생략: +more)

- 1488 · L2 · PUC and California Energy Regulation Disputes
- 1740 · L2 · California Direct Access Suspension and PUC Policy
- 1884 · L2 · Public Utilities Commissions and California’s Energy Crisis
- 1594 · L2 · California Public Utilities Commission and Energy Regulation
- 277 · L1 · California Energy Crisis: Edison, Gray Davis, and the Legislature
- 263 · L1 · CPUC Energy Regulation and Direct Access
- 97 · L1 · CPUC Direct Access Suspension Vote and September 20 Email
- 1655 · L2 · California Power Crisis: Angelides, Procurement and Bond Financing

## Q12 · DWR 장기계약 비용

*전부 나열 · 응답 · 50초 · 읽은 보고서 4,036개 · 묶음 276개 · 점수 붙은 핵심 문장 7개*

**질문**

> SP15 피크시간대 선도가격을 기준으로 한 6월 평가와 West Trading 리스크 분석팀의 7월 재평가에서 엔론이 추정한 DWR 계약의 시장가격 초과비용을 모두 적어라. 각 금액의 할인 여부·할인율과 7월 분석의 계약 범위도 밝혀라.

**응답**

> SP15 피크시간대 선도가격을 기준으로 한 6월 평가액은 제공된 보고서에서 확인할 수 없습니다. 따라서 그 평가의 할인 적용 여부나 할인율도 알 수 없습니다. [Data: Reports (1735)]
>
> 7월 West Trading 리스크 분석팀의 재평가액 역시 보고서로 특정할 수 없습니다. 별도로 언급된 DWR 계약 분석은 가스연동 계약을 반영해 실행된 계약의 시장가격 초과가치를 약 120억 달러로 보고했지만, 이것이 질문에서 지정한 7월 재평가인지는 확인되지 않으며 할인 여부·할인율도 제시되지 않습니다. 그 분석에는 일부 최근 체결 계약이 포함되지 않았다고 되어 있지만, 해당 분석과 7월 재평가의 버전·계약 범위가 같은지도 확인할 수 없습니다. [Data: Reports (1735)]
>
> 보고서에 함께 언급된 약 44억 달러의 좌초비용 추정치와 약 -44억 8천만 달러의 시가평가액도 어느 쪽이든 질문의 6월 평가 또는 7월 재평가에 해당한다고 확인되지 않습니다. 따라서 두 평가의 시장가격 초과비용을 각각 금액·할인 조건·계약 범위와 함께 확정할 수 없습니다. [Data: Reports (292)]

**응답이 인용한 보고서**

- 1735 · L2 · DWR Contract Analysis: Coral, Allegheny and Counterparties
- 292 · L1 · California Energy Crisis: Calpine, State Government, and Utilities

## Q13 · PG&E 채권 신고와 재편안

*전부 나열 · 응답 · 47초 · 읽은 보고서 4,036개 · 묶음 276개 · 점수 붙은 핵심 문장 14개*

**질문**

> 5월 PG&E의 Schedule F에서 분쟁 중이라고 기재된 PX 크레딧 가운데 개별 엔론 법인의 금액이 명시된 항목을 모두 적어라. 금액은 가장 가까운 백만 달러로 반올림하라. 이어 9월 법원에 제출된 재편안에서 변제 방식이 명시된 채권자 범주와 범주별 현금·장기어음 비율을 모두 적어라.

**응답**

> ### 5월 PG&E Schedule F의 분쟁 중 PX 크레딧
>
> 개별 엔론 법인 금액이 확인되는 항목은 두 건입니다. Enron Energy Services(EES)는 $19,737,979.97로, 가장 가까운 백만 달러로 반올림하면 **2,000만 달러**입니다 [Data: Reports (209, 1260)]. Enron Energy Marketing은 $201,964,905.64로, 반올림하면 **2억 200만 달러**입니다 [Data: Reports (1439)]. 다만 한 보고서는 EES 항목의 금액이 명시되지 않았다고 적고 있어 자료 간 불일치가 있습니다 [Data: Reports (1439)].
>
> ### 재편안의 변제 방식
>
> 채권자 범주와 비율을 설명한 보고서에는 **10만 달러 초과 채권자**가 현금 60%, 채권 40%를 받는다고 되어 있습니다. 이 보고서는 전체 지급안으로 현금 91억 달러와 채권 41억 달러를 제안하지만, 해당 자료가 9월 법원 제출안인지, 그리고 채권이 질문의 ‘장기어음’에 해당하는지는 확인되지 않습니다 [Data: Reports (1434)].
>
> 9월 20일 법원 제출 재편안에 관해서는 **대부분의 담보채권자가 허용된 청구액 전액을 현금으로 변제받는다**고 보고되어 있습니다. 그러나 장기어음 비율이나 다른 채권자 범주의 변제 비율은 제시되어 있지 않습니다 [Data: Reports (1797)]. 따라서 제공된 보고서만으로는 9월 제출안의 범주별 현금·장기어음 비율을 모두 확정할 수 없습니다.

**응답이 인용한 보고서**

- 209 · L1 · Enron Environmental Strategies and Energy Services Network
- 1260 · L2 · Enron Energy Services: Energy Markets, Customers, and Oversight
- 1439 · L2 · PG&E Bankruptcy, Creditors, and California Restructuring
- 1434 · L2 · PG&E Bankruptcy and Reorganization
- 1797 · L2 · California Energy Disputes and Bankruptcy Proceedings

## Q14 · 미 동남부 송전기구 조정

*전부 나열 · 응답 · 56초 · 읽은 보고서 4,036개 · 묶음 276개 · 점수 붙은 핵심 문장 52개*

**질문**

> 3월 말 FERC가 조건부 승인하거나 거절한 동남부 지역 송전기구(RTO)의 전체 구성안을 나열하고 각각 어떤 결정을 내렸는지 적어라. 7월의 동남부 단일 RTO 조정에서는 이름이 명시된 RTO들을 참여 의무와 권고로 구분하라.

**응답**

> ### 3월 말 FERC 결정
>
> 제공된 보고서만으로는 3월 말 FERC가 조건부 승인하거나 거절한 동남부 RTO 구성안의 **전체 목록과 각 결정**을 확정할 수 없습니다. 보고서들은 각 결정의 날짜를 일관되게 3월 말로 특정하지 않으며, 전체 구성안을 빠짐없이 제시하지도 않습니다. [Data: Reports (2395, 38, 215, 2527, 2558, +more)]
>
> 확인되는 사례로, FERC는 SPP와 Entergy가 공동 제출한 RTO 구성안이 Order No. 2000의 범위·구성 요건을 충족하지 못한다고 판단해 거절했습니다. 다만 거버넌스 일부는 승인하고 제안된 RTO의 범위에 관한 보고를 요구했다는 기록도 있어, 이를 안 전체의 조건부 승인으로 볼 수는 없습니다. [Data: Reports (381, 399, 2383, 2352, 2555, +more)]
>
> GridSouth 안은 조건부 승인된 것으로 기록되어 있습니다. 관련 조건에는 조직 확대와 독립 이사회 구성, 회원 구성·이사회 절차 개선, 상호접속 기준 마련 및 준수 자료 제출 등이 포함됩니다. 그러나 이 결정이 3월 말에 내려졌다는 날짜는 자료에서 확인되지 않습니다. [Data: Reports (2557, 2558, 2428, 399)]
>
> ### 7월 동남부 단일 RTO 조정
>
> 한 보고서가 구분한 명칭과 분류는 다음과 같습니다. **참여 의무 대상**은 Grid South, SE Trans, SETrans이고, **참여 권고 대상**은 Grid Florida입니다. 이는 해당 보고서에 기재된 구분이며, 다른 자료에서는 이 조정의 RTO별 의무·권고 목록을 확인할 수 없습니다. [Data: Reports (2557)]

**응답이 인용한 보고서** (목록 일부 생략: +more)

- 2395 · L2 · Proposed RTO Orders and Regional Transmission Organizations Dockets
- 38 · L0 · Enron EHS, Florida Energy, and Azurix
- 215 · L1 · Tennessee Energy Policy and TVA
- 2527 · L2 · Southeast RTO Mediation and Judge McCartney
- 2558 · L2 · GridSouth and Southeast RTO Proposals
- 381 · L1 · FERC, Enron, and Energy-Market Regulation
- 399 · L1 · SPP, Enron, and Southeast RTO Regulatory Community
- 2383 · L2 · FERC Review of SPP, Entergy, and Southern Company RTO Proposals
- 2352 · L2 · FERC, Enron, and U.S. Energy Regulation
- 2555 · L2 · Entergy, SPP, and Regional Transmission Organization Proceedings
- 2557 · L2 · Southeast RTO Mediation: Bobbie McCartney and Grid South
- 2428 · L2 · FERC Market, RTO, and Pipeline Regulation

## Q15 · 9월 출장 직원 귀가 지원

*전부 나열 · 응답 · 38초 · 읽은 보고서 4,036개 · 묶음 276개 · 점수 붙은 핵심 문장 4개*

**질문**

> 9·11 이후 귀가가 어려워진 출장 직원에게 엔론은 어디에서 정보를 구하라고 했고, 이동 비용과 체류 연장에 관해 어떤 지원을 안내했나? 후속 여행 지원 현황에서 보고한 예약과 주말 운영 조치도 모두 적어라.

**응답**

> 귀가에 어려움을 겪는 출장 직원은 **Travel Agency in the Park**에서 여행 지원을 받을 수 있었고, 전화 지원도 제공됐다. 해당 여행사를 이용하는 것은 업무상 권장됐지만 의무는 아니었다. [Data: Reports (1144)]
>
> 후속 안내에서 트레이시 램지는 자신의 직원들이 여행사와 협력해 출장 직원의 안전한 귀가를 돕겠다고 알렸다. 여행사는 항공편과 숙박을 예약하고, 전담 비상 인력을 두어 24시간 운영하겠다고 했다. 다만 예약 건수나 개별 예약 내역은 보고서에 제시되어 있지 않다. [Data: Reports (1144)]
>
> 엔론이 이동 비용을 부담했는지, 체류 연장이나 그 비용을 어떻게 지원했는지는 확인되지 않는다. 따라서 보고서에 나온 정보만으로는 비용 부담이나 체류 연장 지원 내용을 특정할 수 없다. [Data: Reports (1144), (1931)]

**응답이 인용한 보고서**

- 1144 · L2 · Amy Kim, Tracy Ramsey, and Enron Coordination

## Q16 · 미국 발전소 다중오염물질 규제안

*전부 나열 · 응답 · 45초 · 읽은 보고서 4,036개 · 묶음 276개 · 점수 붙은 핵심 문장 14개*

**질문**

> 8월에 공유된 Clean Power Group의 발전소 규제안에서 의무 배출 상한과 전국 배출권거래를 적용하자고 제안한 오염물질을 모두 나열하라. CO₂ 감축의 성격과 배출권 가격이 기준을 넘을 때 적용하는 조치도 밝혀라.

**응답**

> 의무 배출 상한과 전국 단위 배출권거래의 대상은 질소산화물(NOx), 이산화황(SO₂), 수은으로 제시됐다. 다만 2001년 8월 10일자 보도는 거래 가능한 배출권을 언급하면서도 거래 범위가 전국이라고 명시하지는 않는다. [Data: Reports (3033, 485, 3032)]
>
> CO₂ 감축은 의무가 아니라 선택 사항으로 제안됐다. 배출권 가격이 정해진 ‘회로 차단’ 기준을 넘으면 감축을 일시 중단하는 조치도 제시됐지만, 구체적인 가격 기준은 확인되지 않는다. 이는 제안 및 보도 내용이지 시행된 정책을 뜻하지 않는다. [Data: Reports (3032, 485)]

**응답이 인용한 보고서**

- 3033 · L2 · Enron and the Clean Power Group Multipollutant Initiative
- 485 · L1 · Enron, Jeff Keeler, and Multipollutant Policy
- 3032 · L2 · Clean Energy Group and Power-Plant Emissions Proposals

## Q17 · 다이너지 합병 발표의 투자 계획

*전부 나열 · 응답 · 56초 · 읽은 보고서 4,036개 · 묶음 276개 · 점수 붙은 핵심 문장 11개*

**질문**

> 11월 엔론과 다이너지의 합병 발표에 명시된 신규 투자 약정을 모두 적어라. 각 투자 약정의 투자자·대상·금액·시점과 우선주 조건을 구별하라.

**응답**

> 11월 9일 합병 제안과 연계된 신규 투자 약정으로 확인되는 것은 **다이너지가 엔론 계열사 노던 내추럴 가스(Northern Natural Gas)에 15억 달러를 투자하고, 그 대가로 우선주를 받는다는 계획**입니다. 합병은 이후 종결될 것으로 예상됐을 뿐, 자료상 완료된 것으로 확인되지는 않습니다. [Data: Reports (176)]
>
> **시점과 조건:** 우선주 발행 또는 투자 집행의 구체적인 날짜는 확인되지 않습니다. 다른 기록은 다이너지가 엔론에 15억 달러를 현금 투입한다고 설명하고 시점을 ‘화요일’이라고만 적어, 정확한 날짜나 우선주 조건을 확정해 주지는 않습니다. [Data: Reports (2206, 348)] 우선주의 종류·배당률·상환 조건도 제시되지 않았습니다. 다만 별도 기록에는 다이너지가 해당 파이프라인 계열사의 우선주와 기타 권리를 받고, 합병이 무산되면 계열사를 인수할 수 있는 옵션 및 추가 대가 없이 우선주를 계열사 주식이나 엔론 주식으로 전환할 권리를 갖는다고 나옵니다. 이 권리들의 실제 행사 여부와 전환 시점은 확인되지 않습니다. [Data: Reports (2217)]
>
> 자료에는 엔론과 다이너지가 현금 투입이나 합병 가능성을 논의했을 뿐 확정 약정은 없었다는 기록도 있고, 11월 발표에 포함된 약정의 전체 목록을 확인할 수 없다는 기록도 있습니다. 따라서 위 15억 달러 계획은 확인되는 약정으로 제시할 수 있지만, **그것이 발표된 약정의 전부였다고 단정할 수는 없습니다.** [Data: Reports (2631, 413, 1180, 1186, +more)]
>
> ChevronTexaco가 인수 과정에서 25억 달러를 제공했다는 기록과 초기 15억 달러가 Dynegy를 거쳐 Enron에 전달됐다는 기록도 있습니다. 그러나 두 금액의 관계는 자료에서 조정되지 않으며, 이 내용이 11월 합병 발표에 명시된 별도의 신규 투자 약정인지도 확인되지 않습니다. 따라서 이를 위 약정에 더하거나 별개의 확정 약정으로 열거할 근거는 부족합니다. [Data: Reports (2217)]

**응답이 인용한 보고서** (목록 일부 생략: +more)

- 176 · L1 · Enron–Dynegy Merger and Energy Trading Community
- 2206 · L2 · Enron's Conference Calls and Dynegy Cash Infusion
- 348 · L1 · Enron Corp. and Its Energy-Market Network
- 2217 · L2 · Dynegy, Enron, and California Power-Market Controversies
- 2631 · L2 · Enron Corp. and Its Energy, Trading, and Regulatory Network
- 413 · L1 · Enron Corp., Enron Credit, and Dabhol
- 1180 · L2 · Dynegy–Enron Merger and Energy-Regulatory Community
- 1186 · L2 · Northern Natural Gas, Dynegy Investment, and OFO

## Q18 · 거래상대방 담보

*전부 나열 · 응답 · 38초 · 읽은 보고서 4,036개 · 묶음 276개 · 점수 붙은 핵심 문장 8개*

**질문**

> 11월 말 EES의 담보 요구 현황에서 신용관리팀(Credit)에 최근 2주간 증거금 문제로 연락한 사업자와, Risk Desk의 ISO 담보 지원 안내에서 담당자를 지정한 시장을 각각 모두 나열하라.

**응답**

> 최근 2주간 증거금 문제로 Credit에 연락한 사업자 명단은 제공된 보고서에서 확인할 수 없습니다. 따라서 해당 사업자를 빠짐없이 나열할 수 없습니다. 보고서는 담보를 구하는 유틸리티가 증거금 목적으로 Credit에 연락할 수 있다고 설명하지만, 실제 연락한 사업자나 기간별 목록은 제시하지 않습니다. [Data: Reports (1073, 1071, 384)]
>
> Risk Desk의 ISO 담보 지원 안내에서 담당자를 지정한 시장은 **ERCOT(Sanjay Hemani), PJM(Michelle Raque), NYISO(Juan Padron)**입니다. [Data: Reports (1079)]
>
> 별도 보고서에는 NEPOOL과 관련해 EPMI와 EES가 6천만 달러를 초과하는 담보를 게시했다는 내용이 있지만, 그 자료만으로는 NEPOOL이 해당 Risk Desk 안내에서 담당자를 지정한 시장이라고 확인할 수 없습니다. [Data: Reports (2438)]

**응답이 인용한 보고서**

- 1073 · L2 · NIMO–EES Collateral and Margin Calls
- 1071 · L2 · Enron Government Affairs, Compliance, and Risk Operations
- 384 · L1 · Enron EPMI, FERC, and NEPOOL Power Markets
- 1079 · L2 · Enron Risk Group, Juan Padron, and NYISO Credit
- 2438 · L2 · NEPOOL, ISO-NE, and FERC Market Governance

## Q19 · 12월 추가 파산 신청 법인

*전부 나열 · 응답 · 24초 · 읽은 보고서 4,036개 · 묶음 276개 · 점수 붙은 핵심 문장 1개*

**질문**

> 12월 엔론의 추가 파산 신청 안내와 같은 날 보낸 법인명 정정 메일을 종합하면, 안내에 적힌 신청 법인들의 최종 명칭은 무엇인가? 모두 적어라.

**응답**

> 12월 추가 파산 신청 안내와 같은 날 보낸 정정 메일을 반영한 신청 법인들의 최종 명칭은 **Enron Energy Information Solutions, Inc., Enron Merchant Investments, Inc., Tenant Services, Inc., Enron Federal Solutions, Inc.**이다. 안내에 적힌 “Enron Energy Solutions, Inc.”는 “Enron Energy Information Solutions, Inc.”로 정정되었다. [Data: Reports (36)]

**응답이 인용한 보고서**

- 36 · L0 · Enron-Affiliated Bankruptcy Filings and Name Correction

## Q20 · 다볼 미지급금과 지급보증

*전부 나열 · 응답 · 44초 · 읽은 보고서 4,036개 · 묶음 276개 · 점수 붙은 핵심 문장 50개*

**질문**

> 1~2월 다볼 발전사업 메일에서 미지급 전력 대금의 보증 청구 대상으로 등장한 정부를 모두 적어라. 각 상대에게 취한 조치와 원문에서 확인할 수 있는 날짜를 밝히고, 실제 청구일과 이메일 보고일이 다르면 구별하라.

**응답**

> ## 확인되는 보증 상대 정부
>
> - **인도 중앙·연방정부:** 1996년 반대보증에 따라 마하라슈트라주 전력위원회(MSEB)가 채무불이행하면 연방정부가 지급할 의무를 부담했습니다. 보고서들에는 보증 청구가 실제로 이루어졌다는 서술과, 청구를 위협하거나 예상했다는 서술이 함께 있어 실제 청구 여부에 대한 기록은 일치하지 않습니다. 별도로 한 기록은 DPC가 연방정부 보증을 **2001년 9월 7일** 실행했다고 기재합니다. [Data: Reports (2696, 2736, 2679, 2683, 348)]
>
> - **마하라슈트라 주정부:** 주정부 보증도 상대 항목으로 등장합니다. 한 기록은 11월분 미지급 잔액 8억9천만 루피(약 1,900만 달러)에 대해 DPC가 주정부 보증을 실행하겠다고 통지했다고 설명하고, 다른 기록은 실제 실행일을 **2001년 8월 29일**로 적습니다. 다만 이 자료만으로 해당 통지나 실행을 1~2월 메일의 내용과 연결할 수는 없습니다. [Data: Reports (2672, 2683, 2737)]
>
> ## 날짜의 한계
>
> 확인되는 **2001년 8월 29일과 9월 7일은 실제 보증 실행일**로 기록되어 있습니다. 반면 1~2월 메일의 발신일이나 그 메일이 청구 사실을 보고한 날짜는 자료에 제시되지 않습니다. 따라서 두 실행일과 이메일 보고일이 서로 다른지, 또는 1~2월 메일에서 두 정부를 모두 보증 청구 대상으로 다뤘는지는 확정할 수 없습니다. [Data: Reports (2683, 2672, 2696, 2736)]

**응답이 인용한 보고서**

- 2696 · L2 · Enron, Dabhol, and India’s Power-Sector Dispute
- 2736 · L2 · Enron India, MSEB, and the Dabhol Dispute
- 2679 · L2 · Enron–Dabhol–MSEB Power Dispute
- 2683 · L2 · Enron, Dabhol Power Co. and the MSEB Dispute
- 348 · L1 · Enron Corp. and Its Energy-Market Network
- 2672 · L2 · Government of Maharashtra–Dabhol Dispute and Enron Probe
- 2737 · L2 · Maharashtra–Enron Dabhol Power-Payment Dispute

## Q21 · 직접구매 중단과 기존 계약 검증

*추세 · 응답 · 55초 · 읽은 보고서 4,036개 · 묶음 276개 · 점수 붙은 핵심 문장 75개*

**질문**

> 6월 엔론 법무·규제팀은 직접구매 중단을 앞두고 기존 계약의 서비스 신청(DASR), 신규 계약의 서명과 서비스 신청에 대해 각각 무엇을 권고했나? 9월 중단 결정 뒤인 10월 초에는 기존 계약의 서비스 신청이 유효한지 어떤 방식으로 확인하려 했나?

**응답**

> 6월 Enron 법무·규제팀이 **기존 계약의 DASR 제출**과 **신규 계약의 서명 및 DASR 제출**에 대해 각각 무엇을 권고했는지는 제공된 보고서에서 확인할 수 없습니다. 따라서 두 계약 유형에 대한 권고를 구분하거나, 이를 서로 다른 시기별 조치로 설명할 근거가 없습니다. [Data: Reports (875, 911, 1531, 826, 1473, +more)]
>
> 10월 초에는 ESP, 유틸리티, CPUC 에너지부서 직원들이 직접구매 중단 명령의 이행을 논의했고, 기존 DASR 제출을 계속할지와 고객 목록 및 기준일 문제가 의제로 다뤄졌습니다. ESP 측 변호사 작업반은 계정을 추가할 때 적용할 확인 절차를 마련하려 했으며, 에너지부서는 적절한 절차적 수단을 확인하기로 했습니다. 다만 보고서는 **기존 계약의 DASR 유효성을 어떤 자료나 기준으로 판정할지**는 밝히지 않습니다. [Data: Reports (252, 1543, 1538)]
>
> 별도 기록에는 DASR이 제출되지 않은 계약을 ESP들이 식별해 달라는 요청과, 목록에 없는 계정의 계약서를 확인하는 방안이 언급됩니다. 그러나 요청이나 방안의 시점이 10월 초인지, 또는 이것이 기존 DASR의 유효성을 확인하기 위해 실제 적용된 절차인지는 확인되지 않습니다. 그러므로 10월 초의 구체적인 검증 방법이나 6월 권고에서 무엇이 바뀌었는지는 자료만으로 특정할 수 없습니다. [Data: Reports (1571, 1494)]

**응답이 인용한 보고서** (목록 일부 생략: +more)

- 875 · L2 · Jeremy Blachman, EES USA, and California Direct Access Issues
- 911 · L2 · WPTF and California Utility Proceedings
- 1531 · L2 · California Public Utilities Commission and Direct-Access Decisions
- 826 · L2 · Enron California Utility and Regulatory Matters
- 1473 · L2 · Direct Access, PX Credit, and SCE Settlement
- 252 · L1 · California Direct-Access Policy Dispute: CPUC, ESPs, and Business Customers
- 1543 · L2 · CPUC Direct-Access Suspension Meeting
- 1538 · L2 · Jeanne Bennett, Meet & Confer, and Proposed CPUC Filing
- 1571 · L2 · SoCal GIR Proposed Decision and Energy-Market Stakeholders
- 1494 · L2 · California ESPs, Edison, and Direct-Access Policy

## Q22 · DWR 계약 비용과 소비자 요금

*추세 · 응답 · 90초 · 읽은 보고서 4,036개 · 묶음 276개 · 점수 붙은 핵심 문장 325개*

**질문**

> 6~7월 엔론은 DWR 장기계약의 비용을 어떤 가격과 비교해 평가했나? 8~10월에는 그 비용을 소비자 요금에 반영하는 절차가 어떻게 쟁점이 됐나? PG&E의 법원 요청과 CPUC의 표결을 구별하라.

**응답**

> ### 6~7월: 엔론의 가격 비교
>
> 제공된 자료로는 엔론이 DWR 장기계약 비용을 어떤 구체적인 가격이나 수치와 비교해 평가했는지 확인할 수 없다. 한 보고서에는 DWR 계약의 가격곡선을 Henwood의 가격곡선과 비교하고 시가평가(mark-to-market) 분석을 했다는 내용이 있지만, 이를 엔론이 직접 수행했는지, 언제 어떤 수치를 사용했는지는 특정되지 않는다. 계약 가격이 당시 시장가격보다 높았다는 일반적인 설명도 있으나, 이를 엔론의 비교 기준으로 단정할 수는 없다. [Data: Reports (1732, 1896, 1893)]
>
> ### 8~10월: 요금 반영을 둘러싼 쟁점
>
> DWR과 PUC의 요금 합의는 전력 프로그램 운영비와 채권 관련 비용을 요금으로 회수하고, 전력 구매 지출 및 주 에너지 대출 상환을 뒷받침하는 방안으로 논의됐다. 고객 부담의 범위가 쟁점이었다. 특히 Direct Access(DA) 고객에게 DWR 전력 구매비용이나 미회수액을 부과할지, 일률적 할증료 또는 소급 적용되는 퇴출 수수료를 둘지가 다투어졌다. 대형 고객들은 합의 거부를 촉구했고, 요금 인상이 공청회나 PUC 감독 없이 이뤄질 수 있다는 우려도 제기됐다. 다만 이 논의의 세부 날짜와 순서는 자료에 모두 명시돼 있지 않다. [Data: Reports (1691, 1888, 268, 1471)]
>
> CPUC의 조치는 하나의 표결로 뭉뚱그릴 수 없다. 한 보고서는 주 전력 구매비용을 유틸리티 요금으로 회수하는 방안에 위원회가 4대 1로 반대했고, 그 표결로 계획된 채권 발행이 지연됐다고 기록한다. 다른 보고서는 2001년 9월 20일 CPUC가 Direct Access를 즉시 중단하기로 표결했으며, 중단이 7월 1일까지 소급될 수도 있다는 경고가 나왔다고 한다. 이 DA 표결은 DWR 비용 회수안 표결과 별개의 사안이다. [Data: Reports (1659, 263)]
>
> ### PG&E의 법원 절차와 CPUC 표결
>
> PG&E의 법원 절차는 CPUC 표결과 별개다. 자료에는 PG&E가 전력비용 회수를 위해 소매요금을 올릴 권리가 있다고 주장하며 연방법원에 소송을 제기했고, 파산법원 결정과의 관계를 검토하는 동안 사건이 보류됐다는 설명이 있다. 또 다른 보고서는 2001년 9월 20일 PG&E가 재조직 계획을 파산법원에 제출하고 주법을 무효화할 수 있도록 승인을 구했다고 기록한다. 이 기록들만으로는 해당 법원 절차가 DWR 장기계약 비용을 소비자 요금에 반영해 달라는 구체적 요청이었다고 확인할 수 없다. 어느 경우든 법원의 절차는 CPUC의 규제 표결과 동일한 조치가 아니다. [Data: Reports (1654, 1797)]

**응답이 인용한 보고서**

- 1732 · L2 · DWR and California’s Power Procurement
- 1896 · L2 · Calpine Corp., California Power Contracts, and San Jose
- 1893 · L2 · California State Government and the 2001 Electricity Crisis
- 1691 · L2 · California Direct Access and the PUC Energy Decisions
- 1888 · L2 · California Energy Bond Sale and Rate Agreement
- 268 · L1 · California DWR Power Procurement and Enron
- 1471 · L2 · Settlement and California Energy Regulatory Matters
- 1659 · L2 · California Power Bonds and Philip Angelides
- 263 · L1 · CPUC Energy Regulation and Direct Access
- 1654 · L2 · California Public Utilities Commission and the Energy Crisis
- 1797 · L2 · California Energy Disputes and Bankruptcy Proceedings

## Q23 · PG&E 파산 절차와 사업 분리

*추세 · 응답 · 43초 · 읽은 보고서 4,036개 · 묶음 276개 · 점수 붙은 핵심 문장 38개*

**질문**

> 4월 PG&E의 Chapter 11 신청 직후 법원이 영업 지속을 위해 허용한 조치는 무엇이었나? 9월 제출된 재편안에서는 배전·가스 배급과 발전·전력 송전·가스 수송을 어떻게 배분했고, 캘리포니아 당국은 왜 반대했나?

**응답**

> PG&E는 2001년 4월 Chapter 11을 신청했다. 신청 직후 법원이 영업 지속을 위해 무엇을 **실제로 허용했는지**는 보고서만으로 확인되지 않는다. 관련 기록에는 잠정적인 현금담보 사용과 천연가스 관련 수입이 언급되지만, 법원의 허가 여부나 조건은 명시되어 있지 않다. [Data: Reports (1777)]
>
> 9월 20일 PG&E와 PG&E Corporation이 제출한 재편안은 **제안**이었으며, 법원 확인 등을 거쳐야 하는 구조였다. 안에 따르면 재편된 PG&E 유틸리티는 배전과 천연가스 유통·서비스를 맡고, 별도 모회사 또는 계열사는 발전, 전력 송전, 가스 수송 사업을 보유할 예정이었다. 이 구상이 실제로 시행됐는지는 제공된 기록에서 확인되지 않는다. [Data: Reports (1797, 1777)]
>
> 확인되는 반대 주체는 캘리포니아 공공사업위원회(CPUC)다. CPUC는 자산이 비규제 회사로 넘어가면 주의 감독권 밖으로 빠질 수 있다고 우려했고, 이전에 위원회 승인이 필요하다고 주장하며 자산 가치 평가도 비판했다. 디아블로캐니언 원전 이전안에서는 발전 관련 요금이 연방 FERC 관할에 놓일 가능성도 규제권한 변화의 쟁점으로 제시됐다. 다만 보고서는 위법 판정이나 최종 결과까지 밝히지 않는다. [Data: Reports (1417, 1434)]

**응답이 인용한 보고서**

- 1777 · L2 · PG&E, California’s Energy Crisis, and Chapter 11 Reorganization
- 1797 · L2 · California Energy Disputes and Bankruptcy Proceedings
- 1417 · L2 · PG&E Bankruptcy, PUC, and Edison Settlement
- 1434 · L2 · PG&E Bankruptcy and Reorganization

## Q24 · 캘리포니아 도매전력 환급 절차

*추세 · 응답 · 74초 · 읽은 보고서 4,036개 · 묶음 276개 · 점수 붙은 핵심 문장 258개*

**질문**

> 캘리포니아 도매전력 환급 절차는 6월 말 합의 협상 개시 이후 7월 행정판사의 권고와 FERC의 조치를 거쳐 어떻게 바뀌었나? 10월 진행 상황 보고에 남아 있던 산정 쟁점과 자료 문제, 12월 FERC가 심리를 정지한 이유를 설명하라.

**응답**

> ### 절차의 변화
>
> 2001년 6월 25일 무렵 캘리포니아 당국자들과 전력 공급업체들은 환급 합의를 위한 협상에 들어갔다. FERC 행정판사 앞에서 15일간 협상하고, 협상 뒤 위원회에 보고하는 절차가 예정되어 있었다. 협상은 7월 9일 합의 없이 끝난 것으로 보고됐다. 캘리포니아는 약 89억 달러를 요구했지만 공급업체들의 제안 총액은 약 7억 1,610만 달러였다. 따라서 절차는 합의에 의한 해결에서 환급액 산정과 미해결 쟁점을 심리하는 방향으로 옮겨갔다. [Data: Reports (1873, 2623, 382, 2401, 2405)]
>
> 7월 행정판사 Curtis Wagner의 권고는 환급 산정 방법을 구체화하려는 단계였지만, 최종 FERC 결정은 아니었다. 한 기록은 7월 12일 권고가 2000년 10월 2일부터 2001년 5월 28일까지의 현물시장 판매를 대상으로 시간별 경쟁가격을 다시 계산하고 구매자 부담액과 판매자 지급액을 재정산하는 방안을 제시했다고 설명한다. 다른 기록은 2000년 10월 2일부터 2001년 6월 19일까지 가격완화 방법론을 소급 적용하고, 발전소 열효율·천연가스 가격·배출허가 비용을 조정하는 권고를 전한다. 보고서마다 적용 기간과 세부 내용이 다르므로, 어느 안이 최종 채택됐다고 단정할 수 없다. [Data: Reports (2461, 382)]
>
> FERC는 6월 19일 가격완화 장치와 환급 산정 방법론을 마련한 바 있다. Wagner의 권고 이후 FERC가 어떤 조치를 최종 채택했는지, 또는 권고를 어떻게 확정했는지는 제공된 자료로 확인되지 않는다. 미해결 쟁점을 신속 심리로 다루자는 제안도 있었지만, 이는 제안이지 완료된 심리나 확정 환급액이 아니다. [Data: Reports (411, 2405, 2406, 382)]
>
> ### 10월 산정·자료 쟁점과 12월 심리 정지
>
> 10월 진행 상황과 관련해 남은 산정 쟁점으로는 소급 가격 통제의 적용, 가스 비용, 발전기 가용성, 환급에 포함할 판매 기간이 기록돼 있다. CAISO가 환급 방법론에 필요한 정보를 제공할 것으로 예상됐지만, 어떤 자료가 누락되거나 불완전했는지는 구체적으로 밝혀져 있지 않다. 별도의 기록은 ISO 계산의 중립성 조정 오류를 바로잡기 위해 재계산하고 심리 종결을 미룰 예정이었다고 전하지만, 이 내용을 10월 보고서의 특정 항목이라고 확정할 근거는 없다. [Data: Reports (1798, 237)]
>
> 12월에는 FERC가 추가 명령이 있을 때까지 환급 산정 심리를 정지한 것으로 기록돼 있다. 보고서는 재심 요청이 계류 중이었다는 점을 정지의 절차적 배경으로 설명하지만, 그 밖의 구체적인 이유나 환급 산정의 최종 결과는 제시하지 않는다. [Data: Reports (2378)]

**응답이 인용한 보고서**

- 1873 · L2 · California Energy Investigation and Settlement Negotiations
- 2623 · L2 · FERC, Judge Wagner, and Western Electricity Refund Proceedings
- 382 · L1 · California Power Refunds and FERC Market Proceedings
- 2401 · L2 · California Power Refund Settlement Talks
- 2405 · L2 · California Power Refund Proceeding and Curtis Wagner
- 2461 · L2 · Cal PX, FERC Proceedings, and California Electricity Refunds
- 411 · L1 · FERC, California Energy Regulation, and RTO Policy
- 2406 · L2 · FERC and California Energy-Market Oversight
- 1798 · L2 · California Electricity Crisis, CAISO and Supplier Disputes
- 237 · L1 · California ISO, Enron, and the California Power-Market Crisis
- 2378 · L2 · FERC Stay of the California Refund Hearing

## Q25 · 미 동북부 지역 송전기구 통합

*추세 · 응답 · 68초 · 읽은 보고서 4,036개 · 묶음 276개 · 점수 붙은 핵심 문장 167개*

**질문**

> 미 동북부 지역 송전기구(RTO)를 단일화하는 과정에서 5월 엔론의 제안, 7월 FERC의 판단과 조정 지시, 9월 조정 판사의 권고는 어떻게 달랐나? 각 단계가 다룬 통합 기반이나 시장 설계의 주체를 밝혀라.

**응답**

> ### 시기별 차이
>
> **5월 — 엔론 주도 연합의 제안:** 엔론이 주도한 ONE RTO Coalition은 PJM 체계를 바탕으로 한 동북부 단일 에너지 시장을 주장하고, PJM의 Option 3-M을 지지했다. 별도 기록은 PJM의 혼잡관리 체계를 통합의 기반으로 제안했다고 설명한다. 제시된 시행 목표는 2002년 12월, 늦어도 2003년 5월이었지만, 이는 시행 목표이지 채택된 결정은 아니다. 자료는 해당 제안의 정확한 5월 문서 날짜를 독립적으로 확인해 주지 않는다. [Data: Reports (391, 2466, 2503)]
>
> **7월 — FERC의 규제 조치:** FERC가 동북부 단일 RTO를 향한 협상을 지시했다는 기록이 있으며, 그 협상 대상은 New York ISO, PJM, PJM West, New England ISO로 적혀 있다. 이는 엔론 연합의 시장 설계 제안과 달리, 지역 운영자들을 협상에 참여시키려는 규제 조치로 설명된다. 다만 자료에는 구체적인 통합 설계나 조정 지시의 세부 내용이 충분히 제시되어 있지 않다. 별도의 기록들은 FERC가 뉴욕 또는 뉴잉글랜드 RTO 제안을 기각했다고 하거나, transco의 RTO 자격과 소유 한도를 재검토했다고 전하지만, 이 조치들이 단일 RTO 협상 지시와 어떤 절차적 관계인지 확인할 수 없다. [Data: Reports (2520, 2462, 298, 6, 411, +more)]
>
> **9월 — 조정 판사의 권고:** 9월 17일 조정 보고서에 관한 기록은 사업계획·시장 설계·거버넌스 검토를 다뤘다고 한다. 시장 설계에 관해서는 판사가 NYISO와 New England ISO의 공동안인 Option 1-M을 지지했다는 기록이 있어, PJM Option 3-M을 지지한 엔론 연합의 제안과 달랐다. 또 다른 기록은 세 ISO가 사용하는 기술을 독립적으로 평가하고, 시장 설계와 거버넌스 및 이해관계자 절차를 더 검토할 것을 권고했다고 설명한다. 거버넌스와 독립성은 합의되지 않은 쟁점으로 남았다. 이는 조정 판사의 권고이지 FERC가 확정한 최종 결정은 아니다. [Data: Reports (2503, 391, 2466, 2530, 2522)]
>
> 요약하면, 자료에서 확인되는 방향은 **엔론 연합의 PJM 기반 단일 시장 제안 → FERC의 운영자 간 협상 추진 → 조정 판사의 NYISO·New England ISO 공동 설계 지지와 추가 검토 권고**다. 다만 7월 조치들 사이의 절차적 관계와 9월 권고의 정확한 세부 범위는 제공된 기록만으로 확정하기 어렵다.

**응답이 인용한 보고서** (목록 일부 생략: +more)

- 391 · L1 · Commission, Judge, and Energy-Regulation Proceedings
- 2466 · L2 · Northeast RTO Proceeding, NYISO, and PJM
- 2503 · L2 · ONE RTO Coalition and Northeast RTO Mediation
- 2520 · L2 · Southeast RTO and FERC Grid Reorganization
- 2462 · L2 · FERC and the Northeast RTO Proposals
- 298 · L1 · New York Energy Policy, Infrastructure, and Enron Activity
- 6 · L0 · New York Energy Policy and Enron Network
- 411 · L1 · FERC, California Energy Regulation, and RTO Policy
- 2530 · L2 · FERC, RTO Week, and Electricity Market Policy
- 2522 · L2 · Southeast RTO Mediation and Enron

## Q26 · SEC 조사 대응과 정보 공개

*추세 · 응답 · 50초 · 읽은 보고서 4,036개 · 묶음 276개 · 점수 붙은 핵심 문장 46개*

**질문**

> 10월 엔론은 SEC의 정보 요청에 대해 공개적으로 어떤 입장을 밝혔고, 직원에게 어떻게 대응하라고 안내했나? 11월 재무제표 재작성 공지에서는 어떤 경로로 어떤 재무 정보를 추가 공개했다고 알렸나?

**응답**

> ### 10월 SEC 정보 요청 대응
>
> 엔론은 특정 특수관계자 거래에 관한 SEC의 정보 요청을 공개적으로 알리고, 요청을 환영하며 정보를 제공하고 조사에 전적으로 협조하겠다고 밝혔다. 10월 22일 시장 개장 전에 요청 사실을 발표했으며, 조사가 법적 성격을 띤다는 이유로 공개 발언은 제한한다고 설명했다. [Data: Reports (609, 1007, 1017, 3524)]
>
> 직원들에게는 케네스 레이가 문제 된 파트너십이 검토와 승인을 거쳤다고 말했다. 별도의 10월 29일 내부 이메일은 SEC 조사에 관해 논평하지 말라고 안내하고, 영향을 받을 수 있는 동료들에게 이메일을 전달해 알리도록 했다. 이 자료들에서 확인되는 직원 지침은 이 정도이며, SEC 문의에 답하는 구체적인 절차나 문구는 제시되지 않는다. [Data: Reports (484, 886, 3018)]
>
> ### 11월 재무제표 재작성 및 추가 공개
>
> 보고서에 따르면 엔론은 재무제표 오류를 발견해 이전에 보고한 실적을 재작성해야 한다고 알렸다. 재작성 대상은 1997~2000년과 2001년 1·2분기 재무제표였으며, 검토 대상에는 부외거래와 법인, JEDI와 Chewco의 1997년 11월부터의 소급 연결, LJM 관련 연결, 전년도 감사 조정 및 재분류가 포함됐다. [Data: Reports (139, 151)]
>
> 11월 8일 엔론은 특수관계자 거래와 부외거래에 관한 추가 정보를 공개했다고 밝혔고, 그 정보를 SEC에 제출한 경로는 Form 8-K였다. 다만 보고서는 이 8-K가 재작성 공지 자체였는지, 또는 재작성 공지에서 추가로 공개했다고 밝힌 정보가 무엇이었는지까지는 명확히 연결하지 않는다. 따라서 확인 가능한 것은 재작성 대상과 검토 항목, 그리고 별도로 8-K를 통한 관련 거래 정보의 추가 공개이며, 공지와 제출의 정확한 관계는 단정하기 어렵다. [Data: Reports (986, 139, 151)]

**응답이 인용한 보고서**

- 609 · L1 · SEC–Enron Inquiry and Oversight Network
- 1007 · L2 · Enron Board Meeting and SEC Request Announcement
- 1017 · L2 · Enron SEC Information Request
- 3524 · L2 · Enron SEC Inquiry and Press Release
- 484 · L1 · Enron, Kenneth Lay, and the Bush Administration
- 886 · L2 · Karen Denne, Enron Communications, and California Energy Outreach
- 3018 · L2 · George W. Bush, Kenneth Lay, and Enron’s Energy-Policy Network
- 139 · L1 · Enron Financial Restatement: JEDI, Chewco, and LJM
- 151 · L1 · Enron Financial-Statement Errors and Earnings Restatement
- 986 · L2 · Enron Transaction Information Release and Form 8-K

## Q27 · 퇴직급여 검토와 인력 감축 후 지원

*추세 · 응답 · 63초 · 읽은 보고서 4,036개 · 묶음 276개 · 점수 붙은 핵심 문장 100개*

**질문**

> 11월 후반 엔론은 직원 감축에 대비해 퇴직급여와 안내 방식을 어떻게 검토했나? 12월 초 감축 뒤에는 남은 조직에서 HR 문의와 비상 연락을 어떻게 이어가려 했나?

**응답**

> ### 11월 후반: 퇴직급여·직원 안내 검토
>
> 11월 20일 Dynegy와의 회의에서 퇴직급여, 인원 감축, 구조조정, 직원 유지 방안을 논의할 예정이었다. David Oxley는 근속연수 1년당 2주분에 급여에 연동된 추가 주수를 더하되 상한을 두고 최소·최대 지급액을 정하는 안을 제안해 계산 확인을 요청했다. 대안별 비용 추정치로 약 3,500만 달러와 4,500만 달러가 제시됐고, 회의 자료는 법무 검토를 거치도록 요청됐다. 이는 제안과 추정치이며, 실제 채택이나 회의 합의 여부는 보고서에서 확인되지 않는다. [Data: Reports (1130, 140)]
>
> 별도 기록에는 비자발적 감축 대상자에게 표준 엔론 퇴직급여 계획을 적용하고 추가 급여 혜택도 검토했지만, 금액과 지급 방식은 최종 승인을 기다리는 미정 사항이었다고 나온다. Sheila Walton은 감축과 퇴직급여를 직원에게 알리는 방식을 조언했고, Oxley는 무엇을 어떤 커뮤니케이션 정책에 따라 알릴지 조율했다. 직원 유지 프로그램이 마련될 때까지 발표를 늦추자는 의견도 있었지만, 최종 안내 시점이나 방침은 확인되지 않는다. [Data: Reports (2032, 1130)]
>
> 다만 일부 안내 기록은 감축 검토와 시기적으로 연결됐다고 단정하기 어렵다. 예컨대 월요일에 서면 정보를 제공하고 화요일에 후속 통화를 하려는 일정과 공지 준비가 기록돼 있으나, 그 계획이 11월 후반의 감축 안내였는지 또는 실제 실행됐는지는 확인되지 않는다. [Data: Reports (1133)]
>
> ### 12월 초 이후: HR 문의와 비상 연락
>
> 12월 초 감축 이후 남은 조직에서 HR 문의를 누가 어떤 창구로 처리했는지, 비상 연락을 어떻게 유지하려 했는지는 제공된 보고서에서 확인되지 않는다. HR 일반업무를 Jo Ann Hill에서 Sheila Walton 쪽으로 옮기고 Walton의 예정된 부재 중 Frank DeJesus가 HR 담당자 역할을 맡게 하려는 기록은 있으나, 이것이 감축 이후 시행된 조치라는 근거는 없다. [Data: Reports (2032)]
>
> 시설 비상 연락망을 Randy Lord가 수정·배포하고 수신자에게 정정 및 추가 정보를 요청한 기록도 있지만, 날짜가 없어 이를 감축 후 남은 직원들을 위한 연락 체계로 볼 수는 없다. 따라서 감축 뒤 HR 문의나 비상 연락을 실제로 이어간 주체·절차·연락처는 자료만으로 특정할 수 없다. [Data: Reports (149, 1197)]

**응답이 인용한 보고서**

- 1130 · L2 · David Oxley, Enron HR, and Dynegy Planning
- 140 · L1 · Enron Human Resources and Workforce Governance
- 2032 · L2 · Ann Hill, Jo Ann, and Enron HR Restructuring
- 1133 · L2 · J. Kean and Enron-Related Email Matters
- 149 · L1 · Enron Facilities, Safety and Security Network
- 1197 · L2 · Enron Leadership, Surveys, and Employee Communications

## Q28 · NEPOOL 재무보증과 선납 협상

*추세 · 응답 · 41초 · 읽은 보고서 4,036개 · 묶음 276개 · 점수 붙은 핵심 문장 22개*

**질문**

> 11월 말 엔론은 NEPOOL의 재무보증 요건을 어떤 방식으로 충족하고 있다고 설명했나? 12월에는 기존 보증에 어떤 문제가 생겼고, 기존 거래를 이어가기 위해 어떤 납부 방식을 협상했나?

**응답**

> 11월 말, EPMI와 EES는 Enron Corp.의 지급보증에 의존하지 않고 **6,000만 달러가 넘는 보증채권(bonds)을 게시해 NEPOOL의 재무보증 요건을 충족하고 있다**고 설명했다. [Data: Reports (2438, 384)]
>
> 12월에는 보증채권이 취소되면서 NEPOOL에서 잠재적인 신용경색 우려가 생겼다. 별도로 ISO New England는 EESI에 재무보증 불이행 통지를 보내 2001년 12월 21일까지 시정하도록 요구했고, Safeco는 Enron의 파산 신청 뒤 보증 신용을 더 제공하지 않겠다고 통보했다. [Data: Reports (2438, 214)]
>
> 기존 수익권 거래(in-the-money agreements)를 계속 서비스하기 위해 Enron 측은 ISO-NE 및 NEPOOL과 재무보증 정책의 **일시적 유예**를 협상했다. 지급 방안으로는 12월 27일부터 EPMI·EES·EEMC가 에너지 및 NEPOOL 서비스 비용을 **3일 단위로 선납**하고, NEPOOL이 비용을 추산해 영업일마다 송금한 뒤 매월 정산하는 방식이 제안됐다. 에스크로 자금을 조성하는 방안도 언급됐지만 최종 승인을 기다리는 상태였다. 따라서 이 자료들은 방안의 제안·협상은 보여 주지만, 선납 방식이나 에스크로가 최종 합의되어 실제 시행됐는지는 확인해 주지 않는다. [Data: Reports (2438, 384)]

**응답이 인용한 보고서**

- 2438 · L2 · NEPOOL, ISO-NE, and FERC Market Governance
- 384 · L1 · Enron EPMI, FERC, and NEPOOL Power Markets
- 214 · L1 · Enron Energy Companies and ISO New England

## Q29 · 교토의정서 이행과 배출권거래

*추세 · 응답 · 43초 · 읽은 보고서 4,036개 · 묶음 276개 · 점수 붙은 핵심 문장 36개*

**질문**

> 5월 덴마크 의회의 조치부터 7월 본(Bonn) 회의와 10월 유럽위원회의 배출권거래제 초안까지, 교토의정서 비준 준비와 시장 규칙은 어떻게 구체화됐나? 본 회의에서 시장 기반 수단의 사용량에 정량적 상한을 두기로 했는지와 유럽위원회 초안이 단계별로 어떤 온실가스를 다루려 했는지를 설명하라.

**응답**

> ### 시기별 구체화
>
> **5월 덴마크:** 2001년 5월 29일 덴마크 의회는 88대 9로 덴마크가 교토의정서의 EU 공동 비준 절차에 참여하도록 하는 결의안을 승인했다. 에너지 장관 스벤 아우켄도 의정서와 기후협상의 지속을 지지했다. 이는 비준을 위한 정치적 조치였지만, 이 단계에서 시장 규칙의 세부 내용까지 정해졌다는 근거는 없다. [Data: Reports (2717, 426)]
>
> **7월 본(Bonn) 회의:** 보고서에 따르면 178개국 대표가 교토의정서 규칙에 합의했고, 회의에서는 정치적 쟁점과 의정서 이행 방안이 다뤄졌다. 배출권거래, 개발도상국의 감축사업을 위한 청정개발체제(CDM), 선진국 간 사업을 위한 공동이행(JI)도 시장 기반 수단으로 언급된다. 그러나 제공된 자료는 이 수단의 사용량에 정량적 상한을 두기로 합의했는지 밝히지 않으므로, 상한의 합의 여부나 수치는 확인할 수 없다. 배출권 이월 제한 가능성에 관한 언급은 시장 기반 수단 전반의 사용량 상한과는 별개다. [Data: Reports (556, 2996, 3290, 565, +more)]
>
> **10월 유럽위원회:** 유럽위원회의 기후정책 묶음에는 EU의 교토의정서 비준을 위한 법적 수단과 배출권거래제 지침 초안이 포함됐다. 초안은 1단계(2005~2007년)와 2단계(2008~2012년)로 시행하는 구상이었으며, 2단계에는 할당 규칙을 조화하고 적용 온실가스 범위를 확대하는 내용이 제시됐다. 다만 보고서에는 각 단계의 대상 온실가스 목록이 없어, 구체적으로 어떤 가스를 어느 단계에서 다루려 했는지는 확인할 수 없다. 또한 초안의 최종 채택 여부도 자료에 나와 있지 않다. [Data: Reports (3365, 565)]

**응답이 인용한 보고서** (목록 일부 생략: +more)

- 2717 · L2 · Denmark, Wind Energy, and Kyoto Policy
- 426 · L1 · Nordic Energy Markets, Vestas, and Enron
- 556 · L1 · Germany’s Energy Market: E.ON, RWE, and Gas Access
- 2996 · L2 · Kyoto Protocol, Bonn Agreement, and U.S. Climate Policy
- 3290 · L2 · Bonn Climate Negotiations and Kyoto Rules Agreement
- 565 · L1 · European Commission, EU Energy Markets, and EDF
- 3365 · L2 · EU Climate Change Package and Emissions Trading Directive

## Q30 · 다볼 발전사업 협상

*추세 · 응답 · 65초 · 읽은 보고서 4,036개 · 묶음 276개 · 점수 붙은 핵심 문장 96개*

**질문**

> 4월 다볼 발전회사가 마하라슈트라 주정부에 보낸 중재 통지의 쟁점은 무엇이었나? 7월 켄 레이가 희망한 인수 주체와 11월 매각 자문보고서가 자금 조달을 검토한 후보는 각각 누구였나? 11월에 검토한 이전 통지를 보내면 어떤 절차가 시작되는지도 설명하라.

**응답**

> ### 4월 중재 통지
>
> 보고서들은 2001년 4월 DPC가 마하라슈트라 주정부에 보낸 중재 통지와 관련해, 주정부가 지원협정상 의무를 이행하지 않았다는 DPC 측 주장과 MSEB의 미지급 전력대금 문제가 있었다고 설명합니다. 당시 분쟁의 배경에는 전력구매계약(PPA) 취소·재협상 및 전력 구매 중단도 포함됐습니다. 다만 통지서의 정확한 청구 항목이나 문구는 자료만으로 확정할 수 없으며, 이는 DPC 측 주장이지 위반이 확정됐다는 뜻은 아닙니다. [Data: Reports (418, 2636, 2680, 2669, +more)]
>
> ### 인수 주체와 자금 조달 후보
>
> 7월 켄 레이가 희망한 인수 주체는 보고서에 명시되어 있지 않습니다. 타타 파워와의 탐색적 협의, NTPC의 잠재적 매수자 거론 등은 별도로 기록돼 있지만, 어느 쪽도 레이가 희망한 인수 주체였다고 단정할 근거는 없습니다. [Data: Reports (2670, 2699, 2677, 418)]
>
> 11월 매각 자문보고서가 자금 조달을 검토한 후보 역시 확인되지 않습니다. 다른 기록에 나오는 잠재적 매수자나 금융기관을 그 자문보고서의 검토 후보로 간주할 수는 없습니다. [Data: Reports (418, 2670, 2683, 414, +more)]
>
> ### 11월 통지의 절차적 효과
>
> 11월에 검토된 이전 통지를 보내면 회사의 가치평가 절차가 시작될 예정이었다고 보고서는 설명합니다. 다만 통지가 실제 발송됐거나 매각이 완료됐다는 내용은 확인되지 않습니다. 별도로, 예비 계약종료 통지는 당사자들에게 11월까지 협상할 기회를 주고 사업 포기 절차의 첫 단계가 되는 것으로 보도됐습니다. 자료는 이 계약종료 통지와 가치평가를 시작하는 이전 통지가 같은 통지였다고 밝히지 않습니다. [Data: Reports (418, 2674, 2684, 2699)]

**응답이 인용한 보고서** (목록 일부 생략: +more)

- 418 · L1 · Dabhol Power Project: Enron, DPC, and MSEB
- 2636 · L2 · Dabhol Power Dispute and Indian Government
- 2680 · L2 · Maharashtra Government and Dabhol Power Dispute
- 2669 · L2 · Dabhol Power Company, Enron, and the Maharashtra Dispute
- 2670 · L2 · MSEB–Dabhol Power Dispute and Renegotiations
- 2699 · L2 · Dabhol Power Project, Indian Financial Institutions, and Tata Power
- 2677 · L2 · Dabhol Power Company, Enron, and the MSEB Dispute
- 2683 · L2 · Enron, Dabhol Power Co. and the MSEB Dispute
- 414 · L1 · Enron India, Dabhol and the Lender Dispute
- 2674 · L2 · Dabhol Power Company Transfer Notice
- 2684 · L2 · Dabhol Power Dispute: DPC, MSEB and Lenders

