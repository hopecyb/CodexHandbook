---
title: 초보자 안전 체크리스트
description: 첫 사용 전에 반드시 볼 안전 점검 항목.
locale: ko
source_locale: zh-CN
source_revision: '86dc9e7'
translation_status: reviewed
translated_at: 2026-07-28
reviewed_at: "2026-11-30"
sidebar:
  order: 120
legacyVerification:
  status: verified
  products: App / CLI / IDE
  basis: 이미 검증된 승인·샌드박스·네트워크·결과 확인·실행 취소·복구 장과 교차 재확인했습니다. 이 페이지는 첫 사용 전 확인할 안전 전제와 저위험 실천만 설명하며, 구체 제품 UI 세부에 의존하지 않습니다.
  checkedAt: '2026-07-26'
---

첫 사용 전에 스스로에게 한 번 물어보세요. 「잘못하면 대가가 너무 크지 않은가?」

이 체크리스트는 첫 사용의 위험을 낮추기 위한 것입니다.

시작 전 확인:

- [ ] 버려도 되는 연습 디렉터리를 쓰고, 프로덕션 저장소가 아님
- [ ] 디렉터리에 실제 인증 키·비밀번호·고객 개인정보가 없음
- [ ] 작업 디렉터리와 수정해도 되는 파일을 확인했다. 실수를 막기 위해 승인 창이 뜨기만을 기다리지 않는다.
- [ ] 이해하지 못한 명령이나 외부망 요청은 승인하지 않음
- [ ] diff를 확인한 뒤 결과를 수락할 계획임
- [ ] [실행 취소](/ko/guide/getting-started/undo-and-recover/) 방법을 앎

개념 보충: [권한과 승인](/ko/guide/foundations/permissions-and-approvals/) · [샌드박스와 네트워크](/ko/guide/foundations/sandbox-and-network/).

## 흔한 오해

### 1. 안전 체크리스트는 특히 신중한 사람만 본다

첫 사용자를 위한 것입니다. 처음에는 「다 이해할 수 있어야 한다」고 과대평가하기 쉽습니다.

### 2. 위험한 명령을 안 누르면 이미 충분히 안전하다

처음에 더 흔한 문제는:

- 잘못된 프로젝트
- 민감 파일을 포함함
- diff를 확인하지 않음
- 철회 방법을 생각하지 않음

### 3. 쓰면서 배우니 미리 확인할 필요 없다

쓰면서 배워도 되지만, 이 목록의 몇 가지는 시작 전에 한 번 보면 더 안전합니다.

Codex를 처음 쓸 때는 실수 비용을 먼저 낮추면, 이후가 훨씬 수월합니다.
