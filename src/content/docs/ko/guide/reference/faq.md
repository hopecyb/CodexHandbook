---
title: 자주 묻는 질문
description: 설치, 로그인, 실행, 결과, 권한, 비용과 개인정보 항목에서 다음 단계를 찾는 30개의 짧은 답변입니다.
contentType: reference
editorialStatus: review
verification:
  kind: source-checked
  checkedAt: "2026-11-30"
  summary: 사이트 내 설치, 인증, 계정, 권한과 검증 문서를 교차 검토했습니다. 질문별 안내 페이지로, 고정 가격이나 기본 권한을 명시하지 않으며 계정, 설치와 클라이언트 화면을 실측하지 않았습니다.
  evidence:
    - label: CLI 설치
      href: /guide/getting-started/install-cli/
    - label: 로그인과 인증
      href: /guide/getting-started/sign-in-and-authentication/
    - label: 계정, 플랜과 접근
      href: /guide/getting-started/account-plans-and-access/
    - label: 검증과 수동 검토
      href: /guide/foundations/verification-and-human-review/
sidebar:
  order: 20
locale: ko
source_locale: zh-CN
source_revision: 'ad6a8ea'
translation_status: draft
translated_at: 2026-11-30
---

이 페이지는 개별 질문을 해당 주제의 기준 문서로 연결하며 전체 작업 안내를 대신하지 않습니다. 먼저 증상을 찾고 짧은 답변의 링크를 여세요. 오류 원문이 있으면 바로 [오류와 메시지 참고](/ko/guide/reference/error-reference/)를 확인하세요.

![한 묶음의 장애 신호가 분류판을 지나 도구 상자, 열쇠 구멍과 돋보기로 나뉘어 들어가며 해당 통로만 빛나는 모습](/illustrations/ko/e-faq-routing.webp)

## 설치가 안 될 때

**1. 처음에는 어떤 클라이언트를 설치해야 하나요?**

작업 위치에 따라 고르세요. 데스크톱에서 작업을 관리할지, 터미널에서 명령을 실행할지, 편집기 안에서 협업할지, 클라우드 저장소 작업을 할지에 따라 다릅니다. [클라이언트 선택](/ko/guide/choose-your-client/)을 참고하세요. 모든 진입점을 함께 설치할 필요는 없습니다.

**2. 터미널에 `command not found: codex`가 나오면 다시 로그인해야 하나요?**

먼저 설치 상태와 현재 shell의 `PATH`를 확인하세요. 명령을 찾지 못하는 단계에서는 인증을 먼저 조사하지 않습니다. [CLI 설치](/ko/guide/getting-started/install-cli/)를 참고하세요.

**3. 인터넷의 설치 명령 하나를 모든 시스템에 써도 되나요?**

다른 시스템의 명령을 그대로 사용하지 마세요. 시스템과 패키지 관리 방식에 맞는 공식 설치 진입점을 선택하고 버전을 확인하세요. [CLI 설치](/ko/guide/getting-started/install-cli/)를 참고하세요.

**4. IDE 확장이 열리지 않는 것은 CLI 설치 실패와 같은 문제인가요?**

실제 진입점에 맞게 편집기, 확장과 로그인 상태부터 조사하세요. 모든 클라이언트를 재설치할 필요는 없습니다. [IDE 문제 해결](/ko/guide/ide/troubleshooting/)을, 데스크톱 문제는 [데스크톱 문제 해결](/ko/guide/desktop-app/troubleshooting/)을 참고하세요.

## 로그인이 안 될 때

**5. ChatGPT 로그인과 API key 로그인을 같은 것으로 봐도 되나요?**

둘은 과금과 관리 경계가 다릅니다. 먼저 현재 신원과 진입점을 확인한 뒤 계정 페이지를 대조하세요. [로그인과 인증](/ko/guide/getting-started/sign-in-and-authentication/)을 참고하세요.

**6. 계정이 있는데 왜 원하는 기능에 접근하지 못하나요?**

로그인했다고 모든 접근 권한이 있는 것은 아닙니다. 플랜, 작업 공간, 좌석, 역할과 관리자 정책도 확인하세요. [계정, 플랜과 접근](/ko/guide/getting-started/account-plans-and-access/)을 참고하세요.

**7. 로그인은 성공했지만 다른 계정을 쓰는 것 같으면 어디부터 보나요?**

활성 계정, 작업 공간 또는 API organization부터 대조하세요. 같은 이메일의 개인 공간과 팀 공간을 혼동하지 마세요. [로그인과 인증](/ko/guide/getting-started/sign-in-and-authentication/)을 참고하세요.

**8. 로컬 API key는 되는데 Cloud에서는 안 되면 장애인가요?**

반드시 그렇지는 않습니다. 사이트의 인증 페이지에서는 Cloud에 ChatGPT 로그인이 필요하다고 설명하며 플랜과 작업 공간 권한도 확인해야 합니다. 현재 요구 사항은 공식 문서를 기준으로 하세요. [계정과 접근](/ko/guide/getting-started/account-plans-and-access/)을 참고하세요.

## 실행이 안 될 때

**9. 시작은 되지만 계속 파일을 찾지 못한다고 하면 프롬프트부터 바꾸나요?**

먼저 실제 작업 디렉터리, 상대 경로와 입력 파일의 존재 여부를 확인하세요. Agent가 빠진 내용을 추측하게 하지 마세요. [CLI 문제 해결](/ko/guide/cli/troubleshooting/)을 참고하세요.

**10. 긴 작업에서 점점 느려지고 앞의 조건을 잊으면 어떻게 하나요?**

목표, 확인된 결론과 남은 단계를 짧은 인수인계로 정리하고 다음 차례 입력을 줄이세요. [컨텍스트 집중 유지](/ko/guide/context/keep-context-focused/)와 [컨텍스트 압축](/ko/guide/context/compaction/)을 참고하세요.

**11. Cloud 작업이 환경 준비에서 멈추면 어디를 보나요?**

환경 준비 단계의 로그부터 보고 의존성, 저장소 접근과 실행 단계 문제를 구분하세요. [Cloud 문제 해결](/ko/guide/web-and-cloud/troubleshooting/)을 참고하고 바로 모델 실패로 판단하지 마세요.

**12. 모델 옵션을 쓸 수 없으면 클라이언트를 바꿔야 하나요?**

현재 계정의 접근 권한, 진입점과 모델 설명부터 확인하세요. 이름으로 지원 여부를 추측하지 마세요. [모델 선택](/ko/guide/reference/model-selection/)을 참고하세요. 사용 가능한 항목은 공식 문서와 계정 페이지를 기준으로 합니다.

**13. 대화형 작업을 그대로 CI에 넣어도 되나요?**

먼저 입력, 허용 범위, 출력과 실패 조건을 빠짐없이 적고 무인 실행 권한을 설계하세요. [비대화형 모드](/ko/guide/cli/non-interactive-mode/)를 참고하고 대화 전체를 그대로 넣지 마세요.

## 결과가 틀릴 때

**14. Codex가 “완료”라고 하면 테스트가 통과했다는 뜻인가요?**

아닙니다. 실제 명령, 종료 상태, 출력과 diff를 봐야 하며 실행하지 않은 검사는 따로 나열해야 합니다. [검증과 수동 검토](/ko/guide/foundations/verification-and-human-review/)를 참고하세요.

**15. 바꾸면 안 되는 파일을 수정했는데 어떻게 복구하나요?**

먼저 수정 범위 확대를 멈추고 diff를 보관하세요. 기존 작업과 이번 변경을 구분한 뒤 해당 부분만 되돌리세요. [실행 취소와 복구](/ko/guide/getting-started/undo-and-recover/)를 참고하고 작업 공간 전체를 바로 비우지 마세요.

**16. 프롬프트가 너무 막연할 때 최소한으로 고치는 방법이 있나요?**

“고쳐 주세요”를 “지정 파일을 읽고 지정 범위만 수정하며 지정 명령으로 검증한 뒤 미검증 항목을 보고하세요”로 바꾸세요. [좋은 작업의 구조](/ko/prompts/task-anatomy/)와 [프롬프트 문제 해결](/ko/prompts/prompt-debugging/)을 참고하세요.

**17. `AGENTS.md`가 적용되지 않으면 전문을 반복해서 붙여 넣는 것이 도움이 되나요?**

먼저 시작 디렉터리, 적용 파일, 재정의 규칙과 충돌을 확인하세요. 지침을 바꾼 뒤 새 세션에서 출처를 검증하세요. [범위와 우선순위](/ko/guide/customization/agents-md/scope-and-precedence/)를 참고하세요.

**18. 다른 도구에서 규칙을 옮겼는데 왜 결과가 달라졌나요?**

규칙 내용은 옮길 수 있지만 로딩 방식, 권한과 세션 상태가 같다고 가정하면 안 됩니다. [다른 도구에서 이전하기](/ko/guide/reference/migrate-from-other-tools/)를 참고하세요. 먼저 규칙 하나를 옮기고 스모크 테스트를 하세요.

## 권한에 막힐 때

**19. 승인과 샌드박스는 같은 것인가요?**

아닙니다. 승인은 언제 물어볼지를 결정하고 샌드박스는 실행 경계를 제한합니다. 환경과 조직 정책도 봐야 합니다. [권한과 승인](/ko/guide/foundations/permissions-and-approvals/) 및 [샌드박스와 네트워크](/ko/guide/foundations/sandbox-and-network/)를 참고하세요.

**20. “모든 작업 허용”이라고 쓰면 더는 차단되지 않나요?**

프로젝트 지침은 실제 권한 설정을 대신하지 못하며 관리형 제한도 해제하지 못합니다. [AGENTS.md란 무엇인가](/ko/guide/customization/agents-md/what-is-agents-md/)를 참고하세요.

**21. 파일 쓰기는 되는데 네트워크가 거부되면 비정상인가요?**

파일 접근과 네트워크 접근은 서로 다른 경계입니다. 어느 단계에 네트워크가 필요하고 대상 도메인은 무엇인지 먼저 확인하세요. [샌드박스와 네트워크](/ko/guide/foundations/sandbox-and-network/)를, Cloud는 [인터넷 접근](/ko/guide/web-and-cloud/internet-access/)도 참고하세요.

**22. MCP 도구가 안 보이면 전체 권한을 주면 해결되나요?**

먼저 설정, 시작, 인증과 도구 호출의 네 계층으로 나누어 조사하세요. 모델 컨텍스트 프로토콜(MCP) 연결은 외부 서비스 권한의 영향도 받습니다. [MCP 문제 해결](/ko/skills/mcp/debugging-mcp/)을 참고하세요.

## 사용량과 비용

**23. ChatGPT 구독은 API 한도와 같은 것인가요?**

두 청구 방식을 하나의 한도 풀로 취급하지 마세요. 이번 로그인과 과금 방식을 먼저 확인하고 구체적인 혜택은 계정 페이지를 기준으로 하세요. [계정, 플랜과 접근](/ko/guide/getting-started/account-plans-and-access/)을 참고하세요.

**24. 지금 월 얼마이며 몇 번 쓸 수 있나요?**

이 페이지는 가격과 한도를 고정하지 않습니다. [플랜 선택과 가격 출처](/chatgpt-pricing/)를 보고 [공식 실시간 가격 페이지](https://learn.chatgpt.com/docs/pricing) 및 자신의 계정 페이지를 확인하세요.

**25. 사용량 제한이 발생한 뒤 재설치하면 도움이 되나요?**

먼저 현재 신원, 사용량과 한도 적용 기간을 확인하세요. 한도 문제를 설치 장애로 처리하지 마세요. [계정과 접근](/ko/guide/getting-started/account-plans-and-access/)을 참고하고 복구 시간은 계정 안내를 기준으로 하세요.

**26. 불필요한 소비를 어떻게 줄이나요?**

작업을 줄이고 입력과 완료 조건을 먼저 확인한 뒤 작업에 맞게 모델을 선택하세요. 고정 절감 비율을 약속하지 않습니다. [사용량, 시간과 모델 선택](/ko/guide/quality/usage-time-and-model-choice/)을 참고하세요.

## 데이터와 개인정보

**27. 로컬에서 실행하면 모든 데이터가 로컬에 남는다는 뜻인가요?**

실행 위치만으로 전체 데이터 흐름을 판단할 수는 없습니다. 모델 서비스, 네트워크와 외부 도구도 확인해야 합니다. [샌드박스와 네트워크](/ko/guide/foundations/sandbox-and-network/) 및 [팀 보안](/ko/guide/team-enterprise/security/)을 참고하세요.

**28. 로그인 파일이나 API key를 지원 요청에 붙여 넣어도 되나요?**

자격 증명을 제출하거나 붙여 넣지 마세요. 로그에서 민감 정보를 제거하고 오류와 단계만 남기면 됩니다. [로그인과 인증의 자격 증명 보안](/ko/guide/getting-started/sign-in-and-authentication/)을 참고하세요.

**29. 프로젝트 데이터를 학습에 쓰나요? 얼마나 보관하나요?**

클라이언트 이름으로 추론하지 마세요. 로그인 방식, 계정 데이터 설정과 조직 정책을 확인하고 공식 문서와 계정 페이지를 기준으로 하세요. [공식 인증 및 데이터 정책 안내](https://learn.chatgpt.com/docs/auth)와 [팀 허용 사용 정책](/ko/guide/team-enterprise/governance/acceptable-use/)을 참고하세요.

**30. Plugin이나 MCP를 연결한 뒤에도 데이터 이동 경로를 확인해야 하나요?**

네. 연결 출처, 승인 범위와 외부 동작을 항목별로 확인하세요. 설치되었다고 검토가 끝난 것으로 여기면 안 됩니다. [Plugin과 MCP 위험](/ko/guide/team-enterprise/security/plugin-and-mcp-risk/)을 참고하세요.

## 여전히 해결되지 않을 때 질문하는 방법

최소 예: “CLI 도움말은 나오지만 입력 파일을 찾지 못합니다. 현재 디렉터리는 연습용 복사본이며 입력 상대 경로는 `starter/input.md`입니다.” 전체 기록에는 클라이언트 버전, 시스템, 민감 정보를 제거한 명령과 로그, 예상 및 실제 결과, 시도한 변경 하나를 더하세요.

잘못된 예: “전부 고장 났으니 다시 설치한다.” 수정: “현재 설정을 보관하고 설치, 인증, 실행 중 실패 단계를 먼저 판단한다. 매번 변수 하나만 바꾸고 결과를 확인한 뒤 계속한다.”

검증할 때는 주제별 페이지에 따라 실제 결과를 확인하고 응답의 어조로 판단하지 마세요. 실패 후 원래 근거를 보관하고 효과 없는 시도를 되돌린 뒤 [문제 해결 색인](/ko/guide/reference/troubleshooting/)으로 돌아가 다음 경로를 고르세요.
