---
prev: false
next:
  link: /ko/prompts/basics/
  label: 프롬프트 기본
title: 프롬프트
description: 작업, 배경, 입력, 제약, 완료 기준을 명확히 전달하는 방법을 배웁니다.
locale: ko
source_locale: zh-CN
source_revision: '7cf021d'
translation_status: reviewed
translated_at: 2026-09-20
reviewed_at: "2026-11-30"
---

프롬프트 장은 Codex가 목표, 맥락, 범위와 완료 기준을 이해하도록 작업을 설명하는 방법을 다룹니다. 실행 중 불확실성을 드러내고 필요한 확인을 요청하며 검토할 수 있는 결과를 받는 방법도 포함합니다.

![일러스트: 목표, 맥락, 제약, 완료 기준 네 조각이 맞물려 완성된 작업 카드가 되어 에이전트에게 전달된다](/illustrations/ko/task-brief.webp)

## 권장 순서

1. [프롬프트 기초](/ko/prompts/basics/)
2. [바로 실행할 때와 먼저 계획할 때](/ko/prompts/ask-for-a-plan/)
3. [작업 구조](/ko/prompts/task-anatomy/)
4. [목표와 컨텍스트](/ko/prompts/goals-and-context/)
5. [제약과 경계](/ko/prompts/constraints-and-boundaries/)
6. [완료 기준 정의](/ko/prompts/define-done/)
7. [이미지 프롬프트](/ko/prompts/prompting-with-images/)
8. [장시간 작업 프롬프트](/ko/prompts/long-running-tasks/)
9. [프롬프트 디버깅](/ko/prompts/prompt-debugging/)
10. [안티패턴](/ko/prompts/anti-patterns/)
11. [프롬프트 템플릿](/ko/prompts/templates/)으로 자주 쓰는 작업 처리하기

## 고정 입력으로 비교하기

[세 작업의 프롬프트 비교](/ko/prompts/comparison-lab/)는 주간 보고서, 기사, 버그 수정에 대해 동일한 입력과 채점 기준으로 A/B를 비교합니다. 과제마다 두 가지 안을 각각 두 번씩, 총 12회 실행했습니다. [소요 시간](/downloads/prompt-comparison-results/runs.json)과 [항목별 검토 결과](/downloads/prompt-comparison-results/review.md)를 볼 수 있습니다. 표본이 작고 블라인드 평가가 아니므로 어느 프롬프트가 일반적으로 더 빠르거나 낫다고 단정할 수 없습니다.

## 재사용할 수 있는 자료

- [프롬프트 템플릿 모음](/ko/prompts/templates/): 작업 유형을 고른 뒤 변수를 바꿉니다.
- [작업 구조 점검표](/ko/prompts/task-anatomy/): 목표, 배경, 입력, 제약, 완료 기준이 모두 있는지 확인합니다.
- [프롬프트 문제 해결 방법](/ko/prompts/prompt-debugging/): 결과가 불안정하면 원인이 목표, 맥락, 범위 중 어디에 있는지 찾습니다.
