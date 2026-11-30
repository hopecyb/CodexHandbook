---
legacyVerification:
  status: "verified"
  products: "조직용 / 팀 기능(요금제에 따라 다름)"
  basis: "OpenAI의 현재 도움말 센터와 Plugin/앱 문서는 팀에서 Codex/ChatGPT를 도입하려면 역할별 접근, Plugin 활성화, 작업 승인, 데이터 경계, 감사 책임 등의 거버넌스 기능이 필요하다고 지속적으로 강조합니다. 이 페이지는 팀과 기업 장의 안내 페이지로서 거버넌스 모델과 읽는 순서에 초점을 맞추며 특정 관리 화면 경로에 종속되지 않습니다."
  checkedAt: "2026-07-26"
title: 팀과 기업
description: 도입, 표준, 관리, 보안 거버넌스로 통제력을 유지하며 Codex 사용을 확장합니다.
sidebar:
  order: 70
locale: ko
source_locale: zh-CN
source_revision: '62b8606'
translation_status: draft
translated_at: 2026-11-30
---

**팀과 기업** 장은 엔지니어링 책임자, 플랫폼 팀, 보안 팀을 대상으로 합니다. 개인이 사용할 수 있는 Codex를 팀이 관리·감사하고 회고할 수 있는 시스템으로 발전시키는 데 중점을 둡니다. [학습 경로 · 팀](/ko/guide/learning-paths/team/)과 함께 읽을 때 이 장은 거버넌스와 실제 도입에 더 초점을 맞춥니다.

아직 개인 용도로 사용하거나 기본 사용법을 익히는 중이라면 이 장은 나중에 읽어도 됩니다. 여기서는 주로 여러 사람이 함께 사용할 때 경계, 절차, 책임을 어떻게 정리할지 다룹니다.

주로 다음 질문을 다룹니다.

- 누가 사용할 수 있는가
- 어느 범위까지 작업할 수 있는가
- 문제가 생기면 어떻게 추적하는가
- 고위험 확장을 어떻게 승인하는가

![일러스트: 팀과 여러 Agent가 공유 규칙을 중심으로 협업하고 주변에는 가드레일이 있으며 사람이 검토대에서 서명으로 확인합니다](/illustrations/ko/team-guardrails.webp)

## 이 장의 내용

- [공유 지침과 Skill 유지 관리](/ko/guide/team-enterprise/shared-instructions-maintenance/): 검토, 버전, 폐기 및 회수, 분기별 점검.
- [비용과 사용량 가드레일](/ko/guide/team-enterprise/cost-and-usage-guardrails/): 작업 예산, 중단 조건, 팀 주간 보고서.

- 소규모 팀 시범 도입에서 조직 확산까지의 경로
- 보안, 규정 준수, 확장(Plugin/MCP) 위험
- 이 핸드북의 다른 장과의 상호 참조

## 대상 독자

| 역할 | 먼저 읽을 페이지 |
|---|---|
| EM / 책임자 | [위협 모델](/ko/guide/team-enterprise/security/threat-model/) · [허용되는 사용](/ko/guide/team-enterprise/governance/acceptable-use/) |
| 플랫폼 엔지니어링 | [팀 규칙](/ko/guide/customization/rules/team-rules/) · [Hooks](/ko/skills/hooks/hooks-overview/) |
| 보안 | [Plugin과 MCP 위험](/ko/guide/team-enterprise/security/plugin-and-mcp-risk/) · [프롬프트 인젝션](/ko/guide/team-enterprise/security/prompt-injection/) |

## 거버넌스 모델(개념)

```text
정책(조직 관리, AUP)
    ↓
표준(AGENTS.md, 승인된 확장 목록)
    ↓
실행(규칙, 샌드박스, Hooks, CI)
    ↓
관측(감사, 지표, 회고)
```

## 이 장의 탐색 안내(시작)

| 주제 | 페이지 |
|---|---|
| 보안 | [위협 모델](/ko/guide/team-enterprise/security/threat-model/) · [Plugin/MCP 위험](/ko/guide/team-enterprise/security/plugin-and-mcp-risk/) · [프롬프트 인젝션](/ko/guide/team-enterprise/security/prompt-injection/) |
| 거버넌스 | [허용되는 사용 정책](/ko/guide/team-enterprise/governance/acceptable-use/) |

로드맵에서는 adoption, administration, deployment-patterns 등의 세부 항목을 보완할 예정입니다. [chapter-outline](https://github.com/hopecyb/CodexHandbook/blob/main/docs/planning/chapter-outline.md)(저장소 계획 문서)을 참고하세요.

## 개인화 설정과의 관계

- [AGENTS.md 우선순위](/ko/guide/customization/agents-md/scope-and-precedence/)의 조직 관리 계층
- [팀 규칙 정책](/ko/guide/customization/rules/team-rules/)

## 흔한 실수

- 좌석만 구매하고 교육과 표준은 마련하지 않음
- 개인의 완화된 샌드박스 설정을 조직 기본값으로 사용
- 목록 없이 모든 커뮤니티 Plugin을 승인

## 완료 확인 목록

- [ ] 서면 AUP 또는 동등한 정책이 있다
- [ ] 고위험 확장의 승인 절차가 있다
- [ ] 사고 대응 연락 담당자가 명확하다(보안/플랫폼)

## 흔한 오해

### 1. 지금 혼자 사용하는데도 이 장을 읽어야 하나요?

지금 당장 깊이 읽을 필요는 없습니다.  
다만 Codex가 개인 도구에서 팀 시스템으로 바뀌면 해결해야 할 문제가 프롬프트 작성법에만 머물지 않는다는 점은 알아 두세요.

### 2. 왜 여기서는 감사, 거버넌스, 정책을 계속 이야기하나요?

팀 환경에서 더 큰 위험은 여러 사람이 오랫동안 함께 사용하면서 경계가 점점 모호해지는 것입니다.

### 3. 처음에 개념만 잡고 싶다면 무엇부터 읽어야 하나요?

먼저 다음을 읽어도 좋습니다.

- [Plugin과 MCP 위험](/ko/guide/team-enterprise/security/plugin-and-mcp-risk/)
- [허용되는 사용 정책](/ko/guide/team-enterprise/governance/acceptable-use/)

지금은 개인 사용을 시작하는 데 주로 관심이 있다면 이 장은 뒤로 미뤄도 됩니다. 팀 도입, 권한 관리, 위험 통제를 시작할 때 다시 돌아오세요.
