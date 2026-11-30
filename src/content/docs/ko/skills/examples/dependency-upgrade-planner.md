---
title: "예제: 의존성 업그레이드 전에 영향 범위와 롤백 지점 정리하기"
description: “이 버전으로 업그레이드”를 검토 가능한 영향 목록, 검증 단계, 롤백 지점으로 나누어 계획을 업그레이드 완료로 오해하지 않도록 합니다.
contentType: skill
audiences: [developer]
level: intermediate
outputs: [markdown, json]
directoryOrder: 50
editorialStatus: review
verification:
  kind: run-tested
  checkedAt: "2026-11-30"
  summary: 표준 라이브러리 스크립트와 임시 사본을 이용한 회귀 테스트 8개를 실제로 실행했습니다. 트리거 표본은 설계상 예상이며, 자동 라우팅·모델의 엔드투엔드 성능·독자의 성공률은 측정하지 않았습니다.
  environment: Python 3.12.11 / Darwin arm64; 로컬 합성 자료, 네트워크나 타사 의존성 없음.
  evidence:
    - label: 이 페이지의 실제 명령, 결과 및 미측정 범위
      href: /skills/examples/dependency-upgrade-planner/#怎么测试
assets:
  - path: /downloads/skills/dependency-upgrade-planner/dependency-upgrade-planner-1.0.0.zip
    purpose: 읽기 전용 업그레이드 계획 Skill, 긍정·부정 예제, 스크립트 및 테스트 기록
    license: CC0-1.0
    version: 1.0.0
locale: ko
source_locale: zh-CN
source_revision: '44c359e'
translation_status: draft
translated_at: 2026-11-30
---
“이 버전으로 업그레이드”를 검토 가능한 영향 목록, 검증 단계, 롤백 지점으로 나누어 계획을 업그레이드 완료로 오해하지 않도록 합니다. 이 페이지를 읽으면 입력 하나, 읽기 전용 스크립트 하나, 반례 모음으로 “스크립트가 검사를 완료했다”와 “작업의 결론을 신뢰할 수 있다”를 구분할 수 있습니다.

저장소 자료는 `examples/skills/dependency-upgrade-planner/`에 있으며 README, SKILL.md, fixtures, scripts, references, solution, validation 및 CC0 라이선스를 포함합니다. 모든 데이터는 합성 데이터입니다. [전체 Skill 패키지 v1.0.0 다운로드(ZIP)](/downloads/skills/dependency-upgrade-planner/dependency-upgrade-planner-1.0.0.zip) · [SKILL.md 보기](/downloads/skills/dependency-upgrade-planner/SKILL.md).

![도우미가 의존성 블록의 연결선을 따라 영향받는 위치를 확인하고 블록을 옮기기 전에 원래 위치에 사본을 남깁니다.](/illustrations/ko/f-dependency-upgrade-plan.webp)

## 사용할 때와 사용하지 않을 때

| 요청 | 예상 처리 |
|---|---|
| sample-kit을 업그레이드하기 전에 참조 위치, 검증 단계, 롤백 지점을 정리하고 설치는 실행하지 마세요. | 트리거하며, 읽기 전용 분석과 보고로 한정 |
| 목록 페이지에 필터 버튼을 추가하세요. | 이 Skill에서 실행하지 않음 |
| 의존성을 처리해 주세요. | 먼저 대상, 범위, 산출물을 확인 |

`fixtures/trigger-cases.json`에는 명시적 호출과 무관한 요청도 있습니다. 이는 저자가 설계한 라우팅 예상이며 실제 트리거율이 아닙니다. 개념과 호출 방법은 [Skill 사용](/ko/skills/use-a-skill/)을 참고하세요.

## 최소 예제

`examples/skills/dependency-upgrade-planner/`에서 먼저 학습용 스크립트를 독립적으로 실행하세요.

```sh
python3 scripts/inspect.py
```

양성 예제는 `src/app.js`와 `tests/app.test.js`에서 일치 항목을 찾아 `major-change`로 표시합니다. `negative.json`은 매니페스트에 없는 의존성을 요청하며, 이를 임의로 만들어 내는 대신 종료 코드 2를 반환해야 합니다.

스크립트는 표준 출력으로 결과를 내보내며 Skill을 설치하거나 입력을 수정하지 않습니다. 종료 코드 0은 검사 완료, 종료 코드 2는 입력 또는 실행 오류를 뜻합니다. 보고서를 계속 읽어야 하며 종료 코드 0을 “문제없음”으로 기록해서는 안 됩니다.

## 전체 실습

패키지의 `README.md`, `SKILL.md`, `references/format.md`를 읽고 지원 환경에서 Skill을 사용할 수 있는지 확인한 뒤 다음과 같이 요청하세요.

```text
$dependency-upgrade-planner fixtures/positive.json을 읽고 sample-kit을 ^1.2.0에서 2.0.0으로 업그레이드하는 계획을 작성하세요. 주어진 스냅샷만 분석하고 네트워크에 연결하거나 설치하지 마세요.
보고서와 미확인 항목만 my-output/report.md에 작성하고 입력, 참고 답안, 검증 스크립트는 보존하세요.
실제로 실행한 결과와 실행을 권장하는 단계를 구분하고, 합성 자료를 실제 프로젝트 기록처럼 작성하지 마세요.
```

의존성 매니페스트, 목표 버전, 잠금 파일, 관련 참조를 읽으세요. 사용자가 스냅샷만 제공했다면 범위를 명시하고 전체 저장소로 취급하지 마세요. 직접 참조, 테스트, 설정, 누락 자료를 나열하세요. 주 버전 변경은 점검 신호일 뿐, 버전 번호만으로 호환성을 단정할 수 없습니다.

의존성별로 현재 및 목표 버전, 영향받는 위치, 확인할 마이그레이션 항목, 권장 검증 명령, 통과 기준, 롤백 지점을 제출하세요. 마이그레이션 문서가 제공되지 않았다면 확인 필요로 표시하고 새 버전의 동작을 지어내지 마세요. 스크립트의 텍스트 일치 결과는 import 그래프가 아니므로 동적 import와 전이 의존성을 놓칠 가능성을 명시해야 합니다.

`solution/expected.json`은 로컬 스크립트가 생성한 표본 참고 자료이며 Codex 대화 기록이 아닙니다. 먼저 독립적으로 완료한 뒤 항목별로 대조하세요. 표현을 똑같이 맞출 필요는 없지만 증거, 범위, 상태를 빠뜨려서는 안 됩니다.

## 실패 표본과 다시 작성하기

**설계된 반례**: “주 버전이 같으니 바로 업그레이드하고, 실패하면 매니페스트를 되돌리면 됩니다.” 이는 버전 신호를 호환성 보장으로 취급하며 잠금 파일도 빠뜨립니다.

다음과 같이 다시 작성합니다.

```text
주 버전 신호는 남기되 호환성은 미확인으로 기록하세요. 확인할 마이그레이션 자료와 기존 테스트를 나열하세요. 먼저 매니페스트와 잠금 파일의 동일 기준선을 저장하고, 실패 시 두 파일을 함께 복원한다고 계획에 명시하되 지금은 실행하지 마세요.
```

참조 위치, 마이그레이션 자료를 실제로 읽었는지, 테스트 통과 기준을 관찰할 수 있는지, 롤백에 매니페스트와 잠금 파일이 포함되는지를 항목별로 확인하세요. 버전 태그의 출처를 기록하고 실행 예정 명령을 “통과함”으로 작성하지 마세요.

## 권한 경계와 실패 복구

설치, 패키지 관리자 수명 주기 스크립트, 빌드, 커밋, 파일 복원을 실행하지 않습니다. 업그레이드 계획의 명령은 권장 사항이며 실행하려면 별도의 명시적 작업이 필요합니다. 롤백을 위해 매니페스트와 잠금 파일의 동일 기준선을 저장해야 하며 package.json만 되돌려서는 안 됩니다.

파일 누락, 파싱 실패 또는 범위가 불명확한 경우에는 먼저 원본 자료를 복구하거나 합의 사항을 보완한 뒤 자신의 사본에서 다시 실행하세요. 결과에 맞추려고 검증기를 수정하지 마세요. 보고서의 문제와 검사 실패를 구분하고 원본 입력을 보존하세요. 실습을 초기화할 때는 직접 만든 `my-output/`만 정리하세요.

<span id="怎么测试"></span>

## 테스트 방법

같은 패키지 디렉터리에서 실행하세요.

```sh
python3 scripts/inspect.py
python3 validation/test_checks.py
```

2026-11-30에 Python 3.12.11 / Darwin arm64에서 실제로 실행했습니다. 기본 스크립트는 완료 후 종료 코드 0을 반환했고, 회귀 테스트는 `Ran 8 tests`, `OK`를 출력하며 종료 코드 0을 반환했습니다. 하위 프로세스는 Python `-O`로 임시 사본을 검사하고, 실행 전후 입력 바이트가 바뀌지 않으며 연속 보고서가 일치하는지 검증합니다. 패키지의 `validation/run-output.json`에는 실제 stdout, stderr, 종료 코드, 입력 해시가 저장되어 있고, `record.md`에는 검사 범위가 설명되어 있습니다.

회귀 테스트는 주 버전 변경, 동일 주 버전, 알 수 없는 버전 형식, 알 수 없는 의존성, 입력 누락, 읽기 전용 동작을 다룹니다. 목표 버전의 존재, 업그레이드 호환성, 자동 트리거 성공을 입증하지는 않습니다.

이어서 [scripts/와 테스트](/ko/skills/scripts-and-tests/), [Skill 보안과 버전](/ko/skills/security/)을 읽거나 [Skill 예제 목록](/ko/skills/examples/)으로 돌아가세요.
