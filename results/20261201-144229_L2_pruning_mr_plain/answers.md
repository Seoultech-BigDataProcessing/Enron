# 질문 응답 기록

- 실행: 2026-12-01T15:02:47+09:00 (갱신 2026-12-01T15:21:21+09:00)
- 설정: 층 2 · 동적 선택 끔 · 응답 형식 Multiple Paragraphs · 질문만 전송 · 모델 gpt-6-luna
- 맵리듀스 작업: Map 지시문 `설정 그대로` · 묶음 글의 엔티티·관계 인용 지움 (docs/mapreduce.md)
- 진행: 15 / 15문항 기록 (응답 15, 답 없음 0)
- 추정 사용량: 입력 20,946,079 · 출력 1,259,832 토큰 ≈ $2.40 (map 단계 토큰 × 캐시 없는 단가 기준 추정이라 캐시가 적용되면 실제는 더 낮다. 정확한 금액은 OpenAI 콘솔)
- 응답의 `[Data: Reports (n)]`에서 n은 커뮤니티 보고서 번호다 (community_reports.parquet의 community 열).

| ID | 주제 | 상태 | 인용 보고서 수 |
|---|---|---|---|
| Q31 | 자료의 주요 주제 | 응답 | 15 |
| Q32 | 엔론이 상대한 정부·규제기관 | 응답 | 15 |
| Q33 | 엔론과 얽힌 에너지 기업 | 응답 | 20 |
| Q34 | 엔론이 공들인 주 | 응답 | 15 |
| Q35 | 엔론 사업부의 비중 | 응답 | 15 |
| Q36 | 엔론의 사업 | 응답 | 15 |
| Q37 | 정부·규제 업무 조직의 일 | 응답 | 25 |
| Q38 | 미국 밖 사업과 규제 대응 | 응답 | 43 |
| Q39 | 엔론이 대응한 연방 정책 | 응답 | 36 |
| Q40 | 엔론이 함께한 업계 단체 | 응답 | 45 |
| Q41 | 엔론의 2001년 | 응답 | 17 |
| Q42 | 캘리포니아 전력위기 | 응답 | 24 |
| Q43 | 연방 전력시장 개편 | 응답 | 19 |
| Q44 | 재무 위기에서 파산까지 | 응답 | 26 |
| Q45 | 기후·대기 규제 논의 | 응답 | 21 |

## Q31 · 자료의 주요 주제

*상위 몇 개 (포괄) · 응답 · 44초 · 읽은 보고서 792개 · 묶음 75개 · 점수 붙은 핵심 문장 225개*

**질문**

> 자료 전체에서 가장 중요한 주제 세 가지는 무엇인가?

**응답**

> 자료 전체에서 가장 중요한 주제 세 가지는 다음과 같습니다.
>
> 1. **2000~2001년 캘리포니아 전력 위기와 대응**  
>    전력 부족과 도매가격 급등, 정전 우려가 유틸리티의 재정난과 맞물렸습니다. 주정부는 긴급 전력 구매와 장기 계약, 재정 지원·채권 조달 등을 추진하거나 검토했고, 비용을 소비자·주주·공공 재정 중 누가 부담할지를 두고 분쟁이 이어졌습니다. PG&E의 파산 절차, Southern California Edison의 비용 회수와 구제안, DWR의 전력 조달도 주요 쟁점입니다. 공급 억제나 가격 조작 의혹은 기록되어 있지만, 자료가 위법성을 확정하지는 않습니다. [Data: Reports (1615, 261, 1415, 270, 1732, +more)]
>
> 2. **에너지 시장의 규제·감독과 시장 설계**  
>    FERC와 CPUC 등을 중심으로 전력 가격·환급, CAISO 운영과 신뢰도, Direct Access, 송전망 및 지역송전기구(RTO), 가스 파이프라인 접근과 용량 배분이 논의됐습니다. 캘리포니아뿐 아니라 미국 여러 지역과 해외 시장의 자유화·시장 규칙 개편도 다뤄집니다. 많은 기록이 제안·심의·조사 단계의 사안을 설명하므로, 모든 조치가 시행됐거나 혐의가 입증됐다고 볼 수는 없습니다. [Data: Reports (381, 2529, 1922, 2494, 406, +more)]
>
> 3. **Enron의 정부·규제 업무와 사업 전략의 연결**  
>    Enron의 Government Affairs 조직과 관련 인사들은 규제 절차와 입법 동향을 추적하고, 의견서·정책 자료를 준비하며, 공직자·규제기관·업계와 소통했습니다. 활동은 전력·가스 시장뿐 아니라 통신과 국제 사업에도 걸쳐 있었고, 규제 정보와 위험 분석은 사업 개발·거래·시장 진입과 맞물렸습니다. 이처럼 폭넓은 정책 참여가 기록돼 있지만, 그 자체만으로 위법 행위나 규정 준수 여부를 입증하지는 않습니다. [Data: Reports (323, 1086, 1051, 75, 873, +more)]

**응답이 인용한 보고서** (목록 일부 생략: +more)

- 1615 · L2 · California Electricity Crisis and Enron
- 261 · L1 · SCE, Enron, and California Energy Restructuring
- 1415 · L2 · PG&E Bankruptcy, Reorganization, and Energy-Market Disputes
- 270 · L1 · California Energy Crisis and Gray Davis Administration
- 1732 · L2 · DWR and California’s Power Procurement
- 381 · L1 · FERC, Enron, and Energy-Market Regulation
- 2529 · L2 · FERC, CAISO, and U.S. Energy Market Oversight
- 1922 · L2 · New York Energy Markets, Infrastructure, and Related Activity
- 2494 · L2 · Pat Wood, FERC, and Energy Market Policy
- 406 · L1 · Western Electricity Markets and RTO Development
- 323 · L1 · Enron Government Affairs and Richard Shapiro
- 1086 · L2 · Enron European Government & Regulatory Affairs
- 1051 · L2 · Steve and Enron’s Transition, Government Affairs, and Communications Network
- 75 · L0 · Enron Government Affairs and Risk Operations
- 873 · L2 · Susan Mara and Enron’s California Regulatory Affairs

## Q32 · 엔론이 상대한 정부·규제기관

*상위 몇 개 (포괄) · 응답 · 45초 · 읽은 보고서 791개 · 묶음 75개 · 점수 붙은 핵심 문장 134개*

**질문**

> 엔론이 가장 자주 상대한 정부·규제기관 세 곳은 어디인가?

**응답**

> 자료에는 기관별 접촉 횟수나 비교 가능한 빈도 집계가 없어, 엔론이 가장 자주 상대했던 세 곳을 정확히 순위 매기거나 확정할 수 없습니다.
>
> 반복적으로 가장 두드러지는 기관은 연방에너지규제위원회(FERC)입니다. 엔론은 전력·가스 시장 규제, 송전 및 시장 규칙, 규제 절차와 환급 문제에서 FERC와 관련된 활동을 했습니다 [Data: Reports (381, 323, 383, 980, 396, +more)]. 캘리포니아 공공사업위원회(CPUC)도 직접접속, 요금 및 캘리포니아 에너지시장 관련 규제 사안에서 반복적으로 등장합니다 [Data: Reports (267, 4, 873, 88, 263, +more)].
>
> 그러나 세 번째 기관은 자료만으로 특정하기 어렵습니다. 텍사스 PUCT, 캘리포니아 수자원부(DWR), CFTC 등 여러 기관이 주요 사례로 언급되지만, 이들을 접촉 빈도 기준으로 비교할 근거는 제시되어 있지 않습니다 [Data: Reports (2406, 59, 569, 1109, 827, +more)].

**응답이 인용한 보고서** (목록 일부 생략: +more)

- 381 · L1 · FERC, Enron, and Energy-Market Regulation
- 323 · L1 · Enron Government Affairs and Richard Shapiro
- 383 · L1 · FERC, the California Energy Crisis, and Enron
- 980 · L2 · Enron Government Affairs, Regulatory Network, and Leadership
- 396 · L1 · FERC, RTO Policy, and Electricity Market Oversight
- 267 · L1 · California Public Utilities Commission and Energy-Crisis Response
- 4 · L0 · Enron, California Utilities, and Energy-Crisis Oversight
- 873 · L2 · Susan Mara and Enron’s California Regulatory Affairs
- 88 · L1 · Enron’s California Energy Policy Network
- 263 · L1 · CPUC Energy Regulation and Direct Access
- 2406 · L2 · FERC and California Energy-Market Oversight
- 59 · L0 · Enron, ERCOT, and Texas Electricity Market Reform
- 569 · L1 · Paul Hennemeyer’s Enron Regulatory and Market Operations
- 1109 · L2 · Howard Fromer, Enron, and New York Energy Markets
- 827 · L2 · Enron Regulatory Affairs: James D. Steffes and Tom Hoatson

## Q33 · 엔론과 얽힌 에너지 기업

*상위 몇 개 (포괄) · 응답 · 83초 · 읽은 보고서 1,445개 · 묶음 125개 · 점수 붙은 핵심 문장 121개*

**질문**

> 엔론과 그 자회사를 빼면 가장 자주 등장하는 에너지 기업 세 곳은 어디인가?

**응답**

> 제공된 자료만으로는 기업별 전체 등장 횟수를 비교해 **정확한 상위 3곳을 확정할 수 없습니다**. 요약에서 반복적으로 확인되는 기업은 **PG&E**와 **Southern California Edison(SCE/Edison)**입니다. PG&E는 캘리포니아 전력·규제, 파산 및 재정 관련 기록에, SCE는 전력 정책·요금·규제 및 에너지 위기 관련 기록에 등장합니다. [Data: Reports (1790, 1127, 1002, 609, 3120, +more)] [Data: Reports (1698, 876, 1741, 2306, 1814, +more)]
>
> 세 번째로는 **Dynegy**가 유력한 후보지만, **Reliant Energy**, **El Paso** 등도 여러 요약에서 반복적으로 언급되어 이들 사이의 순위를 정할 근거는 부족합니다. 따라서 자료가 뒷받침하는 답은 PG&E와 SCE가 두드러지며, 세 번째 기업은 확정할 수 없다는 것입니다. [Data: Reports (1641, 1184, 1863, 1180, 361, +more)] [Data: Reports (1801, 216, 1308, 3198, 220, +more)]

**응답이 인용한 보고서** (목록 일부 생략: +more)

- 1790 · L2 · PG&E Corp, Pacific Gas & Electric, and Bob Glynn
- 1127 · L2 · Enron Correspondents in California Energy Proceedings
- 1002 · L2 · Bryan Gottfredson and Enron Project Work
- 609 · L1 · SEC–Enron Inquiry and Oversight Network
- 3120 · L2 · U.S. Congress and Federal Energy Policy
- 1698 · L2 · California Electricity Policy and Consumer Advocacy
- 876 · L2 · California Regulatory Calls and Enron-Related Matters
- 1741 · L2 · California PUC, Edison, and Utility Rate Proceedings
- 2306 · L2 · Nevada Power, Enron, and Nevada Electricity Matters
- 1814 · L2 · California Energy Legislation: Hertzberg, Keeley, and the Assembly
- 1641 · L2 · California Electricity Crisis: Sellers, Generators, and Investigations
- 1184 · L2 · Enron–Dynegy Proposed Back-to-Back Transaction
- 1863 · L2 · El Paso Natural Gas and California Market Proceedings
- 1180 · L2 · Dynegy–Enron Merger and Energy-Regulatory Community
- 361 · L1 · Nevada Power Emergency, Nevada Power, and State Regulators
- 1801 · L2 · California Power Crisis: FERC, Reliant Energy, and Williams
- 216 · L1 · Enron North America, Cinergy, and Related Energy Assets
- 1308 · L2 · Enron North America–Cinergy Southeast Generation Asset Transfer
- 3198 · L2 · El Paso and California Gas Market Proceedings
- 220 · L1 · Enron North America (ENA) Energy and Regulatory Network

## Q34 · 엔론이 공들인 주

*상위 몇 개 (포괄) · 응답 · 62초 · 읽은 보고서 1,429개 · 묶음 125개 · 점수 붙은 핵심 문장 161개*

**질문**

> 엔론의 정부·규제 업무에서 비중이 가장 큰 미국의 주 세 곳은 어디인가?

**응답**

> 자료에는 엔론의 정부·규제 업무를 주별로 비교한 수치나 공식 순위가 없어, 비중이 가장 큰 세 주를 확정할 수는 없습니다. 다만 **캘리포니아가 가장 두드러진 주**로 반복해서 나타납니다. 전력 위기 대응, CPUC 절차, 전력시장 규제와 조달, 요금·계약 관련 업무가 폭넓게 기록되어 있습니다 [Data: Reports (277, 274, 830, 1071, 2324, +more)].
>
> 텍사스와 일리노이도 PUC·ERCOT 관련 업무, 면허 및 ComEd 요금 사안 등으로 언급되지만, 자료만으로 이 두 주를 확정적인 2·3위라고 할 수는 없습니다 [Data: Reports (83, 33, 209, 2352, 131, +more)]. 다른 기록에서는 오리건, 펜실베이니아, 네바다 등도 주요 사례로 다뤄져 주별 상대 비중은 판단하기 어렵습니다 [Data: Reports (1816, 1838, 2177, 1642, 1694, +more)]. 따라서 신뢰성 있게 말할 수 있는 결론은 **캘리포니아가 가장 두드러지며, 나머지 두 주는 확정할 수 없다**는 것입니다.

**응답이 인용한 보고서** (목록 일부 생략: +more)

- 277 · L1 · California Energy Crisis: Edison, Gray Davis, and the Legislature
- 274 · L1 · Gray Davis and California’s Electricity Crisis
- 830 · L2 · Enron Regulatory Network: Vicki Sharp and Jim Steffes
- 1071 · L2 · Enron Government Affairs, Compliance, and Risk Operations
- 2324 · L2 · Jeffrey Skilling, Enron, and the California Energy Crisis
- 83 · L1 · Enron California Energy Policy and Regulatory Network
- 33 · L0 · Enron Government Affairs and Broadband Services
- 209 · L1 · Enron Environmental Strategies and Energy Services Network
- 2352 · L2 · FERC, Enron, and U.S. Energy Regulation
- 131 · L1 · Enron California Energy and Regulatory Network
- 1816 · L2 · John Burton, California Energy Policy, and Enron Oversight
- 1838 · L2 · Mirant Corp. and California’s Electricity Market
- 2177 · L2 · Washington, DC Energy Policy Network: Enron, Dynegy, and California
- 1642 · L2 · California Electricity Crisis and Market-Policy Response
- 1694 · L2 · San Diego Gas & Electric and California’s Electricity Crisis

## Q35 · 엔론 사업부의 비중

*상위 몇 개 (포괄) · 응답 · 53초 · 읽은 보고서 827개 · 묶음 75개 · 점수 붙은 핵심 문장 146개*

**질문**

> 가장 자주 다뤄진 엔론의 사업부나 자회사 세 곳은 어디인가?

**응답**

> 자료에는 사업부·자회사별 언급 횟수가 집계되어 있지 않아 **정확한 상위 3곳이나 순위는 확정할 수 없습니다**. 다만 반복적으로 다뤄진 사례를 기준으로 꼽으면 다음 세 곳이 두드러집니다.
>
> - **Enron Energy Services(EES)** — 고객·소매 에너지 사업, 규제·인허가, 담보 및 재무보증 문제 등 여러 주제로 언급됩니다 [Data: Reports (203, 113, 1044, 1260, 83, +more)].
> - **Enron Broadband Services(EBS)** — 광대역·통신 사업, 규제 업무, 제휴·거래 제안, 재정 압박과 구조조정 등이 다뤄집니다 [Data: Reports (626, 621, 3609, 3588, 622, +more)].
> - **Enron India / Dabhol Power Company(DPC)** — Dabhol 발전사업을 둘러싼 전력요금 미지급, 계약·중재 분쟁, 자금조달 및 지분 매각 논의가 반복해서 등장합니다 [Data: Reports (105, 12, 348, 2631, 347, +more)].
>
> 이는 언급 횟수를 직접 센 순위가 아니라, 자료에서 반복적으로 확인되는 주제와 비중을 바탕으로 한 요약입니다. Enron Europe, EnronOnline, Government Affairs 등도 여러 보고서에서 두드러지지만, 제공된 정보만으로 이들 사이의 빈도 우열을 정할 수는 없습니다.

**응답이 인용한 보고서** (목록 일부 생략: +more)

- 203 · L1 · Enron Energy Services and Stacey Bolton
- 113 · L1 · Enron Regulatory, Energy Operations, and Financial Assurance Network
- 1044 · L2 · Enron Net Works and Enron Technology Leadership
- 1260 · L2 · Enron Energy Services: Energy Markets, Customers, and Oversight
- 83 · L1 · Enron California Energy Policy and Regulatory Network
- 626 · L1 · Enron Broadband Services, Microsoft, and Blockbuster
- 621 · L1 · Enron Government Affairs: Lara Leibman and Maggy Huson
- 3609 · L2 · Macrovision, Enron Licensing, and Sunnyvale
- 3588 · L2 · Enron Workforce Departures and Reorganizations
- 622 · L1 · Enron Government Affairs and EBS Policy Network
- 105 · L1 · Enron and Its Government Affairs Network
- 12 · L0 · Enron India, Dabhol and Global Assets
- 348 · L1 · Enron Corp. and Its Energy-Market Network
- 2631 · L2 · Enron Corp. and Its Energy, Trading, and Regulatory Network
- 347 · L1 · Enron Corporation: Financial Distress, Partnerships, and Oversight

## Q36 · 엔론의 사업

*전부 나열 (포괄) · 응답 · 39초 · 읽은 보고서 1,173개 · 묶음 100개 · 점수 붙은 핵심 문장 273개*

**질문**

> 엔론은 무슨 일을 하는 회사인가?

**응답**

> 엔론은 미국 휴스턴에 본사를 둔 에너지·상품 기업으로, 천연가스 파이프라인 사업에서 출발해 전력과 천연가스의 생산·거래·마케팅, 발전, 공급 및 에너지 인프라 사업으로 영역을 넓혔습니다. 특히 에너지 거래와 도매 마케팅이 핵심 사업이었습니다. [Data: Reports (105, 980, 348, 2631, 2195, +more)]
>
> 전력·가스의 도매 거래뿐 아니라 소매 고객과 기업에 에너지 공급 계약 및 관련 서비스를 제공했고, 공급 계약 협상과 에너지 가격 위험 관리에도 관여했습니다. EnronOnline은 에너지 거래를 위한 플랫폼으로 언급됩니다. [Data: Reports (1203, 2198, 216, 1199, 306, +more)]
>
> 따라서 엔론은 단순한 파이프라인 회사라기보다, 전력과 천연가스를 중심으로 거래·판매·공급하고 발전 및 관련 에너지 사업도 수행한 회사로 설명할 수 있습니다. [Data: Reports (183, 175, 2660, 2206, 1615)]

**응답이 인용한 보고서** (목록 일부 생략: +more)

- 105 · L1 · Enron and Its Government Affairs Network
- 980 · L2 · Enron Government Affairs, Regulatory Network, and Leadership
- 348 · L1 · Enron Corp. and Its Energy-Market Network
- 2631 · L2 · Enron Corp. and Its Energy, Trading, and Regulatory Network
- 2195 · L2 · Enron Corp.: Energy Markets, Oversight, and Financial Crisis
- 1203 · L2 · Enron Energy Services (EES) and Its Energy Markets
- 2198 · L2 · Aquila Inc. and Enron Trading Relationship
- 216 · L1 · Enron North America, Cinergy, and Related Energy Assets
- 1199 · L2 · Enron Networks and EWS Operations
- 306 · L1 · Enron Online and Federal Market Oversight
- 183 · L1 · Enron: Environmental Strategy, Operations, and Restructuring
- 175 · L1 · Enron, Energy Deregulation, and Andre Meade
- 2660 · L2 · Enron and Reuters Energy-Market Coverage
- 2206 · L2 · Enron's Conference Calls and Dynegy Cash Infusion
- 1615 · L2 · California Electricity Crisis and Enron

## Q37 · 정부·규제 업무 조직의 일

*전부 나열 (포괄) · 응답 · 133초 · 읽은 보고서 4,036개 · 묶음 276개 · 점수 붙은 핵심 문장 943개*

**질문**

> 엔론의 정부·규제 업무 조직은 어떤 일들을 했나?

**응답**

> 자료에 따르면, Sue Nord가 이끈 Enron Government Affairs 팀은 규제·입법 전략을 세우고, 대외 소통을 조정하며, 회사의 정책 입장과 규제기관 제출 자료를 조율했습니다. 이 팀은 EBS 업무도 지원했습니다. 다만 기록만으로는 Enron의 정부·규제 업무 조직 전체의 공식 구성이나 권한, 업무 범위를 확정하기 어렵습니다. 따라서 아래 내용은 문서에 나타난 관련 활동을 요약한 것입니다. [Data: Reports (3577, 396, 1127, 1091, 1077, +more)]
>
> 주요 업무는 에너지 정책과 시장 규칙을 살피고 Enron의 입장을 마련해 정부·규제기관과 정책결정자에게 전달하는 것이었습니다. FERC, CPUC, CAISO, RTO 등과 관련된 절차에서 의견서·신청서·재심 요청·증언 자료를 준비하거나 검토하고, 규제 명령과 제출 일정을 추적하며, 브리핑과 증거자료를 마련했습니다. 전력시장 구조, 송전망 접근, 신뢰도 기준, 전력요금과 가격 규제, 캘리포니아 에너지 사안 등이 다뤄졌습니다. [Data: Reports (90, 1327, 83, 82, 10, +more)]
>
> 또한 에너지 관련 법안과 업계 표준·시장 관행에 관한 회사 입장을 조율하고, 의회·정부 관계자 및 업계 단체와의 회의나 연락을 준비했습니다. 주별 정책·규제 동향도 살펴 사업부의 대응을 지원했습니다. 기록에는 통신 분야의 FCC 절차, CLEC 인허가·요금표 업무 등도 포함되어 있어, 관련 업무가 에너지에만 한정되지는 않았습니다. [Data: Reports (1087, 4026, 323, 13, 113, +more)] [Data: Reports (326, 322, 898, 3569, 899, +more)]
>
> 이런 활동은 사업부의 규제 대응과 승인 지원, 규제 위험 관리 및 사업 기회 검토에도 연결됐습니다. 다만 기록은 각 활동의 최종 성과나 법규 준수 여부까지 일관되게 보여주지는 않으며, 모든 사례를 특정 정부·규제 부서가 직접 수행했다고 단정할 수는 없습니다. [Data: Reports (75, 2034, 738, 1071, 1086)]

**응답이 인용한 보고서** (목록 일부 생략: +more)

- 3577 · L2 · Sue Nord and Enron Government Affairs
- 396 · L1 · FERC, RTO Policy, and Electricity Market Oversight
- 1127 · L2 · Enron Correspondents in California Energy Proceedings
- 1091 · L2 · Enron and European Energy, Trading, and Regulation
- 1077 · L2 · Enron–ComEd Electricity Market Discussions
- 90 · L1 · Enron Western Energy Regulatory Affairs Network
- 1327 · L2 · ENA, Enron, and Energy-Regulatory Affairs
- 83 · L1 · Enron California Energy Policy and Regulatory Network
- 82 · L1 · Enron Regulatory and Commercial Affairs Network
- 10 · L0 · PJM, Enron, and Western Electricity Markets
- 1087 · L2 · Enron Government Affairs and Margaret Huson
- 4026 · L2 · Enron Government Affairs and Project Tracking
- 323 · L1 · Enron Government Affairs and Richard Shapiro
- 13 · L0 · Enron Regulatory Affairs, NERC, and Electricity Standards
- 113 · L1 · Enron Regulatory, Energy Operations, and Financial Assurance Network
- 326 · L1 · Enron Washington Affairs: Linda Robertson and Steve Kean
- 322 · L1 · Enron Government Affairs: John Shelk, Sarah Novosel, and FERC Policy
- 898 · L2 · Enron Government Affairs and Regulatory Network
- 3569 · L2 · Lara Leibman and Enron Government Affairs
- 899 · L2 · Mona Petrochko, Joseph Alamo & Enron Government Affairs
- 75 · L0 · Enron Government Affairs and Risk Operations
- 2034 · L2 · Enron Government Affairs and Regulatory Engagement
- 738 · L1 · Enron Government Affairs and Project Tracking
- 1071 · L2 · Enron Government Affairs, Compliance, and Risk Operations
- 1086 · L2 · Enron European Government & Regulatory Affairs

## Q38 · 미국 밖 사업과 규제 대응

*전부 나열 (포괄) · 응답 · 51초 · 읽은 보고서 825개 · 묶음 75개 · 점수 붙은 핵심 문장 311개*

**질문**

> 엔론은 미국 밖에서 어떤 사업과 규제 대응을 했나?

**응답**

> ## 인도: 다볼 발전사업과 분쟁 대응
>
> 미국 밖에서 가장 큰 사업은 인도 마하라슈트라주의 다볼(Dabhol) 발전사업이었다. 엔론은 Dabhol Power Company(DPC)의 지분 65%를 보유했고, 계획 용량은 총 2,184MW였다. 740MW 1단계는 가동됐고 1,444MW 2단계는 계획돼 있었으며, 마하라슈트라주 전력위원회(MSEB)가 유일한 전력 구매자였다. 전력요금의 부담 가능성, 청구액과 미지급 대금을 둘러싸고 갈등이 커지자 MSEB는 전력 구매를 중단했고, 발전소 운영과 2단계 공사도 멈췄다. [Data: Reports (418, 2679, 1159, 2677, 435, +more)]
>
> DPC와 엔론은 미수금 회수를 요구하고 중재 절차를 추진했으며, 신용장과 인도 중앙정부의 반대보증을 활용하거나 행사하겠다고 통지·위협했다. 당사자들은 전력구매계약 재협상도 논의했고, 분쟁은 정부 간 협의와 법원 절차로 이어졌다. 런던 법원은 주정부가 국제중재에 법적으로 이의를 제기하는 조치를 취하는 데 제약을 가했다. 엔론은 지분 매각과 인도 사업 철수도 검토했고, 최소 10억 달러에 지분을 매각하려 했으나 인도 정부가 매입 제안을 거부한 기록이 있다. 다만 자료는 매각 완료나 분쟁의 최종 해결·법적 책임을 확인하지 않는다. [Data: Reports (2668, 2636, 419, 2643, 2680, +more)]
>
> ## 에너지 사업과 시장·규제 대응
>
> 유럽에서는 전력·가스 거래와 시장 진입을 추진하면서 국경 간 거래, 제3자 네트워크 접근, 공급·거래 사업의 분리, 경쟁 및 시장 개방 정책에 대응했다. Enron Europe의 정부·규제 업무는 EU와 각국의 정책 논의, 규제기관·산업단체와의 협의, 독일 에너지법 개정 논의 등을 다뤘다. 영국의 NETA·전력시장 개편과 북유럽 시장제도에도 관여했고, Skagerrak 케이블 용량을 경매하자는 제안 뒤 Nord Pool에 매일 1,000MW를 제공하는 경매가 이뤄졌다. 이는 시장 규칙에 대한 정책 대응을 보여주지만, 개별 활동이 규제 결과를 초래했다는 뜻은 아니다. [Data: Reports (24, 1090, 1080, 3378, 1081, +more)]
>
> 유럽 각국에서는 프랑스의 실물 전력 거래와 국경 가스 공급, 스페인의 1,200MW 아르코스 발전소 개발 및 가스 인프라 접근, 그리스의 송전 허가와 그리스–이탈리아 연계선 접근 문제 등이 기록돼 있다. 스위스 취리히 시립 전력회사 EWZ와의 거래 벤처는 시의회 승인을 받았지만 실제 운영 여부는 확인되지 않는다. 루마니아에서는 Petrom과 50대 50 가스 합작사를 설립해 가스 수입·판매를 추진했으나 수입과 운송망 접근에 어려움을 겪었고, 엔론은 2001년 지분을 Petrom에 넘겼다. [Data: Reports (557, 564, 567, 2638, 2333, +more)]
>
> 캐나다에서는 Enron Direct가 앨버타에서 상업 고객을 대상으로 가스·전력 소매사업을 시작하고 온타리오에도 진출했다. 온타리오 전력 소매업자 면허는 받았지만 가스 판매 면허 신청은 미결 상태였으며, 앨버타에서는 705MW 규모 Sundance B 전력구매계약(PPA)을 C$3억에 매입했다. 온타리오 시장 개방을 둘러싼 정부·업계 접촉과 홍보 계획도 있었으나, 시장 개방의 실제 일정과 시행 여부는 자료상 확정되지 않는다. [Data: Reports (3991, 3994, 726)]
>
> 브라질에서는 Elektro 전력사업, Cuiabá 발전 프로젝트, 가스 공급·인프라 사업을 추진하거나 검토했고, 전력시장 개혁과 규제 논의에도 관여했다. 가격 상한, 관세, 계약, 전력위기 및 시장협정 등에 대한 정책 제안과 업계 대응이 기록돼 있지만, 제안 채택 여부나 여러 사업의 최종 성과는 확인되지 않는다. [Data: Reports (32, 3494, 605, 604)]
>
> ## 그 밖의 국제 사업
>
> 아르헨티나에서는 계열사 Azurix가 부에노스아이레스주에서 30년 상수도·하수도 사업권을 운영해 71개 도시 약 250만 명에게 서비스를 제공했다. 주정부와 분쟁을 겪은 뒤 엔론은 물 사업 통합 전략을 접고 Azurix를 매각했다. 별도로 TGS의 면허·에너지 규제 분쟁 대응도 검토됐지만, 관련 법적 주장이나 계획된 대응의 결과는 자료에서 확정되지 않는다. [Data: Reports (651, 38, 643)]
>
> 영국에서는 1,875MW Teesside 가스발전소를 운영해 인근 산업체에 전력과 열을 공급했고, 터키에는 478MW Trakya 발전 프로젝트가 기록돼 있다. 일본에서는 Enron Japan의 가스·전력 시장 활동과 EPower 발전 개발, 시장 자유화 관련 정책 대응이 있었지만, 규제 승인·송전망 접근 지연과 사업 축소 또는 매각 검토도 언급된다. [Data: Reports (560, 2687, 633, 3618, 3614, +more)]
>
> 베네수엘라에서는 PDVSA가 최대 25% 지분을 보유하는 구상의 호세 LNG 사업에 7억 달러 규모 투자를 제안했으나, 대통령 승인이 필요한 제안 단계로 기록돼 실제 완공·운영은 확인되지 않는다. 볼리비아에서는 Transredes 관련 가스 운송·규제 활동이 있었고, 요금 산정 변경으로 유예 비용을 회수할 수 있는 체계가 마련됐다는 기록이 있으나 실제 회수액은 확인되지 않는다. 카타르의 Dolphin 가스 프로젝트에서는 엔론이 보유 지분 이전을 추진했고, 별도의 가스 파이프라인 사업에서 철수한 기록도 있다. [Data: Reports (3948, 724, 3692, 650, 2312, +more)]
>
> 통신 분야에서는 Enron Broadband Services가 아시아 대역폭 거래 사업을 추진하고 싱가포르를 기반으로 라이선스·규제 요건을 검토했으며, 한국에서도 규제상 장애물 조사와 현지 법률 자문을 계획했다. 자료는 아시아 각국에서 모든 허가가 취득됐거나 사업 성과가 실현됐다고 확인하지 않는다. [Data: Reports (3587, 3593, 3596)]

**응답이 인용한 보고서** (목록 일부 생략: +more)

- 418 · L1 · Dabhol Power Project: Enron, DPC, and MSEB
- 2679 · L2 · Enron–Dabhol–MSEB Power Dispute
- 1159 · L2 · Enron Government Affairs and Dabhol Communications
- 2677 · L2 · Dabhol Power Company, Enron, and the MSEB Dispute
- 435 · L1 · Enron’s Dabhol Power Project and Mumbai Network
- 2668 · L2 · Dabhol Power Project, Security and Contingency Planning
- 2636 · L2 · Dabhol Power Dispute and Indian Government
- 419 · L1 · Enron–Dabhol Project and Maharashtra Payment Dispute
- 2643 · L2 · Enron India Unit: Arbitration and Court Ruling
- 2680 · L2 · Maharashtra Government and Dabhol Power Dispute
- 24 · L0 · Enron’s European Energy and Regulatory Network
- 1090 · L2 · Enron Regulatory and Energy-Market Network
- 1080 · L2 · Enron Europe Leadership, Regulatory Affairs, and Communications
- 3378 · L2 · Paul Hennemeyer and Enron’s European Regulatory Affairs
- 1081 · L2 · Enron Europe Brussels Regulatory Affairs
- 557 · L1 · France’s Electricity and Gas Markets: RTE, CRE, and Market Liberalization
- 564 · L1 · Spain’s Energy Market, Enron Projects, and Regulation
- 567 · L1 · Greece Energy Market and Vicky Ha’s Trip
- 2638 · L2 · Enron–EWZ Zurich Power-Trading Venture
- 2333 · L2 · Petrom-Enron Gas SRL and SNP Petrom
- 3991 · L2 · Enron Direct and the AUMA Energy Supply Deal
- 3994 · L2 · Enron Canada Government Affairs and Sundance B PPA
- 726 · L1 · Ontario Energy Market: Enron and Aleck Dadson
- 32 · L0 · Enron, Luiz Maurer, and Brazil’s Energy Markets
- 3494 · L2 · Brazil Energy Market, Reform, and Enron
- 605 · L1 · Luiz Maurer, Enron, and Energy-Market Policy
- 604 · L1 · Brazil Energy Sector, Enron, and Regulatory Network
- 651 · L1 · Azurix, Enron, and the Buenos Aires Water Concession
- 38 · L0 · Enron EHS, Florida Energy, and Azurix
- 643 · L1 · Enron, TGS, and Argentina’s Energy Sector
- 560 · L1 · Enron’s Teesside Power Station Explosion and Outage
- 2687 · L2 · Trakya, U.S. Government and Turkey
- 633 · L1 · Landmark Conference, Enron, and Japan’s Electricity Reforms
- 3618 · L2 · METI, Enron Japan, and Electricity Reform
- 3614 · L2 · Japan Energy Reform, Brattle, and Enron
- 3948 · L2 · Venezuela, PDVSA, and Enron’s Jose LNG Proposal
- 724 · L1 · Jose LNG Project, Enron, PDVSA, and Venezuela
- 3692 · L2 · Transredes, Bolivia, and Gas Transportation Regulation
- 650 · L1 · Transredes, Edgar Zuleta, and Bolivia Energy Operations
- 2312 · L2 · Dolphin Project, Enron, and UAE Offsets Group
- 3587 · L2 · EBS and Technology for All Asia Expansion
- 3593 · L2 · Enron TARL Meetings and Related Business Correspondence
- 3596 · L2 · Xi Xi and Enron Telecommunications Affairs

## Q39 · 엔론이 대응한 연방 정책

*전부 나열 (포괄) · 응답 · 79초 · 읽은 보고서 1,441개 · 묶음 125개 · 점수 붙은 핵심 문장 533개*

**질문**

> 엔론은 연방 차원의 어떤 에너지·환경 정책과 규제 절차에 대응했나?

**응답**

> ### 전력시장·송전 규제
>
> 엔론은 연방에너지규제위원회(FERC)의 지역송전기구(RTO) 및 전력시장 구조 논의에 폭넓게 참여했다. 단일 RTO, PJM식 시장설계, 독립 송전회사 구조, 혼잡관리 방식인 locational marginal pricing(LMP)과 financial transmission rights(FTRs) 등을 지지하거나 제안했고, RTO 간 연계(seams), 송전요금·계획, 비용 회수, 시장감시와 완화 조치에도 대응했다. 일부 제안은 계획·검토 단계였으며, 실제 채택이나 시행 여부는 자료에서 확인되지 않는다 [Data: Reports (891, 2521, 411, 828, 1679, +more)].
>
> FERC의 각종 시장 규칙과 사건에도 의견서·항의서·청원 또는 답변을 준비하거나 제출했다. 여기에는 ICAP을 별도 상품으로 유지하는 데 대한 반대, ComEd 요금 사건 개입, ISO 감사 범위와 PJM 관련 제출, MISO 송전요건에 대한 우려, 캘리포니아 시장의 용량 거래 가격상한 관련 대응 등이 포함된다. 기록상 초안이나 제출 계획만 확인되는 경우도 있어, 모든 대응이 실제 제출됐거나 엔론의 입장이 받아들여졌다고 볼 수는 없다 [Data: Reports (381, 396, 388, 2487, 1331, +more)].
>
> FERC의 정보제출·보고 요건에는 행정 부담과 상업적으로 민감한 정보의 공개 가능성을 우려했다. 특히 거래별 추가 자료를 요구하는 공공사업자 제출 요건에 의견을 냈으며, 캘리포니아 전력판매 보고 명령과 천연가스 보고 요건에 대해서는 의견 제출이나 재심을 요청한 기록이 있다. 천연가스 보고 요건 재심은 기록 작성 당시 FERC의 결정 전이었다. 따라서 이런 기록은 엔론의 규제상 주장과 대응을 보여주지만 최종 판단까지 입증하지는 않는다 [Data: Reports (1064, 110, 94, 1006, 1332, +more)].
>
> ### 캘리포니아 전력 위기 및 환급
>
> 캘리포니아 전력시장과 관련해 엔론은 FERC의 가격 완화·시장감시 및 환급 절차에 대응했다. 2000년 10월 2일부터 2001년 6월 20일까지 CAISO에 판매한 전력의 환급 책임, 구매·판매 상계와 미수금 등을 검토했으며, 분석 오류를 수정한 뒤 내부 추정치 5,700만 달러가 제시됐다. 이는 최종 확정액이 아니며, 관련 심리는 재심 검토 중 무기한 중단된 것으로 기록돼 있다. 별도로 FERC 도매 환급 노출과 관련한 4천만 달러 준비금도 언급된다 [Data: Reports (2623, 944, 826, 401, 246)].
>
> 미 에너지부(DOE)가 공급자들에게 캘리포니아 판매를 요구한 긴급 명령에는 엔론이 강하게 반대했지만, 기록에 따르면 명령에는 전적으로 협조했다. 명령은 연장되지 않고 예정된 시점에 만료됐다 [Data: Reports (3040, 488)].
>
> ### 환경·신뢰도 및 기타 연방 정책
>
> 환경정책에서는 발전 부문의 NOx, SO₂, 수은을 국가 단위 배출총량거래제로 규제하는 다오염물질 정책안을 추진했다. 이 구상은 청정대기법과 신규오염원검토(NSR) 규정의 변경을 연계했으며, 제안 자체는 탄소 배출 상한을 지지하지 않았다. 엔론은 EPA의 NSR 검토와 관련한 회의·청문회에도 참여해 접근을 반영하려 했다. 이는 정책 제안과 영향력 행사 시도를 보여줄 뿐, EPA가 이를 채택했다는 뜻은 아니다 [Data: Reports (3033, 485, 3027, 15)].
>
> 전력 신뢰도와 보안 기준을 두고는 NERC의 기준 설정·준수 감시·집행 권한, FERC의 감독 역할, 신뢰도기구의 구조 등을 둘러싼 논의에 참여했다. 엔론 측은 NERC 운영정책·기술 표준과 시장정보 제한, 송전 혼잡 완화 등의 영향을 검토하고 회사 입장을 조율했으며, 대안 조직 EISB를 지지한 기록도 있다. 자료는 정책 대응을 보여주지만 최종 권한 배분이나 위반 사실을 확정하지 않는다 [Data: Reports (13, 389, 441, 452, 2780, +more)].
>
> 이 밖에 엔론은 연방 에너지 법안과 RTO·전력 신뢰도 입법 논의에 대응했고, 국가에너지정책개발그룹에 전력망 개방 의제를 제시했다. LNG 터미널의 FERC 관할권·오픈액세스, 마케팅 계열사 규칙, CFTC의 파생상품 감독 권한과 ‘에너지 면제’도 검토·논의했다. EnronOnline은 FERC 조사에 협조한 것으로 기록돼 있으나, 해당 자료만으로 위법성이나 모든 사안의 최종 결과를 판단할 수는 없다 [Data: Reports (2025, 3020, 168, 409, 318, +more)].

**응답이 인용한 보고서** (목록 일부 생략: +more)

- 891 · L2 · Janel Guerrero and Enron Policy Outreach
- 2521 · L2 · Southeast RTO Proceeding and Mediation
- 411 · L1 · FERC, California Energy Regulation, and RTO Policy
- 828 · L2 · Enron Email Network: D. Steffes, L. Nicolay, and Regulatory Operations
- 1679 · L2 · Enron Power Marketing Inc. and CDWR Power Proposals
- 381 · L1 · FERC, Enron, and Energy-Market Regulation
- 396 · L1 · FERC, RTO Policy, and Electricity Market Oversight
- 388 · L1 · Midwest RTOs: MISO, Alliance, Enron, and FERC
- 2487 · L2 · MISO, Enron, and Midwest RTO Market Development
- 1331 · L2 · FERC Comments and the ENA/EES Draft Response
- 1064 · L2 · Susan Lindberg and Enron Regulatory Affairs
- 110 · L1 · Enron Regulatory Affairs, Market Planning, and Power Projects
- 94 · L1 · Enron and California Energy Policy Network
- 1006 · L2 · Enron Regulatory and Energy-Market Network
- 1332 · L2 · FERC Rehearing Proceeding and Tolling Order
- 2623 · L2 · FERC, Judge Wagner, and Western Electricity Refund Proceedings
- 944 · L2 · Enron Government Affairs, Ray Alvarez, and California Refund Proceedings
- 826 · L2 · Enron California Utility and Regulatory Matters
- 401 · L1 · California ISO, FERC, and California Electricity Markets
- 246 · L1 · PGE, Enron, and Western Electricity Regulation
- 3040 · L2 · U.S. Department of Energy and California Energy Orders
- 488 · L1 · U.S. Department of Energy, Spencer Abraham, and California’s Energy Crisis
- 3033 · L2 · Enron and the Clean Power Group Multipollutant Initiative
- 485 · L1 · Enron, Jeff Keeler, and Multipollutant Policy
- 3027 · L2 · EPA, New Source Review, and Enron
- 15 · L0 · Enron, Federal Energy Policy, and California
- 13 · L0 · Enron Regulatory Affairs, NERC, and Electricity Standards
- 389 · L1 · FERC, Pat Wood, and the Regional Transmission Organization Debate
- 441 · L1 · Enron Regulatory Affairs and NERC Network
- 452 · L1 · NERC, FERC, and the Electricity Standards Debate
- 2780 · L2 · Charles Yeung, Enron, and NERC Policy
- 2025 · L2 · John Shelk, Enron, and Federal Electricity Policy
- 3020 · L2 · Cheney Energy Policy Group, Andrew Lundquist, and Enron
- 168 · L1 · Enron Government Affairs, Dabhol PR, and South America
- 409 · L1 · FERC Affiliate Rules, Dan Larcamp, and INGAA
- 318 · L1 · Lee Sachs, Jeff Girth, and Enron Energy Policy

## Q40 · 엔론이 함께한 업계 단체

*전부 나열 (포괄) · 응답 · 45초 · 읽은 보고서 815개 · 묶음 75개 · 점수 붙은 핵심 문장 227개*

**질문**

> 엔론은 어떤 업계 단체·연합과 함께 움직였나?

**응답**

> 엔론이 함께 움직인 업계 단체·연합은 사안과 지역에 따라 다양했습니다. 다만 기록 대부분은 공동 정책 대응, 회의·위원회 참여, 의견서 조율 등을 보여줄 뿐, 엔론의 **정식 회원 자격이나 공식 제휴**까지 확인해 주지는 않습니다.
>
> 미국 전력시장·규제 분야에서 가장 뚜렷한 사례는 엔론 주도의 **Clean Power Group**과 **ONE RTO Coalition**입니다. Clean Power Group은 Calpine, NiSource, Trigen Energy, El Paso와 함께 발전 부문 오염물질 규제안을 마련하고 정부 관계자들에게 제안했으며, ONE RTO Coalition은 PJM 기반의 단일 에너지 시장 구상을 지지했고 PJM 송전 소유자들도 참여했습니다. [Data: Reports (3033, 485, 2503, 391)] 앨버타에서는 Enron Canada가 **PPA Buyer Coalition**을 이끌며 전력구매계약 구매자들을 대변하고 송전요금안에 반대했습니다. [Data: Reports (3993)]
>
> 캘리포니아 및 서부 전력시장에서는 **AReM(기록에 따라 ARM으로도 표기)**, **IEP**, **WPTF**와의 협력·조율이 반복해서 나타납니다. 특히 AReM과 WPTF는 직접접근(Direct Access) 유지와 관련한 규제 대응, 의견서 및 항소 조율에 관여했습니다. [Data: Reports (83, 87, 873, 909, 938, +more)] 엔론은 **Direct Access Coalition**과도 관련 의견서·정책 대응을 검토했고, ESP Coalition 및 APSES와 연결된 직접접근 사안도 기록돼 있습니다. [Data: Reports (920, 743, 88, 252, 261)] 재생에너지 관련해서는 Texas Renewable Coalition, Evolution Markets, O2와 함께 대기질 계획에서 재생에너지 크레딧 등을 배출권으로 인정하는 방안을 제안했습니다. [Data: Reports (1204)]
>
> 전력 공급·신뢰도·송전 규제에서는 **EPSA**, **ELCON**, **NERC**와의 활동이 확인됩니다. 엔론은 EPSA와 입법·규제 대응 및 홍보를 조율했고, EPSA·ELCON·Reliant·Dynegy와 함께 FERC에 지역 간 송전망 조정 문제를 다룰 기술회의를 요청한 사례도 있습니다. [Data: Reports (13, 1679, 2025, 2792, 444, +more)] NERC와는 신뢰도 및 운영정책 논의, 위원회·포럼 참여가 있었으며, EISB 표준 논의에도 관여했습니다. [Data: Reports (441, 2832, 452, 942, 2785)] 천연가스 분야에서는 **INGAA**와 New Source Review 관련 의견을 함께 제출한 기록이 있습니다. [Data: Reports (2621)]
>
> 지역별·개별 사안에서도 여러 조직과 접점이 나타납니다. 뉴욕에서는 다른 에너지 마케터 8곳과 미디어·로비 캠페인을 위한 연합을 결성했고, **Competitive Coalition**과는 MISO 요금안 관련 항의·검토를 조율했습니다. [Data: Reports (1914, 439, 2765)] **ERCOT Change Committee**, **ICAP working group**, **NEPOOL** 등 시장·운영 조직에도 참여하거나 관련 사안을 조율한 기록이 있습니다. [Data: Reports (1020, 123, 384, 2438)] 캐나다에서는 IPPSA 이사회와 산업 위원회 활동이 확인됩니다. [Data: Reports (2034)]
>
> 그 밖에 국제·정책 활동에서는 **Energy Services Coalition**, 아르헨티나의 **ACEERA**, 독일의 **EFET Germany**, 브라질의 **Abradee** 및 **ABRACEEL**과의 논의·협력이 기록돼 있습니다. [Data: Reports (3160, 643, 569, 1105, 3535)] 이들 사례도 일부는 엔론 직원의 참여나 자료 제공을 보여주는 것이며, 공식 회원 자격이나 단체 전체와의 공동 입장을 뜻한다고 단정할 수는 없습니다. 한편 일부 기록은 특정 단체와의 공동 활동이 확인되지 않거나 접촉·참여 계획만 보여주므로, 모든 언급을 정식 연대 관계로 해석해서는 안 됩니다. [Data: Reports (2050, 2525, 2125, 946, 1813, +more)]

**응답이 인용한 보고서** (목록 일부 생략: +more)

- 3033 · L2 · Enron and the Clean Power Group Multipollutant Initiative
- 485 · L1 · Enron, Jeff Keeler, and Multipollutant Policy
- 2503 · L2 · ONE RTO Coalition and Northeast RTO Mediation
- 391 · L1 · Commission, Judge, and Energy-Regulation Proceedings
- 3993 · L2 · Alberta PPA Transmission Rate Dispute
- 83 · L1 · Enron California Energy Policy and Regulatory Network
- 87 · L1 · Enron, Sue Mara, AReM and California Energy Advocacy
- 873 · L2 · Susan Mara and Enron’s California Regulatory Affairs
- 909 · L2 · Enron California Energy Affairs: Sue Mara and Colleagues
- 938 · L2 · Enron’s California Energy and Regulatory Network
- 920 · L2 · Enron California Policy Advocacy: Direct Access, DWR and Tax
- 743 · L2 · Enron’s California Policy Network: Jeff Dasovich and Colleagues
- 88 · L1 · Enron’s California Energy Policy Network
- 252 · L1 · California Direct-Access Policy Dispute: CPUC, ESPs, and Business Customers
- 261 · L1 · SCE, Enron, and California Energy Restructuring
- 1204 · L2 · Stacey Bolton and Enron Environmental Strategy
- 13 · L0 · Enron Regulatory Affairs, NERC, and Electricity Standards
- 1679 · L2 · Enron Power Marketing Inc. and CDWR Power Proposals
- 2025 · L2 · John Shelk, Enron, and Federal Electricity Policy
- 2792 · L2 · EPSA and Its Energy-Policy Network
- 444 · L1 · EPSA and Its Regulatory Advocacy Network
- 441 · L1 · Enron Regulatory Affairs and NERC Network
- 2832 · L2 · NERC Reliability Standards and Governance
- 452 · L1 · NERC, FERC, and the Electricity Standards Debate
- 942 · L2 · Steve Walton, Christi Nicolay, and Enron Energy Policy
- 2785 · L2 · ELCON and the Reliability Legislation Effort
- 2621 · L2 · INGAA and Natural Gas Policy Activities
- 1914 · L2 · Enron and the Eight-Energy-Marketer Coalition
- 439 · L1 · Michael Roan, Enron, and Energy-Market Coordination
- 2765 · L2 · Michael Roan, Kerry Stroup, and Enron Regulatory Work
- 1020 · L2 · Ron McNamara and Enron’s ERCOT Regulatory Efforts
- 123 · L1 · Howard Fromer and Enron’s Regulatory and Market Network
- 384 · L1 · Enron EPMI, FERC, and NEPOOL Power Markets
- 2438 · L2 · NEPOOL, ISO-NE, and FERC Market Governance
- 2034 · L2 · Enron Government Affairs and Regulatory Engagement
- 3160 · L2 · USTR, Energy Services Coalition, and GATS Negotiations
- 643 · L1 · Enron, TGS, and Argentina’s Energy Sector
- 569 · L1 · Paul Hennemeyer’s Enron Regulatory and Market Operations
- 1105 · L2 · Enron’s Brazil Regulatory Affairs Network
- 3535 · L2 · Elektro, Brazilian Energy Rationing, and CVM Oversight
- 2050 · L2 · Steven Kean and Enron’s Policy and Operations Network
- 2525 · L2 · Southern Co., Southeast RTO Talks, and Energy Strategy
- 2125 · L2 · NOAA and the Energy, Environment, and Technology Panel
- 946 · L2 · Enron Staff and Western Wholesale Energy Calls
- 1813 · L2 · California State Senate, Energy Crisis and Edison Policy

## Q41 · 엔론의 2001년

*추세 (포괄) · 응답 · 142초 · 읽은 보고서 3,494개 · 묶음 250개 · 점수 붙은 핵심 문장 965개*

**질문**

> 2001년 한 해 동안 엔론의 상황은 어떻게 바뀌었나?

**응답**

> 제공된 기록만으로 2001년 엔론의 상황을 연초부터 연말까지 완전한 연대기로 재구성하기는 어렵습니다. 확인되는 큰 흐름은, 엔론이 에너지 사업과 정책·규제 대응을 이어가는 동안 재정·신용 압박과 투자자·규제기관의 관심이 커졌다는 것입니다. 일부 사업과 자산의 처분·검토도 진행됐고, 아즈릭스 등 물 사업에서는 철수한 것으로 기록됩니다. [Data: Reports (292, 1816, 289, 651, 2638)]
>
> 특히 하반기에는 파트너십 거래와 회계 처리에 대한 우려가 커졌습니다. 엔론은 파트너십 손실과 관련해 이익이 3,500만 달러 줄고 주주자본이 12억 달러 감소했다고 공개했습니다. 이어 과거 재무제표를 수정해 이전에 보고한 이익을 5억 달러 넘게 낮추는 내용이 기록됐으며, 3분기에는 10억 달러를 넘는 손실 또는 비용·상각도 보고됐습니다. 10월 26일 주가는 15.40달러로 마감했습니다. [Data: Reports (2208, 2195, 2188, 1009, 160, +more)]
>
> 이 회계 문제는 외부 조사와 지배구조 논란으로 이어졌습니다. SEC의 자료 요청과 조사가 언급됐고, 이사회는 앤드루 패스토 관련 파트너십을 검토할 특별위원회를 구성했습니다. 주주 소송도 제기됐지만, 제공된 자료에는 조사나 소송의 최종 결과 또는 법적 책임이 확정됐다는 내용은 없습니다. [Data: Reports (32, 2319, 986)]
>
> 연말에는 신용 상황 악화도 뚜렷해졌습니다. Fitch는 11월 5일 엔론의 선순위 무담보 채권 등급을 BBB+에서 BBB-로 낮추고 부정적 관찰 대상으로 두었습니다. Moody’s도 장기채 등급을 낮췄으며, 추가 강등 시 39억 달러의 부채를 즉시 갚아야 할 수 있다는 유동성 위험이 언급됐습니다. [Data: Reports (2299, 2207)]
>
> 일부 기록에는 정부업무 그룹을 20% 줄이려는 계획과 상파울루 사무소의 11월 27일 감원 예정도 나옵니다. 다만 이는 계획·예정으로 기록된 사항이며, 회사 전체의 감원 규모나 재정 상황을 보여주는 완전한 자료는 아닙니다. [Data: Reports (323, 122)] 종합하면 엔론은 한 해 동안 사업 활동을 계속했지만, 특히 하반기에 회계 공개와 파트너십 논란, 주가 하락, 신용등급 강등 및 재정 압박이 겹쳤습니다. 이 기록만으로 연간 전체 재무 상태나 연말의 최종 결과를 확정할 수는 없습니다.

**응답이 인용한 보고서** (목록 일부 생략: +more)

- 292 · L1 · California Energy Crisis: Calpine, State Government, and Utilities
- 1816 · L2 · John Burton, California Energy Policy, and Enron Oversight
- 289 · L1 · California Power-Market Investigations: Bill Lockyer and TURN
- 651 · L1 · Azurix, Enron, and the Buenos Aires Water Concession
- 2638 · L2 · Enron–EWZ Zurich Power-Trading Venture
- 2208 · L2 · Enron Financial Crisis and Dynegy Merger
- 2195 · L2 · Enron Corp.: Energy Markets, Oversight, and Financial Crisis
- 2188 · L2 · Enron Corporation: Financial, Operational, and Regulatory Community
- 1009 · L2 · Enron Share Decline, Broadband Unit, and Third-Quarter Losses
- 160 · L1 · Enron Writedowns and Moody’s Debt Review
- 32 · L0 · Enron, Luiz Maurer, and Brazil’s Energy Markets
- 2319 · L2 · Enron Board, Related-Party Arrangements, and Directors
- 986 · L2 · Enron Transaction Information Release and Form 8-K
- 2299 · L2 · Fitch and the Enron Debt Downgrade
- 2207 · L2 · Moody’s and Enron Credit-Rating Community
- 323 · L1 · Enron Government Affairs and Richard Shapiro
- 122 · L1 · Enron Regulatory Affairs: Japan and South America

## Q42 · 캘리포니아 전력위기

*추세 (포괄) · 응답 · 119초 · 읽은 보고서 3,513개 · 묶음 250개 · 점수 붙은 핵심 문장 884개*

**질문**

> 캘리포니아 전력위기는 2001년 동안 어떻게 전개됐나?

**응답**

> ## 2001년의 전개
>
> 제공된 자료만으로는 캘리포니아 전력위기의 1년 전체를 월별로 재구성하거나 시작·정점·종료 시점을 확정할 수 없습니다. 다만 연초에는 전력 공급 불안과 급등한 도매가격이 맞물렸습니다. 소매요금이 도매 조달비 상승을 충분히 반영하지 못해 전력회사들의 재정난과 미수금이 커졌고, 낮은 예비전력과 발전·송전 제약도 공급 불안을 키운 요인으로 언급됩니다. 수력발전 감소와 가스 수송능력 부족이 가스 가격 압박에 기여했다는 분석도 있습니다. [Data: Reports (1617, 1616, 266, 1777, 1663, +more)]
>
> 2001년 1월 비상사태 선언 이후, AB 1X에 따라 캘리포니아주 수자원부(DWR)가 전력 조달의 중심 역할을 맡았습니다. 주정부는 전력회사들을 대신해 현물시장과 장기계약으로 전력을 구매하고 부족분을 보충했습니다. 2월 6일 발표된 계약에는 총 5,000MW가 포함됐으며, 그중 500MW는 즉시 공급되고 나머지는 3~10년에 걸쳐 공급될 예정이었습니다. 다만 자료는 제안이나 계약 내용이 모두 실제로 이행됐는지를 확인해 주지는 않습니다. [Data: Reports (1701, 1684, 1732, 1828, 272)]
>
> 조달 부담은 봄까지 이어졌습니다. 1~5월 구매를 다룬 기록은 4~5월에 1,510만 MWh를 구매하고 69개 기관에 77억 달러를 지급했다고 보고합니다. 또 다른 기록은 긴급 조달 비용을 하루 약 4,500만 달러로 묘사하고, 1월 이후 주정부 구매액이 거의 85억 달러에 이르렀다고 합니다. 3월 31일까지의 전력 관련 재정 부족액은 32억 달러로 추정됐으며, 4월 말까지 35억 달러가 필요할 수 있다는 전망도 나옵니다. [Data: Reports (3790, 1893, 269, 88)]
>
> 여름에는 전력 부족과 순환정전 위험이 우려됐습니다. 기록에는 예비전력 부족에 따른 ISO 비상 단계 선포와 공급업체의 공급 약속 철회 또는 판매 기피가 언급되며, 여름철 최소 3,000MW 부족 가능성도 제기됐습니다. 그러나 자료만으로 실제 정전의 발생 시기나 범위를 확정하기는 어렵습니다. 한 기록은 예상됐던 여름철 정전이 실제로 발생하지 않았다고 전하지만, 이것만으로 연중 공급 상황을 완전히 설명할 수는 없습니다. [Data: Reports (1628, 1641, 1746, 2423, 2073)]
>
> 따라서 확인 가능한 흐름은 연초의 공급·가격 압박과 주정부의 직접 조달, 이어진 계약·재정 부담, 여름철 정전 우려입니다. 위기의 원인별 비중, 전력가격의 연속적 변화, 실제 정전의 전체 규모, 정책 대응의 최종 결과와 위기 종식 시점은 제공된 자료만으로 판단할 수 없습니다. [Data: Reports (3021, 2052, 1749, 1937, 2385, +more)]

**응답이 인용한 보고서** (목록 일부 생략: +more)

- 1617 · L2 · California Energy Crisis, Deregulation and Power Response
- 1616 · L2 · California Power Crisis, State Purchases, and Market Response
- 266 · L1 · Enron and California’s Electricity Crisis
- 1777 · L2 · PG&E, California’s Energy Crisis, and Chapter 11 Reorganization
- 1663 · L2 · CEC Gas-Market Fundamentals and Capacity Developments
- 1701 · L2 · Gray Davis and California’s Electricity Crisis
- 1684 · L2 · California Power Purchasing, DWR, and AB 1X
- 1732 · L2 · DWR and California’s Power Procurement
- 1828 · L2 · Governor Gray Davis and California’s Energy Crisis
- 272 · L1 · California DWR Power Procurement and Regulatory Community
- 3790 · L2 · California Spot Power Purchases and Market Suppliers, 2001
- 1893 · L2 · California State Government and the 2001 Electricity Crisis
- 269 · L1 · California Electricity Crisis: San Diego, SDG&E, and Sempra
- 88 · L1 · Enron’s California Energy Policy Network
- 1628 · L2 · California Electricity Shortage and Emergency Power Response
- 1641 · L2 · California Electricity Crisis: Sellers, Generators, and Investigations
- 1746 · L2 · Gray Davis and California’s Electricity Crisis
- 2423 · L2 · Western Electricity Crisis and FERC Price Controls
- 2073 · L2 · Michael Isikoff, Newsweek, and the Ken Lay/Enron Story
- 3021 · L2 · Kenneth Lay and Enron’s Energy-Policy Network
- 2052 · L2 · Jeff Dasovich, Enron Communications and Energy Policy
- 1749 · L2 · AB 31X and California Community College Energy Conservation
- 1937 · L2 · East Coast, Gray Davis, and Regional Risks
- 2385 · L2 · Hebert and FERC Energy-Market Regulation

## Q43 · 연방 전력시장 개편

*추세 (포괄) · 응답 · 111초 · 읽은 보고서 4,021개 · 묶음 275개 · 점수 붙은 핵심 문장 891개*

**질문**

> 연방 차원의 전력시장 개편은 2001년 동안 어떻게 진행됐나?

**응답**

> ## 2001년의 진행 상황
>
> 2001년 연방 차원의 전력시장 개편은 하나의 전국 단위 법률을 제정해 일괄 시행하기보다는, **FERC의 캘리포니아·서부 전력위기 대응**과 **지역송전기구(RTO) 추진**, 그리고 의회의 입법 논의가 병행되는 형태로 진행됐다. 자료만으로는 포괄적인 연방 개편안이 그해 최종 통과·시행됐다고 확인할 수 없다. [Data: Reports (3001, 2368, 3907, 2391, 214)]
>
> 초기에는 캘리포니아 도매전력시장에 대한 가격 완화와 감시가 중심이었다. FERC는 4월 26일 계획을 채택하고 5월 25일 시행 지침을 보완했으며, 계획은 5월 29일 발효될 예정이었다. 지침에는 발전기 자료 제출, 가격 완화, 신용도 및 천연가스 가격 대리변수 등이 포함됐다. [Data: Reports (1474)] 6월에는 조치가 서부 전역으로 확대됐다. FERC의 6월 19일 명령은 전력 비상 상황과 연계한 가격 완화 장치와 환급 산정 기준을 마련했으며, 관련 절차에서는 환급 방식과 소급 적용 등을 둘러싼 검토가 이어졌다. 다만 자료는 그 후속 권고가 최종 확정됐는지, 조치가 실제로 어떤 효과를 냈는지 보여주지 않는다. [Data: Reports (2623, 382, 2608, 2607)] 상원에서도 FERC의 가격 조치를 청문하고 별도 가격상한 입법 가능성을 거론했지만, 제공된 자료는 해당 논의의 최종 입법 결과를 확인해 주지 않는다. [Data: Reports (406, 508, 1639)]
>
> 송전망과 시장 운영의 지역화도 추진됐다. FERC는 Order No. 2000에 따른 RTO 구상 아래 캘리포니아 ISO와 두 전력회사에 6월 1일까지 계획을 제출하도록 했고, 9월 14일까지 이행 현황과 신규 발전설비 관련 보고서를 요구했다. 별도로 공공 전력회사들이 12월 15일까지 RTO 참여 의향을 밝히도록 하는 기한도 제안됐으며, 연말 운영이 예상된다는 기록이 있다. 그러나 모든 회사가 참여했거나 계획이 완전히 실행됐다는 증거는 없다. [Data: Reports (2576, 389)] 북동부에서도 PJM 등을 아우르는 광역 RTO 구상이 제안·조정됐지만, 범위와 지배구조, 시행 방식에는 이견이 남았다. [Data: Reports (386)]
>
> 의회에서는 전력 신뢰성, RTO, 시장 투명성 등과 관련한 법안·정책안이 논의됐고, FERC 규제 절차와 시장구조에 관한 논쟁도 계속됐다. 예컨대 실시간 운영자료 공개를 구상한 전력시장 투명성 법안은 당시 발의 전 단계였다는 기록이 있어, 통과·시행된 법률로 볼 수 없다. [Data: Reports (2965, 3002, 2106)]
>
> 따라서 2001년의 연방 차원 대응은 가격 규제와 환급 절차 같은 위기 대응, RTO를 통한 송전망 운영 통합 구상, 의회의 입법 검토가 함께 진행된 과정으로 요약된다. 이는 여러 규제 조치와 제안이 추진된 해였지만, 자료는 이를 완결된 전국 개편으로 확정하거나 전반적인 시행 결과를 확인해 주지는 않는다.

**응답이 인용한 보고서**

- 3001 · L2 · Joe Barton and Congressional Energy Policy
- 2368 · L2 · Nora Brownell, FERC Staffing, and Western RTO Policy
- 3907 · L2 · Consumers Union, Janee Briesemeister, and Western Energy Regulation
- 2391 · L2 · FERC Orders and Traders’ Reactions
- 214 · L1 · Enron Energy Companies and ISO New England
- 1474 · L2 · FERC California Market Mitigation and SRAC Gas Pricing
- 2623 · L2 · FERC, Judge Wagner, and Western Electricity Refund Proceedings
- 382 · L1 · California Power Refunds and FERC Market Proceedings
- 2608 · L2 · Western Energy Crisis and Grid Reliability
- 2607 · L2 · The West Energy Crisis: Power Shortages and Policy
- 406 · L1 · Western Electricity Markets and RTO Development
- 508 · L1 · U.S. Senate Energy and Environmental Policy Network
- 1639 · L2 · U.S. Federal Energy Policy and California’s Electricity Crisis
- 2576 · L2 · California ISO, FERC Oversight, and Enron-Related Matters
- 389 · L1 · FERC, Pat Wood, and the Regional Transmission Organization Debate
- 386 · L1 · PJM, Enron, and the Northeast RTO Process
- 2965 · L2 · Congress, NERC Reliability, and U.S. Energy Legislation
- 3002 · L2 · U.S. House Energy Policy, EPSA, and Capitol Operations
- 2106 · L2 · Senator Wyden, McLane Layton, and Transparency Legislation

## Q44 · 재무 위기에서 파산까지

*추세 (포괄) · 응답 · 46초 · 읽은 보고서 1,155개 · 묶음 100개 · 점수 붙은 핵심 문장 241개*

**질문**

> 엔론은 2001년 동안 어떻게 파산에 이르렀나?

**응답**

> ## 2001년 위기의 전개
>
> 제공된 자료만으로는 엔론이 파산에 이른 전체 과정이나 직접 원인, 파산 신청 날짜와 절차를 확정할 수 없습니다. 다만 2001년에 재무보고와 거래에 대한 의문, 큰 손실, 신용·유동성 압박, 투자자 신뢰 저하가 겹쳐 위기가 심화된 정황은 확인됩니다. [Data: Reports (183, 380, 360, 36, +more)]
>
> 위기의 한 축은 CFO 앤드루 패스토가 엔론의 재무 책임자이면서 동시에 엔론과 거래하는 LJM 등 파트너십을 운영한 구조였습니다. 이로 인해 이해상충 우려가 제기됐고 SEC와 엔론 이사회가 관련 거래와 공시를 조사했습니다. 엔론은 거래가 검토·승인되고 공시됐다고 주장했지만, 자료에는 조사 결과나 위법성에 대한 확정 판단이 없습니다. [Data: Reports (364, 2317, 351, 2247, 347, +more)]
>
> 회사는 파트너십 관련 거래 등을 공개하면서 주주자본이 12억 달러 감소했다고 밝혔고, 과거 4년 반의 실적을 정정해 기존에 보고한 이익을 5억 달러 넘게 낮췄습니다. 2001년 3분기에는 10억 1,000만 달러의 비용을 반영한 뒤 6억 1,800만 달러의 손실을 보고했습니다. 이러한 공개는 회계와 재무 상태에 대한 우려를 키웠습니다. [Data: Reports (348, 347, 2208, 2195, 2188, +more)]
>
> 투자자 신뢰와 주가도 크게 흔들렸습니다. 파트너십 관련 손실 공개 뒤 주가가 급락했고, 한 기록은 10월 16일 공개 이후 10월 26일까지 주가가 절반 넘게 떨어져 15.40달러로 마감했다고 전합니다. 다만 자료는 특정 보도나 사건 하나만을 주가 하락의 원인으로 확정하지 않습니다. [Data: Reports (9, 347, 348, 2208, 2650)]
>
> 경영진 변화와 신용등급 하락은 불확실성을 더했습니다. 스킬링은 2001년 8월 CEO에서 물러났고, 자료는 그 퇴진이 투자자 신뢰를 약화했다고 설명합니다. 이후 Fitch는 11월 5일 엔론의 선순위 무담보 채권 등급을 BBB+에서 BBB-로 낮췄으며, 다른 평가사들의 하향 조정과 신용 감시도 이어졌습니다. [Data: Reports (25, 3455, 360, 2299, 2207, +more)]
>
> 신용 악화는 자금 조달과 영업에도 부담이 될 수 있었습니다. 엔론은 10월 은행 신용한도의 대부분을 인출하고 기업어음을 상환했으며, 파이프라인 자산을 담보로 약 10억 달러를 마련하려 했습니다. 추가 강등 시 6억 9,000만 달러 어음의 상환이나 담보 제공이 요구될 가능성이 있었고, 별도 기록에는 39억 달러 규모의 부채 상환 요구 가능성도 언급됩니다. 자료는 이 금액들이 실제로 청구되거나 지급됐는지는 확인하지 않습니다. [Data: Reports (2188, 2631, 348, 347, 2247, +more)]
>
> 엔론은 자산 매각과 Dynegy의 자금 지원·인수 제안을 해결책으로 추진했지만, 자료상 합병이 완료된 것으로 확인되지는 않습니다. 신용 악화가 거래 상대방의 거래 제한이나 추가 신용보강 요구로 이어질 수 있다는 우려도 기록돼 있습니다. [Data: Reports (348, 2208, 347, 176, 2188, +more)]
>
> 요약하면, 기록은 재무 공시와 파트너십 거래에 대한 의문, 손실과 주가 하락, 신용·유동성 압박, 불확실한 구제책이 함께 나타난 위기를 보여줍니다. 그러나 이 자료만으로 각 요인의 상대적 중요성이나 파산으로 이어진 정확한 인과관계를 단정할 수는 없습니다. [Data: Reports (113, 609, 2660, 3021, 1, +more)]

**응답이 인용한 보고서** (목록 일부 생략: +more)

- 183 · L1 · Enron: Environmental Strategy, Operations, and Restructuring
- 380 · L1 · Enron Investor Call, Kenneth Lay, and Jeff Skilling
- 360 · L1 · Enron Pipeline Subsidiaries and Fitch Ratings
- 36 · L0 · Enron-Affiliated Bankruptcy Filings and Name Correction
- 364 · L1 · Enron, Andrew S. Fastow, and the Financial Crisis
- 2317 · L2 · Andrew Fastow, LJM Partnerships, and the Enron Financial Crisis
- 351 · L1 · SEC Oversight of Enron, Arthur Andersen, and Corporate Accounting
- 2247 · L2 · SEC Oversight of Enron and Financial Disclosures
- 347 · L1 · Enron Corporation: Financial Distress, Partnerships, and Oversight
- 348 · L1 · Enron Corp. and Its Energy-Market Network
- 2208 · L2 · Enron Financial Crisis and Dynegy Merger
- 2195 · L2 · Enron Corp.: Energy Markets, Oversight, and Financial Crisis
- 2188 · L2 · Enron Corporation: Financial, Operational, and Regulatory Community
- 9 · L0 · Enron, Andrew Fastow, and the 2001 Financial Crisis
- 2650 · L2 · Enron Share Decline, William Maze, and Banc of America Securities
- 25 · L0 · Jeff Skilling, Enron, and Houston Fire Chief Selection
- 3455 · L2 · Jeff Skilling and Enron’s Executive Network
- 2299 · L2 · Fitch and the Enron Debt Downgrade
- 2207 · L2 · Moody’s and Enron Credit-Rating Community
- 2631 · L2 · Enron Corp. and Its Energy, Trading, and Regulatory Network
- 176 · L1 · Enron–Dynegy Merger and Energy Trading Community
- 113 · L1 · Enron Regulatory, Energy Operations, and Financial Assurance Network
- 609 · L1 · SEC–Enron Inquiry and Oversight Network
- 2660 · L2 · Enron and Reuters Energy-Market Coverage
- 3021 · L2 · Kenneth Lay and Enron’s Energy-Policy Network
- 1 · L0 · Enron Government Affairs and Regulatory Network

## Q45 · 기후·대기 규제 논의

*추세 (포괄) · 응답 · 59초 · 읽은 보고서 1,437개 · 묶음 125개 · 점수 붙은 핵심 문장 350개*

**질문**

> 기후·대기 규제를 둘러싼 논의는 2001년 동안 어떻게 전개됐나?

**응답**

> ## 2001년의 전개
>
> 자료는 2001년의 기후·대기 규제 논의를 하나의 연속된 절차로 보여주지는 않는다. 확인되는 흐름은 전력 공급 위기에 대응한 대기 규제 조정, 연방 차원의 기후·발전소 규제 검토, 그리고 배출권 거래와 기후정책을 둘러싼 제안 및 기업 활동이 병행된 모습이다. 최종 결정이나 실제 환경 효과까지 확인되는 경우는 제한적이다.
>
> 연초 캘리포니아에서는 전력난에 대응해 비상 발전기 운전을 허용하는 조치가 나왔다. 1월 26일 AQMD는 정전이 발생했거나 임박한 경우 필수 공공서비스 시설이 비상 발전기를 연간 최대 500시간 가동할 수 있도록 했으며, 명령은 갱신될 수 있었다. 2월 9일 데이비스 주지사는 발전소 입지·출력 확대와 운영 감독 등을 다루는 행정명령 5건을 발령했다. D-24-01은 배출 한도 조정, 완화 비용, 배출 저감 크레딧을 발전 용량 확대와 연결했다. 다만 CARB의 마이클 케니는 청정대기 규제가 전력 부족의 원인이라는 주장에 반박하고 규제 면제에 반대했다. [Data: Reports (3003, 1832, 278, 1833)]
>
> 기후정책에서는 3월 미국의 교토의정서 거부와 함께 부시 행정부의 대안적 기후정책 검토 및 태스크포스 권고 준비가 기록돼 있다. 의회에서는 온실가스 감축과 재생에너지 관련 제안이 논의됐지만, 일부는 위원회에서 부결되거나 본회의 심의 전에 철회됐다. 반면 덴마크 의회는 5월 29일 교토의정서 절차에 EU와 함께 참여하는 결의안을 승인했다. 이는 각국의 정책 방향이 달랐음을 보여주지만, 미국에서 대체 정책이 최종 채택됐는지나 감축 효과가 있었는지는 자료로 확인되지 않는다. [Data: Reports (2996, 3015, 397, 2998, 2717)]
>
> 봄부터는 기업의 정책 대응과 발전소 규제 검토도 두드러졌다. Enron은 기후변화·교토의정서 및 대기 규제에 관한 내부 입장과 대외 답변을 조율했고, Greenpeace는 4월 5일 Jeff Skilling에게 서한을 보냈다. 5월에는 기업 부문이 참여하는 배출 전략 회의가 예정돼 규제, 시장, 정책 대응과 사업 기회를 함께 다루려 했다. 한편 연방 차원에서는 EPA의 New Source Review(NSR) 규정·집행 변경 가능성이 검토됐고, 여름에 결정이 나올 것으로 예상됐으나 실제 개정 결과는 자료에 없다. NOx SIP Call은 법적 다툼에도 유효하게 남아 대상 주와 워싱턴 D.C.에 시행계획 제출을 요구하는 제도로 제시됐다. [Data: Reports (173, 2178, 1192, 229, 1345, 221)]
>
> 캘리포니아에서는 6월 일부 발전소의 배출 제한을 완화해 더 많은 전력을 공급하려는 조치가 이어졌다. 목적은 정전 방지였고 오염 관련 비용을 전기요금에 포함할 수 있도록 했지만, 환경단체와 지역 대기 당국은 규제기관의 재량 약화나 지역 대기질 영향에 우려를 나타냈다. 실제 배출량 증가나 환경 영향은 기록돼 있지 않다. [Data: Reports (470, 2919, 1978)]
>
> 가을에는 온타리오의 NOx·SO₂ 배출권 거래 규정 논의가 구체화됐다. Enron은 10월 초 규정안에 의견을 제출했고, 주는 10월 24일 배출 상한과 할당, 배출권의 생성·사용 및 감축 크레딧 승인 절차를 포함한 최종 규정을 발표했다. 다만 사업자별 준수 여부나 제도의 실제 성과는 확인되지 않는다. [Data: Reports (3967, 726, 729)]
>
> 종합하면, 2001년에는 전력 공급 안정과 대기질 보호의 절충, 기후정책의 국제·국내 방향 설정, 발전소 규제 및 배출권 거래의 검토가 나란히 진행됐다. 그러나 기록만으로는 논의 전체를 월별로 재구성하거나, 제안된 조치의 최종 시행 여부와 실제 배출·기후 효과를 판단하기 어렵다.

**응답이 인용한 보고서**

- 3003 · L2 · AQMD Emergency Generator Operations Order
- 1832 · L2 · California 2001 Electricity and Emissions Orders
- 278 · L1 · California Energy Crisis and Governor Davis’s Response
- 1833 · L2 · California Air Resources Board, Power Shortages, and Energy Policy
- 2996 · L2 · Kyoto Protocol, Bonn Agreement, and U.S. Climate Policy
- 3015 · L2 · Bush Administration Energy and Climate Policy Network
- 397 · L1 · Waxman Amendments on Power Pricing and Greenhouse Gas Reductions
- 2998 · L2 · House Energy and Commerce Committee, Tauzin, and Enron
- 2717 · L2 · Denmark, Wind Energy, and Kyoto Policy
- 173 · L1 · Enron Corporate Responsibility, HR, and Stakeholder Network
- 2178 · L2 · Jeffrey Keeler and Enron Environmental Strategy
- 1192 · L2 · Enron Environmental Strategies and Lisa Jacobson
- 229 · L1 · DOJ, New Source Review, and the ORR–EWS Investigation
- 1345 · L2 · U.S. EPA and the NOx SIP Call
- 221 · L1 · Maryland, Georgia, and U.S. Energy Regulation
- 470 · L1 · Gray Davis Power-Plant Pollution Order and County Air Districts
- 2919 · L2 · Gray Davis Power Plant Pollution Order
- 1978 · L2 · NRDC, Ashok Gupta, and New York Power Policy
- 3967 · L2 · Ontario Electricity Market Opening and Enron Advocacy
- 726 · L1 · Ontario Energy Market: Enron and Aleck Dadson
- 729 · L1 · Ontario Electricity: Hydro One, OPG and Government Reform

