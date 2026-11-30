---
title: 오류와 메시지 참고
description: 최소 재현, 판단 근거와 단일 변수 수정으로 흔한 실패를 분류합니다. 확인되지 않은 오류 코드 표는 관리하지 않습니다.
contentType: reference
editorialStatus: review
verification:
  kind: source-checked
  checkedAt: "2026-11-30"
  summary: 사이트 내 문제 해결 문서를 읽고 로컬에서 codex --help, codex exec --help와 codex --version(0.162.1)을 실제 실행했습니다. 인증, 네트워크, Cloud 또는 MCP 사고는 재현하지 않았으며 증상 이름을 고정된 오류 원문으로 취급하지 않습니다.
  evidence:
    - label: CLI 문제 해결
      href: /guide/cli/troubleshooting/
    - label: 비대화형 모드
      href: /guide/cli/non-interactive-mode/
    - label: MCP 문제 해결
      href: /skills/mcp/debugging-mcp/
sidebar:
  order: 100
locale: ko
source_locale: zh-CN
source_revision: 'a2ed8d4'
translation_status: draft
translated_at: 2026-11-30
---

이 페이지는 실패 기록에서 다음 검사 항목을 고르도록 돕습니다. 표에서 명시적으로 표시한 터미널 메시지를 제외하면 모두 **증상 분류이며 반드시 나타나는 오류 원문이 아닙니다**. 이를 근거로 고정된 종료 코드나 서버 오류의 의미를 추측하지 마세요.

## 먼저 최소 재현 하나 남기기

클라이언트, 버전, 시스템, 작업 디렉터리, 입력, 오류 원문과 예상 결과를 기록하세요. 문제를 일으키는 최소 작업만 남기며 로그에서 자격 증명과 개인 내용을 제거해야 합니다.

로컬에서는 모델을 호출하지 않는 도움말 검사부터 실행할 수 있습니다.

```sh
codex --version
codex --help
codex exec --help
```

이번 편집에서 이 세 명령을 실제로 실행했습니다. 버전 출력은 `codex-cli 0.162.1`이었고 두 도움말 모두 사용법을 표시했으며 종료 코드는 모두 0이었습니다. 샌드박스는 PATH aliases를 만들 수 없다는 경고도 출력했습니다. 도움말 성공만으로 설치, 로그인이나 모델 작업이 모두 정상임을 증명하지는 않습니다. 아래 장애 재현은 모두 **권장 검사 단계이며 실제 계정에서 사고를 일으킨 것이 아닙니다**.

## 설치, 디렉터리, 인수와 설정

| 메시지 또는 증상 | 최소 재현 / 검사 입력 | 판단 근거 | 수정과 재확인 |
|---|---|---|---|
| `command not found: codex` | 새 터미널에서 `codex --help` 실행 | shell이 아직 명령을 찾지 못한 것으로 모델 작업 실패가 아님 | [CLI 설치](/ko/guide/getting-started/install-cli/)에 따라 설치 방식과 `PATH`를 확인하고 같은 도움말 명령 재실행 |
| 도움말은 나오지만 파일을 찾지 못하거나 다른 프로젝트를 수정함 | 연습용 복사본에서 현재 디렉터리와 아는 파일 하나의 상대 경로 확인 | 시작 디렉터리가 실제 대상 프로젝트인지, 파일이 존재하는지 | 올바른 디렉터리로 이동. 로컬 도움말에서 `-C` / `--cd <DIR>`로 작업 루트를 지정할 수 있음을 확인함. [CLI 문제 해결](/ko/guide/cli/troubleshooting/) 참고 |
| 인수를 인식하지 못함 | 원래 명령을 `codex --help`, `codex exec --help`와 비교 | 어느 진입점의 인수이며 로컬 버전이 나열하는지 | 로컬 도움말에 있는 인수만 유지. 다른 도구나 버전에서 그대로 가져오지 않음. [비대화형 모드](/ko/guide/cli/non-interactive-mode/) 참고 |
| 설정 변경 후 시작 또는 로딩 이상 | 변경 전 복사본을 보관하고 가장 최근 설정 차이 하나만 비교 | 파일 계층, 구문과 현재 버전 지원 항목이 일치하는지 | 해당 변경 하나를 되돌린 뒤 [설정 기초](/ko/guide/customization/configuration/config-basics/)에 따라 하나씩 추가. 전체 설정 디렉터리를 삭제하지 않음 |

로컬 도움말로 확인한 최소 명령 골격은 다음과 같습니다. **여기서는 인수만 확인했으며 아래 모델 작업을 실행하지 않았습니다**. 현재 디렉터리가 연습용 복사본인지 확인한 뒤 사용하세요.

```sh
codex exec --cd . --sandbox read-only "README.md를 읽고 용도를 요약하며 원문을 인용하세요. 파일을 수정하거나 네트워크에 접속하지 마세요."
```

자연어의 “수정하지 말 것”은 작업 제약이고 `--sandbox read-only`는 실행 제한입니다. 둘 다 모든 모델 서비스 통신을 차단한다는 뜻은 아닙니다. 네트워크 경계는 [샌드박스와 네트워크](/ko/guide/foundations/sandbox-and-network/)를 참고하세요.

## 인증, 사용량과 권한

| 메시지 또는 증상 | 최소 재현 / 검사 입력 | 판단 근거 | 수정과 재확인 |
|---|---|---|---|
| 로그인 또는 인증 실패 | 사이트 내 인증 페이지에 따라 `codex login status`를 확인하고 민감 정보를 제거한 메시지 기록 | 명령이 설치되었는지, 현재 신원과 대상 진입점이 맞는지 | [로그인과 인증](/ko/guide/getting-started/sign-in-and-authentication/)에 따라 처리. Token을 로그에 넣지 않음 |
| 로그인 후에도 접근 불가 또는 사용량 제한 발생 | 현재 계정, 작업 공간, 플랜과 사용량 메시지 확인 | 설치가 아닌 접근 또는 한도 문제인지 | 계정 페이지와 관리자 정책 기준. [계정과 접근](/ko/guide/getting-started/account-plans-and-access/) 참고. 계속 재설치하지 않음 |
| 쓰기 또는 도구 호출 거부 | 복사본에서 거부된 단계, 대상 경로와 현재 권한 설명을 남기고 테스트 범위를 확대하지 않음 | 파일 경계, 승인 거절 또는 조직 정책 중 무엇인지 | 허용 경로로 좁히거나 해당 동작 중단. [권한과 승인](/ko/guide/foundations/permissions-and-approvals/) 및 [CLI 승인과 샌드박스](/ko/guide/cli/approvals-and-sandbox/) 참고 |
| 네트워크 접근 실패 | 실패한 동작에 필요한 도메인과 발생 단계를 기록하고 무관한 사이트는 테스트하지 않음 | 파일 쓰기 가능이 네트워크 허용을 뜻하지 않으며 로컬, Cloud와 외부 서비스를 구분해야 함 | [샌드박스와 네트워크](/ko/guide/foundations/sandbox-and-network/) 또는 [Cloud 인터넷 접근](/ko/guide/web-and-cloud/internet-access/) 확인. 모든 경계를 바로 해제하지 않음 |

`codex login status`의 근거는 사이트 내 인증 페이지입니다. 이번에는 실행하지 않았으며 자격 증명도 읽지 않았습니다. 서비스가 반환한 상태 코드는 응답 본문과 함께 공식 설명을 확인해야 합니다. 이 페이지는 숫자 하나를 유일한 원인으로 단정하지 않습니다.

## Cloud, 확장과 작업 결과

| 메시지 또는 증상 | 최소 재현 / 검사 입력 | 판단 근거 | 수정과 재확인 |
|---|---|---|---|
| Cloud가 저장소에 접근하지 못함 | 원래 권한이 있어야 하는 대상 하나를 골라 저장소 승인 단계의 민감 정보 제거 로그 기록 | 저장소 연결 실패인지 환경 준비 실패인지 | [GitHub 연결](/ko/guide/web-and-cloud/connect-github/)에 따라 승인을 확인하고 [Cloud 문제 해결](/ko/guide/web-and-cloud/troubleshooting/) 확인 |
| Cloud에 변수 또는 의존성 누락 | 작업에 필요한 변수명, 설정 단계와 로그를 대조하되 변수 값은 출력하지 않음 | 이름, 적용 범위 또는 환경 준비가 불일치하는지 | [Secrets와 변수](/ko/guide/web-and-cloud/secrets-and-variables/)에 따라 한 항목을 수정하고 같은 작업 재시도 |
| PR 생성 또는 푸시 실패 | 대상 브랜치와 거부 원문을 보관하고 반복 푸시하지 않음 | 저장소 권한, 브랜치 보호 또는 절차 요구와 관련될 수 있음 | [Pull Request 생성](/ko/guide/web-and-cloud/create-pull-requests/)에 따라 확인. 오류를 없애려고 보호 규칙을 바꾸지 않음 |
| MCP가 시작되지 않거나 도구 누락 또는 시간 초과 | 매번 조사할 서버 하나만 남기고 명령 경로, 시작 로그와 연결 단계 기록 | 설정, 전송, 인증과 도구 실행 계층 구분 | [MCP 문제 해결](/ko/skills/mcp/debugging-mcp/)에 따라 계층별 검증. 의존성 누락과 도구 시간 초과는 다른 장애 |
| 컨텍스트 혼란 또는 제약 누락 | 입력 하나와 명확한 목표 하나로 작업 다시 시작 | 새 작업도 실패하는지, 이전 컨텍스트에 충돌이 있는지 | 짧은 인수인계 작성. [집중 유지](/ko/guide/context/keep-context-focused/) 및 [압축](/ko/guide/context/compaction/) 참고 |
| exec가 0이 아닌 코드로 종료되거나 성공했다는 응답과 달리 결과가 부적합함 | 명령, 종료 상태, 로그와 실제 산출물을 저장하고 독립 검사로 재확인 | 프로세스 실패와 내용의 완료 조건 미충족을 구분. 최종 응답만 보지 않음 | [비대화형 모드](/ko/guide/cli/non-interactive-mode/) 및 [검증과 수동 검토](/ko/guide/foundations/verification-and-human-review/) 참고. 근거로 특정한 항목 하나만 수정 |

## 전체 기록 예시와 잘못된 접근 고치기

다음은 합성 보고서 템플릿이며 이번의 실제 사고 로그가 아닙니다.

```text
진입점과 버전: CLI, codex --version의 실제 출력 기입
시스템과 디렉터리: 시스템 기입. 현재 디렉터리는 연습용 복사본
최소 입력: README.md. 용도만 요약하고 파일은 쓰지 않음
명령: 실제 실행 명령을 붙여 넣고 자격 증명 제거
예상: README.md의 원문 인용
실제: 오류 원문, 종료 상태와 발생 단계 붙여 넣기. 시작하지 않았다면 시작 안 함으로 기입
최근 변경: 시작 디렉터리만 수정함
재확인: 올바른 복사본으로 돌아가 재시도. 결과를 기록하고 “통과할 것”으로 쓰지 않음
```

잘못된 예: “권한 실패가 보이면 전체 권한 모드로 바꾸고 모델 변경, 재설치, 설정 초기화까지 한다.” 수정: “오류를 보관하고 거부된 대상과 적용 정책부터 확인한다. 작업 범위만 조정해 같은 최소 입력으로 재시도한다.”

## 수정 후 검증과 복구

1. 원래의 최소 입력과 같은 조건으로 재시도하고 오류가 사라졌는지만이 아니라 예상 결과를 확인합니다.
2. 유일하게 바뀐 항목, 명령, 종료 상태, 산출물과 미검증 항목을 기록합니다. 실행하지 않은 검사는 “실행 안 함”으로 씁니다.
3. 효과가 없으면 방금 바꾼 설정이나 연습용 복사본을 복구하며 사용자의 기존 작업을 덮어쓰지 않습니다. 파일 복구는 [실행 취소와 복구](/ko/guide/getting-started/undo-and-recover/)를 참고하세요.
4. 여전히 원인을 찾지 못하면 민감 정보를 제거한 기록을 가지고 [공식 자료](/ko/guide/reference/official-resources/)를 확인하거나 [증상별 분류](/ko/guide/reference/troubleshooting/)로 돌아갑니다.
