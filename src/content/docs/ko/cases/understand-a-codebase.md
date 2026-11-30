---
caseCategory: development
directoryOrder: 60
contentType: case
title: "코드베이스 이해: 대조 가능한 요청 주 경로 그리기"
description: "파일 20개의 합성 Python 프로젝트를 읽기 전용으로 탐색하고 파일·행 번호, 입력·출력, 반례 교정으로 요청에서 응답까지의 지도를 검증합니다."
audiences: [developer, beginner]
task: codebase-tour
casePreparation: repository
level: beginner
estimatedMinutes: 60
outputs: [markdown]
editorialStatus: review
verification:
  kind: run-tested
  checkedAt: "2026-11-30"
  summary: "파일 20개의 합성 프로젝트, 참고 지도, 필수 인용 3개, 요청 테스트 8개를 로컬에서 확인했습니다. 실제 저장소, 네트워크 배포, 모델의 이해 성공률은 검증하지 않았습니다."
  environment: "Darwin / arm64, Python 3.12.11. 표준 라이브러리를 이용한 오프라인 요청 모의 실행이며 외부 의존성은 없습니다."
  evidence:
    - label: 이 페이지의 실제 실행 기록 보기
      href: "#实际运行记录"
prev:
  link: /ko/cases/
  label: 실습 과제 선택
next:
  link: /ko/cases/workflows/explore-plan-execute-verify/
  label: 탐색—계획—실행—검증
assets:
  - path: /downloads/codebase-tour/codebase-tour-1.0.0.zip
    purpose: 파일 20개로 구성된 합성 프로젝트, 참고 경로 지도, 인용 대조 스크립트 및 반례
    license: CC0-1.0
    version: 1.0.0
locale: ko
source_locale: zh-CN
source_revision: '30b5b78'
translation_status: draft
translated_at: 2026-11-30
---

프로젝트를 처음 맡았을 때 디렉터리 트리는 “어떤 파일이 있는지” 알려 주지만 “요청이 어떤 파일을 거치는지” 증명하지는 않습니다. 이 페이지에서는 파일 20개의 작은 합성 프로젝트로 읽기 전용 탐색을 연습하고 요청에서 응답까지의 주 경로 지도를 만듭니다. 그럴듯한 아키텍처 설명을 믿게 하는 대신 다른 사람이 코드를 따라 재확인할 수 있게 합니다.

대상 독자는 Python 코드를 조금 읽을 수 있지만 이 프로젝트에는 아직 익숙하지 않은 개발자입니다. 예상 소요 시간 45~75분은 편집상의 추정치이며 독자를 대상으로 시간을 재보지 않았습니다. 참고 명령 실행에는 Python 3.10+가 필요합니다. 의존성을 설치하거나 네트워크에 연결하지 않으며 모든 파일을 미리 이해할 필요도 없습니다.

![돋보기가 연결된 모듈을 따라 작은 공의 이동 경로를 추적하고 옆의 연결되지 않은 모듈은 어둡게 남아 있는 모습](/illustrations/ko/a1-codebase-path.webp)

## 최소 예제

`examples/complete-workflows/developer/codebase-tour/starter/mini-service/`를 열고 해당 디렉터리에서 실행합니다.

```sh
printf '%s\n' '{"method":"GET","path":"/tasks","query":{"owner":"team-a"}}' | PYTHONDONTWRITEBYTECODE=1 python3 -m app
```

이 명령은 작업 조회 요청 하나를 모의 실행합니다. 입력은 표준 입력에서 받고 출력은 JSON 한 줄입니다. 본문에는 `T01` “检查灯塔”와 `T04` “整理索引”가 포함되고 업무 상태 `status`는 `200`, 프로세스 종료 코드는 `0`이어야 합니다. 브라우저, 수신 포트, 실제 HTTP 서비스를 시작하지 않습니다.

`PYTHONDONTWRITEBYTECODE=1`은 Python이 입력 프로젝트에 바이트코드 캐시를 쓰지 않도록 합니다. 여기서 “읽기 전용”은 함수만 수정하지 않는다는 뜻이 아니라 원본 프로젝트에 설정을 추가하거나 의존성을 설치하거나 임시 파일을 생성하지 않는 것도 포함합니다. 자신의 지도는 연습 패키지의 `my-output/`에 쓰고 `starter/`에는 쓰지 마세요.

이번 연습에서 답할 최소 질문은 왜 `team-a`가 T01·T04를 받고 T02·T03은 받지 못하는가입니다. “서비스 계층이 처리하기 때문”이라는 답만으로는 수정을 안내하기에 부족합니다. 적절한 답은 필터 표현식, 데이터 출처, 호출자, 출력 반환 위치를 짚어야 합니다.

## 자료와 제출 규칙

[자료 README 보기](https://github.com/hopecyb/CodexHandbook/blob/main/examples/complete-workflows/developer/codebase-tour/README.md). [전체 연습 패키지 v1.0.0 다운로드(ZIP)](/downloads/codebase-tour/codebase-tour-1.0.0.zip)를 다운로드할 수도 있습니다. 모든 요청, 작업 제목, 모듈은 교육용 합성 자료이며 라이선스는 자료의 `LICENSE.md`를 참고하세요.

```text
codebase-tour/
├── README.md、LICENSE.md、brief.md
├── starter/mini-service/       # 프로젝트 파일 정확히 20개
│   ├── app/                   # 진입점, 라우팅, 핸들러, 업무 로직, 데이터 접근
│   ├── data/tasks.json
│   ├── tests/test_flow.py
│   └── README.md
├── prompts/01-explore.md、02-map.md、03-verify.md、04-correct.md
├── solution/map.md、wrong-map.md
└── validation/check.py、anchors.json、input-manifest.json、record.md
```

낯선 저장소의 경계는 `starter/mini-service/`입니다. 교재의 `solution/`을 프로젝트 구현으로 생각하지 마세요. 자신의 지도를 먼저 완성한 뒤 참고 답안을 읽으세요. 명령을 실행해야 할 때는 현재 디렉터리를 확인하세요. 프로젝트 내부 명령과 연습 패키지 루트의 검증 명령은 다릅니다.

`my-output/map.md`를 제출하세요. 진입점, 7단계 안팎의 주 경로, 파일·행 번호, 데이터 필터링, 실패 분기, 곁가지, 미확인 질문을 포함합니다. 행 번호는 `app/router.py:10`처럼 `starter/mini-service/` 기준입니다. 행 번호를 장식으로 쓰지 마세요. 중요한 이동마다 실제 호출이나 가져오기 위치를 찾을 수 있어야 합니다.

## 전체 연습

### 1. 디렉터리 이름으로 추측하지 말고 실행 방식에서 진입점 찾기

`prompts/01-explore.md`를 Codex에 전달하거나 아래 짧은 프롬프트를 사용하세요.

```text
starter/mini-service를 읽기 전용으로 살펴보고 solution은 읽지 마세요. 먼저 파일 20개를 나열하세요.
README의 python3 -m app에서 실제 진입점을 찾아 지정 요청부터 JSON 응답까지 추적하세요.
먼저 읽을 순서를 제시하고 다음으로 8단계 이내의 주 경로를 작성하세요. 각 호출 연결에는 파일:행과 짧은 코드 조각을 붙이세요.
호출을 보지 못했으면 확인 대기로 표시하고 handler, memory, audit라는 이름만으로 연결을 추가하지 마세요.
소스 수정, 의존성 설치, 네트워크 서비스 시작은 하지 말고 my-output에만 지도를 쓰세요.
```

이 예제는 `python3 -m app`으로 실행합니다. 모듈 진입점 `app/__main__.py:1`은 `cli.main`을 가져오고 3행에서 `raise SystemExit(main())`을 실행합니다. 이 사실이 “프로젝트에 handler라는 파일이 있다”는 것보다 탐색의 시작점을 더 잘 결정합니다.

다음으로 `app/cli.py`를 읽으세요. 표준 입력에서 JSON을 읽고 `parse_request`, `dispatch`를 차례로 호출한 뒤 응답을 직렬화합니다. 함수 정의를 봤다고 주 경로를 확인한 것은 아닙니다. 호출 위치로 돌아가 인수와 반환값을 확인해야 합니다. 그렇지 않으면 같은 디렉터리의 오래된 코드까지 지도에 연결할 수 있습니다.

디렉터리를 읽으면 위치 파악에 도움이 되지만 첫 탐색에서 파일별 요약을 할 필요는 없습니다. 질문을 주어진 입력으로 좁혀 실제 실행 경로를 먼저 따라간 뒤 예외 분기를 추가하세요. 그러면 “나중에 쓸 수도 있는 구성 요소”를 “현재 실행 중인 구성 요소”로 잘못 쓰는 일을 줄일 수 있습니다.

### 2. 연결을 하나씩 재확인할 수 있는 지도 제출

`prompts/02-map.md`를 이어서 사용합니다.

```text
my-output/map.md에 지정 요청의 주 경로를 쓰고 입력 프로젝트는 수정하지 마세요.
진입점, 파싱, 분배, owner 검증, 업무 필터링, 데이터 읽기, 응답 구성, 직렬화를 포함하세요.
각 호출 연결에 파일:행, 짧은 코드 조각, 입력과 출력을 쓰세요. 주 경로는 8단계를 넘지 않게 하세요.
T01/T04 보존과 T02/T03 제외를 설명하고 실패 분기를 두 개 이상 설명하세요.
읽어서 확인한 사실, 추론, 확인 대기를 구분하세요. legacy_handler와 audit가 실제 호출되는지 확인하세요.
```

참고 주 경로는 7단계입니다. 아래 표는 디렉터리별 역할표가 아니라 이번 요청이 실제 거친 위치를 뼈대로 삼은 것입니다.

| 단계 | 증거 위치 | 입력 또는 상태 변화 |
|---|---|---|
| 진입점 | `app/__main__.py:3` | `main()`을 호출하고 최종적으로 프로세스 종료 코드 반환 |
| 파싱 | `app/cli.py:11`, `app/http.py:12` | JSON 텍스트가 `Request` 객체로 변환 |
| 분배 | `app/cli.py:15`, `app/router.py:10` | 경로와 메서드 검사 통과 후 `list_tasks` 진입 |
| 필드 검증 | `app/handlers/tasks.py:8`, `app/validation.py:5` | query의 owner를 알려진 두 값으로 제한 |
| 데이터 읽기 | `app/services/task_service.py:5`, `app/repositories/memory.py:7` | 설정이 가리키는 로컬 JSON에서 작업 목록 읽기 |
| 필터링과 프로젝션 | `app/services/task_service.py:6`, `:7` | 다른 owner와 보관된 항목을 제외하고 ID순 정렬 후 id/title만 남김 |
| 출력 | `app/responses.py:2`, `app/cli.py:16` | 딕셔너리에 상태와 본문을 담은 뒤 표준 출력으로 직렬화 |

두 반환 층위를 특히 구분해야 합니다. `responses.response`가 반환하는 것은 Python 딕셔너리이며 `cli.main`이 이를 JSON 문자열로 바꿉니다. “딕셔너리를 반환”을 “네트워크 응답을 전송”이라고 쓰면 이 예제의 실제 구현을 과장합니다.

전체 참고 지도 `solution/map.md`는 각 단계의 호출 조각과 출처를 보충합니다. 그대로 베끼라는 뜻이 아니라 증거의 밀도를 보여 주는 것입니다. 다른 사람이 지도를 보며 인수를 따라갈 수 있어야 하며 모듈 이름 몇 개 사이의 연결을 상상으로 메우게 해서는 안 됩니다.

### 3. 구체적인 기록으로 업무 규칙 설명

`data/tasks.json`에는 합성 작업 네 개가 있습니다. T01과 T04는 `team-a` 소속이며 보관되지 않았습니다. T02도 `team-a` 소속이지만 보관됐고 T03은 `team-b` 소속이며 보관되지 않았습니다.

주 경로의 핵심 표현식은 `app/services/task_service.py:6`에 있습니다.

```python
visible = [task for task in tasks if task["owner"] == owner and not task["archived"]]
```

이 요청의 `owner`는 `team-a`이므로 T02는 보관 상태 때문에, T03은 owner가 달라서 제외됩니다. 다음 행은 결과를 ID순으로 정렬한 뒤 id/title 두 필드로 프로젝션합니다. 여기서 “프로젝션”은 원본 필드를 모두 그대로 반환하지 않고 호출자에게 전달할 필드만 남기는 것입니다.

데이터 접근 모듈의 이름은 `memory.py`이지만 매번 `DATA_FILE.read_text`로 JSON을 읽습니다. `app/config.py:3`이 파일 위치를 결정합니다. 이름에 데이터베이스가 없다고 데이터베이스가 없다는 증거는 아니며 memory가 있다고 캐시가 있다는 증거도 아닙니다. 실제 구현을 읽어야 합니다.

### 4. 경로를 바꾸는 오류 분기 보충

성공 경로만 있는 지도도 시작점이 될 수 있지만 문제 해결의 진입점을 설명하기에는 부족합니다. 이 프로젝트에서는 적어도 다음 상황을 구분해야 합니다.

| 입력 | 코드의 결정 위치 | 업무 상태 / 프로세스 종료 코드 |
|---|---|---|
| JSON 파싱 불가 또는 query가 객체가 아님 | `app/cli.py:12`의 예외 분기 | `400` / `2` |
| owner 누락 또는 유효하지 않은 owner 값 | `app/handlers/tasks.py:9`의 예외 분기 | `400` / `0` |
| 경로가 `/tasks`가 아님 | `app/router.py:6–7` | `404` / `0` |
| `/tasks`에서 GET 이외 메서드 사용 | `app/router.py:8–9` | `405` / `0` |

업무 상태는 요청 결과를 표현하고 프로세스 종료 코드는 이번 명령에서 시뮬레이터가 입력 구조에 따라 정상 처리했는지를 표현합니다. 모든 `400`을 프로그램 종료 `2`라고 말하지 마세요. “실행 오류가 없었다”는 것이 업무 성공을 증명하지 못하는 이유이기도 합니다.

데이터 읽기 실패는 아직 사용자 친화적으로 처리하지 않습니다. 데이터 파일이 손상되면 현재 구현은 예외로 종료할 수 있습니다. 참고 지도는 이를 확인 대기 중인 견고성 문제로 나열하고 존재하지 않는 `500` 응답 핸들러를 만들어내지 않습니다. 이해 단계에서 빈틈을 발견하면 기록만 하고 이 작업에서 겸사겸사 리팩터링하지 마세요.

## 잘못된 예와 수정

`solution/wrong-map.md`는 저자가 설계한 반례이며 실제 모델 대화가 아닙니다.

> 명령은 먼저 legacy_handler로 들어간 뒤 audit를 통해 로그를 씁니다. memory는 데이터베이스에서 작업을 읽고 router는 모든 owner의 작업을 반환합니다.

이 문장의 문제는 “세부 설명 부족”이 아니라 핵심 연결에 소스 근거가 없다는 것입니다. `legacy_handler.py`는 오래된 핸들러를 정의하지만 `router.py`가 가져오는 것은 `handlers.tasks.list_tasks`입니다. `audit.py`에는 형식화 함수가 있지만 현재 주 경로에 연결돼 있지 않습니다. 소스에서도 데이터베이스 연결을 찾을 수 없습니다.

| 잘못된 주장 | 확인할 증거 | 수정 |
|---|---|---|
| legacy_handler가 진입점 | `__main__.py`와 `cli.py`의 가져오기·호출 | 진입점은 `cli.main` 호출 |
| 모든 요청이 감사 로그 기록 | audit 정의와 프로젝트 내부 참조 | 파일은 있지만 현재 주 경로에서 호출하지 않음 |
| memory가 데이터베이스 읽기 | `repositories/memory.py:7`과 `config.py:3` | 실제로는 로컬 JSON 읽기 |
| 모든 owner의 작업 반환 | `services/task_service.py:6` | owner와 archived를 함께 필터링 |

궤도 수정 프롬프트는 `prompts/04-correct.md`에 있습니다. 핵심은 모델이 다시 상상하게 하는 대신 호출 증거로 돌아가는 것입니다.

```text
이 지도는 파일 이름을 실행 관계로 취급했습니다. app/__main__.py부터 실제 호출을 다시 추적하세요.
legacy_handler, audit, 데이터베이스, “모든 owner”라는 네 주장의 증거를 각각 찾으세요.
“기존 주장 / 파일:행과 짧은 코드 조각 / 수정”을 출력하고 근거 없는 주장은 철회하거나 확인 대기로 분류하세요.
my-output/map.md만 다시 쓰고 기존 지도를 맞추려고 소스 코드를 추가하지 마세요. 잘못된 표본은 보존하세요.
```

“쓸모없는 파일”을 삭제하고 싶다면 그것은 별도 변경 작업입니다. 이 페이지에서는 이 경로가 해당 파일들을 거치지 않는다고 설명하기만 하면 됩니다. 요청 하나가 호출하지 않았다는 사실만으로 향후 모든 용도에서도 무의미하다고 추론하면 안 됩니다.

## 검증 방법

Codex에 막연히 “이 그림이 맞나요?”라고 묻는 대신 명확한 세 곳의 행 번호를 표본 확인하세요.

1. `app/__main__.py:3`을 열어 `raise SystemExit(main())`을 확인하고 위로 올라가 main을 `cli`에서 가져왔는지 확인합니다. 진입점과 프로세스 종료의 출처를 검사합니다.
2. `app/router.py:10`을 열어 `return list_tasks(request)`를 확인하고 가져오기 대상이 실제로 `handlers.tasks`인지 봅니다. 지도에 있는 실제 호출 연결 하나를 검사합니다.
3. `app/services/task_service.py:6`을 열어 전체 결합 조건을 확인하고 5행의 데이터 출처와 7행의 반환 프로젝션도 봅니다. 함수 이름만이 아니라 필터 규칙을 검사합니다.

`prompts/03-verify.md`를 사용하고 `starter/mini-service/`에서 실행합니다.

```sh
PYTHONDONTWRITEBYTECODE=1 python3 -m unittest discover -s tests -v
```

테스트 8개는 team-a 성공 경로, team-b, owner 누락, 알 수 없는 owner, 추가 쿼리 필드, 라우팅·메서드 오류, 잘못된 JSON, 잘못된 요청 구조를 다룹니다. 라우팅과 메서드는 같은 테스트에서 각각 한 번 요청하므로 테스트 수는 요청 수와 다릅니다.

연습 패키지 루트로 돌아가 다음을 실행합니다.

```sh
python3 validation/check.py
python3 validation/check.py --map my-output/map.md
```

첫 명령은 참고 지도를 확인합니다. 두 번째는 자신의 지도에 필수 앵커 세 개와 코드 조각이 있는지, 매칭된 모든 인용 행 번호가 파일 범위 안인지 검사합니다. 또한 고정 요청과 테스트를 다시 실행하고 파일 20개의 해시를 확인합니다.

이 검사기는 자연어 이해를 판정하는 심판이 아닙니다. 올바른 인용 둘 사이의 화살표가 반드시 맞는지 증명하지 못하며 인용 없는 잘못된 주장을 모두 찾아내지도 못합니다. 통과해도 호출 위치를 사람이 연결별로 읽고 근거 없는 “캐시, 인증, 배포” 결론을 확인 대기 부분으로 옮겨야 합니다.

## 실패 복구

| 현상 | 먼저 확인 | 다음 단계 |
|---|---|---|
| `No module named app` | `starter/mini-service/`에 있는지 | 현재 디렉터리를 수정하고 외부 패키지부터 설치하지 않음 |
| `400`이지만 종료 `0` | 업무 필드 오류인지 JSON 구조 오류인지 | 핸들러 분기와 대조하고 종료 코드를 임의로 바꾸지 않음 |
| 행 번호 불일치 | 다른 버전이나 다른 디렉터리의 동명 파일을 읽었는지 | 자료에 포함된 소스로 돌아가 다시 위치를 찾고 자신의 지도 갱신 |
| 입력 해시 변경 | 소스 수정, 파일 추가, 캐시 생성 여부 | 차이를 비교하고 연습 사본에서 자신이 만든 파일을 옮긴 뒤 원본 자료 다시 읽기 |
| 잘못된 지도 검증 실패 | 진입점·라우팅·필터 앵커 누락 여부 | 궤도 수정 프롬프트로 다시 추적하고 답안에 코드 세 조각을 기계적으로 붙이지 않음 |
| 데이터 파일 손상 후 예외 | 구현에 실제 예외 처리가 있는지 | 미처리 분기로 기록하고 지도에 복구 메커니즘을 지어내지 않음 |

지도 자체가 틀렸다면 이전 버전과 교정 기록을 보존하고 새 산출물에 다시 그리세요. 소스 프로젝트는 그대로 둡니다. 이미 실수로 소스를 수정했다면 먼저 차이를 확인하고 깨끗한 자료 사본에서 이번 연습 파일을 복구하세요. 다른 작업에 영향을 주는 저장소 전체 초기화 명령은 실행하지 마세요.

<span id="实际运行记录"></span>

## 실제 실행 기록

2026-11-30, Darwin / arm64, Python 3.12.11에서 유효한 요청, unittest 8개, 독립 검사를 실제 실행했습니다. 참고 검사 출력은 다음과 같습니다.

```text
result: PASS (20 files; 3 anchors; 32 citations in range; 8 tests; source hashes unchanged)
```

프로세스는 `0`으로 종료했습니다. 유효한 요청은 T01과 T04를 반환했으며 실행 전후 입력 프로젝트 파일 20개의 해시는 같았습니다. 실행 기록과 기계로 캡처한 출력은 자료의 `validation/record.md`와 `validation/run-output.json`에 보관했습니다.

참고 지도의 핵심 행 세 곳과 인접 호출을 소스와 대조했습니다. 반례는 교육용 교정을 위한 것이며 특정 모델의 실제 실수를 나타내지 않습니다. 네트워크 서버, 데이터베이스, 동시성, 실제 신원 인증, 일반 독자의 완료율은 테스트하지 않았습니다. 스크립트가 한 번 통과했다는 사실로 이런 결론을 대신하지 않았습니다.

## 완료 조건과 다음 단계

- 지도는 실제 실행 진입점에서 시작하고 중요한 호출 연결마다 재확인 가능한 위치가 있습니다.
- 보존 기록 두 개와 제외 기록 두 개를 설명하며 업무 상태와 프로세스 종료 코드를 구분합니다.
- 곁가지는 거치지 않았다고 명확히 표시하고 파일 이름을 실행 증거로 삼지 않습니다.
- 인용 세 개, 성공 요청 하나, 오류 분기를 확인했고 입력 해시는 바뀌지 않았습니다.
- 읽어 확인한 사실, 실제 실행, 추론, 확인 대기를 각각 구분하며 시스템 기능을 지어내 채우지 않았습니다.

자신의 `map.md`를 보관하세요. 다음 변경 전에는 관련 경로부터 갱신한 뒤 검증 가능한 변경 하나로 범위를 좁히세요. [이해 템플릿](/ko/prompts/templates/understand/)이나 [탐색—계획—실행—검증](/ko/cases/workflows/explore-plan-execute-verify/)을 이어서 읽고, 인지 지도를 계획의 증거로 사용하세요. 탐색을 바로 건너뛰고 코드 수정부터 시작하지 마세요.
