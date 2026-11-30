---
caseCategory: office
directoryOrder: 80
title: 먼저 미리 보고 어지러운 문서 일괄 정리하기
description: 문서마다 이름, 형식, 필드가 제각각일 때 원본을 잃지 않고 정리하는 방법을 다룹니다.
contentType: case
audiences: [creator, beginner]
casePreparation: repository
level: beginner
estimatedMinutes: 40
outputs: [markdown, csv]
editorialStatus: review
verification:
  kind: run-tested
  checkedAt: "2026-11-30"
  summary: 표준 라이브러리 참고 구현, 독립 검증, 설계된 실패 표본을 실제 실행했습니다. 독자 실습, 두 번째 사람의 검토, 브라우저 시각 검수는 아직 거치지 않았습니다.
  environment: Darwin arm64 / Python 3.12.11; 오프라인 표준 라이브러리를 사용하며 특정 Codex 클라이언트에 의존하지 않음.
  evidence:
    - label: 이 페이지의 실행 요약과 자료 내 기록
      href: /cases/batch-clean-documents/#verification
assets:
  - path: /downloads/batch-clean-documents/batch-clean-documents-1.0.0.zip
    purpose: 합성된 어지러운 문서, 미리보기 및 실행 취소 스크립트, 참고 결과와 실패 표본
    license: CC0-1.0
    version: 1.0.0
locale: ko
source_locale: zh-CN
source_revision: '03b75ef'
translation_status: draft
translated_at: 2026-11-30
---

이 페이지는 문서마다 이름, 형식, 필드가 제각각일 때 원본을 잃지 않고 정리하는 방법을 다룹니다. 읽고 나면 미리보기를 먼저 검토한 뒤 합성 일반 텍스트 문서 세 개를 표준화된 사본과 필드 표로 정리하고, 이번에 생성한 결과를 되돌릴 수 있습니다.

Codex에 로컬 자료를 제공할 수 있어야 합니다. 읽기와 수동 대조에는 프로그래밍이 필요 없지만 패키지의 참고 스크립트를 실행하려면 Python 3.10+가 필요합니다. 예상 소요 시간은 편집상 추정이며 독자를 대상으로 측정하지 않았습니다.

![어지러운 문서가 미리보기 관문을 통과한 뒤 정돈된 사본으로 만들어지고 원본은 별도 트레이에 남는 모습](/illustrations/ko/b-document-preview-gate.webp)

## “파일 정리” 연습과의 차이

[파일 정리 중 이름이 겹치면 어떻게 할까요](/ko/guide/context/file-and-folder-context/#organize-files)는 디렉터리 컨텍스트와 이름 중복 처리를 연습합니다. 이번에는 파일 더미를 옮기는 대신 **파일 내부**의 필드 별칭, 날짜 형식, 본문 구조를 정리하고 출처를 추적할 수 있는 필드 표도 출력합니다.

범위는 UTF-8 일반 텍스트 세 개이며 Word 스타일, PDF 레이아웃, 스캔 인식은 포함하지 않습니다. 파일명 표준화는 납품물의 일부일 뿐이며 원본 txt는 항상 보존합니다.

## 최소 예시와 자료

`零散记录 甲.txt`의 `日期：2026/06/03`, `主题：选题会`를 정리해 `documents/2026-06-03_DOC-01.md`를 만들고 필드 표에 `DOC-01,2026-06-03,选题会,角色甲`를 기록합니다. 본문은 앞뒤 공백만 제거하고 “초안 두 편 확인”이라는 내용은 다듬지 않습니다.

저장소 자료 디렉터리는 `examples/complete-workflows/creator/batch-clean-documents/`입니다. 모든 인명은 합성 역할명이며 자료는 CC0 1.0을 따릅니다. [전체 연습 패키지 v1.0.0 다운로드(ZIP)](/downloads/batch-clean-documents/batch-clean-documents-1.0.0.zip)를 다운로드하거나 [README](/downloads/batch-clean-documents/README.md)만 확인하세요.

| 자료 | 내용 |
|---|---|
| `brief.md`, `input/rules.md` | 수정 범위, 필드 별칭, 날짜와 명명 규칙 |
| `input/*.txt` | 이름과 콜론 표기가 다른 합성 문서 세 개 |
| `prompts/` | 먼저 읽기, 미리보기와 실행, 마지막 대조 |
| `solution/clean.py`, `solution/preview.json`, `solution/reference/` | 표준 라이브러리 참고 도구, 미리보기, 납품 사본 |
| `validation/` | 독립 기댓값, 입력 해시, 실패/복구 시험과 기록 |

## 1. 실행 전에 반드시 미리보기

```text
brief.md, input/rules.md와 txt 세 개를 읽고 solution은 보지 마세요.
원본 이름, 대상 이름, 번호, 날짜, 제목, 담당자, 본문 처리 결정을 나열하세요.
날짜는 YYYY-MM-DD로 통일하고 ID/编号, 主题/标题, 内容/正文은 규칙에 따라 대응시키세요.
먼저 preview.json만 출력하고 최종 문서는 쓰지 않은 채 매핑 세 건을 제가 대조할 때까지 기다리세요.
필드 누락, 중복 ID, 알 수 없는 필드, 유효하지 않은 날짜가 있으면 추측하지 말고 멈추세요.
원본은 건드리지 말고 결과는 새로 만드는 my-output/에만 쓰세요.
```

대상 이름과 날짜를 한 건씩 사람이 확인하고 본문이 실수로 삭제·변경되지 않았는지도 보세요. 미리보기는 단순히 “파일 3개 처리 예정”이라는 개수 표시가 아닙니다. 패키지의 `prompts/02-produce.md`는 이 지점에서 멈춰 확인받도록 요구하며, 한 지시로 미리보기와 실행을 자동 연결하지 않습니다.

참고 도구의 미리보기 명령은 다음과 같습니다. 자료 디렉터리에서 실행하며 Python 3.10+가 필요합니다.

```sh
python3 solution/clean.py preview --plan preview.json
```

최종 문서는 생성하지 않습니다. 미리보기에는 원본 파일의 SHA-256(바이트 변경 여부를 검사하는 지문)과 전체 필드가 포함됩니다. 같은 이름의 미리보기가 있으면 덮어쓰기를 거부하므로 재검토 후 새 이름을 선택하세요.

## 2. 확인 후 사본과 필드 표 생성

미리보기를 확인한 다음 별도로 실행하세요.

```sh
python3 solution/clean.py apply --plan preview.json --output my-output
python3 validation/check.py --output my-output
```

납품물에는 `documents/*.md` 세 개, `fields.csv`, `execution.json`이 포함됩니다. 도구는 원본을 다시 읽고 전체 미리보기를 현재 내용과 비교합니다. 입력이 바뀌었거나 미리보기를 수동 수정했다면 중단합니다. 출력 디렉터리는 존재하지 않아야 하며 기존 디렉터리를 덮어쓰거나 자동으로 접미사를 붙이지 않습니다.

독립 검증기는 정리 함수를 호출하지 않고 고정 기댓값 세 묶음으로 이름, 본문, 필드, 원본 해시를 검사합니다. 사람이 문서 세 개를 다시 열어 번호, 날짜, 담당자가 원본과 일대일로 대응하는지 확인하세요. 파일 수가 맞는다고 내용까지 맞는 것은 아닙니다.

## 3. 잘못된 예시와 수정

**설계된 반례**: “모든 문서를 한 형식으로 바꾸고, 이름이 겹치면 덮어쓰고, 담당자가 없으면 하나 채워 줘.” 이는 같은 이름과 같은 내용을 혼동하고 기록을 지어내게 합니다.

수정: “필드가 없으면 문제를 나열하고 인명을 채우지 마세요. 매핑 세 건을 먼저 검토하고 새 디렉터리가 이미 있으면 중단하세요. 원본을 보존하고 사본에서 구조를 통일하세요.” 부정 시험은 만료된 미리보기, 변경된 미리보기, 중복 실행, 편집 후 되돌리기를 실제로 다뤘습니다. 모델 대화 실록이 아닙니다.

## 4. 이후 수정 내용을 잃지 않고 되돌리기

이번에 생성한 결과 중 변경되지 않은 것만 되돌립니다.

```sh
python3 solution/clean.py rollback --output my-output
```

되돌리기는 **이번 산출물 디렉터리 전체**를 삭제하며 원본은 그대로 둡니다. 실행 전에 납품물이 여전히 필요한지 확인하고 필요하면 사본을 따로 저장하세요. 도구는 실행 명세, 파일 해시, 추가 파일/디렉터리를 대조합니다. 결과가 편집되었거나 원본이 바뀌었거나 디렉터리에 파일이 추가되면 삭제를 거부하고, 사람이 확인하도록 현 상태를 보존하며 강제로 정리하지 않습니다.

| 현상 | 다음 단계 |
|---|---|
| 입력이 바뀌어 미리보기가 만료됨 | diff를 읽고 새 미리보기 이름으로 다시 생성해 확인 |
| 출력이 이미 존재함 | 이전 디렉터리를 보존하고 새 빈 대상 경로 사용 |
| 필드 누락 또는 중복 ID | 원자료로 돌아가 확인하고 검증기를 바꿔 우회하지 않기 |
| 되돌리기 거부 | 실행 명세와 후속 변경을 확인하고 보존할 내용을 따로 저장한 뒤 사람이 결정 |

- [ ] 개수만이 아니라 미리보기 세 건을 사람이 확인했다.
- [ ] 문서 세 개와 필드 표가 항목별로 대응하며 본문을 재작성하지 않았다.
- [ ] 입력 해시가 바뀌지 않았고 실행 명세로 출처를 추적할 수 있다.
- [ ] 임시 사본에서 거부와 되돌리기를 시험했고 최종 납품 디렉터리는 남겨 두었다.

이어서 [결과 검증](/ko/guide/quality/)을 읽으세요. 이 예시의 복구는 “원본을 바꾸지 않는다”는 데서 나오며, 이미 덮어쓴 임의의 파일까지 복원할 수 있다는 약속이 아닙니다.

<a id="verification"></a>

## 실행 기록과 범위

2026-11-30에 저자는 Darwin arm64 / Python 3.12.11에서 참고 구현, `python3 validation/check.py`, `python3 validation/test_failures.py`를 실행했으며 모두 종료 코드 0이었습니다. 독립 대조 출력은 다음과 같습니다.

```text
CHECK PASS: 3 names, bodies, fields; input hashes unchanged
```

실패 표본의 검증 또는 실행 하위 명령은 예상대로 종료 코드 1을 반환했고, 시험 스크립트는 거부를 확인한 뒤 종료 코드 0을 반환했습니다. 전체 명령, 원문 출력, 종료 코드는 자료의 `validation/record.md`에 있습니다. 입력 SHA-256은 `validation/input-manifest.json`을 참고하세요.

사이트 빌드, 실제 클라이언트 작업, 독자 소요 시간 측정은 수행하지 않았습니다. 차트의 시각적 표현, 자연어 판단, 삽화는 사람의 검수를 기다립니다. 스크립트 통과는 이 연습의 고정 자료와 정해진 구조에만 적용됩니다.
