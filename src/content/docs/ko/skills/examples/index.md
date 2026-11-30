---
legacyVerification:
  status: "verified"
  products: "App / CLI / IDE / Cloud"
  basis: "이 페이지는 예제 안내 페이지입니다. 여기에 나열된 글쓰기, 검토, 조사, 자동화 예제는 모두 현재 Codex/Skills로 구현할 수 있는 일반적인 workflow 유형에 해당합니다."
  checkedAt: "2026-07-26"
title: Skill 예제
description: 글쓰기, 검토, 조사, 자동화, 업그레이드 계획, 릴리스 노트, 보안 점검, 번역 동기화 예제 안내.
locale: ko
source_locale: zh-CN
source_revision: 'f706ad4'
translation_status: draft
translated_at: 2026-11-30
---

먼저 자료 상태를 확인한 뒤 예제를 선택하세요. 전체 패키지는 입력, 참고 자료, 검증 스크립트를 제공합니다. 골격 예제는 리소스와 실제 검사를 직접 보완해야 하며, 검증된 워크플로로 바로 취급해서는 안 됩니다.

| 예제 | 자료 상태 | 검사한 범위 |
|---|---|---|
| [글쓰기 Skill](/ko/skills/examples/writing-skill/) | 전체 source-backed-writer 다운로드 패키지 | 구조 회귀 테스트 8개 통과. 사실과 문체는 저자 자체 점검이며 모델 품질은 미측정 |
| [검토 Skill](/ko/skills/examples/review-skill/) | 전체 scoped-review 다운로드 패키지 | 변경 범위 회귀 테스트 7개 통과. 모델 라우팅과 탐지율은 미측정 |
| [조사 Skill](/ko/skills/examples/research-skill/) | 전체 evidence-research 다운로드 패키지 | 출처 및 증거 구조 회귀 테스트 8개 통과. 모델의 조사 품질은 미측정 |
| [자동화 Skill](/ko/skills/examples/automation-skill/) | 전체 quiet-link-monitor 다운로드 패키지 | 상태 테스트 8개 통과. 실제 스케줄 실행과 전달은 미측정 |
| [의존성 업그레이드 계획](/ko/skills/examples/dependency-upgrade-planner/) | dependency-upgrade-planner 소스 자료 패키지 | 읽기 전용 계획 회귀 테스트 8개 통과. 실제 설치와 호환성은 미측정 |
| [릴리스 노트 초안](/ko/skills/examples/release-notes-drafter/) | release-notes-drafter 소스 자료 패키지 | 그룹화 및 경계 회귀 테스트 8개 통과. 문안의 사실과 실제 게시는 미측정 |
| [간단한 보안 점검](/ko/skills/examples/security-review-lite/) | security-review-lite 소스 자료 패키지 | 정적 규칙 회귀 테스트 8개 통과. 완전한 보안 감사가 아니며 탐지율은 미측정 |
| [번역 드리프트 보고서](/ko/skills/examples/doc-translation-sync/) | doc-translation-sync 소스 자료 패키지 | 구조적 드리프트 회귀 테스트 8개 통과. 번역문의 의미적 품질은 미측정 |

관련 페이지: [첫 Skill 만들기](/ko/skills/create-your-first-skill/).

[워크플로 평가 방법](/ko/guide/quality/workflow-evaluation/)으로 트리거, 경계, 형식, 품질, 소요 시간을 각각 기록하세요. 예제 스크립트의 통과가 모델의 전체 성공률을 뜻하지는 않습니다.
