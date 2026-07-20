# CODEX_WORK_ORDER

## 1. TASK

```text
TASK-120
YQP v2 Repository Foundation Build
and Phase 1 Artifact Adoption Preparation
```

---

## 2. 작업 배경

YIL Quant Platform은 기존 프로젝트 정체성을 유지하면서 Major Version을 `YQP v2.0`으로 전환한다.

YQP v2는 기존 저장소를 직접 확장하지 않고 별도의 신규 폴더 및 신규 저장소 구조로 구축한다.

현재 Workspace에는 다음 폴더가 존재한다.

```text
YQP_V2/
```

현재 `YQP_V2`는 신규로 생성된 폴더이며, 다음과 같은 전환 산출물만 존재한다.

```text
README.md

TASK-119 또는 YQP v2 전환 과정에서 작성된:
- Project Charter
- Architecture Vision
- v1 → v2 Transition Decision
- Phase Roadmap
- Versioning Policy
- Artifact Adoption Register
- TASK–Phase Mapping
- Migration Plan
- Source–Target Manifest
- Entry Gate Checklist
- 기타 전환 관련 문서 및 Registry 산출물
```

현재 상태에서는 다음이 존재한다고 가정해서는 안 된다.

```text
실행 가능한 Python Package
pyproject.toml
src/yqp 구현 코드
실제 Data Pipeline
Feature Engine
Candidate Engine
Prediction Engine
Contract Test
Integration Test
Acceptance Test
CI/CD 설정
운영 Dataset
Model Artifact
Phase 1 원본 구현 코드
```

Codex는 `YQP_V2` 폴더에 존재하는 README 및 주요 산출물을 이미 숙지한 상태이다.

---

## 3. 작업 목적

본 작업의 목적은 문서와 Registry만 존재하는 `YQP_V2` 폴더를 실제 개발을 시작할 수 있는 신규 YQP v2 Repository Foundation으로 구축하는 것이다.

핵심 목표는 다음과 같다.

```text
YQP v2 표준 Repository 구조 생성
→ Python Project Foundation 생성
→ Governance Validation 기반 생성
→ Phase 1 Artifact 승계 준비
→ Legacy 격리
→ TASK-200 진입 준비 상태 검증
```

본 작업은 AI Prediction 모델을 개발하는 작업이 아니다.

---

## 4. 공식 프로젝트 상태

```yaml
project:
  name: YIL Quant Platform
  short_name: YQP
  platform_version: 2.0.0
  architecture_generation: 2
  repository_generation: 2
  status: ACTIVE_TRANSITION

current_task:
  task_id: TASK-120
  task_name: YQP v2 Repository Foundation Build and Phase 1 Artifact Adoption Preparation
  status: DEFINED

phase_1:
  architecture_status: ACCEPTED
  implementation_status: COMPLETE_IN_LEGACY_PROJECT
  migration_status: NOT_STARTED
  operational_validation_status: BLOCKED_TEMPORAL_ALIGNMENT

phase_2:
  first_task: TASK-200
  architecture_start_allowed_after_task_120: true
  operational_model_approval_allowed: false
```

다음 상태는 반드시 유지해야 한다.

```text
TASK-118:
BLOCKED_TEMPORAL_ALIGNMENT

BLOCK REASON:
LATEST_CONFIRMED_CLOSE_PRECEDES_INDUSTRY_ACTIVATION

FULL FEATURE SNAPSHOT:
NOT CREATED

GATE B2:
BLOCKED

GATE B3:
NOT RUN

GATE B4:
NOT RUN
```

Repository를 새로 구축한다고 해서 위 상태가 해소된 것으로 처리해서는 안 된다.

---

## 5. Source of Truth

Codex는 `YQP_V2` 폴더에 존재하는 다음 유형의 산출물을 Source of Truth로 사용한다.

```text
README
Project Charter
Architecture Vision
Transition Decision
Phase Roadmap
Versioning Policy
Artifact Adoption Register
TASK–Phase Mapping
Migration Plan
Source–Target Manifest
Entry Gate Checklist
```

문서 간 불일치가 발견되면 다음 우선순위를 적용한다.

```text
1. CTO가 승인한 최신 결정
2. Project Charter
3. v1 → v2 Transition Decision
4. Phase Roadmap
5. Versioning Policy
6. Registry 및 Contract
7. README 및 설명 문서
```

불일치를 임의 해석하여 숨기지 말고 결과 보고서에 기록한다.

---

## 6. 작업 범위

### 6.1 신규 Repository 구조 구축

다음 표준 구조를 기준으로 `YQP_V2`를 구성한다.

```text
YQP_V2/
├─ README.md
├─ pyproject.toml
├─ .gitignore
├─ config/
│  ├─ environments/
│  ├─ logging/
│  └─ governance/
├─ contracts/
│  ├─ governance/
│  ├─ data/
│  ├─ features/
│  ├─ candidates/
│  ├─ predictions/
│  ├─ risk/
│  └─ portfolio/
├─ registry/
│  ├─ artifacts/
│  ├─ datasets/
│  ├─ features/
│  ├─ models/
│  └─ schemas/
├─ src/
│  └─ yqp/
│     ├─ __init__.py
│     ├─ data/
│     ├─ features/
│     ├─ eligibility/
│     ├─ candidates/
│     ├─ prediction/
│     ├─ risk/
│     ├─ portfolio/
│     ├─ execution/
│     ├─ monitoring/
│     └─ governance/
├─ pipelines/
│  ├─ phase1/
│  ├─ phase2/
│  └─ shared/
├─ scripts/
├─ tests/
│  ├─ unit/
│  ├─ contract/
│  ├─ integration/
│  ├─ replay/
│  └─ acceptance/
├─ docs/
│  ├─ architecture/
│  ├─ adr/
│  ├─ governance/
│  ├─ operations/
│  └─ tasks/
├─ migrations/
├─ reports/
│  └─ workspace/
└─ legacy_reference/
```

기존 산출물의 위치가 위 구조와 다르면, 의미에 맞는 위치로 이동하거나 복사할 수 있다.

단, 원본 문서의 내용과 이력을 잃지 않도록 Source–Target Mapping을 기록한다.

---

### 6.2 Python Project Foundation 생성

최소 실행 기반을 생성한다.

필수 항목:

```text
pyproject.toml
src/yqp/__init__.py
Package Version
Python Version 정책
기본 Dependency 정책
pytest 설정
```

권고 기준:

```yaml
package_name: yqp
platform_version: 2.0.0
python_version: ">=3.11"
build_backend: setuptools 또는 hatchling
test_framework: pytest
```

불필요한 외부 라이브러리는 추가하지 않는다.

초기 Dependency는 가능한 최소로 유지한다.

예:

```text
PyYAML
pytest
```

실제로 필요한 경우에만 추가한다.

---

### 6.3 Repository Metadata 생성

다음을 생성하거나 정비한다.

```text
.gitignore
README의 Repository 상태 설명
Platform Version 선언
Architecture Generation 선언
Current TASK 선언
Phase 상태 선언
```

README에는 현재 Repository가 다음 상태임을 명시한다.

```text
Foundation Repository
No Operational Model
No Live Trading
No Approved Prediction
Phase 1 Migration Pending
```

---

### 6.4 Governance Validation Foundation

다음 위치에 최소 Governance Validation 모듈을 생성한다.

```text
src/yqp/governance/transition.py
```

최소 책임:

```text
필수 디렉터리 존재 검증
필수 전환 산출물 존재 검증
Platform Version 검증
Architecture Generation 검증
TASK-118 제한 상태 보존 검증
Phase 2 시작 TASK가 TASK-200인지 검증
Machine-readable 결과 생성
```

권고 인터페이스:

```python
validate_repository_structure(...)
validate_required_transition_artifacts(...)
validate_platform_identity(...)
validate_task_118_limitation(...)
evaluate_task_200_entry_readiness(...)
```

구체적인 함수명은 코드 일관성에 맞게 조정할 수 있다.

---

### 6.5 Validation CLI 생성

다음 CLI를 생성한다.

```text
scripts/validate_yqp_v2_foundation.py
```

실행 예:

```bash
python scripts/validate_yqp_v2_foundation.py
```

권고 출력:

```yaml
task_id: TASK-120
repository_foundation: VALID
platform_version: 2.0.0
architecture_generation: 2
required_artifacts_present: true
task_118_limitation_preserved: true
task_200_architecture_entry: READY
operational_model_approval: BLOCKED
errors: []
warnings:
  - phase_1_source_implementation_not_migrated
```

CLI는 외부 API나 네트워크를 호출하지 않는다.

---

### 6.6 Phase 1 Artifact Adoption 준비

TASK-111~118의 실제 구현 코드를 현재 `YQP_V2`에서 찾을 수 없다면, 임의로 구현하거나 승인된 것으로 간주하지 않는다.

현재 단계에서는 다음만 수행한다.

```text
Adoption Register 검증
Source–Target Manifest 검증
Migration 대상 디렉터리 준비
Migration 상태 필드 정비
Source Evidence 부재 명시
향후 이관 절차 정의
```

승계 상태는 다음 체계를 사용한다.

```text
ADOPTED_AS_IS
ADOPTED_WITH_METADATA_UPDATE
ADOPTED_WITH_CONTRACT_UPDATE
REQUIRES_REVALIDATION
PENDING_SOURCE_EVIDENCE
REPLACED
DEPRECATED
RESEARCH_ONLY
```

TASK별 초기 상태는 기존 Adoption Register를 우선한다.

다만 실제 코드와 검증 Evidence가 없으면 다음을 함께 명시한다.

```text
migration_execution_status: NOT_STARTED
source_evidence_status: PENDING
runtime_availability: NOT_AVAILABLE_IN_YQP_V2
```

---

### 6.7 Legacy 격리

다음 Legacy 설계는 Active Architecture로 승격하지 않는다.

```text
강제 Top-20 선정
단일 Score 기반 최종 투자 판단
AI 직접 주문 생성
Random Train/Test Split
Future Date Assumption
Cross-date Substitution
Silent Fallback
Generated Operational Input
Deep Learning 의무 도입
기술 종류별 Legacy Phase 체계
```

`legacy_reference/`는 다음 원칙을 따른다.

```text
Reference Only
No Runtime Import
No Active Configuration Dependency
No Operational Approval
```

Pattern1은 다음 상태를 유지한다.

```text
RESEARCH_ONLY_PENDING_REVIEW
```

---

### 6.8 초기 Contract Test 생성

현재는 코드가 없는 신규 Repository이므로, 최소 Foundation Contract Test를 생성한다.

필수 테스트:

```text
tests/contract/test_repository_structure.py
tests/contract/test_platform_identity.py
tests/contract/test_task_118_limitation_preservation.py
tests/contract/test_task_200_entry_readiness.py
```

필수 시나리오:

```text
표준 Repository 구조가 존재한다.
Platform Version은 2.0.0이다.
Architecture Generation은 2이다.
필수 전환 산출물이 존재한다.
TASK-118 Block 상태가 유지된다.
Phase 2 첫 TASK는 TASK-200이다.
Operational Model Approval은 BLOCKED다.
Phase 1 구현 부재는 Warning이며 승인으로 간주되지 않는다.
```

---

### 6.9 Acceptance Test 생성

다음 Acceptance Test를 생성한다.

```text
tests/acceptance/test_task_120_foundation_acceptance.py
```

Acceptance 기준:

```text
Repository Foundation Valid
Python Package Importable
Governance Validator Executable
Transition Artifacts Present
TASK-118 Limitation Preserved
TASK-200 Architecture Entry Ready
Operational Model Approval Blocked
```

---

### 6.10 Validation Report 생성

다음 보고서를 생성한다.

```text
reports/workspace/TASK-120_YQP_V2_REPOSITORY_FOUNDATION_REPORT.md
```

포함 내용:

```text
작업 목적
작업 전 Repository 상태
생성한 디렉터리
생성한 파일
이동 또는 정리한 기존 산출물
Platform Identity 결과
Governance Validation 결과
Phase 1 Adoption 준비 상태
TASK-118 제한 상태
TASK-200 Entry Readiness
Test 결과
Known Limitations
Unresolved Items
최종 판정
```

---

## 7. 필수 생성 파일

최소 다음 파일을 생성한다.

```text
pyproject.toml
.gitignore

src/yqp/__init__.py
src/yqp/governance/__init__.py
src/yqp/governance/transition.py

scripts/validate_yqp_v2_foundation.py

tests/contract/test_repository_structure.py
tests/contract/test_platform_identity.py
tests/contract/test_task_118_limitation_preservation.py
tests/contract/test_task_200_entry_readiness.py

tests/acceptance/test_task_120_foundation_acceptance.py

reports/workspace/TASK-120_YQP_V2_REPOSITORY_FOUNDATION_REPORT.md
```

필요한 경우 다음을 추가할 수 있다.

```text
config/governance/platform.yaml
contracts/governance/repository_foundation_contract.yaml
registry/schemas/artifact_adoption.schema.yaml
```

---

## 8. 비범위

본 TASK에서는 수행하지 않는다.

```text
TASK-111~118 실제 구현을 임의로 재작성
TASK-118 Block 해소
Full Feature Snapshot 생성
Gate B2/B3/B4 실행
Prediction Target 설계
Label Dataset 생성
AI Model 학습
Walk-forward Engine 구현
Economic Viability Gate 구현
Portfolio Engine 구현
Broker API 연동
실거래
Dashboard 개발
배포
```

---

## 9. 금지 사항

```text
외부 API 호출
운영 데이터 생성
미래 날짜 데이터 가정
누락 데이터 임의 생성
Phase 1 구현이 존재한다고 가정
Source Evidence 없는 코드를 ADOPTED 처리
TASK-118 제한 상태 삭제
승인 상태 임의 상향
기존 Legacy 저장소 수정
Git Push
Remote Repository 생성
Deployment
Broker 연결
실거래 주문
```

로컬 Git 초기화와 Commit은 허용할 수 있다.

단:

```text
Git Push 금지
Remote 설정 금지
Commit Hash 결과 보고
```

---

## 10. 검증 명령

다음 또는 동등한 명령으로 검증한다.

```bash
python -m compileall src
python -m pytest tests/contract -q
python -m pytest tests/acceptance -q
python -m pytest -q
python scripts/validate_yqp_v2_foundation.py
```

각 명령의 결과를 보고서에 기록한다.

---

## 11. 완료 기준

다음 조건을 모두 충족해야 한다.

```text
[ ] YQP_V2 표준 Repository 구조 생성
[ ] Python Project Foundation 생성
[ ] yqp Package Import 가능
[ ] Platform Version 2.0.0 선언
[ ] Architecture Generation 2 선언
[ ] 기존 전환 산출물 보존 및 정리
[ ] Governance Validation 모듈 생성
[ ] Foundation Validation CLI 생성
[ ] Phase 1 Adoption 준비 상태 명시
[ ] TASK-118 BLOCKED_TEMPORAL_ALIGNMENT 보존
[ ] TASK-200 Architecture Entry Readiness 검증
[ ] Operational Model Approval BLOCKED 유지
[ ] Contract Test 통과
[ ] Acceptance Test 통과
[ ] 전체 Test 통과
[ ] Validation Report 생성
[ ] 외부 호출·Push·Deployment 없음
```

목표 판정:

```yaml
task_120:
  implementation_status: COMPLETE
  verification_status: PASSED
  approval_recommendation: ACCEPT

yqp_v2:
  repository_foundation: READY

phase_1:
  migration_status: PENDING_SOURCE_ARTIFACTS
  operational_validation: BLOCKED_TEMPORAL_ALIGNMENT

phase_2:
  task_200_architecture_entry: READY

operational_model_approval:
  status: BLOCKED_PENDING_PHASE_1_GATE_B4
```

---

## 12. 기대 CODEX_RESULT 형식

```markdown
# CODEX_RESULT

## 1. TASK

TASK-120_YQP_V2_REPOSITORY_FOUNDATION_BUILD

## 2. Summary

작업 요약

## 3. Initial Repository State

- Existing folder:
- Existing artifacts:
- Existing runtime code:
- Existing tests:
- Existing package configuration:

## 4. Repository Foundation Created

- Directory structure:
- Python package:
- Governance validation:
- CLI:
- Tests:

## 5. Phase 1 Adoption Preparation

- Adoption register:
- Source evidence:
- Migration readiness:
- Runtime migration:

## 6. Files Created

- ...

## 7. Files Updated or Moved

- ...

## 8. Verification

- Compile check:
- Contract tests:
- Acceptance tests:
- Full tests:
- Validation CLI:

## 9. Gate Result

```yaml
task_120_status:
repository_foundation:
task_118_limitation_preserved:
task_200_architecture_entry:
operational_model_approval:
```

## 10. Known Limitations

- ...

## 11. Safety Compliance

```yaml
external_api_called: false
broker_connected: false
operational_data_generated: false
future_date_assumed: false
git_push_performed: false
remote_repository_created: false
deployment_performed: false
legacy_repository_modified: false
```

## 12. Git

```yaml
local_repository_initialized:
local_commit_created:
commit_hash:
remote_push_performed: false
```

## 13. Final Recommendation

TASK-120 승인 권고와 TASK-200 진입 가능 여부
```

---

## 13. 최종 지시

Codex는 현재 `YQP_V2`가 README 및 전환 산출물만 존재하는 신규 폴더라는 사실을 기준으로 작업한다.

기존 코드나 테스트가 이미 존재한다고 가정해서는 안 된다.

가장 중요한 원칙은 다음과 같다.

```text
Repository Foundation을 새로 구축한다.

Phase 1 결과의 존재와
Phase 1 구현의 v2 이관 완료를 혼동하지 않는다.

TASK-118 제한 상태는 그대로 보존한다.

TASK-200 Architecture 작업 진입은 허용할 수 있으나,
Operational Model 승인은 Phase 1 Gate B4 이전에 금지한다.
```
