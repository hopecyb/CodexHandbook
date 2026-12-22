---
title: 산출물 우선
description: 먼저 최종 산출물 형태와 경로를 정한 뒤 단계를 역산합니다—문서, 설정, 보고서 등 납품할 산출물에 적합합니다.
locale: ko
source_locale: zh-CN
source_revision: 'db770b2'
translation_status: draft
translated_at: '2026-12-22'
verification:
  kind: run-tested
  checkedAt: "2026-11-30"
  environment: "macOS arm64 / Python 3.12.11. 함께 제공되는 로컬 샘플."
  summary: "고정 샘플 4건. 약속, 제안, 담당자, 기한을 확인하며 자유 서술 표현은 평가하지 않음."
  evidence:
    - label: "샘플, 검수 기준, 재실행 방법"
      href: /downloads/meeting-actions/README.md
assets:
  - path: /downloads/meeting-actions/meeting-actions-1.0.0.zip
    purpose: "회의 발언, 빈 실행 항목 표, 참고 답안, 필드 검사"
    license: CC0-1.0
    version: 1.0.0
---

**산출물 우선**은 납품할 산출물의 형태와 위치를 먼저 밝힌 뒤, Codex가 단계를 역산하게 하는 방식입니다. Markdown 문서, OpenAPI, 마이그레이션 스크립트, 슬라이드 개요처럼 출력이 명확한 작업에 적합하며, [스펙 주도](/ko/cases/workflows/specification-driven-work/)와 함께 쓸 수도 있습니다.

## 이 페이지의 초점

- 과정 세부보다 산출물 구조를 어떻게 설명할지
- 여러 파일 산출물의 일관성 검사
- [파일과 산출물](/ko/guide/files-and-artifacts/) 기능과의 연계

<span id="meeting-actions"></span>

## 회의록을 추적 가능한 실행 항목으로 만들기

회의 후 동료에게 보내는 표는 "내가 맡는다"와 "그 사람에게 물어볼 수 있다"를 구분해야 합니다. [회의 실행 항목 연습 패키지(ZIP) 내려받기](/downloads/meeting-actions/meeting-actions-1.0.0.zip) 후 압축을 풀고 `starter/notes.md`의 회의 기록 5문장을 Codex에게 주세요. 표에서는 중국어 자료의 고정 상태 세 가지를 씁니다: `已承诺`(약속함), `提议`(제안), `待确认`(확인 필요).

<figure class="workshop-illustration">
  <img src="/illustrations/en/meeting-actions.webp" srcset="/illustrations/en/meeting-actions-560.webp 560w, /illustrations/en/meeting-actions.webp 960w" sizes="(max-width: 42rem) calc(100vw - 3rem), 38rem" width="960" height="540" alt="회의 탁자 옆의 빈 의자. 탁자에는 누군가 적어 넣은 작업 카드와 아직 맡을 사람이 없는 쪽지가 놓여 있다." loading="lazy" decoding="async">
  <figcaption>누가 무슨 말을 했는지 기록한 뒤, 약속인지 제안인지 확인이 필요한 일인지 정합니다.</figcaption>
</figure>

```text
starter/actions-template.csv의 헤더에 맞춰 회의 기록을 my-actions.csv로 정리하고 원본은 고치지 마세요. 항목마다 할 일, 상태(README.md의 세 상태 원문을 그대로 사용), 담당자, 기한, 원문 문장 번호와 원문을 쓰고, 이어서 어떻게 후속 조치할지 적으세요. 확정된 사람이나 시간이 없으면 "未定"으로 쓰고, 제안한 사람을 실행자로 보지 마세요. 자료의 중국어 간체 헤더, 상태, 인용문은 글자체를 바꾸지 말고 그대로 두세요. 확정된 기한은 YYYY-MM-DD HH:MM 형식으로 씁니다.
```

**검수할 때 행 수만 세지 마세요.** M02에서 方晴은 신청 페이지 문구를 맡고 마감 시간도 밝혔습니다. M05에서 周禾는 로드맵 검토에 응했지만 날짜는 주지 않았습니다. 두 행 모두 약속이지만 기한은 첫 행만 채울 수 있습니다. 두 행을 더 확인하세요. M03은 제안이고, M04에 언급된 林舟는 일을 맡지 않았습니다.

먼저 출력을 자신의 말로 읽고, `solution/actions.csv`와 대조하거나 연습 폴더에서 Codex에게 `python3 scripts/check.py my-actions.csv`를 실행하게 해 인용 네 건과 핵심 필드를 확인합니다. 다음으로 [인도 판정 문제](/ko/guide/quality/definition-of-done/#delivery-verdict)를 풀어 보세요.

## 최소 실행 방법

```text
목표 산출물:
- docs/api/auth.md(개요, 엔드포인트, 오류 코드 세 절 포함)
- 스타일은 @docs/api/users.md 와 일치

먼저 목차 개요와 각 절 요점을 출력하고, 전문은 쓰지 마세요.
내가 확인한 뒤 생성하고, 내부 링크가 유효한지 자체 검사하세요.
```

## 권장 워크플로

```text
산출물 목록 정의(경로 + 형식 + 샘플 참조)
    → 개요 또는 골격 파일
    → 사람 확인
    → 내용 채우기 + 교차 링크
    → 검증(lint, 링크 검사, 미리보기)
```

시각 산출물은 스크린샷 또는 미리보기 설명을 요구할 수 있습니다. [산출물 검증](/ko/guide/quality/verify-artifacts/)을 참고하세요.

## 흔한 실수

- 산출물 경로가 저장소 약속과 맞지 않음(잘못된 디렉터리)
- 단일 파일만 생성하고 내비게이션·index 업데이트를 무시
- 샘플을 대조하지 않아 스타일이 어긋남
- 바이너리 산출물(pptx/docx)을 사람이 어떻게 열어 검수할지 설명하지 않음

## 보안 경계

- 생성물에 제3자 저작권 내용이 있으면 사람이 컴플라이언스 검사해야 합니다
- 프로덕션 설정 경로를 덮어쓰지 말고, 먼저 브랜치 또는 `draft/` 아래에 산출하세요

## 검수 체크리스트

- [ ] 선언한 모든 파일이 존재하고 열 수 있음
- [ ] 형식과 참조 샘플이 일치
- [ ] 링크/목차/Frontmatter가 유효
- [ ] [완료 정의](/ko/prompts/define-done/)를 충족
