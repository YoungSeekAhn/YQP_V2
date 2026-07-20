# Phase 1 Artifact Migration Plan

## 원칙

1. 파일 복사가 아니라 Artifact 승계다.
2. Source Commit 또는 Source Identity가 없는 코드는 운영 승계하지 않는다.
3. 계약·테스트·알려진 제한을 함께 옮긴다.
4. 행동 변경이 있으면 `ADOPTED_AS_IS`를 사용할 수 없다.
5. TASK-118 Block은 신규 저장소에서도 동일하게 유지한다.

## 순서

```text
Inventory
→ Classification
→ Source Identity Capture
→ Target Contract Mapping
→ Selective Migration
→ Contract Test
→ Replay / Acceptance Evidence
→ Adoption Approval
```

## 초기 Migration Wave

- Wave 1: 문서·Registry·Contract·상태 메타데이터
- Wave 2: TASK-111~116 구현과 테스트
- Wave 3: TASK-117 Candidate Engine
- Wave 4: TASK-118 Operational Validation Pipeline

현재 저장소에는 Wave 1 기준 구조만 생성되었다. 실제 구현 파일의 이관은 원본 저장소와 Commit Identity가 확보된 후 수행한다.
