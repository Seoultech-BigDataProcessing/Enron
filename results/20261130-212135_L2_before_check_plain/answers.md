# 질문 응답 기록

- 실행: 2026-11-30T22:14:17+09:00 (갱신 2026-11-30T22:16:29+09:00)
- 설정: 층 2 · 동적 선택 끔 · 응답 형식 Multiple Paragraphs · 질문만 전송 · 모델 gpt-6-luna
- 진행: 1 / 1문항 기록 (응답 1, 답 없음 0)
- 추정 사용량: 입력 3,428,847 · 출력 256,316 토큰 ≈ $0.40 (map 단계 토큰 × 캐시 없는 단가 기준 추정이라 캐시가 적용되면 실제는 더 낮다. 정확한 금액은 OpenAI 콘솔)
- 응답의 `[Data: Reports (n)]`에서 n은 커뮤니티 보고서 번호다 (community_reports.parquet의 community 열).

| ID | 주제 | 상태 | 인용 보고서 수 |
|---|---|---|---|
| Q42 | 캘리포니아 전력위기 | 응답 | 17 |

## Q42 · 캘리포니아 전력위기

*추세 (포괄) · 응답 · 130초 · 읽은 보고서 4,036개 · 묶음 276개 · 점수 붙은 핵심 문장 1286개*

**질문**

> 캘리포니아 전력위기는 2001년 동안 어떻게 전개됐나?

**응답**

> ### 2001년의 전개
>
> 제공된 기록만으로는 위기를 월별로 완전히 재구성하거나 시작·정점·해소 시점을 확정하기 어렵습니다. 다만 확인되는 흐름은 **전력 조달난과 공급 부족 우려가 주정부의 직접 개입으로 이어졌고, 높은 도매가격과 유틸리티의 재정난이 정책·비용 논쟁으로 번진 것**입니다.
>
> 2001년 초, 전력시장 규제완화 체계 아래에서 전력회사들이 전력을 안정적으로 조달하기 어려워지고 공급업체들도 추가 신용 제공을 꺼리자, 주정부가 조달을 맡았습니다. 1월 17일 비상사태 선포 뒤 캘리포니아 수자원부(DWR)는 유틸리티를 대신해 전력을 구매하기 시작했고, AB1X에 따라 현물시장 구매와 장기계약을 병행했습니다. [Data: Reports (1684, 1701, 1732, 210)]
>
> 같은 시기 전력 공급 불안은 정전으로도 나타났습니다. 1월에 이틀간 순환정전이 있었다는 기록이 있으며, 이후 여름에도 추가 정전 가능성이 우려됐습니다. 전력 대금 미지급으로 일부 발전사업자들이 연료·인건비를 감당하기 어려워져 발전소를 멈추거나 SCE에 전력 판매를 중단했다는 내용도 있습니다. [Data: Reports (1633, 1720, 1618] 자료는 정전의 전체 규모나 연중 발생 양상을 충분히 보여주지는 않습니다.
>
> 전력 구매 부담과 유틸리티의 재정 압박은 요금·재정 논쟁으로 이어졌습니다. 3월 SDG&E는 공급업체에 갚을 돈을 마련하기 위해 약 16%의 요금 할증을 요청했지만, 실제 승인·부과 여부는 확인되지 않습니다. 주정부는 전력 구매 비용을 충당하려고 대규모 차입과 채권 발행을 추진했으며, 장기 전력계약의 비용과 조건을 둘러싸고도 논란이 이어졌습니다. [Data: Reports (1695, 267, 1697)]
>
> 여름을 앞두고 공급 부족과 계통 신뢰도 우려가 커졌습니다. 전망 자료에는 여름철 공급이 수요보다 약 5,000MW 부족할 수 있고 순환정전이 발생할 수 있다는 예측이 나옵니다. CAISO는 예비력이 수요의 7% 아래로 떨어지면 Stage 1 경보를 발령했고, 7월 3일 예비력이 5% 아래로 내려가 Stage 2로 격상됐습니다. 이는 당시의 위험 경보를 보여주지만, 전망된 정전 시간이 실제로 발생했는지는 기록만으로 확인할 수 없습니다. [Data: Reports (1856, 276, 1879, 3037)]
>
> 가격과 조달 비용도 위기의 핵심이었습니다. 천연가스 가격 상승이 전력가격 급등에 영향을 줬다는 설명이 있으며, 한 기록은 평균 전력가격이 3일 사이 MWh당 249달러에서 700달러로 오른 사례를 제시합니다. 주정부는 현물시장에서 계속 전력을 구매했고, 7월 6일 보도에는 전날 283,000MWh를 구매한 내역과 주의 현물시장 구매액 약 90억 달러가 기록돼 있습니다. [Data: Reports (1648, 2860, 1632)]
>
> 연중 후반에도 시장 규제와 대응을 둘러싼 논쟁은 계속됐습니다. FERC의 가격완화·시장감시 조치와 환급 문제 등이 다뤄졌고, 12월 8일에는 ISO 책임자가 도매가격 상한인 250달러를 없애 달라는 긴급 요청을 제출해 연방 규제당국이 신속히 승인했다는 기록이 있습니다. [Data: Reports (2352, 401, 1400)]
>
> 요약하면, 기록에서 확인되는 2001년의 흐름은 **초기 조달난과 주정부의 전력 구매 개입 → 정전 및 여름철 공급 부족 우려 → 가격·구매 비용과 유틸리티 재정 부담의 확대 → 규제·요금·계약 대응 논쟁**입니다. 다만 자료에는 연중 가격·공급 변화와 정전의 전체 경과, 위기가 언제 어떻게 해소됐는지를 보여주는 연속적인 연표가 없습니다.

**응답이 인용한 보고서**

- 1684 · L2 · California Power Purchasing, DWR, and AB 1X
- 1701 · L2 · Gray Davis and California’s Electricity Crisis
- 1732 · L2 · DWR and California’s Power Procurement
- 210 · L1 · The Bentley Company, Western Region, and SR Technics
- 1695 · L2 · Sempra, SDG&E, and California Transmission Negotiations
- 267 · L1 · California Public Utilities Commission and Energy-Crisis Response
- 1697 · L2 · California Electricity Contracts: JBS Energy, Alliance-Colton, and Mirant
- 1856 · L2 · California Energy Commission and Summer 2001 Supply Planning
- 276 · L1 · California Energy Crisis, Market Oversight, and Senate Inquiry
- 1879 · L2 · CERA and California’s 2001 Power Shortage Forecast
- 3037 · L2 · Spencer Abraham, DOE, and the California Electricity Crisis
- 1648 · L2 · California Power-Market Volatility and Utility Insolvency
- 2860 · L2 · California Gas and Electricity Price Surge
- 1632 · L2 · California Energy-Crisis Power Procurement and Financing
- 2352 · L2 · FERC, Enron, and U.S. Energy Regulation
- 401 · L1 · California ISO, FERC, and California Electricity Markets
- 1400 · L2 · Terry Winter, ISO Price Caps, and California Energy Investigations

