# YQP v2 Versioning Policy

## 독립 버전

- Platform Version: 전체 Architecture Generation과 제품 계약
- Feature Registry Version: Feature 정의와 스키마
- Dataset Version/Identity: 데이터 내용과 시점 계보
- Contract Version: 입력·출력·상태 계약
- Model Version: 학습된 모델 Artifact

## 규칙

Platform 2.0.0 전환은 Feature Registry를 강제로 2.0.0으로 변경하지 않는다. Feature Registry 0.5.0은 Adoption Register에 의해 승계한다.

Semantic Versioning을 기본으로 한다.

- MAJOR: 호환되지 않는 책임·계약 변경
- MINOR: 하위호환 기능·필드 추가
- PATCH: 의미를 바꾸지 않는 수정
