# YIL Quant Platform v2

YIL Quant Platform(YQP) v2는 국내 주식시장을 대상으로 하는 **통제 가능한 AI 투자 의사결정 플랫폼**이다.

## 현재 상태

```yaml
platform_version: 2.0.0
architecture_generation: 2
status: ACTIVE_TRANSITION
current_task: TASK-119
phase_1_status: OPERATIONAL_VALIDATION_PENDING
phase_2_status: READY_AFTER_TASK_119
```

## 공식 의사결정 생명주기

```text
Data, Feature & Candidate Foundation
→ AI Prediction & Uncertainty
→ Economic Viability & Risk
→ Portfolio Construction & Capital Allocation
→ Pre-trade Risk & Execution Readiness
→ Shadow Operations, Monitoring & Attribution
→ Controlled Live Trading
→ Platform Productization
```

## 핵심 운영 원칙

- 기준일은 오늘이 아니라 `Latest Confirmed Common Close`다.
- 모든 입력은 `decision_timestamp` 기준 PIT-valid해야 한다.
- Future Date Assumption, Generated Operational Input, Silent Fallback, Cross-date Substitution을 금지한다.
- `NO_CANDIDATE`, `NO_PREDICTION`, `NO_TRADE`, `CASH`는 정상 상태다.
- AI는 주문을 직접 생성하지 않는다.
- Contract → Implementation → Test → Artifact → Gate → Approval 순서를 따른다.

## Legacy 관계

초기 YIL ST Trading Platform Starter와 YQP v1 산출물은 삭제하지 않는다. 검증된 결과만 Adoption Register와 Migration Manifest를 통해 v2로 승계한다.
