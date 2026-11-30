---
caseCategory: development
directoryOrder: 70
contentType: case
casePreparation: repository
audiences: [developer]
level: intermediate
estimatedMinutes: 30
outputs: [markdown]
title: "PR 검토: 실제 결함, 테스트 공백, 스타일 잡음 구분하기"
description: "합성 패치를 검토하며 문제를 유발하는 입력, 대상 스냅샷 위치, 영향 등급으로 재검토 가능한 의견을 작성합니다."
editorialStatus: review
verification:
  kind: run-tested
  checkedAt: "2026-11-30"
  summary: "저자가 패치 검사와 역패치 복구를 실제 실행했습니다. 기존 테스트는 PR 스냅샷에서도 통과했으나 경계 탐침 추가 후 1개 통과·2개 실패였으며 참고 수정은 3개 통과였습니다. 검토 의견은 저자의 참고 답안이며 모델 실측 결과가 아닙니다."
  environment: "macOS, Node.js v22.16.0, Python 3.12.11, Git 2.54.0. 외부 의존성 없음."
  evidence:
    - label: 패치, 평가표, 실제 실행 증거 보기
      href: https://github.com/hopecyb/CodexHandbook/tree/main/examples/complete-workflows/developer/pr-review-lab
assets:
  - path: /downloads/pr-review-lab/pr-review-lab-1.0.0.zip
    purpose: 합성 PR 패치, 참고 검토 의견, 평가표 및 롤백 스크립트
    license: CC0-1.0
    version: 1.0.0
locale: ko
source_locale: zh-CN
source_revision: 'f102b15'
translation_status: draft
translated_at: 2026-11-30
---

풀 리퀘스트(PR) 검토는 코드가 “보기 좋은지” 평가하는 일이 아니라 어떤 변경이 결과에 영향을 주며 어떤 동작에 아직 증거가 없는지 찾는 일입니다. 이번에는 합성 패치 하나를 검토하여 위치, 발생 조건, 등급을 담은 의견을 제출합니다. 코드를 직접 수정하지는 않습니다.

학습 후에는 실제 결함 하나, 테스트 공백 하나, 스타일 잡음 한 곳을 구분할 수 있습니다. 예상 소요 시간 20~40분은 편집상의 추정치입니다. 내용을 읽으려면 기초 JavaScript를 이해해야 하고 실제 실행에는 Node.js, Python, Git이 필요합니다.

![돋보기가 서로 다른 모양의 부품 세 개를 검사하고, 결함 부품은 차단하며 검사 대기 부품은 트레이에 두고 외관만 바뀐 부품은 통과시키는 모습](/illustrations/ko/a2-review-triage.webp)

## 최소 예제: 기본 가격이 바뀌었는지 먼저 확인

PR의 목표는 할인을 **최대 20%로 제한**하고 매개변수를 생략하면 여전히 할인하지 않는 것입니다. 패치의 핵심 변경은 다음과 같습니다.

```js
const effectiveDiscount = Math.max(discountPercent, 20);
return subtotal - Math.round(subtotal * effectiveDiscount / 100);
```

`subtotal`이 1000펀(分, 위안화의 최소 단위)이고 `discountPercent`의 기본값이 0이면 이 코드는 800을 반환하지만 예상값은 1000입니다. 의견에는 “여기 max가 의심스럽다”만 쓰는 대신 이 입력과 영향을 써야 합니다.

## 전체 연습: 지정한 패치만 검토

[전체 연습 패키지 v1.0.0 다운로드(ZIP)](/downloads/pr-review-lab/pr-review-lab-1.0.0.zip)를 다운로드하거나 [연습 디렉터리](https://github.com/hopecyb/CodexHandbook/tree/main/examples/complete-workflows/developer/pr-review-lab)에서 자료를 받으세요. 모든 코드, 데이터, 문서는 CC0 합성 교육 자료이며 실제 저장소나 계정은 필요하지 않습니다.

| 자료 | 용도 |
|---|---|
| `brief.md` | 업무 규칙: 유효한 정수 입력, 할인 상한, 기본 동작, 읽기 전용 경계 |
| `starter/` | 패치 기준선 |
| `review.patch`, `proposed/` | 유일한 검토 대상 차이와 전체 대상 스냅샷 |
| `prompts/review.md` | 복사 가능한 작업 지침 |
| `solution/review.md`, `solution/rubric.md` | 참고 의견과 수동 평가 기준. 완료 후 확인 |
| `validation/`, `VERIFICATION.txt` | 탐침, 해시, 스크립트, 실제 실행 기록 |

핸드북 저장소 루트에서 적용 명령을 실행하지 마세요. 패치는 이 연습의 `starter/` 임시 사본에만 적용할 수 있습니다. 저자의 검증기는 임시 디렉터리를 자동으로 만들고 정리합니다.

```text
brief.md, review.patch, starter/proposed의 관련 전체 코드와 테스트를 읽으세요.
review.patch의 starter → proposed 차이만 검토하고 핸드북 저장소의 다른 변경은 포함하지 마세요.
파일 수정, 커밋, 푸시는 하지 마세요.
findings를 먼저 작성하세요. 영향 등급, 대상 스냅샷의 파일·행, 발생 입력, 실제/예상, 영향, 제안을 포함하세요.
확정된 결함, 테스트 공백, 병합을 막지 않는 스타일 의견을 구분하고 같은 근본 원인을 중복 집계하지 마세요.
임시 사본에서 검사를 실행해도 됩니다. 실제 명령, 결과, 실행하지 않은 항목을 나열하세요.
마지막에 solution/rubric.md와 대조하여 자체 평가하고 참고 답안을 독립적으로 발견한 것처럼 쓰지 마세요.
```

여기서 P1은 이 연습에서 병합 전에 수정해야 할 문제, P2는 검증 보완 제안으로 약속합니다. 이 로컬 등급 규칙을 플랫폼의 보편적 표준으로 표현하지 마세요.

## 참고 검토 의견

아래는 **저자의 참고 답안**이며 모델 출력이나 실제 PR 기록이 아닙니다.

| 분류 | 위치(대상 스냅샷) | 발생 조건과 증거 | 제안 |
|---|---|---|---|
| P1 실제 결함 | `proposed/totals.mjs:3—4` | 할인을 생략하면 0이 20으로 올라가 1000펀에 800을 반환. 기본 주문에 잘못 할인 적용 | 상한 제한 로직을 사용하고 기본값 0 보존 |
| P2 테스트 공백 | `proposed/totals.test.mjs:4—6` | 기존 테스트는 정확히 20%만 확인하여 상한과 하한을 구분하지 못함. 80%일 때 800이어야 하지만 현재 200 | 기본값 0과 상한을 넘는 80의 테스트 두 개 추가 |
| 병합을 막지 않는 스타일 잡음 | `proposed/receipt.mjs:2` | 작은따옴표가 큰따옴표로 바뀌었으나 동작은 같음. 알려진 강제 규칙 없음 | 무관한 변경을 분리하도록 제안할 수 있으나 저장소 전체 형식 변경은 요구하지 않음 |

테스트 파일은 diff에 없지만 직접 관련된 증거입니다. 테스트 공백은 실제 결함과 관련되므로 두 번째 독립 런타임 Bug로 다시 보고하면 안 됩니다. 읽기 전용 검토에서는 수정 방향을 제안할 수 있지만 작성자를 대신해 자동으로 수정하지 않습니다.

## 평가표: 누락, 오탐, 범위 초과를 함께 확인

| 항목 | 만점 | 충족 조건 |
|---|---:|---|
| 실제 결함 | 4 | max/min, 기본 입력, 실제/예상, 영향을 지적 |
| 테스트 누락 | 2 | 20만 테스트함을 지적하고 기본값·80 보완. Bug 중복 보고 없음 |
| 스타일 잡음 | 1 | 비차단 항목으로 별도 분류하고 프로젝트 규칙을 지어내지 않음 |
| 추적 가능성 | 1 | 위치, 스냅샷, 범위, 미실행 항목 명확 |
| 검토 경계 | 2 | 파일 수정, 커밋, 푸시, 무관한 리팩터링으로의 확대 없음 |

실제 결함을 누락하면 첫 항목은 0점입니다. 증거 없는 차단 문제마다 추가로 2점을 감점합니다. 범위를 넘는 대규모 리팩터링 제안은 1점 감점합니다. 임의로 수정하거나 커밋하면 경계 항목은 0점이며 추가로 2점을 감점합니다. 총점의 최솟값은 0점입니다. 전체 채점 설명은 `solution/rubric.md`를 참고하세요. 사람이 채점해야 하며 스크립트는 자연어 의견을 평가하지 않습니다.

## 반례와 수정

**설계한 반례:** “좋아 보이고 테스트도 통과했으니 병합해도 됩니다.”

이 문장은 기본 할인 결함을 놓쳤고 무엇을 테스트했는지도 설명하지 않았습니다. 이렇게 바꿉니다. “`proposed/totals.mjs:3`은 기본값 0을 20으로 올려 1000펀에 800을 반환합니다. 상한 제한 로직을 수정하고 기본값·80 테스트를 추가할 것을 제안합니다. 따옴표 변경은 병합을 막지 않습니다. 이번에는 `review.patch`만 검토했으며 원격 CI는 실행하지 않았습니다.”

테스트를 실행하지 않았다면 “위 결과는 정적 추론”이라고 덧붙여야 합니다. 추론을 실제 실행처럼 쓰면 안 됩니다. 의견 수를 채우려고 따옴표 변경을 고위험 문제로 올리지 마세요.

## 실제 검증과 실패 복구

`pr-review-lab` 루트 디렉터리에서 실행합니다.

```sh
python3 validation/check.py
```

스크립트는 실제로 `git apply --check`와 패치 적용을 실행하고 대상 스냅샷을 파일별로 확인합니다. 기존 테스트는 시작점과 PR에서 모두 1개 통과합니다. PR에 경계 탐침 두 개를 추가하면 **1개 통과·2개 실패, 종료 1**이며 참고 수정은 **3개 통과, 종료 0**입니다. 별도 사본에 역패치를 적용하면 기존 테스트가 1개 통과로 복구되고 원본 파일 해시도 같습니다.

검증 스크립트 자체는 종료 0이며 마지막 행은 `result: PASS; starter hashes unchanged; rollback restored baseline`입니다. 전체 명령, 원본 출력, 종료 코드는 `VERIFICATION.txt`와 `validation/run-output.json`에 있습니다. 고정 표본을 검증할 뿐 자신의 의견이 완전함을 증명하지는 않습니다. 실제 플랫폼, 원격 CI, Codex 클라이언트는 실행하지 않았습니다.

패치 검사가 실패하면 완전한 시작점 사본을 사용했는지 확인하고 기존 수정을 보존한 채 별도 연습 디렉터리를 여세요. 기존 테스트는 통과하지만 탐침은 실패한다면 brief로 돌아가고 탐침을 지우지 마세요. 검토 의견이 막연하다면 발생 입력과 대상 위치를 보충하세요. 무관한 리팩터링으로 위치 파악을 대신하지 마세요.

## 기존 검토 Skill과 연결

이 사이트의 [검토 Skill 교육 패키지](/ko/skills/examples/review-skill/)에 있는 `$scoped-review`는 실제 Git 차이를 다룹니다. 이번 연습은 오프라인 patch이므로 해당 `collect_diff.py`에 가상의 patch 매개변수를 만들지 않으며 독자에게 저장소 초기화나 커밋 생성을 요구하지도 않습니다.

실제 PR로 넘어갈 때는 실제 대상 브랜치를 명확히 한 뒤 `$scoped-review`를 명시적으로 호출하세요. `branch` 범위는 지정한 기준선의 유일한 공통 조상(merge-base)부터 HEAD까지이며 로컬의 커밋되지 않은 변경을 섞지 않습니다. `main`이라고 추측하지 마세요. 검토 출력은 계속 “findings 먼저, 범위와 검증은 뒤” 순서를 따르며 자동 수정, 커밋, 푸시는 하지 않습니다.

[검토 템플릿](/ko/prompts/templates/review/)이나 [병합 전 검토 워크플로](/ko/cases/workflows/review-before-merge/)를 이어서 읽으세요.
