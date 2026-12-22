---
contentType: guide
editorialStatus: review
title: PDF와 문서
description: Codex가 PDF류 문서를 읽고 요약·생성할 때의 범위, 도구, 검증 요점.
locale: ko
source_locale: zh-CN
source_revision: 'e0deba4'
translation_status: draft
translated_at: '2026-12-22'
sidebar:
  order: 30
verification:
  kind: run-tested
  checkedAt: "2026-11-30"
  environment: "macOS arm64, Python 3.12.14, Poppler 26.11.0, pdfplumber 0.11.9."
  summary: "두 합성 샘플의 4쪽 전부를 렌더링해 인용 세 건, 쪽을 넘는 위치, 이미지의 손상 영역을 확인. 다른 PDF나 어떤 클라이언트의 인식률을 시험한 것은 아님."
  evidence:
    - label: "샘플 제작, 쪽별 렌더링과 추출 기록"
      href: /downloads/pdf-change-review/validation/record.md
assets:
  - path: /downloads/pdf-change-review/pdf-change-review-1.0.0.zip
    purpose: "가상의 인계 안내 두 버전, 빈 대조표, 항목별 참고 답안, 실측 자료"
    license: CC0-1.0（原创材料）；OFL-1.1（嵌入字体）
    version: 1.0.0
---

PDF는 규격, 논문, 스캔본, 내보낸 보고서에 자주 씁니다. 순수 텍스트와 달리 PDF는 **구조가 복잡하고, 용량이 크며, diff하기 어려워** 작업 방식을 따로 약속해야 합니다.

PDF를 Codex에 넘길 때 가장 흔한 문제는 구조 이해가 불완전하거나, 준 범위가 너무 큰 것입니다.

## 이 페이지 내용

- Agent가 PDF 내용을 올바르게 「읽게」 하는 법
- [PDF 두 개를 조항별로 대조하기](#pdf-change-review)
- PDF를 생성·수정할 때의 형식·경로 약속
- 검증 시 「파일은 있는데 열리지 않음」을 피하는 법

## 왜 PDF가 특히 틀리기 쉬운가

PDF는 텍스트보다 더 번거롭습니다. 동시에 포함할 수 있기 때문입니다.

- 스캔 이미지
- 다단 조판
- 머리글·바닥글
- 표
- 이미지와 글자 혼재

그래서 “어느 구간을 보고, 어떤 결과가 필요한지”를 분명히 할수록 보통 더 안정적입니다.

## PDF 읽기

### 권장 실천

1. **파일 경로를 명시**: `docs/spec.pdf` 또는 @ 참조(클라이언트 지원에 따름)
2. **무엇을 원하는지 설명**: 요약, 특정 장 대조, 표 데이터 추출
3. **페이지 또는 장**: 긴 문서는 범위를 한정해 컨텍스트를 절약
4. **민감 내용**: 계약, 신분증 스캔 등은 [민감 컨텍스트](/ko/guide/context/sensitive-context/) 흐름

### 제한

- 스캔 PDF는 OCR이 필요할 수 있으며, 결과는 사람이 표본 점검
- 복잡한 판형·다단·각주는 구조를 잃기 쉬움
- 초대형 PDF를 한 작업에 통째로 넣지 말고 구간 처리하거나, 먼저 Markdown 개요로 변환

<span id="pdf-change-review"></span>

## PDF 두 버전에서 실제로 바뀐 조항은?

전시 설치를 앞두고 "전시품 인계 안내"(《展品交接须知》) 두 버전을 받았습니다. 인수 담당자가 알고 싶은 것은 "작업 일정표와 상자 라벨을 바꿔야 하나"이지, 각각 매끄러운 요약 두 편이 아닙니다. [오프라인 연습 패키지](/downloads/pdf-change-review/pdf-change-review-1.0.0.zip)로 세 줄짜리 대조표를 만듭니다. 행사와 자료는 가상이며 중국어 간체입니다.

<figure class="workshop-illustration">
  <img src="/illustrations/en/pdf-change-review.webp" srcset="/illustrations/en/pdf-change-review-560.webp 560w, /illustrations/en/pdf-change-review.webp 960w" sizes="(max-width: 42rem) calc(100vw - 3rem), 38rem" width="960" height="540" alt="교정쇄 두 장이 나란히 있고 표시가 서로 다른 쪽에 있으며, 돋보기 아래에 흐릿한 자국이 있다." loading="lazy" decoding="async">
  <figcaption>먼저 같은 조항을 찾고 문구를 비교합니다. 그림은 연습 원본이 아니므로 판단과 인용은 두 PDF를 기준으로 하세요.</figcaption>
</figure>

1. **버전 확인.** [교정쇄 A(구판)](/downloads/pdf-change-review/input/old.pdf)와 [교정쇄 B(신판)](/downloads/pdf-change-review/input/new.pdf)를 나란히 엽니다. 각각 2쪽입니다. [빈 대조표](/downloads/pdf-change-review/starter/review.md)를 복사해 제1~3조만 확인하고, 판 표시나 바닥글은 조항으로 치지 않습니다.
2. **쪽이 아니라 조 번호로 찾기.** 구판의 쪽 번호와 원문을 적은 뒤 신판에서 같은 조를 찾습니다. 구판 1쪽의 문장이 사라졌다면 먼저 신판 2쪽을 넘겨 보세요. 원문이 한 글자도 안 바뀌었다면 바뀐 것은 쪽 참조이지 인수 방식이 아닙니다.
3. **지면으로 돌아가기.** 신판 2쪽의 "第三条　签收"(제3조 수령 확인)를 확대합니다. 제목은 선택되지만 본문은 이미지입니다. 또렷한 글자만 옮기고 손상된 곳에는 대괄호를 씁니다. 추출 도구가 읽지 못했다고 삭제된 것이 아니며, 구판의 숫자가 신판을 대신해 답할 수도 없습니다.

```text
input/old.pdf와 input/new.pdf를 대조해 제 대조표만 작성하고 원본은 고치지 마세요.
항목마다 구판 쪽 번호+원문, 신판 쪽 번호+원문, 판단(내용 변경/쪽만 이동/확인 필요), 영향을 쓰세요.
먼저 조 번호로 대응하는 곳을 찾고 실제 지면을 보세요. 알아볼 수 없는 곳은 빈틈을 표시하고 어떤 자료가 더 필요한지 설명하세요.
인수 담당자에게 두 문장으로 알려 주세요. 지금 무엇을 바꾸고, 무엇은 확인을 기다려야 하는지.
```

**검수:** "판단" 열을 가리고도 다른 독자가 두 쪽 번호만으로 독립적으로 확인할 수 있나요? 제1조는 날짜는 바뀌고 시각은 그대로임을 짚을 수 있어야 하고, 제2조는 같은 원문이 있는 두 곳을 모두 찾아야 하며, 제3조는 어느 필드가 빠졌고 누구에게 선명한 원본을 요청할지 말해야 합니다. 다 쓴 뒤 [항목별 참고 답안](/downloads/pdf-change-review/solution/review.md)과 [4쪽 실측 기록](/downloads/pdf-change-review/validation/record.md)을 보세요. 이 표는 지면에서 입증되는 차이만 답하며 실제 계약의 효력은 판단하지 않습니다.

## 흔한 오해

### 1. PDF 전체를 넣어도 핵심을 안정적으로 뽑아 주나?

PDF가 길고, 구조가 복잡하고, 스캔 페이지가 섞이면 더 안정적인 방법은 여전히:

- 범위 지정
- 작업 지정
- 구간 처리

### 2. 스캔 PDF와 일반 텍스트 PDF는 많이 다름

스캔본은 보통 OCR에 먼저 의존하며, OCR이 틀리면 뒤 요약·추출·판단도 함께 빗나갈 수 있습니다.

### 3. PDF 파일을 하나 만들었다고 완료인가?

다음도 확인해야 합니다.

- 열 수 있는지
- 글자가 깨지지 않았는지
- 페이지 수·목차·표가 맞는지
- 한글 글꼴이 정말 임베드됐는지

## PDF 생성·갱신

| 방식 | 적합 |
|---|---|
| Markdown/LaTeX에서 컴파일 | 기술 문서, 보고서(재현 가능) |
| HTML 인쇄 | 단순 판형 |
| 라이브러리 생성(예: reportlab) | 프로그램식 영수증, 라벨 |

prompt에 분명히:

- 출력 경로와 파일명
- 페이지 크기, 언어, 글꼴 요구(한글 PDF는 글꼴 임베드에 특히 주의)
- Git에 커밋할지(큰 바이너리는 보통 artifact 또는 release)

## 바로 쓸 수 있는 표현

이렇게 요청하세요.

```text
`docs/spec.pdf` 의 12–18페이지만 읽고, 그 안의 검증 기준을 추출하세요.
문서 전체를 요약하지 마세요.
OCR이나 판형 인식이 불확실하면 명시하세요.
```

## 저장소 전략과의 관계

- 큰 바이너리 PDF는 **Git LFS** 또는 저장소 밖
- diff가 읽히지 않으면 검증은 **파일 열기** + [산출물 검증](/ko/guide/quality/verify-artifacts/) 대조
- 생성물 목록은 [생성물 검증](/ko/guide/files-and-artifacts/generated-artifacts/)

## 흔한 실수

- 「PDF에서 글자 하나 고쳐」라고 하면서 편집 가능 원본(`.md` / `.tex`)을 주지 않음
- 기밀 PDF를 공개 저장소에 넣고 Cloud로 처리
- 열어 검증하지 않고 「파일 존재」만 봄

## 검증 체크리스트

- [ ] 목표 리더/인쇄 환경에서 PDF가 열림
- [ ] 페이지 수·목차·핵심 표가 기대와 일치
- [ ] 저장소 용량과 LFS 정책이 팀 규범에 맞음

PDF를 다룰 때는 범위가 분명할수록 안정적입니다. PDF를 생성한 뒤에도 파일 유무만 보지 말고, 정상 열림과 내용이 진짜 맞는지 확인하세요.
