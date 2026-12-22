---
title: 구조화 출력
description: exec가 기계가 파싱할 수 있는 결과를 내게 합니다——후속 단계, 대시보드, 게이트용입니다.
locale: ko
source_locale: zh-CN
source_revision: '68a69d7'
translation_status: draft
translated_at: '2026-12-22'
sidebar:
  order: 30
legacyVerification:
  status: verified
  products: CLI / API
  basis: 현재 Non-interactive mode와 CLI reference를 대조하여 `--output-schema`, `-o/--output-last-message`, `--json` JSONL 이벤트 스트림의 용도를 확인했습니다.
  checkedAt: '2026-11-19'
---

처음 자동화할 때 Codex가 “그럴듯한 문장”을 쓰게 두는 경우가 많습니다. 사람이 읽기에는 괜찮지만, 스크립트에는 불친절합니다.

구조화 출력이 푸는 문제는 단순합니다. Codex가 정해 둔 형식으로 결과를 돌려주게 하는 것입니다.

비대화형 작업이 자유 텍스트만 내면, 다운스트림이 “통과인가 실패인가”, “문제가 몇 개인가”, “심각도는 무엇인가”를 자동으로 판단하기 어렵습니다. 구조화 출력은 결과를 기계가 이어 처리하기 쉽게 만듭니다.

## 이 페이지 내용

- JSON / Markdown 표 / 고정 필드를 언제 요구할지
- `--output-schema`로 JSON Schema를 연결하는 방법
- 파싱 실패 시 폴백 전략

## 흔한 오해

### 구조화 출력은 다음 단계가 받을 수 있게 하려는 것입니다

JSON, schema 같은 말을 엔지니어링 강박으로 이해하기 쉽습니다.

더 현실적인 이유는, 다음 단계가 스크립트로 성패를 판단하고, 봇이 댓글을 달고, 대시보드가 결과를 보여야 한다면, 안정된 형식이 필요하고 프로그램이 매번 의미를 추측하게 두면 안 되기 때문입니다.

### 형식이 안정하다고 결론이 신뢰할 만한 것은 아닙니다

구조화 출력은 “요구한 모양처럼 보이게”만 보장합니다. 작업을 올바르게 이해했는지는 자동으로 보장하지 않습니다.

출력 인터페이스 문제를 푸는 데 맞으며, 작업 정의와 결과 검증을 대체하지 않습니다.

## 직접적인 구분

- 자유 텍스트：사람이 읽기에 적합
- 구조화 출력：프로그램이 읽기에 적합

다음 단계가 `jq`, 스크립트, 대시보드, 게이트 규칙, 자동 댓글 봇이라면, 자유로운 자연어에만 의존하면 안 됩니다.

## 최소 사용법

먼저 출력 인터페이스를 버전 관리되는 JSON Schema로 저장합니다. 예를 들어 `schemas/review-output.json`:

```json
{
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "type": "object",
  "additionalProperties": false,
  "required": ["pass", "findings"],
  "properties": {
    "pass": { "type": "boolean" },
    "findings": {
      "type": "array",
      "items": {
        "type": "object",
        "additionalProperties": false,
        "required": ["severity", "file", "message"],
        "properties": {
          "severity": { "enum": ["P0", "P1", "P2"] },
          "file": { "type": "string" },
          "message": { "type": "string" }
        }
      }
    }
  }
}
```

CLI가 최종 메시지를 검증해 파일에 쓰게 한 뒤, 다운스트림에서 업무 조건을 검증합니다.

```bash
mkdir -p artifacts
tmp=$(mktemp artifacts/.review.XXXXXX)
if codex exec --cd . \
    --output-schema schemas/review-output.json \
    --output-last-message "$tmp" \
    "$(cat prompts/structured-review.md)" \
  && jq -e '.pass == true' "$tmp" >/dev/null; then
  mv "$tmp" artifacts/review.json || {
    status=$?
    rm -f "$tmp"
    exit "$status"
  }
else
  status=$?
  rm -f "$tmp"
  exit "$status"
fi
```

임시 파일은 정식 artifact와 같은 디렉터리에 두며, 명령, schema, 업무 조건이 모두 통과해야만 원자적으로 교체합니다. 실패하면 0이 아닌 종료 코드를 유지하고, 이전 artifact를 이번 결과로 착각하지도 않습니다. prompt에는 여전히 필드의 의미를 설명하되, 형식 제약은 schema를 기준으로 합니다.

## 세 가지 출력 구분

| 진입점 | 얻는 것 | 적합 |
|---|---|---|
| 기본 stdout | 사람이 읽을 수 있는 최종 메시지 | 터미널 확인, 간단한 파이프 |
| `-o` / `--output-last-message` | 최종 메시지만 지정한 파일에 기록 | artifact, `--output-schema`와 함께 사용 |
| `--json` | 실행 과정의 JSONL 이벤트 스트림 | 진행 상황, 도구 호출, 텔레메트리 소비. 단일 업무 JSON 객체가 아님 |

## 흔한 함정

### 1. prompt로만 “JSON을 출력하라”고 말함

결과에 설명이 섞이거나 필드가 어긋날 수 있습니다. 현재 CLI에서는 `--output-schema`를 우선 사용해야 하며, prompt만 쓰는 방식은 옛 버전 호환용입니다.

### 2. 오늘 필드명, 내일 다른 필드명

스크립트가 특정 필드에 의존하기 시작하면 schema를 인터페이스처럼 관리해야 하며 마음대로 바꾸면 안 됩니다.

### 3. 구조화 출력이 모든 모호함을 해결하길 기대함

해결할 수 있는 것은 “형식 안정”입니다. 작업 자체의 정의가 불명확하면 JSON도 애매한 결과를 안정적으로 낼 뿐입니다.

## 권장 워크플로

```text
schema 정의(버전 v1)
    → 프롬프트가 schema 파일 @schemas/review-output.json 참조
    → exec 실행
    → jq / 커스텀 validator 검증
    → 통과하지 않으면 exit 1
```

큰 출력은 파일 경로 필드를 요구하고, Agent가 `artifacts/`에 쓰게 한 뒤 CI가 artifact를 업로드하게 할 수 있습니다.

## 어떻게 판단할까

결과가 “다음 프로그램”에 소비되어야 하면 되도록 구조화하세요.  
주로 사람이 읽고 토론한다면 자유 텍스트가 보통 더 자연스럽습니다.

결과가 프로그램에 이어져야 한다면, Codex가 약속한 필드로 안정적으로 돌려주게 하세요.

## SDK와 비교

| | CLI + output schema | SDK |
|---|---|---|
| 통합 비용 | 낮음 | 중간 |
| 타입 안전 | 약속 + 검증 | SDK 타입 사용 가능 |
| 적합 | CI 스크립트 | 멀티테넌트 서비스 |

[SDK 개요](/ko/guide/developer-platform/sdk-overview/)를 보세요.

## 흔한 실수

- prompt만으로 JSON을 제약해 모델이 설명을 섞으면서 파싱 실패
- Schema 변경 후 버전을 올리지 않아 옛 CI가 잘못 파싱
- 키를 JSON 필드에 넣어 로그로 되돌림
- 파싱 실패에 대한 명확한 종료 동작이 없음

## 검수 체크리스트

- [ ] schema 파일 또는 문서화된 필드가 있음
- [ ] CI가 파싱 실패를 명시적으로 실패 처리
- [ ] 샘플 출력을 `fixtures/`에 두어 회귀용으로 사용
- [ ] [종료 코드](/ko/guide/developer-platform/non-interactive/exit-codes-and-retries/) 전략과 일치

## 참고 출처
- [OpenAI: Non-interactive mode](https://learn.chatgpt.com/docs/non-interactive-mode)
- [OpenAI: CLI reference](https://learn.chatgpt.com/docs/cli/reference)
