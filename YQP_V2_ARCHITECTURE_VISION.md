# YQP v2 Architecture Vision

## 공식 구조

```text
Phase 1  Data, Feature & Candidate Foundation
Phase 2  AI Prediction & Uncertainty
Phase 3  Economic Viability & Risk
Phase 4  Portfolio Construction & Capital Allocation
Phase 5  Pre-trade Risk & Execution Readiness
Phase 6  Shadow Operations, Monitoring & Attribution
Phase 7  Controlled Live Trading
Phase 8  Platform Productization
```

## Architecture Rules

1. Contract-first: 구현 전에 입력·출력·상태·시간 계약을 정의한다.
2. Registry-first: Feature, Dataset, Model, Prediction, Decision, Portfolio Artifact를 식별한다.
3. Gate-separated: 후보선정, 예측, 경제성, 자본배분, 주문 준비를 분리한다.
4. Selective action: 예측·투자·주문을 하지 않는 것이 정상일 수 있다.
5. PIT-first: 모든 Replay와 Shadow는 당시 이용 가능 정보만 사용한다.
6. No automatic promotion: Challenger·Shadow Artifact는 자동으로 운영 승인되지 않는다.
