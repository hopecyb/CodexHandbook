---
title: IDE에서 Cloud 작업 사용하기
description: IDE에서 긴 작업을 Codex Cloud에 위임하고 검토 가능한 결과로 돌아오는 방법.
locale: ko
source_locale: zh-CN
source_revision: '2f19726'
translation_status: draft
translated_at: '2026-12-22'
sidebar:
  order: 60
legacyVerification:
  status: verified
  products: IDE / Cloud
  checkedAt: '2026-11-19'
---

IDE에서는 빠른 반복 작업을 로컬에서 진행할 수도 있고, Codex web에 연결해 시간이 더 걸리는 작업을 Cloud에 위임할 수도 있습니다. 시작점은 편집기 안에 그대로 있지만 실행 환경, 저장소 상태, 네트워크 경계는 클라우드로 바뀝니다.

## 위임할 시점

| 로컬에서 계속하기 | Cloud에 위임하기 |
|---|---|
| 현재 선택 영역을 보며 빠르게 여러 번 수정해야 함 | 작업 단계가 많고 실행 시간이 김 |
| 내 컴퓨터에서 바로 검증해야 하고 현재 변경 사항을 업로드하고 싶지 않음 | 입력이 이미 원격 저장소에 있거나, IDE handoff와 함께 업로드해도 된다고 확인됨 |
| 내 컴퓨터의 전용 도구에 접근해야 함 | 클라우드 환경에서 의존성과 검증 절차를 재구성할 수 있음 |
| 실행 중인 프로세스를 실시간으로 조작해야 함 | 로컬에서 다른 일을 계속하고 싶음 |

먼저 진입 경로를 구분해야 합니다. Web/원격 저장소에서 직접 만든 작업은 선택한 저장소, 브랜치, 커밋을 출발점으로 하며 내 컴퓨터의 파일을 자동으로 읽지 않습니다. IDE에서 Cloud handoff를 사용하면 현재 대화 컨텍스트가 위임과 함께 전달되며, **여기에는 로컬 소스 변경 사항이 포함될 수 있습니다**. 실행 중인 로컬 프로세스는 함께 옮겨지지 않습니다. 위임하기 전에 diff, 추적되지 않은 파일, 컨텍스트를 점검해 무엇을 업로드해도 되는지 확인하고, 어떤 자격 증명도 파일, diff, 프롬프트에 넣지 마세요.

## 위임 전 체크리스트

- [ ] ChatGPT 계정으로 로그인했습니다. Codex Cloud는 API key 로그인을 받지 않습니다.
- [ ] GitHub를 연결했거나 현재 지원되는 GitLab Beta 통합을 사용 중입니다.
- [ ] 클라우드 환경에서 설치 및 검증 스크립트를 실행할 수 있습니다.
- [ ] 필요한 변수와 secrets를 환경에 설정했으며 프롬프트에 적지 않았습니다.
- [ ] 로컬 diff, 추적되지 않은 파일, 대화 컨텍스트를 점검했고 handoff와 함께 업로드해도 되는 내용을 확인했습니다.
- [ ] 목표, 허용 경로, 금지 영역, 검수 명령을 분명히 적었습니다.

## 처음부터 끝까지의 예시

```text
목표: 재시도 모듈이 상한에 도달한 뒤에도 한 번 더 기다리는 문제를 수정합니다.
시작점: acme/retry-service 저장소, fix/retry-limit 브랜치.
범위: src/retry.ts와 해당 테스트만 수정합니다.
제약: 의존성을 업그레이드하거나 공개 API를 수정하거나 main에 푸시하지 않습니다.
검수: pnpm test -- retry와 pnpm typecheck를 실행하고 diff와 명령 결과를 보여 줍니다.
```

권장 흐름:

1. IDE에서 관련 파일이나 선택 영역을 첨부해 문제의 경계를 먼저 확인합니다.
2. 더 긴 작업은 Cloud에서 계속하도록 선택합니다.
3. Cloud에서 계획, 진행 상황, 검증 결과를 확인합니다.
4. IDE나 Web으로 돌아와 검토할 수 있는 결과를 확인합니다.
5. 브랜치를 가져오거나 PR을 통해 변경 사항을 받습니다.
6. 신뢰할 수 있는 로컬 환경에서 다시 테스트하고 사람이 검토한 뒤 병합합니다.

Cloud에서 “완료”라고 표시되는 것은 원격 실행이 끝났다는 뜻일 뿐, 코드가 곧바로 병합에 적합하다는 뜻은 아닙니다. 원격의 의존성, 운영체제 또는 자격 증명이 로컬이나 CI와 달라 환경 차이가 드러날 수 있습니다.

## 충돌과 보안

- 위임한 뒤 로컬과 Cloud가 동시에 같은 파일을 수정하지 않도록 합니다.
- 프로덕션 키를 프롬프트에 붙여 넣지 말고 환경 secrets를 사용합니다.
- Cloud의 네트워크 접근을 기본 기능으로 가정하지 말고 환경의 허용 목록에 맞게 설정합니다.
- 푸시, PR 생성, 병합은 서로 다른 작업입니다. 병합에는 사람 또는 CI의 승인 단계를 남겨야 합니다.

이어서 [클라우드 환경](/ko/guide/web-and-cloud/cloud-environments/)과 [Pull Request 만들기](/ko/guide/web-and-cloud/create-pull-requests/)를 읽어 보세요.

## 공식 근거

- [Codex IDE](https://learn.chatgpt.com/docs/codex/ide)
- [Codex Cloud](https://learn.chatgpt.com/docs/cloud)
- [Prompting: IDE에서 Cloud로의 컨텍스트 전달](https://learn.chatgpt.com/docs/prompting)
