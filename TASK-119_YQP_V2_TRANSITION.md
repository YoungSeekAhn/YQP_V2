# TASK-119 — YQP v2 Major Architecture Transition and Phase 1 Artifact Adoption

## 1. 목적

신규 v2 저장소의 기준 구조를 확립하고, YQP Phase 1의 검증된 결과물을 계보·제약·상태와 함께 선택적으로 승계하여 TASK-200 진입 기반을 만든다.

## 2. 범위

1. YQP v2 Project Identity 및 Architecture Generation 확정
2. 승인 가능한 시스템 능력 기반 Phase 1~8 채택
3. Legacy Starter와 YQP v1 Roadmap을 `SUPERSEDED`로 보존
4. TASK-111~118 Artifact Adoption 분류
5. Source-to-target Migration Manifest 작성
6. Phase 1의 `BLOCKED_TEMPORAL_ALIGNMENT` 상태 보존
7. 신규 저장소 Contract-first Skeleton 생성
8. TASK-200 Entry Gate 정의 및 검증

## 3. 비범위

- TASK-118 Temporal Block을 인위적으로 해소하는 작업
- Full Feature Snapshot을 생성했다고 간주하는 작업
- AI 모델 학습 및 Prediction 생성
- Portfolio·Execution 구현
- Legacy 파일 전량 복사

## 4. 공식 상태

```yaml
task_id: TASK-119
task_status: IMPLEMENTED
verification_status: INITIAL_VERIFICATION_PASSED
approval_status: PENDING_CTO_ACCEPTANCE
platform_status: ACTIVE_TRANSITION
```

## 5. Gate

| Gate | 기준 | 초기 상태 |
|---|---|---|
| T1 | YQP v2 Project Identity 확정 | PASSED |
| T2 | Repository Architecture 생성 | PASSED |
| T3 | Phase 1 Artifact 분류 | PASSED |
| T4 | Migration Manifest 작성 | PASSED |
| T5 | Contract 구조 검증 | PASSED |
| T6 | Phase 1 제한 상태 보존 | PASSED |
| T7 | TASK-200 Entry Readiness | PENDING_CTO_ACCEPTANCE |

## 6. 완료 조건

TASK-119는 CTO가 Adoption Register, Migration Manifest, Phase Roadmap 및 Entry Gate를 승인하면 `ACCEPTED`로 전환한다.
