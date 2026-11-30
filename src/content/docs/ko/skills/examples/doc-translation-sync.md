---
title: "예제: 중국어 원문과 번역문의 구조적 드리프트만 보고하기"
description: 중국어 원문과 번역문을 나란히 대조해 문단 수, 링크, 코드 블록, 용어의 드리프트를 찾습니다. 스크립트는 보고만 하며 번역문을 자동으로 다시 작성하지 않습니다.
contentType: skill
audiences: [developer]
level: intermediate
outputs: [markdown, json]
directoryOrder: 53
editorialStatus: review
verification:
  kind: run-tested
  checkedAt: "2026-11-30"
  summary: 표준 라이브러리 스크립트와 임시 사본을 이용한 회귀 테스트 8개를 실제로 실행했습니다. 트리거 표본은 설계상 예상이며, 자동 라우팅·모델의 엔드투엔드 성능·독자의 성공률은 측정하지 않았습니다.
  environment: Python 3.12.11 / Darwin arm64; 로컬 합성 자료, 네트워크나 타사 의존성 없음.
  evidence:
    - label: 이 페이지의 실제 명령, 결과 및 미측정 범위
      href: /skills/examples/doc-translation-sync/#怎么测试
assets:
  - path: /downloads/skills/doc-translation-sync/doc-translation-sync-1.0.0.zip
    purpose: 번역문 드리프트 검사 Skill, 긍정·부정 예제, 스크립트 및 테스트 기록
    license: CC0-1.0
    version: 1.0.0
locale: ko
source_locale: zh-CN
source_revision: 'c4fdb56'
translation_status: draft
translated_at: 2026-11-30
---
중국어 원문과 번역문을 나란히 대조해 문단 수, 링크, 코드 블록, 용어의 드리프트를 찾습니다. 스크립트는 보고만 하며 번역문을 자동으로 다시 작성하지 않습니다. 이 페이지를 읽으면 입력 하나, 읽기 전용 스크립트 하나, 반례 모음으로 “스크립트가 검사를 완료했다”와 “작업의 결론을 신뢰할 수 있다”를 구분할 수 있습니다.

저장소 자료는 `examples/skills/doc-translation-sync/`에 있으며 README, SKILL.md, fixtures, scripts, references, solution, validation 및 CC0 라이선스를 포함합니다. 모든 데이터는 합성 데이터입니다. [전체 Skill 패키지 v1.0.0 다운로드(ZIP)](/downloads/skills/doc-translation-sync/doc-translation-sync-1.0.0.zip) · [SKILL.md 보기](/downloads/skills/doc-translation-sync/SKILL.md).

![도우미가 두 열의 문서 카드를 정렬하고 연결선으로 누락과 어긋남을 표시하며 펜은 꺼내지 않습니다.](/illustrations/ko/f-translation-drift.webp)

## 사용할 때와 사용하지 않을 때

| 요청 | 예상 처리 |
|---|---|
| 중국어 원문과 영어 번역문의 동기화 누락 여부를 확인하고 네 종류의 차이로 보고하되 다시 작성하지 마세요. | 트리거하며, 읽기 전용 분석과 보고로 한정 |
| 이 새 글을 영어로 번역하고 기존 파일을 덮어쓰세요. | 이 Skill에서 실행하지 않음 |
| 문서를 동기화해 주세요. | 먼저 대상, 범위, 산출물을 확인 |

`fixtures/trigger-cases.json`에는 명시적 호출과 무관한 요청도 있습니다. 이는 저자가 설계한 라우팅 예상이며 실제 트리거율이 아닙니다. 개념과 호출 방법은 [Skill 사용](/ko/skills/use-a-skill/)을 참고하세요.

## 최소 예제

`examples/skills/doc-translation-sync/`에서 먼저 학습용 스크립트를 독립적으로 실행하세요.

```sh
python3 scripts/inspect.py
```

양성 예제는 구조가 일치합니다. `negative.json`은 두 문단을 하나로 합치고 링크와 코드를 바꾸며 용어를 누락하므로 네 종류의 드리프트를 보고해야 합니다. 그래도 종료 코드는 0이며, 이는 검사 완료를 뜻할 뿐 “드리프트 없음”을 뜻하지 않습니다.

스크립트는 표준 출력으로 결과를 내보내며 Skill을 설치하거나 입력을 수정하지 않습니다. 종료 코드 0은 검사 완료, 종료 코드 2는 입력 또는 실행 오류를 뜻합니다. 보고서를 계속 읽어야 하며 종료 코드 0을 “문제없음”으로 기록해서는 안 됩니다.

## 전체 실습

패키지의 `README.md`, `SKILL.md`, `references/format.md`를 읽고 지원 환경에서 Skill을 사용할 수 있는지 확인한 뒤 다음과 같이 요청하세요.

```text
$doc-translation-sync fixtures/positive.json의 중국어 원문, 번역문, 용어집을 대조하여 문단, 링크, 코드 블록, 용어의 드리프트를 보고하세요. 원문을 보존하고 대체 원고를 생성하지 마세요.
보고서와 미확인 항목만 my-output/report.md에 작성하고 입력, 참고 답안, 검증 스크립트는 보존하세요.
실제로 실행한 결과와 실행을 권장하는 단계를 구분하고, 합성 자료를 실제 프로젝트 기록처럼 작성하지 마세요.
```

원문과 번역문의 짝, 버전, 용어 규칙을 확인하세요. 입력에 수정 번호가 없으면 미확인으로 표시하고 번역문의 수정 시각만으로 동기화되었다고 추정하지 마세요. 학습용 스크립트는 주어진 텍스트만 비교합니다.

문단 수, 링크 대상과 반복 횟수, 완전한 펜스 코드 블록, 용어 존재 여부에 따라 차이를 나열하세요. 차이는 검토 후보이지 곧바로 번역 오류를 뜻하지 않습니다. 현지화 링크는 의도적으로 다를 수 있으므로 실제 프로젝트에서는 먼저 매핑을 정해야 합니다. 최종 보고서에는 쌍 번호, 규칙, 양쪽 값, 수동 검토 제안을 남기고 대체 본문은 출력하지 마세요.

`solution/expected.json`은 로컬 스크립트가 생성한 표본 참고 자료이며 Codex 대화 기록이 아닙니다. 먼저 독립적으로 완료한 뒤 항목별로 대조하세요. 표현을 똑같이 맞출 필요는 없지만 증거, 범위, 상태를 빠뜨려서는 안 됩니다.

## 실패 표본과 다시 작성하기

**설계된 반례**: “문단 수가 같으므로 번역문이 완전히 동기화되었습니다. 다른 링크를 발견해서 자동으로 바꿨습니다.” 같은 구조에도 정반대 의미가 담길 수 있으며 링크도 의도적으로 현지화했을 수 있습니다.

다음과 같이 다시 작성합니다.

```text
구조 검사와 의미 검토를 구분하세요. 양쪽 링크 대상을 나열하고 확인 필요로 표시하며 입력을 보존하세요. aligned-structure여도 부정어, 범위, 숫자, 원문 수정 번호를 사람이 확인해야 합니다. 텍스트를 자동으로 바꾸지 마세요.
```

각 차이가 허용된 현지화 변경인지 확인하세요. 구조적 드리프트가 없어도 부정어, 숫자, 한정 조건, 버전을 대조하세요. 용어가 존재한다고 모든 번역이 정확한 것은 아닙니다.

## 권한 경계와 실패 복구

입력은 읽기만 하고 차이 보고서만 제출합니다. 원문이나 번역문을 작성하거나 용어를 자동 수정하지 않으며 구조 일치를 번역 정확성으로 표현하지 않습니다. 입력이 누락되거나 코드 펜스가 닫히지 않았다면 중단하세요. 파싱 실패를 드리프트 없음으로 취급해서는 안 됩니다.

파일 누락, 파싱 실패 또는 범위가 불명확한 경우에는 먼저 원본 자료를 복구하거나 합의 사항을 보완한 뒤 자신의 사본에서 다시 실행하세요. 결과에 맞추려고 검증기를 수정하지 마세요. 보고서의 문제와 검사 실패를 구분하고 원본 입력을 보존하세요. 실습을 초기화할 때는 직접 만든 `my-output/`만 정리하세요.

<span id="怎么测试"></span>

## 테스트 방법

같은 패키지 디렉터리에서 실행하세요.

```sh
python3 scripts/inspect.py
python3 validation/test_checks.py
```

2026-11-30에 Python 3.12.11 / Darwin arm64에서 실제로 실행했습니다. 기본 스크립트는 완료 후 종료 코드 0을 반환했고, 회귀 테스트는 `Ran 8 tests`, `OK`를 출력하며 종료 코드 0을 반환했습니다. 하위 프로세스는 Python `-O`로 임시 사본을 검사하고, 실행 전후 입력 바이트가 바뀌지 않으며 연속 보고서가 일치하는지 검증합니다. 패키지의 `validation/run-output.json`에는 실제 stdout, stderr, 종료 코드, 입력 해시가 저장되어 있고, `record.md`에는 검사 범위가 설명되어 있습니다.

회귀 테스트는 네 종류의 드리프트, 중복 링크, 닫히지 않은 펜스, 정반대 의미도 통과하는 사각지대를 다룹니다. 번역 품질, 실제 모델 트리거, 모든 Markdown/MDX 문법을 검사하지는 않습니다.

이어서 [scripts/와 테스트](/ko/skills/scripts-and-tests/), [Skill 보안과 버전](/ko/skills/security/)을 읽거나 [Skill 예제 목록](/ko/skills/examples/)으로 돌아가세요.
