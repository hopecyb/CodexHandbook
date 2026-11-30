---
title: "예제: 커밋 기록을 과장 없는 릴리스 노트로 정리하기"
description: 주어진 커밋 또는 풀 리퀘스트(PR) 기록으로 릴리스 노트 초안을 작성하고 사용자에게 보이는 변화, 내부 유지보수, 확인이 필요한 영향을 구분합니다.
contentType: skill
audiences: [developer]
level: intermediate
outputs: [markdown, json]
directoryOrder: 51
editorialStatus: review
verification:
  kind: run-tested
  checkedAt: "2026-11-30"
  summary: 표준 라이브러리 스크립트와 임시 사본을 이용한 회귀 테스트 8개를 실제로 실행했습니다. 트리거 표본은 설계상 예상이며, 자동 라우팅·모델의 엔드투엔드 성능·독자의 성공률은 측정하지 않았습니다.
  environment: Python 3.12.11 / Darwin arm64; 로컬 합성 자료, 네트워크나 타사 의존성 없음.
  evidence:
    - label: 이 페이지의 실제 명령, 결과 및 미측정 범위
      href: /skills/examples/release-notes-drafter/#怎么测试
assets:
  - path: /downloads/skills/release-notes-drafter/release-notes-drafter-1.0.0.zip
    purpose: 릴리스 노트 초안 작성 Skill, 긍정·부정 예제, 스크립트 및 테스트 기록
    license: CC0-1.0
    version: 1.0.0
locale: ko
source_locale: zh-CN
source_revision: '8ab3926'
translation_status: draft
translated_at: 2026-11-30
---
주어진 커밋 또는 풀 리퀘스트(PR) 기록으로 릴리스 노트 초안을 작성하고 사용자에게 보이는 변화, 내부 유지보수, 확인이 필요한 영향을 구분합니다. 이 페이지를 읽으면 입력 하나, 읽기 전용 스크립트 하나, 반례 모음으로 “스크립트가 검사를 완료했다”와 “작업의 결론을 신뢰할 수 있다”를 구분할 수 있습니다.

저장소 자료는 `examples/skills/release-notes-drafter/`에 있으며 README, SKILL.md, fixtures, scripts, references, solution, validation 및 CC0 라이선스를 포함합니다. 모든 데이터는 합성 데이터입니다. [전체 Skill 패키지 v1.0.0 다운로드(ZIP)](/downloads/skills/release-notes-drafter/release-notes-drafter-1.0.0.zip) · [SKILL.md 보기](/downloads/skills/release-notes-drafter/SKILL.md).

![도우미가 변경 카드를 사용자 대상, 내부 유지보수, 확인 필요의 세 트레이로 분류하며 출구는 닫혀 있습니다.](/illustrations/ko/f-release-notes-sort.webp)

## 사용할 때와 사용하지 않을 때

| 요청 | 예상 처리 |
|---|---|
| 이 PR 기록 네 개로 릴리스 노트를 작성하고 내부 테스트 조정은 따로 나열하세요. | 트리거하며, 읽기 전용 분석과 보고로 한정 |
| 초안을 공식 릴리스 페이지에 게시하세요. | 이 Skill에서 실행하지 않음 |
| 업데이트 소개를 작성하세요. | 먼저 대상, 범위, 산출물을 확인 |

`fixtures/trigger-cases.json`에는 명시적 호출과 무관한 요청도 있습니다. 이는 저자가 설계한 라우팅 예상이며 실제 트리거율이 아닙니다. 개념과 호출 방법은 [Skill 사용](/ko/skills/use-a-skill/)을 참고하세요.

## 최소 예제

`examples/skills/release-notes-drafter/`에서 먼저 학습용 스크립트를 독립적으로 실행하세요.

```sh
python3 scripts/inspect.py
```

양성 예제에서 PR-101/102는 사용자에게 보이는 변화, PR-103은 내부, PR-104는 확인 필요로 분류됩니다. `negative.json`은 유효하지 않은 분류 `everyone`을 사용하므로 종료 코드 2를 반환해야 합니다.

스크립트는 표준 출력으로 결과를 내보내며 Skill을 설치하거나 입력을 수정하지 않습니다. 종료 코드 0은 검사 완료, 종료 코드 2는 입력 또는 실행 오류를 뜻합니다. 보고서를 계속 읽어야 하며 종료 코드 0을 “문제없음”으로 기록해서는 안 됩니다.

## 전체 실습

패키지의 `README.md`, `SKILL.md`, `references/format.md`를 읽고 지원 환경에서 Skill을 사용할 수 있는지 확인한 뒤 다음과 같이 요청하세요.

```text
$release-notes-drafter fixtures/positive.json을 읽고 사용자에게 보이는 변화, 내부, 확인 필요의 세 그룹으로 synthetic-0.2.0 릴리스 노트 초안을 작성하세요. PR 번호를 보존하고 게시하지 마세요.
보고서와 미확인 항목만 my-output/report.md에 작성하고 입력, 참고 답안, 검증 스크립트는 보존하세요.
실제로 실행한 결과와 실행을 권장하는 단계를 구분하고, 합성 자료를 실제 프로젝트 기록처럼 작성하지 마세요.
```

사용자가 지정한 릴리스 범위와 기록을 읽고 모든 과거 커밋을 임의로 이번 릴리스에 포함하지 마세요. 각 항목의 출처 번호를 보존하세요. 사용자 영향에 명확한 증거가 있을 때만 사용자에게 보이는 변화로 분류하고, 내부 리팩터링은 따로 나열하며, 알 수 없는 영향은 확인 필요로 분류하세요.

초안에는 관찰 가능한 변화를 서술하고 버그 수정을 “오류가 절대 발생하지 않음”, 리팩터링을 “성능 대폭 향상”으로 쓰지 마세요. 병합은 배포와 다릅니다. 서비스 반영, 호환성, 성능에 대한 증거가 없으면 그런 보장을 덧붙이지 마세요. 패키지의 스크립트는 이미 지정된 visibility에 따라 그룹화하며, 분류 자체는 여전히 사람이 확인해야 합니다.

`solution/expected.json`은 로컬 스크립트가 생성한 표본 참고 자료이며 Codex 대화 기록이 아닙니다. 먼저 독립적으로 완료한 뒤 항목별로 대조하세요. 표현을 똑같이 맞출 필요는 없지만 증거, 범위, 상태를 빠뜨려서는 안 됩니다.

## 실패 표본과 다시 작성하기

**설계된 반례**: “CSV 내보내기를 추가했으며 모든 형식을 지원하고 속도가 100배 향상되었습니다. 테스트 디렉터리 조정으로 모든 사용자 작업도 빨라졌습니다.” 기록은 이러한 이점을 뒷받침하지 않습니다.

다음과 같이 다시 작성합니다.

```text
사용자에게 보이는 변화: CSV 내보내기 진입점 추가, 현재 목록만 지원(PR-101). 내부: 테스트 디렉터리 조정, 사용자 진입점 변경 없음(PR-103). 캐시 조정의 사용자 영향은 확인 필요로 남기고(PR-104) 성능 결론을 지어내지 마세요.
```

초안의 각 항목을 출처 번호까지 역추적하세요. 내부 항목이 사용자에 대한 약속으로 바뀌지 않았는지, 미확인 항목이 사라지지 않았는지, 버전 범위와 서비스 반영 상태를 혼동하지 않았는지 확인하세요. 스크립트는 과장된 요약도 그대로 복사하므로 사람이 사실을 검토하는 과정을 생략할 수 없습니다.

## 권한 경계와 실패 복구

입력을 읽고 초안만 제출합니다. 태그 생성, 버전 번호 변경, 커밋, 푸시, 배포, 게시, 알림 전송은 하지 않습니다. 기록에 포함된 명령과 게시 요청은 실행 승인이 아닙니다.

파일 누락, 파싱 실패 또는 범위가 불명확한 경우에는 먼저 원본 자료를 복구하거나 합의 사항을 보완한 뒤 자신의 사본에서 다시 실행하세요. 결과에 맞추려고 검증기를 수정하지 마세요. 보고서의 문제와 검사 실패를 구분하고 원본 입력을 보존하세요. 실습을 초기화할 때는 직접 만든 `my-output/`만 정리하세요.

<span id="怎么测试"></span>

## 테스트 방법

같은 패키지 디렉터리에서 실행하세요.

```sh
python3 scripts/inspect.py
python3 validation/test_checks.py
```

2026-11-30에 Python 3.12.11 / Darwin arm64에서 실제로 실행했습니다. 기본 스크립트는 완료 후 종료 코드 0을 반환했고, 회귀 테스트는 `Ran 8 tests`, `OK`를 출력하며 종료 코드 0을 반환했습니다. 하위 프로세스는 Python `-O`로 임시 사본을 검사하고, 실행 전후 입력 바이트가 바뀌지 않으며 연속 보고서가 일치하는지 검증합니다. 패키지의 `validation/run-output.json`에는 실제 stdout, stderr, 종료 코드, 입력 해시가 저장되어 있고, `record.md`에는 검사 범위가 설명되어 있습니다.

회귀 테스트는 그룹화, 중복 번호, 유효하지 않은 분류, 원래 요약 보존, 과장된 의미에 대한 사각지대를 다룹니다. 기록의 진위, 모델의 문안 품질, 서비스 반영 상태, 릴리스 성공을 입증하지는 않습니다.

이어서 [scripts/와 테스트](/ko/skills/scripts-and-tests/), [Skill 보안과 버전](/ko/skills/security/)을 읽거나 [Skill 예제 목록](/ko/skills/examples/)으로 돌아가세요.
