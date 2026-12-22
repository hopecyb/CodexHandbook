---
title: 안내서 업데이트와 수정
description: 안내서 변경 사항, 영향을 받는 연습, 검증 범위를 확인하고 특정 페이지와 연결된 문제를 신고합니다.
contentType: reference
editorialStatus: review
verification:
  kind: editorial
  checkedAt: "2026-11-30"
  summary: 현재 저장소 내용과 실행 기록을 바탕으로 정리했습니다. 안내서의 변경 기록이지 OpenAI 제품 출시 기록이나 사이트 배포 완료를 뜻하지 않습니다.
locale: ko
source_locale: zh-CN
source_revision: 'dc211fe'
translation_status: draft
translated_at: '2026-12-22'
---

이 페이지는 안내서에서 무엇이 바뀌었고 어떤 작업에 영향을 주며 어디까지 검증했는지 기록합니다. 날짜는 내용을 정리한 날입니다. 실제 게시 상황은 지금 방문 중인 사이트 버전을 기준으로 확인하세요. 제품 기능의 변화는 관련 튜토리얼에 연결된 공식 출처를 확인하세요.

<span id="twelve-topics"></span>

## 2026-11-30: 이번에 추가한 12개 항목 읽는 법

처음부터 다 읽을 필요는 없습니다. 막 시작했다면 앞의 세 개를, 처리할 파일이 있다면 과제를 골라 보세요. 새 연습 패키지 6개는 각 본문에 있으며 로그인이나 자료 업로드가 필요 없습니다.

| 유형 | 겪는 문제 | 읽거나 해 보면 얻는 것 |
|---|---|---|
| 원리 도해 | [채팅을 닫은 뒤 무엇이 남나?](/ko/guide/foundations/threads-tasks-and-projects/#state-after-close) | 대화 기록, 작업 디렉터리, Git 커밋, 클라우드 결과를 구분하는 그림 |
| 결정 가이드 | [Codex에게 맡길까, 스크립트를 쓸까, 직접 할까?](/ko/guide/start-here/what-is-codex/#choose-human-script-or-codex) | 영향, 검증 가능성, 반복 빈도로 맡길 단계를 나누기 |
| 버전 요약 | [예전엔 이렇게 썼는데 지금 바꿔야 하나?](/ko/guide/updates/#migration-quick-reference) | 옛 표현, 해당 클라이언트, 실제 작업 없이 확인하는 방법 |
| 개발 | [Windows에서 장바구니 버그 고치기](/ko/cases/use-cases/software-development/fix-a-bug-with-verification/#powershell-cart) | PowerShell 작업 사본에서 빨강·초록 테스트 확인 |
| 문서 | [번역이 낡았나, 링크가 깨졌나, 뜻이 바뀌었나?](/ko/cases/use-cases/content-creation/refactor-docs-with-review/#translation-drift) | 기계 검사와 사람 판단을 분리한 수정 기록 |
| 읽기 | [PDF 두 버전에서 실제로 바뀐 조항은?](/ko/guide/files-and-artifacts/pdf-and-documents/#pdf-change-review) | 실질 변경, 쪽 이동, 근거 부족을 따로 정리 |
| 이전 | [Claude Code나 Cursor에서 Codex로 옮기기](/ko/guide/choose-your-client/#agent-import) | 한 항목을 옮기고 새 클라이언트에서 적용되는지 확인 |
| 파일 연습 | [파일 정리 중 이름이 겹치면?](/ko/guide/context/file-and-folder-context/#organize-files) | 미리보기 가능하고 동명 파일을 덮어쓰지 않는 방안과 복구 절차 |
| 협업 연습 | [회의 발언을 액션 아이템으로](/ko/cases/workflows/artifact-first-work/#meeting-actions) | 약속, 제안, 미결을 구분하고 남의 일을 대신 떠맡지 않기 |
| 조사 연습 | [피드백 20건은 누가 말했나?](/ko/cases/use-cases/research-and-learning/#feedback-evidence) | 사용자 단위 중복 제거, 원인이 다른 의견과 소수 의견 보존 |
| 웹 연습 | [마우스 없이 행사 페이지 검수](/ko/cases/build-a-website/#keyboard-event) | 반복 가능한 키보드 경로와 수정 전후 포커스 기록 |
| 전달 판단 | [이 결과를 그대로 전달하시겠습니까?](/ko/guide/quality/definition-of-done/#delivery-verdict) | 먼저 결정하고 원문으로 핵심 항목 대조 |

<span id="migration-quick-reference"></span>

## 예전엔 이렇게 썼는데 지금 바꿔야 하나?

먼저 변화가 **제품 버전** 때문인지 **핸드북 정정**인지 보세요. 아래 표는 2026-11-30 기준으로 대조했으며 모든 기능이 그날 출시됐다는 뜻은 아닙니다. CLI는 `codex --version`을 실행한 뒤 자신의 클라이언트 도움말과 비교하세요. 사용법만 확인할 때는 작업을 보내거나 권한을 바꿀 필요가 없습니다.

<figure class="workshop-illustration">
  <img src="/illustrations/en/migration-quick-reference.webp" srcset="/illustrations/en/migration-quick-reference-560.webp 560w, /illustrations/en/migration-quick-reference.webp 960w" sizes="(max-width: 42rem) calc(100vw - 3rem), 38rem" width="960" height="540" alt="버전이 다른 기계 도면 두 장이 나란히 있고, 곁의 게이지로 새 도면을 대조한다." loading="lazy" decoding="async">
  <figcaption>도면을 교정하듯 버전을 확인하세요. 옛 설명, 새 사용법, 내 환경은 나눠서 봅니다.</figcaption>
</figure>

| 옛 사용법 또는 설명 | 지금 하는 방법 | 영향받는 진입점 | 확인 방법 |
|---|---|---|---|
| 옛 스크립트가 `codex exec --full-auto`를 사용 | CLI 0.147.0에서 이 인자가 제거되었습니다. 작업 공간 쓰기가 필요하면 릴리스 노트대로 `--sandbox workspace-write`를 쓰고, 승인 정책은 따로 확인하며 승인 생략으로 바꾸지 마세요. | 비대화형 CLI 스크립트. 데스크톱 앱에는 베낄 명령줄이 없습니다. | 스크립트가 실제 도는 환경에서 작업 없이 `codex exec --help`의 샌드박스 옵션을 봅니다. [0.147.0 릴리스 노트](https://github.com/openai/codex/releases/tag/rust-v0.147.0) 참고. |
| 도구를 바꾸면 설정을 전부 손으로 옮겨야 함 | 가져오기를 지원하는 버전은 필요한 항목만 고를 수 있습니다. 민감 정보 없는 규칙 하나로 먼저 시험하세요. | 데스크톱의 Import와 CLI의 `/import`는 같은 화면이 아닙니다. | 가져오기 미리보기의 출처와 유형을 확인하고, 진입점이 없으면 원래 설정을 유지합니다. [8월 11일 업데이트](https://learn.chatgpt.com/docs/changelog)와 [이전 절차](/ko/guide/choose-your-client/#agent-import) 참고. |
| "`/title`로 채팅 이름 변경", "`codex queue`로 대기열 보기" | 앞의 것은 터미널 제목 설정이며 채팅 이름은 `/rename`입니다. 뒤의 것은 기존 세션에 메시지를 보내며 읽기 전용 조회가 아닙니다. | CLI 대화형 명령과 터미널 하위 명령. 웹 버튼이 아닙니다. **핸드북 정정입니다.** | 입력창에 `/`를 쳐 설명을 보고, 터미널에서는 `codex queue --help`의 `--thread`와 `--message`만 읽고 시험 전송은 하지 마세요. [공식 명령 목록](https://learn.chatgpt.com/docs/developer-commands?surface=cli) 참고. |
| 승인 창이 뜨면 파일이 써졌다는 증거로 기다림 | 추가 승인이 필요한지는 작업 공간과 권한 설정이 정합니다. 창이 아니라 실제 파일이나 diff를 보세요. | 로컬 CLI / 데스크톱 앱. 관리 환경은 조직 정책도 따릅니다. **이것도 핸드북 정정입니다.** | 현재 모드와 디렉터리를 먼저 보고, 작업 후 대상 파일을 읽기 전용으로 확인합니다. [공식 승인 설명](https://learn.chatgpt.com/docs/agent-approvals-security)과 [첫 작업](/ko/guide/getting-started/run-your-first-task/) 참고. |

## 2026-11-30 · 승인, 실습 디렉터리, 기능 비교표

- [첫 작업](/ko/guide/getting-started/run-your-first-task/)에서는 요청을 보내기 전에 디렉터리와 파일을 확인하고 실행 후에 차이를 검토합니다. 파일을 쓸 때마다 승인 창이 뜨는 것은 아닙니다. 모드별 차이는 [승인과 샌드박스](/ko/guide/cli/approvals-and-sandbox/)를 참고하세요.
- [장바구니 버그 사례](/ko/cases/use-cases/software-development/fix-a-bug-with-verification/)와 [개발자 학습 경로](/ko/guide/learning-paths/developer/) 모두 실습 루트에서 시작합니다. `starter/`를 `work/`로 복사한 뒤 수정 전후에 같은 `work/cart.test.js`를 실행하세요. 예전 실습을 했다면 기존 작업을 덮어쓰지 말고 보관한 다음 새 복사본에서 시작하세요.
- [사례 목록](/ko/cases/)은 자료 준비 방법을 안내하고 [초보자 경로](/ko/guide/learning-paths/beginner/)는 다운로드에 실제로 들어 있는 자료만 나열합니다. [프롬프트 비교](/ko/prompts/comparison-lab/)는 12회의 실행 기록과 일반적인 성능 주장을 구분합니다.
- [경쟁 제품 기능 비교표](/ko/cases/use-cases/research-and-learning/competitive-feature-matrix/)에 오프라인 자료, 빈 표, 참고 답안을 추가했습니다. 여섯 칸 중 한 칸은 근거가 서로 충돌하고, 한 칸은 정보가 부족합니다. 각각 무엇을 더 확인해야 하는지 적으세요.
- [CLI 명령어](/ko/guide/reference/commands/)는 메시지 전송과 대기열 조회를, [슬래시 명령어](/ko/guide/reference/slash-commands/)는 터미널 제목과 채팅 이름을 구분합니다. [PR 리뷰](/ko/cases/review-a-pr/)에서는 배포 패키지에 선언된 `$scoped-review`를 호출합니다.

## 2026-09-18: 따라 할 수 있는 자료와 검증 범위

| 변경 사항 | 독자에게 미치는 영향 | 검증 기록 |
|---|---|---|
| [주간 매출 보고서](/ko/cases/analyze-a-spreadsheet/)에 전체 입력과 결과 추가 | 46행의 합성 데이터를 내려받아 환불, 중복 제거, 전기 대비 변화를 연습할 수 있음 | [독립 계산 검증](/downloads/sales-weekly-report/record.md) |
| [출처 기반 글](/ko/cases/write-an-article/)에 사실 매핑과 상충 자료 추가 | 모르는 점을 남기고 합성 인터뷰를 실제 증언으로 취급하지 않는 연습 | [출처 및 구조 검사](/downloads/source-backed-article/validation/record.md) |
| [발표 자료](/ko/cases/create-a-slide-deck/)에 PPTX, PDF, 8쪽 미리 보기 제공 | 편집 가능한 텍스트와 화면을 확인할 수 있으나 모든 소프트웨어와의 호환성은 보장하지 않음 | [소프트웨어 및 렌더링 기록](/downloads/article-to-slides/validation/record.md) |
| [제작자 경로](/ko/guide/learning-paths/creator/)와 [개발자 경로](/ko/guide/learning-paths/developer/)를 결과물 중심 단계로 변경 | 각 단계에 자료, 완료 기준, 다음 단계가 있고 개발자는 실패와 성공 테스트를 기록 가능 | [개발자 재실행 기록](/downloads/developer-path/run-record.json) |
| [네 종류의 Skill](/ko/skills/examples/)에 완전한 다운로드 패키지 제공 | 리뷰, 글쓰기, 조사, 자동화에 참고 자료와 확인 절차가 있음. 호출 샘플을 라우팅 측정으로 취급하지 않음 | 각 상세 페이지의 “검증 환경과 증거” |
| [Issue 분류](/ko/cases/use-cases/team-automation/issue-triage-suggestions/)의 schema와 도입 기준 수정 | “샘플 3개와 일치율 80%”를 도입 근거로 삼지 않고 사람의 검토를 권장 | [드라이런 기록](/downloads/issue-triage/validation/record.md) |
| [링크 검사](/ko/cases/use-cases/team-automation/scheduled-link-check/)와 [실패 복구](/ko/guide/reference/troubleshooting/failure-recovery-lab/)에 실행 자료 추가 | 로컬 오류와 복구를 재현할 수 있음. 외부 링크, 실제 예약 실행, 로그인 장애는 검증하지 않음 | [복구 기록](/downloads/failure-recovery/validation/record.md) |

## 2026-09-18: 사례 필터와 학습 경로 탐색

[사례 목록](/ko/cases/)은 작업 유형과 키워드 필터, 공유할 수 있는 필터 URL을 제공합니다. 카드의 결과물과 검증 상태는 각 사례의 메타데이터에서 읽습니다. 중국어 간체와 번체에서는 학습 경로의 사이드바에 현재 경로, 단계, 관련 도움말만 표시합니다. 초보자 개요를 맨 위에 두고 다섯 단계에 순서를 매겼습니다. 결과가 없으면 필터를 초기화할 수 있으며 스크립트를 쓰지 않아도 모든 사례를 읽을 수 있습니다.

## 2026-09-18: 프롬프트 비교 실측 12회

[세 가지 프롬프트 비교](/ko/prompts/comparison-lab/)에는 주간 매출 보고서, 출처 기반 글, 버그 수정 각각에서 A/B를 두 번씩 실행한 실제 결과물, 소요 시간, 항목별 점수가 추가되었습니다. [결과 패키지](/downloads/prompt-comparison-results/prompt-comparison-results-1.0.0.zip)는 도구 오류, 로그 누락, 경로를 비식별화한 해시를 보존합니다. 주 Agent의 평가는 눈가림 방식이 아니었고 실제 모델 표시는 알 수 없으며, 일반적인 성공률이나 시간 절감을 입증하지 않습니다.

## 2026-09-18: 완전한 웹사이트 연습

[웹사이트 만들기](/ko/cases/build-a-website/) 사례에 고정 요구사항, HTML 시작 페이지, 참고 완성본, 검수 양식, 버튼 앵커 오류를 추가했습니다. 참고 페이지는 데스크톱과 너비 375px 화면에서 확인했으며 실제 수정과 링크 로그를 보존했습니다. 배포, 가입자 확보, 모델 효과를 주장하지 않습니다.

## 2026-09-18: 중국어 시작 화면 정리

홈은 작업하기, 역할별 경로, 문제 찾기, 재사용 자료를 중심으로 구성하고 반복되는 소개와 기능 설명을 덜어냈습니다. 간체와 번체 중국어 주 메뉴는 작업, 학습 경로, 참고 자료를 강조합니다. 로드맵은 자료 메뉴로 옮겼고 모바일도 같은 메뉴를 사용합니다.

## 2026-09-18: 초보자 고정 자료와 복구 연습

[초보자 다섯 단계 경로](/ko/guide/learning-paths/beginner/)는 하나의 합성 행사 자료, 참고 공지, 네 가지 오류 샘플, 검토와 인계 양식을 사용합니다. 읽기 전용, 단일 파일 수정에서 실제 복사본 복구까지 진행합니다. 작성자의 스크립트 기록은 파일 작업 흐름만 증명하며 독립적인 모델 평가나 독자의 완주 결과는 없습니다.

## 2026-09-18: 로드맵 날짜와 실습 안내

[AI 애플리케이션 로드맵](/ko/ai-roadmap/)은 이제 논문, 제품 출시, 엔지니어링 글, 최초 발표일 순으로 정렬하지 않은 프로젝트 주제를 구분합니다. 각 주제에 구체적인 출처와 연습 링크가 있습니다. 글 한 편의 날짜로 업계 전체의 확산 시기를 표현하지 않고, Skill 패키지 구조 검사도 클라이언트 호출 실측으로 제시하지 않습니다. 기존 URL은 유지하며 옛 연월은 현재 사건의 날짜가 아닙니다. 각 주제 본문에 출처 링크와 적용 한계를 안내합니다.

## 2026-09-18: 오해를 줄이는 설명 수정

- 가격 메뉴 이름을 “가격 참고”로 바꿨습니다. 출처 있는 원래 통화의 스냅샷과 알 수 없는 정보를 분리하고 추정치로 전 세계 가격 순위를 매기지 않습니다. 구매 전에는 판매 채널에 실제 표시되는 가격을 확인하세요.
- 관련 페이지는 출처, 적용 범위, 실제 실행 범위를 이제 본문에서 직접 설명합니다. “실행됨”은 나열한 스크립트와 환경에만 해당하며 모델 출력의 신뢰성 비율이 아닙니다.
- [지침 우선순위](/ko/guide/context/context-priority/)는 메시지 역할, 프로젝트 지침 발견 규칙, 실행 권한을 구별하고 “더 새롭거나 엄격하면 항상 우선”이라고 일반화하지 않습니다.
- [SDK](/ko/guide/developer-platform/sdk-overview/)와 [Webhook](/ko/guide/developer-platform/webhooks/overview/)는 로컬 실행, 자체 운영 서비스, 콜백 설계를 나누며 설계 인터페이스를 공식 계약처럼 쓰지 않습니다.
- [작업 수준](/ko/prompts/ask-for-a-plan/)은 직접 실행, 선계획, 행동 승인을 구분해 모든 단계에서 무차별적으로 중단하지 않습니다.

관련 페이지는 출처와 적용 한계를 본문에 설명합니다. 이 업데이트 요약을 완전한 API 문서로 취급하지 마세요.

## 페이지 문제를 발견하면

핸드북의 모든 페이지 아래에는 현지화된 GitHub 문제 신고 초안 링크가 있습니다. 페이지 제목과 사이트 경로만 넣고 아직 제출되지 않은 공개 Issue 초안을 엽니다. 제출 전에 내용을 확인해야 하며 GitHub 계정이 필요합니다.

해당 섹션, 기대한 내용과 현재 내용, 필요한 환경, 공개 근거를 적으세요. API 키, 계정 정보, 비공개 경로, 고객 데이터, 비식별 처리하지 않은 로그는 삭제하세요. 초안은 작업 데이터를 수집하지 않고 페이지 쿼리 문자열도 포함하지 않습니다.

GitHub 계정이 없다면 페이지 경로와 문제 설명을 로컬 메모에 저장하고 권한이 있는 협업자에게 제출을 요청하세요. 응답 시간을 보장하지 않으며 메시지를 자동으로 보내지 않습니다.

## 관리자의 처리 방법

문제를 재현하거나 출처를 확인한 뒤 접수, 수정, 아직 확인 불가의 이유를 기록합니다. 제품 사실을 바꿀 때는 본문과 근거를 갱신하고 관련 없는 페이지를 업데이트된 것으로 표시하지 않습니다. 연습을 바꿀 때는 원본 자료, 다운로드 패키지, 본문을 함께 맞춥니다. 이전 결론이 더는 유효하지 않다면 단순히 “내용 개선”이라고 쓰지 말고 옛 방법의 영향과 이전 절차를 설명합니다.

이 페이지를 고칠 때는 영향을 받는 페이지와 공개 출처를 연결하고 아직 시험하지 않은 범위를 밝힙니다. 이는 커뮤니티 핸드북의 변경 기록이지 OpenAI의 공식 제품 출시 기록이 아닙니다.
