---
title: CLI
description: 명령줄 입구의 최소 사용 설명.
sidebar:
  order: 11
locale: ko
source_locale: zh-CN
source_revision: 'a80ef7e'
translation_status: reviewed
translated_at: 2026-07-28
reviewed_at: '2026-10-26'
legacyVerification:
  status: verified
  products: CLI
  basis: OpenAI Help Center 현행 CLI 입문 자료는 Codex CLI를 터미널 입구로 설명하며, 대화형 사용과 더 자동화된 명령줄 워크플로를 구분합니다. 이 페이지는 CLI 장 탐색용이며, 대화형·비대화형 두 사용 방식만 개괄하고 구체 매개변수나 설치 명령에 묶이지 않습니다.
  checkedAt: '2026-07-26'
---

CLI는 터미널 사용자와 스크립트·CI 통합에 맞습니다.

처음 “CLI”를 보면, GUI 없이 터미널에서 Codex와 협업하는 입구로 이해하면 됩니다.

다음과 같은 상황에 적합합니다.

- 명령줄에 익숙한 사람
- 스크립트와 결합하고 싶은 사람
- CI/자동화에 연결해야 하는 사람

터미널에 전혀 익숙하지 않은 초보자에게 CLI는 반드시 가장 먼저 배워야 할 도구는 아닙니다. 다만 기본 `cd`·`ls`와 프로젝트 디렉터리에서 명령을 실행할 줄 알면 매우 효율적입니다.

- [설치와 업데이트](/ko/guide/cli/installation-and-updates/)
- [대화형 모드](/ko/guide/cli/interactive-mode/)
- [비대화형 모드](/ko/guide/cli/non-interactive-mode/)
- [CLI 구성](/ko/guide/cli/configuration/)
- [명령과 단축](/ko/guide/cli/commands-and-shortcuts/)
- [승인과 샌드박스](/ko/guide/cli/approvals-and-sandbox/)
- [문제 해결](/ko/guide/cli/troubleshooting/)

완전한 명령 참고는 [CLI 명령 참고](/ko/guide/reference/commands/)를 보세요.

![일러스트: 작은 도우미가 터미널 창 위에 앉아 명령을 입력하고, 터미널은 스크립트와 테스트로 이어진다](/illustrations/ko/cli.webp)

## 처음 사용할 때 먼저 구분할 것

첫 단계에서는 두 모드를 구분하세요.

1. **대화형 모드**: 터미널에서 Codex와 직접 대화하듯 사용
2. **비대화형 모드**: Codex를 명령처럼 스크립트나 CI에 연결

첫 시험이라면 보통 대화형 모드가 더 수월합니다. 자동화가 필요할 때 비대화형 모드를 보세요.
