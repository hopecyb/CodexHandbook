---
title: 리서치와 학습
description: 출처가 있는 조사, 비교, 학습형 사례 진입점입니다. 검색, 인용, 결론 경계를 중점으로 봅니다.
locale: ko
source_locale: zh-CN
source_revision: '40f2b17'
translation_status: draft
translated_at: '2026-12-22'
verification:
  kind: run-tested
  checkedAt: "2026-11-30"
  environment: "macOS arm64 / Python 3.12.11. 함께 제공되는 로컬 샘플."
  summary: "고정 샘플에서 피드백 20건과 사용자 14명을 번호로 대조. 전체 집단이나 기술적 근본 원인은 추정하지 않음."
  evidence:
    - label: "샘플, 검수 기준, 재실행 방법"
      href: /downloads/feedback-evidence/README.md
assets:
  - path: /downloads/feedback-evidence/feedback-evidence-1.0.0.zip
    purpose: "피드백 20건, 빈 표, 분류 정답, 확인 스크립트"
    license: CC0-1.0
    version: 1.0.0
---

리서치 작업과 일반 “질의응답”의 가장 큰 차이는 이것입니다:

> **답이 필요한 것만이 아니라, 그 답이 어떻게 나왔는지, 믿을 만한지도 알고 싶다.**

## 이 그룹 진입점

- [경쟁 제품 기능 비교표](/ko/cases/use-cases/research-and-learning/competitive-feature-matrix/) — 가상 제품 두 개의 자료와 빈 표를 내려받아 여섯 칸을 채운 뒤, 각 결론을 원문과 대조한다.

<span id="feedback-evidence"></span>

## 사용자 피드백 20건을 문제 표로 정리하기

"업로드가 마지막에 멈춘다"와 "결제가 수동 확인 대기에서 멈춘다"는 둘 다 "멈춘다"인데, 같은 문제일까요? [사용자 피드백 연습 패키지(ZIP) 내려받기](/downloads/feedback-evidence/feedback-evidence-1.0.0.zip). 입력은 `starter/feedback.csv`이며 각 행에 피드백 번호, 사용자 번호, 원문이 있습니다. 출력은 번호를 따라 원문을 찾을 수 있는 문제 표입니다. 자료는 중국어 간체로 되어 있습니다.

<figure class="workshop-illustration">
  <img src="/illustrations/en/feedback-evidence.webp" srcset="/illustrations/en/feedback-evidence-560.webp 560w, /illustrations/en/feedback-evidence.webp 960w" sizes="(max-width: 42rem) calc(100vw - 3rem), 38rem" width="960" height="540" alt="같은 표시가 있는 피드백 쪽지 여러 장은 함께 집혀 있고, 고유한 표시가 있는 쪽지 한 장은 따로 보관되어 있다." loading="lazy" decoding="async">
  <figcaption>한 사람이 여러 건을 쓸 수 있습니다. 한 번만 나온 의견도 남겨 두고 찾을 수 있어야 합니다.</figcaption>
</figure>

```text
starter/issues-template.csv의 헤더에 맞춰 starter/feedback.csv를 my-issues.csv로 정리해 주세요. 구체적인 단계와 현상에 따라 묶고, 피드백 하나는 주 문제 하나에만 넣습니다. 피드백 건수와 그룹 내 고유 사용자 수를 따로 쓰고, 피드백 번호를 모두(공백 구분) 나열하며, 그룹마다 원문 한 문장을 번호와 함께 인용하세요. 한 사람만 제기한 것도 남기고, 확인되지 않은 원인은 확인할 질문으로 바꾸세요. 원래 표의 중국어 간체 열 이름을 그대로 쓰고, 글자체를 바꾸지 말고 그대로 인용하세요. 표 전체의 중복 제거 인원도 보고하세요.
```

**장부 확인법:** F01과 F08은 같은 사람이 업로드 문제를 두 번 보고한 것이라 2건, 1명입니다. F02는 결제 이야기이므로 업로드 문제에 넣지 않습니다. F06은 한 사람만 제기했지만 스크린 리더 사용자가 진입점을 찾을 수 있는지와 관련되므로 "기타"로 덮지 마세요.

`solution/issues.csv`와 대조합니다. 문제 6개에 피드백 20건, 표 전체의 고유 사용자는 14명입니다. U03이 두 그룹에 나오므로 그룹별 인원을 더하면 15가 됩니다. `python3 scripts/check.py my-issues.csv`로 각 번호가 정확히 한 번 쓰였는지, 인용이 글자 그대로 일치하는지 확인하세요. 문제의 심각성은 따로 판단해야 합니다.

## 이 그룹의 초점

- 출처와 인용을 어떻게 요구할지
- “내 생각”을 “내가 찾은 증거”로 바꾸는 방법
- 자료가 뒷받침할 수 있는 범위를 넘지 않도록 결론을 제한하는 방법
