---
caseCategory: development
casePreparation: repository
level: beginner
directoryOrder: 50
contentType: case
outputs: [code, tests, markdown]
legacyVerification:
  status: "verified"
  products: "CLI / IDE"
  basis: "시작 예제에서는 3개 테스트 중 1개가 예상대로 실패했고, 참고 해법에서는 3개 모두 통과함을 확인했다. 이 문서는 실패 재현, 원인 파악, 최소 수정, 통과 확인, 회귀 검사, 사람의 검토 순서로 근거를 정리한다."
  checkedAt: "2026-08-25"
title: "사례: 검증을 동반한 버그 수정"
description: 실행 가능한 할인 계산 버그를 통해 실패 재현, 원인 파악, 최소 수정, 테스트 통과, 회귀 검사, diff 검토를 수행합니다.
locale: ko
source_locale: zh-CN
source_revision: '7b2fd73'
translation_status: draft
translated_at: '2026-12-22'
---

저장소의 장바구니 예제를 복사해 실습합니다. 먼저 복사본에서 테스트 실패를 재현하고, 직접 코드를 수정한 뒤 같은 테스트가 통과하는지 확인하세요.

## 메타 정보

| 항목 | 내용 |
|---|---|
| 대상 독자 | 개발자 |
| 클라이언트 | 로컬 저장소에서 사용하는 CLI 또는 IDE |
| 예상 소요 시간 | 25~45분 |
| 사전 지식 | 터미널에서 Node.js 명령을 실행하고 간단한 JavaScript를 읽을 수 있음 |
| 의존성 | Node.js 22.16+, Git(Windows는 Git for Windows 가능). npm 패키지 설치 불필요 |
| 기존 검증 기록 | [초기 코드와 참고 답안의 과거 실행 결과](/downloads/developer-path/run-record.json). 자신의 복사본은 별도로 검증해야 합니다. |

## 1. 목표와 배경

**업무 배경:** 장바구니의 `calculateTotal` 함수는 할인율을 백분율로 입력받습니다. 할인이 없을 때는 결과가 맞지만, `10`을 전달해 10% 할인을 적용하려 하면 함수가 `10`을 비율 값으로 그대로 곱해 음수 금액을 반환합니다.

**목표:** 할인 계산 오류의 원인을 찾고 최소한으로 수정한 뒤, 같은 테스트 묶음으로 실패가 통과로 바뀌었음을 입증합니다.

**성공 기준:**

- 시작 코드의 테스트 3개 중 1개가 일관되게 실패하고, 단언 결과에 ‘기대값 36, 실제값 -360’이 나타납니다.
- 수정 후 테스트 3개가 모두 통과합니다.
- 장바구니 API를 다시 작성하지 않고 할인율의 백분율 변환만 수정합니다.
- ‘수정 후 통과’ 기록과 ‘수정 전 실패’ 기록을 함께 보관해야 하는 이유를 설명할 수 있습니다.

**범위 밖:** 금액 정밀도 라이브러리, 세금, 통화 환산, 의존성 업그레이드, UI.

![검증을 동반한 버그 수정 작업 흐름](/illustrations/ko/flow-bug-fix.webp)

그림에서 중요한 것은 두 되돌아가기 경로입니다. 관련 테스트가 실패하면 최소 수정 단계로 돌아가고, 전체 회귀 검사나 diff 검토가 실패하면 원인 분석으로 돌아갑니다. 서둘러 테스트를 통과시키려고 단언을 삭제하거나 변경 범위를 넓히지 마세요.

<a id="powershell-cart"></a>

## 2. 준비 자료

[저장소의 실습 디렉터리](https://github.com/hopecyb/CodexHandbook/tree/main/examples/complete-workflows/developer/verified-bug-fix)에서 코드를 준비하세요. 저장소 루트에서 시작한다면 먼저 실습 디렉터리로 이동합니다.

```sh
cd examples/complete-workflows/developer/verified-bug-fix
```

Codex에서 이 디렉터리를 열어 `brief.md`와 `starter/`가 보이는지 확인하세요. 이후의 명령은 모두 여기서 실행합니다. 처음이라면 작업용 복사본을 만드세요. [개발자 학습 경로](/ko/guide/learning-paths/developer/)에서 이미 `work/`를 만들었다면 다시 복사하지 말고 그대로 사용합니다.

**Bash (macOS / Linux):**

```bash
# 첫 연습. 디렉터리가 이미 있으면 멈추고 이전 기록을 확인한다.
if [ ! -e work ] && [ ! -e evidence ]; then
  cp -R starter work && mkdir evidence &&
    git hash-object --no-filters starter/cart.js starter/cart.test.js > evidence/starter-before.txt
else
  echo 'work or evidence already exists; keep the previous run'
fi
```

**Windows PowerShell (같은 터미널에서 진행):**

```powershell
if ((Test-Path work) -or (Test-Path evidence)) { throw "Keep the previous run; choose a fresh exercise folder." }
Copy-Item -LiteralPath starter -Destination work -Recurse -ErrorAction Stop
New-Item -ItemType Directory -Path evidence -ErrorAction Stop | Out-Null
$original = Get-FileHash starter/cart.js, starter/cart.test.js -Algorithm SHA256
$original.Hash | Set-Content evidence/starter-before.txt
```

| 디렉터리 | 용도 |
|---|---|
| `starter/` | 버그가 있는 원본입니다. 비교할 수 있도록 수정하지 않습니다. |
| `work/` | 작업용 복사본입니다. 여기서 실패를 재현하고 코드를 수정한 뒤 테스트합니다. |
| `solution/` | 작성자의 참고 답안입니다. 마지막에 비교할 때만 보세요. 답안의 테스트 결과가 내 복사본의 결과는 아닙니다. |

먼저 `brief.md`를 읽으세요. `work/`에 기존 수정 사항이 있고 처음부터 다시 하고 싶다면 이전 작업은 보존하고 실습 디렉터리 전체를 새로 준비하세요.

<figure class="workshop-illustration">
  <img src="/illustrations/en/powershell-cart.webp" srcset="/illustrations/en/powershell-cart-560.webp 560w, /illustrations/en/powershell-cart.webp 960w" sizes="(max-width: 42rem) calc(100vw - 3rem), 38rem" width="960" height="540" alt="같은 테스트 카드 묶음에 장바구니 표시가 있고, 원본은 봉인되어 있으며, 두 테스트 칸에 X와 체크가 표시되어 있다." loading="lazy" decoding="async">
  <figcaption>빨강과 초록 모두 같은 작업 사본을 테스트해야 합니다. 참고 답안을 내 수정 대신 제출하지 마세요.</figcaption>
</figure>

## 3. 첫 번째 단계: 실패 재현

실습 루트에서 아직 수정하지 않은 복사본을 테스트하고 터미널에 표시되는 실패 요약을 남기세요.

**Bash:**

```bash
node --test work/cart.test.js > evidence/red.txt 2>&1
echo "red exit=$?"
cat evidence/red.txt
```

**Windows PowerShell:**

```powershell
node --test work/cart.test.js *> evidence/red.txt
"red exit=$LASTEXITCODE"
Get-Content evidence/red.txt
```

예상 결과는 명령이 0이 아닌 종료 코드로 끝나고 테스트 3개 중 1개가 실패하는 것입니다. 핵심 증거는 다음과 비슷합니다.

```text
Expected values to be strictly equal:

-360 !== 36
```

테스트가 통과하면 멈추세요. `solution/`을 실행한 것은 아닌지 확인하고 `work/`의 구현과 테스트를 `starter/`와 비교하세요. 먼저 실패가 재현되어야 수정 결과를 검증할 수 있습니다.

## 4. 두 번째 단계: 읽기 전용 탐색

### 탐색

```text
아직 파일을 수정하지 마세요. 다음 파일을 읽으세요.
- brief.md
- work/cart.js
- work/cart.test.js

다음 내용을 6개 항목 이내로 설명해 주세요.
1. 어떤 입력에서 실패하는가?
2. 기대값과 실제값은 무엇인가?
3. 계산식에서 백분율과 비율 값은 어떻게 다른가?
4. 최소 수정은 어느 줄에서 해야 하는가?
5. 변경해서는 안 되는 공개 동작은 무엇인가?
6. 수정 후 어떤 검증을 실행해야 하는가?
```

올바른 원인 설명에는 다음 내용이 들어가야 합니다. 호출자는 `10`을 10%라는 뜻으로 전달하지만, 구현은 이를 `subtotal * 10`으로 직접 계산합니다. `100`으로 나누는 변환이 빠져 있습니다.

## 5. 세 번째 단계: 최소 수정 계획 및 실행

```text
work/cart.js의 할인율 백분율 변환 부분만 수정하세요.
starter/와 solution/은 변경하지 마세요.
함수 이름, 인자, 테스트 단언, 파일 구조는 바꾸지 말고 의존성도 추가하지 마세요.

수정한 뒤 순서대로 다음을 수행하세요.
1. node --test work/cart.test.js를 실행합니다.
2. 실제 테스트 결과 요약을 보여 줍니다.
3. 수정한 줄과 수정 이유를 정리합니다.
4. Git 커밋이나 푸시는 하지 않습니다.
```

최소 수정의 핵심은 다음과 같습니다.

```js
const discount = subtotal * (discountPercent / 100);
```

테스트의 `36`을 `-360`으로 바꿔서 통과시키지 마세요. 이는 기대값을 바꾼 것일 뿐, 업무 규칙을 고친 것이 아닙니다.

## 6. 네 번째 단계: 통과 확인

같은 실습 루트에서 조금 전 실패한 명령을 다시 실행하고 파일을 원본과 비교합니다.

**Bash:**

```bash
node --test work/cart.test.js > evidence/green.txt 2>&1
echo "green exit=$?"
cat evidence/green.txt
diff -u starter/cart.js work/cart.js
echo "implementation diff exit=$?"
diff -u starter/cart.test.js work/cart.test.js
echo "test diff exit=$?"
node --test starter/cart.test.js > evidence/original.txt 2>&1
echo "original exit=$?"
git hash-object --no-filters starter/cart.js starter/cart.test.js > evidence/starter-after.txt
cmp evidence/starter-before.txt evidence/starter-after.txt && echo 'original unchanged'
```

**Windows PowerShell:**

```powershell
node --test work/cart.test.js *> evidence/green.txt
"green exit=$LASTEXITCODE"
Get-Content evidence/green.txt
git --no-pager diff --no-index -- starter/cart.js work/cart.js
"implementation diff exit=$LASTEXITCODE"
git --no-pager diff --no-index -- starter/cart.test.js work/cart.test.js
"test diff exit=$LASTEXITCODE"
node --test starter/cart.test.js *> evidence/original.txt
"original exit=$LASTEXITCODE"
$after = Get-FileHash starter/cart.js, starter/cart.test.js -Algorithm SHA256
if (Compare-Object (Get-Content evidence/starter-before.txt) $after.Hash -SyncWindow 0) { throw "Original changed" }
"original unchanged"
```

두 경로는 같은 코드를 읽습니다. 초록은 **3개 통과, 종료 코드 0**, 구현 diff는 백분율 환산만 바뀌어야 하고(종료 코드 1은 차이 있음), 테스트 diff는 출력 없이 종료 코드 0이어야 합니다. `evidence/original.txt`를 열면 원본 재실행은 여전히 **2개 통과 1개 실패, 종료 코드 1**이고, 두 원본의 지문도 시작할 때와 같아야 합니다. 파일 존재나 종료 코드만 보고 단언과 차이를 읽지 않으면 통과가 아닙니다.

**검증 범위:** 작성자는 macOS/Bash에서 이 과정을 실행했으며 Windows에서는 실행하지 않았습니다. Windows 사용자는 연습 루트에서 `.\verify-windows.ps1`을 실행할 수 있습니다(PowerShell, Node, Git 필요). 새 임시 디렉터리에서 참고 변경을 적용하고 빨강, 초록, diff, 원본 지문을 하나씩 검사합니다. 스크립트 성공이 내 수정의 통과는 아니므로 위의 수동 기록은 남겨 두세요.

검증 기록에는 적어도 다음 항목이 있어야 합니다.

| 증거 | 답해야 할 질문 |
|---|---|
| 수정 전 실패한 명령 | 원래 문제를 안정적으로 재현할 수 있는가? |
| 실패한 단언 | 테스트가 실제로 이 버그를 검사하는가? |
| 코드 diff | 변경이 원인에만 국한되어 있는가? |
| 수정 후 관련 테스트 | 같은 동작이 이제 올바른가? |
| 더 넓은 범위의 테스트 | 인접 기능을 망가뜨리지 않았는가? |

이 실습 디렉터리에는 테스트 묶음이 하나뿐입니다. 실제 프로젝트에서는 `AGENTS.md`의 지침에 따라 lint, 타입 검사, 전체 테스트도 실행해야 합니다.

## 7. 다섯 번째 단계: 검토

```text
파일은 수정하지 말고 이번 수정을 검토하세요. 먼저 발견 사항을 나열한 뒤 결론을 내려 주세요.
- 테스트 기준을 완화한 것이 아니라 백분율 변환을 실제로 고쳤는가?
- 함수 시그니처나 관계없는 로직이 바뀌었는가?
- 빈 장바구니, 할인 없음, 10% 할인이 모두 테스트로 다뤄지는가?
- 이 사례의 범위 밖에 남는 금액 정밀도 위험은 무엇인가?
```

사람이 직접 확인할 사항도 있습니다. 불필요한 의존성이나 디버그 로그가 추가되지 않았는지, 파일 전체를 포맷하지 않았는지, Git 작업을 하지 않았는지 살펴보세요.

## 8. 실패와 복구

| 문제 | 대응 |
|---|---|
| 시작 코드의 테스트가 실패하지 않음 | `work/cart.test.js`를 실행했는지 확인하세요. 기존 수정 사항을 보존하고 변경되지 않은 원본으로 별도의 실습 디렉터리를 준비하세요. |
| 테스트를 수정한 뒤 통과함 | 테스트를 원본과 비교해 복사본의 단언을 복원하고 `work/cart.js`만 수정하세요. |
| 관련 테스트가 계속 실패함 | 실패 값을 비교하고 `/ 100`을 잘못된 위치에 넣지 않았는지 확인합니다. |
| 전체 테스트에서 새 실패가 발생함 | 원인 분석으로 돌아가 공개 동작과 변경 범위를 확인합니다. |
| 테스트가 간헐적으로 실패함 | 먼저 테스트 환경을 안정화합니다. 한 번 통과한 결과만으로는 증거가 되지 않습니다. |

## 9. 실습을 실제 저장소에 적용하기

예제 경로를 자신의 파일 경로로 바꾸되, 증거를 남기는 구조는 유지하세요.

```text
목표: 【관찰 가능한 잘못된 동작】을 수정합니다.
재현 명령: 【정확한 명령】. 현재 일관되게 실패하는 항목은 【핵심 단언】입니다.
범위: 【구현 파일】과 필요한 테스트만 수정합니다. 리팩터링이나 의존성 업그레이드는 하지 않습니다.
인수 기준: 원래 실패하던 테스트 통과, 새 경계 조건 테스트 통과, 【전체 테스트 명령】 통과, diff에 무관한 변경 없음.
권한: push, 배포, 운영 데이터 변경은 금지합니다. 추가 권한이 필요하면 멈추고 설명합니다.
먼저 읽기 전용으로 원인과 위험을 파악하고, 제가 계획을 확인한 뒤 수정하세요.
```

## 10. 작업 방식으로 정착시키기

- 이런 버그가 반복된다면 `AGENTS.md`에 관련 규칙을 한 줄 추가합니다.
- 실패, 통과, 회귀 검사의 증거를 반드시 기록하게 하는 `regression-guard` Skill로 추출할 수 있습니다.
- 자주 발생하는 경계 조건 테스트는 대화에만 남겨 두지 말고 CI에 추가합니다.

## 11. 관련 문서

- [수정 전에 진단하기](/ko/cases/workflows/diagnose-before-fixing/)
- [개발자 학습 경로](/ko/guide/learning-paths/developer/)
- [테스트 실행](/ko/guide/quality/run-tests/)
- [diff 검토](/ko/guide/quality/review-diffs/)
- [완료 기준 정의](/ko/prompts/define-done/)
