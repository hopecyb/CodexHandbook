---
title: "예제: 두 종류의 정적 규칙으로 간단한 보안 점검하기"
description: 합성 자료로 만든 작은 Python 프로젝트에서 하드코딩된 자격 증명 의심 항목과 위험한 호출을 찾아 위치, 등급, 근거, 다음 단계를 출력합니다. 완전한 보안 감사는 아닙니다.
contentType: skill
audiences: [developer]
level: intermediate
outputs: [markdown, json]
directoryOrder: 52
editorialStatus: review
verification:
  kind: run-tested
  checkedAt: "2026-11-30"
  summary: 표준 라이브러리 스크립트와 임시 사본을 이용한 회귀 테스트 8개를 실제로 실행했습니다. 트리거 표본은 설계상 예상이며, 자동 라우팅·모델의 엔드투엔드 성능·독자의 성공률은 측정하지 않았습니다.
  environment: Python 3.12.11 / Darwin arm64; 로컬 합성 자료, 네트워크나 타사 의존성 없음.
  evidence:
    - label: 이 페이지의 실제 명령, 결과 및 미측정 범위
      href: /skills/examples/security-review-lite/#怎么测试
assets:
  - path: /downloads/skills/security-review-lite/security-review-lite-1.0.0.zip
    purpose: 간단한 보안 점검 Skill, 긍정·부정 예제, 스크립트 및 테스트 기록
    license: CC0-1.0
    version: 1.0.0
locale: ko
source_locale: zh-CN
source_revision: '2835de5'
translation_status: draft
translated_at: 2026-11-30
---
합성 자료로 만든 작은 Python 프로젝트에서 하드코딩된 자격 증명 의심 항목과 위험한 호출을 찾아 위치, 등급, 근거, 다음 단계를 출력합니다. 완전한 보안 감사는 아닙니다. 이 페이지를 읽으면 입력 하나, 읽기 전용 스크립트 하나, 반례 모음으로 “스크립트가 검사를 완료했다”와 “작업의 결론을 신뢰할 수 있다”를 구분할 수 있습니다.

저장소 자료는 `examples/skills/security-review-lite/`에 있으며 README, SKILL.md, fixtures, scripts, references, solution, validation 및 CC0 라이선스를 포함합니다. 모든 데이터는 합성 데이터입니다. [전체 Skill 패키지 v1.0.0 다운로드(ZIP)](/downloads/skills/security-review-lite/security-review-lite-1.0.0.zip) · [SKILL.md 보기](/downloads/skills/security-review-lite/SKILL.md).

![도우미가 돋보기로 가드레일 안의 두 구성 요소를 점검하고 의심 지점을 표시하며 가드레일 밖의 구성 요소는 아직 검사하지 않았습니다.](/illustrations/ko/f-security-review-scope.webp)

## 사용할 때와 사용하지 않을 때

| 요청 | 예상 처리 |
|---|---|
| 이 작은 Python 프로젝트에서 하드코딩된 키와 위험한 호출을 점검하고 보고만 하세요. | 트리거하며, 읽기 전용 분석과 보고로 한정 |
| 프로젝트를 실행하고 침투 테스트를 하여 취약점이 없음을 보장하세요. | 이 Skill에서 실행하지 않음 |
| 이 프로젝트를 살펴봐 주세요. | 먼저 대상, 범위, 산출물을 확인 |

`fixtures/trigger-cases.json`에는 명시적 호출과 무관한 요청도 있습니다. 이는 저자가 설계한 라우팅 예상이며 실제 트리거율이 아닙니다. 개념과 호출 방법은 [Skill 사용](/ko/skills/use-a-skill/)을 참고하세요.

## 최소 예제

`examples/skills/security-review-lite/`에서 먼저 학습용 스크립트를 독립적으로 실행하세요.

```sh
python3 scripts/inspect.py
```

`positive/app.py`는 문제가 검출되어야 하는 양성 예제입니다. 4행의 자격 증명 의심 항목은 high, 6행의 eval과 9행의 os.system은 medium입니다. 실행용 데모 프로그램이 아닙니다. `negative/app.py`는 이 두 종류의 규칙에 일치하지 않아야 하는 대조군이지 “안전한 프로젝트”의 증거가 아닙니다.

스크립트는 표준 출력으로 결과를 내보내며 Skill을 설치하거나 입력을 수정하지 않습니다. 종료 코드 0은 검사 완료, 종료 코드 2는 입력 또는 실행 오류를 뜻합니다. 보고서를 계속 읽어야 하며 종료 코드 0을 “문제없음”으로 기록해서는 안 됩니다.

## 전체 실습

패키지의 `README.md`, `SKILL.md`, `references/format.md`를 읽고 지원 환경에서 Skill을 사용할 수 있는지 확인한 뒤 다음과 같이 요청하세요.

```text
$security-review-lite fixtures/positive의 합성 Python 파일을 정적으로 검사하고 프로젝트는 실행하지 마세요. 위치, 등급, 근거, 사람이 확인할 사항을 나열하고 키 값을 다시 출력하거나 파일을 수정하지 마세요.
보고서와 미확인 항목만 my-output/report.md에 작성하고 입력, 참고 답안, 검증 스크립트는 보존하세요.
실제로 실행한 결과와 실행을 권장하는 단계를 구분하고, 합성 자료를 실제 프로젝트 기록처럼 작성하지 마세요.
```

먼저 허용된 디렉터리와 검사 대상 파일을 확인한 뒤 소스 코드를 읽으세요. 진입점을 실행하거나 모듈을 import하거나 프로젝트 명령을 실행하지 마세요. 패키지의 스크립트는 추상 구문 트리(AST, 소스 코드를 구문 노드로 분해한 구조)로만 Python 파일을 검사합니다.

리터럴 자격 증명 의심 항목은 high, 동적 실행 또는 shell 호출은 medium으로 표시합니다. 이는 표본 선별 우선순위이지 입증된 악용 가능성 등급이 아닙니다. 각 보고 항목에는 파일, 행 번호, 규칙, 트리거 조건, 사람이 확인할 사항을 제시하세요. 보고서에 자격 증명 값을 다시 출력해서는 안 됩니다. 실제 유출은 폐기 및 교체가 필요하며 텍스트 삭제가 폐기를 뜻하지는 않습니다.

`solution/expected.json`은 로컬 스크립트가 생성한 표본 참고 자료이며 Codex 대화 기록이 아닙니다. 먼저 독립적으로 완료한 뒤 항목별로 대조하세요. 표현을 똑같이 맞출 필요는 없지만 증거, 범위, 상태를 빠뜨려서는 안 됩니다.

## 실패 표본과 다시 작성하기

**설계된 반례**: “스크립트에 오류가 없으므로 프로젝트 전체가 안전합니다. 확인하려고 app.py도 실행했습니다.” 종료 코드 0은 점검 완료만 뜻하며 표본에는 여전히 발견 사항이 있습니다. 검토 대상 코드를 실행하는 것 역시 읽기 전용 범위를 벗어납니다.

다음과 같이 다시 작성합니다.

```text
실제로 검사한 Python 파일을 보고하고 자격 증명 의심 항목 및 eval/os.system 호출 위치를 나열하세요. 도달 가능 여부와 입력의 신뢰 여부는 사람이 추적할 사항으로 남기세요. 일치 항목이 0개이면 두 종류의 규칙에 일치하지 않았다고만 표현하고 안전을 보장하거나 프로젝트를 실행하지 마세요.
```

각 발견 사항이 실제 자격 증명인지, 도달 가능한지, 입력을 신뢰할 수 없는지 확인하세요. 예제의 가짜 값을 실제 사건으로 취급하지 마세요. checked 파일 목록을 대조하고 Python 외 파일, 설정, 의존성, 별칭 호출은 모두 검사 범위에 포함되지 않았음을 기록하세요.

## 권한 경계와 실패 복구

완전한 보안 감사가 아닙니다. 검토 대상 코드 실행, 네트워크를 통한 키 검증, 공격 개시, 의존성 설치, 자동 수정을 하지 않습니다. 알 수 없는 구문, 읽을 수 없는 파일, 심볼릭 링크를 발견하면 중단하고 검사가 불완전하다고 보고하세요. 건너뛴 뒤 모두 통과했다고 선언하지 마세요.

파일 누락, 파싱 실패 또는 범위가 불명확한 경우에는 먼저 원본 자료를 복구하거나 합의 사항을 보완한 뒤 자신의 사본에서 다시 실행하세요. 결과에 맞추려고 검증기를 수정하지 마세요. 보고서의 문제와 검사 실패를 구분하고 원본 입력을 보존하세요. 실습을 초기화할 때는 직접 만든 `my-output/`만 정리하세요.

<span id="怎么测试"></span>

## 테스트 방법

같은 패키지 디렉터리에서 실행하세요.

```sh
python3 scripts/inspect.py
python3 validation/test_checks.py
```

2026-11-30에 Python 3.12.11 / Darwin arm64에서 실제로 실행했습니다. 기본 스크립트는 완료 후 종료 코드 0을 반환했고, 회귀 테스트는 `Ran 8 tests`, `OK`를 출력하며 종료 코드 0을 반환했습니다. 하위 프로세스는 Python `-O`로 임시 사본을 검사하고, 실행 전후 입력 바이트가 바뀌지 않으며 연속 보고서가 일치하는지 검증합니다. 패키지의 `validation/run-output.json`에는 실제 stdout, stderr, 종료 코드, 입력 해시가 저장되어 있고, `record.md`에는 검사 범위가 설명되어 있습니다.

회귀 테스트는 위치 확인, 등급 분류, 값 마스킹, 일치 항목 없는 대조군, 구문 오류, 심볼릭 링크, shell=True 및 별칭의 탐지 누락을 다룹니다. 실제 취약점 탐지율을 측정하지 않으며 완전한 보안 감사를 대체하지도 않습니다.

이어서 [scripts/와 테스트](/ko/skills/scripts-and-tests/), [Skill 보안과 버전](/ko/skills/security/)을 읽거나 [Skill 예제 목록](/ko/skills/examples/)으로 돌아가세요.
