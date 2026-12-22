---
title: 검토와 함께 문서 사이트 리팩터
description: "Astro/Starlight 문서 사이트를 작은 단위로 개편합니다. 중국어 한 페이지와 번역 두 개로 만료 표시, 본문 수정, 공유 다운로드 검증을 연습합니다."
locale: ko
source_locale: zh-CN
source_revision: '6873734'
translation_status: draft
translated_at: '2026-12-22'
verification:
  kind: run-tested
  checkedAt: "2026-11-30"
  environment: "Darwin arm64, Python 3.12.11 표준 라이브러리."
  summary: "번역 어긋남 연습만 실행. 나쁜 예는 종료 코드 1, 페이지별 검토 후 0. 회귀 테스트 3개 통과. 문서 사이트 빌드 단계는 예시이며 독립 번역 검토나 클라이언트 실측은 하지 않음."
  evidence:
    - label: "오프라인 검사 명령, 예상 실패, 실제 결과"
      href: /downloads/translation-drift/validation/run.md
assets:
  - path: /downloads/translation-drift/translation-drift-1.0.0.zip
    purpose: "중국어 한 페이지, 일부러 틀린 번역 두 개, 오프라인 검사 스크립트, 페이지별 검토 참고"
    license: CC0-1.0
    version: 1.0.0
caseCategory: development
directoryOrder: 75
contentType: case
---

이 사례는 **콘텐츠 엔지니어링** 작업을 보여 줍니다: 여러 Markdown 파일, 사이드바 설정, 빌드 검증. 기술 스택은 이 핸드북과 비슷하지만, 시나리오는 임의의 정적 사이트로 옮길 수 있습니다.

번역 업데이트만 연습하려면 [한 페이지 두 번역 오프라인 실습](#translation-drift)으로 바로 가세요. 문서 사이트를 먼저 만들 필요는 없습니다.

## 메타데이터

| 항목 | 값 |
|---|---|
| 영역 | 콘텐츠 창작 / 문서 엔지니어링 |
| 진입점 | CLI 또는 IDE |
| 위험 | 중간(대량 링크와 내비게이션) |
| 소요 시간 | 1～3시간(규모에 따라) |

템플릿 설명: [사례 템플릿](/ko/cases/use-cases/case-study-template/)

## 배경

문서 사이트에 장을 추가한 뒤 필요한 일:

1. `astro.config` 사이드바 slug 갱신
2. 본문 상대 링크 수정
3. `npm run build` 오류 제로

사람은 slug를 놓치기 쉽습니다. Agent가 **체크리스트대로 실행 + 빌드 검증**하기에 적합합니다.

## 준비

- [ ] 깨끗한 git 브랜치
- [ ] 로컬에서 `npm run build`가 통과
- [ ] 새 페이지 경로와 목표 sidebar 위치를 나열

## 작업 prompt(예시)

```text
목표: 12-reference에 environment-variables.md를 추가하고 사이드바와 index 링크에 연결하세요.
제약: src/content/docs 와 astro.config.mjs 만 수정하세요. 의존성을 업그레이드하지 마세요.
완료 기준: npm run build 성공; 죽은 링크 없음.
단계: 먼저 config를 고치고, 이어서 md를 쓰고, 마지막에 12-reference/index.md를 갱신하세요.
```

## 실행 포인트

- **먼저 config, 그다음 콘텐츠**: build의 missing slug를 피함
- 배치당 3～5개 파일을 커밋해 review하기 쉽게
- [탐색—계획—실행—검증](/ko/cases/workflows/explore-plan-execute-verify/) 사용

## 검사

- [ ] 사이드바 각 항목 slug에 대응 파일이 있음
- [ ] 사이트 내 링크가 상대 경로 규약을 따름
- [ ] build 로그에 Starlight 경고 없음(팀이 경고 제로를 요구하는 경우)

<a id="translation-drift"></a>

## 중국어 원문을 고쳤는데, 다른 언어가 옛 절차를 가르치지 않게 하려면?

중국어 장바구니 강의안에서 "원본을 수정"이 "먼저 복사하고 사본만 수정"으로 바뀌었고, 내려받는 점검표도 v2가 되었습니다. 영어 독자는 여전히 원본을 망가뜨리고, 일본어 독자는 마지막 단계에서 없는 점검표를 누릅니다. 두 페이지 모두 빌드는 됩니다. 번역에 `reviewed`라고 되어 있어도 지난번에 누군가 봤다는 뜻일 뿐입니다.

<figure class="workshop-illustration">
  <img src="/illustrations/en/translation-drift.webp" srcset="/illustrations/en/translation-drift-560.webp 560w, /illustrations/en/translation-drift.webp 960w" sizes="(max-width: 42rem) calc(100vw - 3rem), 38rem" width="960" height="540" alt="서로 다른 표시가 있는 카드 세 장이 원문 폴더와 다운로드 쟁반에 선으로 연결되어 있고, 돋보기가 연결 부분을 확인하고 있다." loading="lazy" decoding="async">
  <figcaption>버전 표시는 확인하라는 신호일 뿐입니다. 독자가 어떤 파일을 고치고 어디서 내려받는지는 본문을 따라 확인해야 합니다.</figcaption>
</figure>

[한 페이지 두 번역 오프라인 연습(ZIP, v1.0.0) 내려받기](/downloads/translation-drift/translation-drift-1.0.0.zip). 압축을 풀고 `drift.py`가 있는 디렉터리에서 터미널을 여세요. Python 3.10+만 있으면 되고 약 20~30분 걸립니다. 아래 명령을 하나씩 실행하며, Windows에서는 `python3`를 `py -3`으로 바꿀 수 있습니다. 연습의 페이지는 중국어, 영어, 일본어입니다.

```sh
python3 drift.py init
python3 drift.py check
python3 drift.py mark-stale
```

첫 번째는 새 `work/`만 만들고 입력 원본은 보존합니다. 두 번째는 종료 코드 **1**이 나와야 합니다. 영어는 `EDIT_TARGET`, 일본어는 `DOWNLOAD`, 둘 다 `REVIEW`를 보고합니다. `input/zh-before.md.txt`와 `work/zh.md`를 비교해 "수정 대상이 바뀜"과 "점검표가 바뀜"을 구분하세요. 세 번째는 만료된 번역 두 개를 `stale`로 표시하고 **이전 `source_revision`은 유지**합니다. 라벨을 바꾸는 것은 번역을 고치는 것이 아닙니다.

| 어느 페이지 | 사본에서 이것만 수정 | 검토 동작 |
|---|---|---|
| `work/en.md` | 2단계의 `starter/cart.js` → `work/cart.js` | 번역을 읽어 보세요. 먼저 복사한 뒤 사본만 고치라는 내용인가요? "만"을 빠뜨리지 말고 원본을 수정 대상으로 쓰지 마세요. |
| `work/ja.md` | 다운로드 대상 `/ja/downloads/cart-check-v2.txt` → `/downloads/cart-check-v2.txt` | 공유 파일에는 언어 접두어를 붙이지 않습니다. `work/public/downloads/cart-check-v2.txt`를 열어 새 점검표가 맞는지 확인하세요. |

먼저 영어를 고치고 `python3 drift.py check`를 실행합니다. 대상 오류는 사라지지만 `stale`은 남아야 합니다. 문장별로 대조한 뒤 한 번에 한 언어만 확인하세요. 날짜는 실제 검토일로 바꿉니다.

```sh
python3 drift.py review en --date 2026-11-30
python3 drift.py check
# 이때 비로소 일본어를 고치고 점검표를 열어 검토한다.
python3 drift.py review ja --date 2026-11-30
python3 drift.py check
```

중간에는 `en: OK`, 일본어는 아직 빨간색이며 종료 코드 **1**, 마지막에야 `en: OK`, `ja: OK`로 **0**이 됩니다. 검토할 때마다 `source_revision`, `translation_status`, `reviewed_at`이 갱신됩니다. 빨강·초록 출력과 본문 차이 두 곳을 저장하세요. 고치지 않고 `review`를 실행하면 실패하며, 버전 번호를 일괄 갱신해 빨간 표시를 없애서도 안 됩니다.

**초록불이 번역을 대신 읽게 하지 마세요.** 영어의 "only"를 "never"로 바꿔도 경로는 그대로라 검사기가 통과할 수 있습니다. 검사기는 이 연습의 경로, 링크, 검토 기록만 확인합니다. 패키지의 `reference/`에 참고 결과 두 개가 있고, `python3 test_drift.py`는 임시 디렉터리에서 따로 재현하며 사본을 건드리지 않습니다. 내 사이트로 가져갈 것은 "영향받는 페이지 나열 → 만료 표시 → 본문 수정과 사람 검토 → 언어별 확인"이지, 연습 스크립트로 전체 번역에 도장을 찍는 것이 아닙니다.

## 실패 복구

| 문제 | 처리 |
|---|---|
| Sidebar slug 오류 | astro 문서에 맞춰 slug를 고치거나 md를 보완 |
| 죽은 링크 | 목표 경로를 `grep`; 링크를 고치거나 페이지를 보완 |
| 빌드 OOM | 배치로 수정; 로컬 Node 메모리 증가 |

## 회고

- 같은 「새 장+사이드바」가 세 번째면 Skill로 정리
- ROADMAP에서 완료 항목을 체크해 문서와 계획이 어긋나지 않게

## 참고 출처
- 이 저장소의 실제 M2 문서 반복 흐름
