---
title: 문제 해결 색인
description: 증상, 실패 단계와 관찰 가능한 근거에 따라 문제 해결 경로를 선택합니다.
contentType: reference
editorialStatus: review
verification:
  kind: source-checked
  checkedAt: "2026-11-30"
  summary: 사이트 내 CLI, 인증, 권한, Cloud와 MCP 문제 해결 페이지를 교차 검토했습니다. 증상별 안내 페이지이며 계정이나 클라이언트 장애를 재현했다고 주장하지 않습니다.
  evidence:
    - label: CLI 문제 해결
      href: /guide/cli/troubleshooting/
    - label: 로그인과 인증
      href: /guide/getting-started/sign-in-and-authentication/
    - label: Cloud 문제 해결
      href: /guide/web-and-cloud/troubleshooting/
    - label: MCP 문제 해결
      href: /skills/mcp/debugging-mcp/
sidebar:
  order: 110
locale: ko
source_locale: zh-CN
source_revision: '2532231'
translation_status: draft
translated_at: 2026-11-30
---

문제가 생겼지만 App, CLI, IDE, Cloud 중 어디서 조사해야 할지 모를 때 이 표로 다음 페이지를 고르세요. 먼저 설치, 로그인, 시작, 실행, 검증 중 **가장 먼저 실패한 단계**를 찾으세요. 재설치, 설정 변경과 모델 변경을 동시에 하지 마세요.

## 증상 → 확인할 페이지

| 증상 | 먼저 확인할 근거 | 확인할 페이지 | 지금은 하지 말 것 |
|---|---|---|---|
| 설치가 안 되거나 명령을 찾지 못함 | 사용하는 클라이언트, 시스템, 설치 방식. CLI 도움말 표시 여부 | [CLI 설치](/ko/guide/getting-started/install-cli/) · [데스크톱 문제 해결](/ko/guide/desktop-app/troubleshooting/) · [IDE 문제 해결](/ko/guide/ide/troubleshooting/) | 모든 클라이언트를 함께 재설치 |
| 로그인 또는 인증 실패 | 현재 신원, 작업 공간, 민감 정보를 제거한 오류와 발생 단계 | [로그인과 인증](/ko/guide/getting-started/sign-in-and-authentication/) | 로그인 파일이나 키 붙여 넣기 |
| 로그인했지만 모델이나 기능을 쓸 수 없음 | 계정 접근 권한, 플랜, 역할, 사용량과 관리자 정책 | [계정과 접근](/ko/guide/getting-started/account-plans-and-access/) · [모델 선택](/ko/guide/reference/model-selection/) | 접근 제한을 설치 실패로 취급 |
| CLI 시작 또는 설정 이상 | 버전, 도움말 출력, 최근 설정 변경 하나 | [CLI 문제 해결](/ko/guide/cli/troubleshooting/) · [설정 기초](/ko/guide/customization/configuration/config-basics/) | 모든 설정 삭제 |
| 파일을 찾지 못하거나 잘못된 디렉터리를 수정함 | 실제 작업 디렉터리와 입력 상대 경로 | [CLI 문제 해결](/ko/guide/cli/troubleshooting/) | Agent에게 누락된 입력을 재생성하게 하기 |
| 파일 쓰기 또는 도구 동작 거부 | 거부된 대상, 동작과 권한 설정 | [권한과 승인](/ko/guide/foundations/permissions-and-approvals/) · [CLI 승인과 샌드박스](/ko/guide/cli/approvals-and-sandbox/) | 메시지를 없애려고 모든 권한 허용 |
| 읽기·쓰기는 되지만 네트워크 실패 | 연결할 도메인, 실행 위치와 실패 단계 | [샌드박스와 네트워크](/ko/guide/foundations/sandbox-and-network/) · [Cloud 인터넷 접근](/ko/guide/web-and-cloud/internet-access/) | 파일 권한으로 네트워크 권한 추론 |
| Cloud 복제 또는 환경 준비 실패 | 저장소 승인과 준비 단계 로그 | [GitHub 연결](/ko/guide/web-and-cloud/connect-github/) · [Cloud 문제 해결](/ko/guide/web-and-cloud/troubleshooting/) | 바로 업무 코드 수정 |
| Cloud 변수 누락 또는 PR 실패 | 변수명과 범위, 대상 브랜치와 메시지 원문 | [Secrets와 변수](/ko/guide/web-and-cloud/secrets-and-variables/) · [PR 생성](/ko/guide/web-and-cloud/create-pull-requests/) | secret 출력 또는 브랜치 보호 해제 |
| MCP가 시작되지 않거나 도구가 안 보이거나 시간 초과 | 설정, 시작, 인증과 호출 중 실패 계층 | [MCP 문제 해결](/ko/skills/mcp/debugging-mcp/) | 모든 서버를 동시에 업데이트 |
| 긴 작업에서 제약을 잊거나 컨텍스트 혼란 | 현재 목표, 필요한 파일, 충돌 또는 중복 지침 | [집중 유지](/ko/guide/context/keep-context-focused/) · [컨텍스트 압축](/ko/guide/context/compaction/) | 이전 대화 전체를 계속 추가 |
| 실행은 끝났지만 결과가 틀리거나 exec 실패 | 실제 diff, 종료 상태, 산출물과 독립 검사 | [결과 확인](/ko/guide/getting-started/review-the-result/) · [비대화형 모드](/ko/guide/cli/non-interactive-mode/) · [프롬프트 문제 해결](/ko/prompts/prompt-debugging/) | “완료”라는 말만으로 결과 수락 |
| 파일 손상 또는 범위 밖 수정 | 변경 전 상태, 기존 작업과 이번 diff | [실행 취소와 복구](/ko/guide/getting-started/undo-and-recover/) | 작업 공간 전체 초기화 |
| 이전 후 규칙이 적용되지 않거나 권한 변경 | 원본 규칙, 대상 규칙, 적용 범위와 이전 차이 | [다른 도구에서 이전하기](/ko/guide/reference/migrate-from-other-tools/) | 이름만 바꾸면 완전히 호환된다고 가정 |
| 어떤 진입점을 골라야 할지 또는 과금 방식을 모름 | 작업 위치, 로그인과 과금 방식 | [클라이언트 선택](/ko/guide/choose-your-client/) · [자주 묻는 질문](/ko/guide/reference/faq/) | 도구 선택을 장애 수정으로 취급 |

## 최소 기록에서 단일 변수 재확인까지

최소 예: “CLI 도움말은 나오지만 연습용 복사본에서 `README.md`를 읽으면 파일을 찾지 못한다고 합니다.” 바로 다시 로그인하지 말고 디렉터리부터 확인하세요.

전체 기록에는 이 템플릿을 복사해 쓸 수 있습니다. 먼저 개인 정보를 제거하세요.

```text
클라이언트와 버전:
시스템과 작업 디렉터리:
입력 파일과 수정 허용 범위:
실제 명령 또는 최소 조작:
예상 결과:
실제 결과, 종료 상태와 민감 정보를 제거한 로그:
가장 먼저 실패한 단계:
이번에 바꾼 항목 하나:
재확인 결과와 미검증 항목:
```

잘못된 예: “작동하지 않아서 모델, 네트워크와 설정을 이미 바꿨다.” 수정: “원래 오류를 보관한다. 모델, 입력과 네트워크를 고정하고 시작 디렉터리만 고쳐 재시도한다.”

검증할 때는 동일한 최소 입력의 전후 결과를 비교하세요. 효과가 없으면 이번 변경 하나를 되돌리고 근거를 보관하세요. 기존 작업을 덮어쓰지 마세요. 구체적인 방법은 [오류와 메시지 참고](/ko/guide/reference/error-reference/)를, 짧은 문답은 [FAQ](/ko/guide/reference/faq/)를 참고하세요.

## 로그를 보며 따라 하기

[다섯 가지 실패 복구 기록](/ko/guide/reference/troubleshooting/failure-recovery-lab/)은 다운로드 가능한 입력과 실제 명령 로그를 제공하여 출처 오수정, 인용 번호, 제안 입력 연결, 디렉터리 범위와 상태 손상을 연습하게 합니다. 각 예에는 단일 변수 수정과 복구 기록이 있습니다. 로컬에서 설계한 실습이며 클라이언트 로그인이나 네트워크 사고가 아닙니다.

## 여전히 원인을 찾지 못했을 때

위의 민감 정보를 제거한 기록을 가지고 [공식 자료](/ko/guide/reference/official-resources/)를 확인하세요. 원인을 모르는 문제를 확인된 제품 결함으로 적거나 실행하지 않은 복구 단계를 성공 기록으로 쓰지 마세요.
