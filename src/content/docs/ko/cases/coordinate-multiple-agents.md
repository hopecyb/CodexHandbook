---
caseCategory: team
directoryOrder: 115
contentType: case
casePreparation: repository
audiences: [developer]
level: intermediate
estimatedMinutes: 40
outputs: [code, tests, markdown]
title: "여러 Agent 조율하기: 파일 세 개로 분할과 통합 연습"
description: "합성 태그 프로젝트로 독립된 파일 경계, 항목별 인수 검사, 통합 검사, 충돌 복구를 연습합니다."
editorialStatus: review
verification:
  kind: run-tested
  checkedAt: "2026-11-30"
  summary: "저자가 고정 표본을 실제 실행했습니다. 시작점 4개 실패, 참고 수정 4개 통과, 역패치 복구 4개 실패였으며 같은 파일의 패치 충돌은 거부되고 복구 후 4개가 통과했습니다. 모델의 병렬 할당은 실측하지 않았습니다."
  environment: "macOS, Node.js v22.16.0, Python 3.12.11, Git 2.54.0. 외부 의존성 없음."
  evidence:
    - label: 연습 코드와 실제 실행 기록 보기
      href: https://github.com/hopecyb/CodexHandbook/tree/main/examples/complete-workflows/developer/multi-agent-split
assets:
  - path: /downloads/multi-agent-split/multi-agent-split-1.0.0.zip
    purpose: 파일 세 개로 경계를 나눈 합성 프로젝트, 분할 템플릿, 충돌 표본 및 롤백 스크립트
    license: CC0-1.0
    version: 1.0.0
locale: ko
source_locale: zh-CN
source_revision: '65444d2'
translation_status: draft
translated_at: 2026-11-30
---

실행자 세 명이 각각 “완료”라고 해도 합쳤을 때 쓸 수 있다는 뜻은 아닙니다. 이번에는 파일 세 개로 구성된 합성 태그 프로젝트로 작업을 서로 겹치지 않는 수정으로 나누고 동일한 인수 기준으로 통합하는 연습을 합니다.

학습 후에는 파일 경계와 인수 검사 명령을 담은 분할표를 작성하고 두 Agent가 같은 행을 수정하는 충돌을 처리할 수 있습니다. 예상 소요 시간 30~45분은 편집상의 추정치입니다. 파일 복사와 Node.js·Python 실행 방법을 알아야 합니다. 먼저 한 사람이 차례로 모의 실행할 수 있으며 특정 클라이언트의 자동 할당 기능에 의존하지 않습니다.

![독립된 작업 통로 세 곳의 부품이 각각 검사를 마친 뒤 같은 조립대로 들어가는 모습](/illustrations/ko/a2-parallel-lanes.webp)

## 먼저 최소 작업 하나 완료하기

[전체 연습 패키지 v1.0.0 다운로드(ZIP)](/downloads/multi-agent-split/multi-agent-split-1.0.0.zip)를 다운로드하거나 [연습 디렉터리](https://github.com/hopecyb/CodexHandbook/tree/main/examples/complete-workflows/developer/multi-agent-split)에서 전체 자료를 받아 디렉터리 안에서 아래 Bash 명령을 실행하세요. 이미 `work/`가 있으면 기존 기록을 보존하고 새 연습 사본을 사용하세요. 기존 성과를 덮어쓰지 마세요.

```sh
test ! -e work && cp -R starter work
cp validation/*.test.mjs work/
node --test work/normalize.test.mjs
```

마지막 명령은 시작점에서 **실패하는 것이 정상**입니다. 먼저 실행자 한 명이 `work/normalize.mjs`만 수정하게 하고 같은 테스트가 통과하면 세 명의 분업을 연습하세요. 참고 답안의 통과 결과를 자신의 완료 증거로 삼지 마세요.

## 전체 작업: 인터페이스를 고정한 뒤 병렬 진행

프로젝트는 `[' B ', 'a', 'b', ' ']`를 `['b', 'a', 'b']`로 정리한 뒤 개수를 세고 정렬하여 `a: 1`과 `b: 2` 두 줄을 출력합니다. 중복을 보존해야 하며 그렇지 않으면 한 번 적게 집계됩니다. 입력은 ASCII 문자와 공백으로 제한하며 운영 데이터는 처리하지 않습니다.

자료에는 `brief.md`, `starter/`, `prompts/`, `solution/`, `failures/`, `validation/`이 있으며 모두 CC0입니다. 먼저 함께 brief를 읽고 “배열 → 개수 객체 → 문자열” 인터페이스를 고정한 뒤 수정을 시작하세요.

| 담당자 | 유일하게 쓰기 가능한 파일 | 독립 인수 검사 명령(연습 루트 디렉터리) | 예상 결과 |
|---|---|---|---|
| A | `work/normalize.mjs` | `node --test work/normalize.test.mjs` | 빈 항목 제거, 소문자 변환, 중복 보존. 1개 통과 |
| B | `work/summarize.mjs` | `node --test work/summarize.test.mjs` | 횟수 누적. 1개 통과 |
| C | `work/format.mjs` | `node --test work/format.test.mjs` | 정렬하여 출력. 1개 통과 |
| 통합 담당자 | 위 결과물을 파일별로 수령 | `node --test work/*.test.mjs` | 모듈 테스트 3개와 통합 테스트 1개 모두 통과 |

템플릿은 `prompts/split-template.md`에 있습니다. 실제 작업에 적용할 때는 공동 기준선, 읽기 전용 의존성, 진행 중단 조건, 인수 기준을 작성하세요. “백엔드 담당”처럼 넓은 경계는 쓰지 마세요. 통합 담당자가 테스트를 미리 복사하며 실행자 세 명은 모두 테스트를 편집하지 않습니다.

### 하위 작업 A: 정리

```text
brief.md와 validation/normalize.test.mjs를 읽고 solution은 보지 마세요.
work/normalize.mjs만 수정하세요. 앞뒤 공백 제거, 소문자 변환, 빈 항목 삭제를 수행하고 중복은 보존하세요.
인터페이스는 유지하고 다른 파일은 읽기만 하세요. 테스트 수정, 의존성 추가, 커밋, 푸시는 하지 마세요.
node --test work/normalize.test.mjs를 실행하세요.
이 파일의 차이, 실제 출력과 종료 코드, 미검증 항목을 제출하세요. 경계가 충돌하면 중단하고 보고하세요.
```

### 하위 작업 B: 집계

```text
brief.md와 validation/summarize.test.mjs를 읽고 solution은 보지 마세요.
work/summarize.mjs만 수정하세요. 중복 태그를 누적 집계하고 빈 배열에는 빈 객체를 반환하세요.
인터페이스는 유지하고 다른 파일은 읽기만 하세요. 테스트 수정, 의존성 추가, 커밋, 푸시는 하지 마세요.
node --test work/summarize.test.mjs를 실행하세요.
이 파일의 차이, 실제 출력과 종료 코드, 미검증 항목을 제출하세요. 인터페이스가 충돌하면 중단하고 보고하세요.
```

### 하위 작업 C: 형식화

```text
brief.md와 validation/format.test.mjs를 읽고 solution은 보지 마세요.
work/format.mjs만 수정하세요. ASCII 태그 오름차순으로 tag: count를 출력하고 줄바꿈으로 연결하세요.
빈 객체에는 빈 문자열을 출력하세요. 인터페이스는 유지하고 다른 파일은 읽기만 하세요. 테스트 수정, 의존성 추가, 커밋, 푸시는 하지 마세요.
node --test work/format.test.mjs를 실행하세요.
이 파일의 차이, 실제 출력과 종료 코드, 미검증 항목을 제출하세요. 경계가 충돌하면 중단하고 보고하세요.
```

패키지의 프롬프트 세 개는 각각 복사할 수 있습니다. 인터페이스를 바꿔야 한다면 통합 담당자가 관련 작업을 중단하고 공통 규칙을 갱신한 뒤 다시 할당해야 합니다. 각자 서로 다른 인터페이스에 맞추게 하지 마세요.

## 병합 전 체크리스트

- [ ] 각 결과물은 동일한 원본 해시를 기준으로 하며 자신의 파일만 포함합니다.
- [ ] 세 모듈의 인터페이스와 중복 처리 의미가 바뀌지 않았습니다.
- [ ] 각자의 명령, 실제 출력, 미검증 항목이 빠짐없이 있습니다.
- [ ] 통합 사본은 파일별로 결과를 받아들이며 다른 사람의 작업을 덮어쓰는 디렉터리 전체 교체가 없습니다.
- [ ] 통합 사본에서 테스트 4개를 모두 실행했습니다. 개별 통과 세 건을 합쳐 하나의 결론으로 삼지 않았습니다.
- [ ] 사람이 diff를 읽었으며 테스트 삭제·수정, 추가 의존성, 무관한 형식 변경이 없습니다.

## 실패 표본: 두 Agent가 같은 파일 수정

**설계한 반례이며 실제 모델 대화가 아닙니다.** `failures/agent-a.patch`는 중복을 보존하고 `agent-b.patch`는 같은 행에 중복 제거를 추가합니다. 둘 다 “정리”를 완료했다고 생각하지만 B는 집계 규칙을 깨뜨렸습니다.

저자의 스크립트는 실제로 임시 사본에 A를 먼저 적용한 뒤 `git apply --check`로 B를 검사해 종료 1을 얻었습니다. B는 원래 기준선에는 적용할 수 있으므로 결과물의 기준선 변경이 실패 원인임을 입증합니다. 텍스트를 병합할 수 있어도 업무 의미가 올바르다는 뜻은 아닙니다.

복구 단계:

1. 같은 파일 쓰기를 중단하고 두 패치와 실패 출력을 보관합니다.
2. brief와 대조하여 중복 보존이 필수임을 확인하고 A만 해당 파일을 담당하도록 지정합니다.
3. 새 시작점 사본에서 A와 B/C가 원래 담당하던 집계·형식화 결과를 받아들입니다. 중복 제거 패치는 거부합니다.
4. 통합 테스트를 실행하여 `b`의 개수가 여전히 2인지 확인합니다. 선택 근거를 기록한 뒤 통합을 계속합니다.

잘못된 프롬프트 “이 디렉터리를 함께 최적화하고 먼저 끝낸 사람이 덮어쓰세요”는 이렇게 바꿀 수 있습니다. “각자 쓰기 가능한 파일은 하나뿐입니다. 공유 인터페이스 충돌은 통합 담당자에게 맡기고 직접 덮어쓰지 마세요.”

## 검증과 실패 복구

연습 루트에서 실행합니다.

```sh
python3 validation/check.py
```

실제 실행 결과는 시작점 4개 실패 → 수정 후 4개 통과 → 다른 사본에서 되돌린 뒤 4개 실패였고, 충돌 검사는 종료 1 → 선택한 의미에 따라 복구 후 4개 통과였습니다. 스크립트 자체는 종료 0이며 마지막 행은 `result: PASS; starter hashes unchanged; rollback restored baseline`입니다.

기록은 `VERIFICATION.txt`와 `validation/run-output.json`에 있으며 원본 해시는 `validation/input-manifest.json`을 참고하세요. 고정 표본 자체 점검이므로 모델 세 개가 실제 병렬로 작업했다는 증거가 아니며 자신의 `work/`도 검사하지 않습니다. 자신의 결과물에는 여전히 위 모듈·통합 테스트를 실행해야 합니다.

단위 테스트는 통과하지만 통합 테스트는 실패한다면 인터페이스와 중복 처리 의미를 확인하세요. 패치 검사가 실패하면 공동 기준선을 확인하고 강제로 적용하지 마세요. 테스트를 찾지 못하면 현재 디렉터리와 복사 경로를 확인하세요. 복구할 때는 기존 작업을 보존하고 새 사본에서 다시 수행하세요. 테스트를 바꿔 실패를 없애지 마세요.

할당 진입점과 개념은 [Subagent 가이드](/ko/guide/agent-work/subagents/)를 읽으세요. 이 분업을 장기 절차로 만드는 방법은 [여러 Agent 협업 워크플로](/ko/cases/workflows/multi-agent-coordination/)를 읽으세요. 이 페이지는 이번 연습의 제출과 인수 검사만 다룹니다.
