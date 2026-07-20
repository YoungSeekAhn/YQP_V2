# YQP v1 to v2 Transition Decision

## Decision

YIL Quant Platform의 프로젝트 정체성은 유지하되, Architecture Generation을 2로 올리고 신규 저장소 `yil-quant-platform-v2`에서 개발한다.

## Rationale

초기 Roadmap은 기술 구성요소 중심이었으나 v2는 승인 가능한 투자 의사결정 능력 중심이다. Top-N 강제선정, 단일 Score 중심 판단, Deep Learning 독립 Phase, 단순 Backtest 우선 구조는 운영 거버넌스 요구를 충족하지 못한다.

## Legacy Status

```yaml
legacy_architecture: SUPERSEDED
legacy_artifacts: RETAINED_FOR_HISTORY
legacy_repository: READ_ONLY_REFERENCE_RECOMMENDED
```

## Continuity

TASK-111~118의 유효 결과물은 Adoption Review를 통과한 경우 v2 Phase 1 Foundation으로 승계한다. 기존 제한과 Block은 삭제하거나 초기화하지 않는다.
