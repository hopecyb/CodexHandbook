---
title: Automations와 Scheduled tasks
description: ChatGPT에서 시간 또는 지원되는 App 이벤트에 따라 검증을 마친 작업을 실행합니다.
locale: ko
source_locale: zh-CN
source_revision: 'f31f352'
translation_status: draft
translated_at: '2026-12-22'
legacyVerification:
  status: verified
  products: ChatGPT Web / 데스크톱 App; CLI와 IDE는 준비와 테스트에만 사용하며 관리 화면은 제공하지 않음
  checkedAt: '2026-11-19'
---

Automations는 시간에 따라 실행할 수 있고, 자격이 되는 계정에서는 지원되는 App 이벤트로 트리거할 수도 있습니다. 정기 보고, 지속적인 후속 확인, 범위가 정해진 이벤트 흐름에 적합합니다. 그래도 임의의 webhook이나 범용 CI 자동화와 같은 것은 아닙니다.

![일러스트: 큰 시계와 달력 아래에서 도는 순환 컨베이어. 검증된 작업 카드가 일정대로 실행되어 보고서를 내고, 사람 검토자가 확인해 승인하며 언제든 일시 정지할 수 있다](/illustrations/ko/automations-schedule.webp)

## 먼저 적합성 판단하기

| 적합한 경우 | 적합하지 않은 경우 |
|---|---|
| 입력 출처가 안정적이고 결과를 검토할 수 있음 | 매번 문제를 새로 정의해야 함 |
| 시간/간격 기반, 또는 지원되는 App의 이벤트 | 임의의 사용자 지정 webhook, 지원되지 않는 저장소 이벤트 |
| 읽기 전용 검사, 요약, 초안 작성 | 사람의 감독 없이 기본 브랜치를 병합하거나 대량 삭제 |
| “변화 없음”과 중단 조건이 명확함 | 실패 후 무한 재시도 |

## 현재 관리 위치

- ChatGPT Web, 모바일, 데스크톱 App에서 현재 제공되는 진입점으로 만들고 관리합니다. 구체적인 진입점은 계정, 요금제, 배포 진행 상황에 따라 다릅니다.
- Codex CLI와 IDE 확장에는 Scheduled 관리 화면이 없습니다. 프롬프트, Skill, 스크립트를 먼저 테스트하는 데 적합합니다.
- 데스크톱 App에서는 작업이 로컬 프로젝트나 격리된 worktree를 사용할 수 있지만, 컴퓨터가 켜져 있고 App이 실행 중이며 프로젝트가 디스크에 남아 있어야 합니다.
- Web 예약 작업은 업로드한 컨텍스트, 연결된 도구, Skills, Plugins를 사용할 수 있지만 로컬 폴더에 직접 접근하지는 못합니다.

## 세 가지 트리거 경계

| 유형 | 예시 | 적합한 진입점 |
|---|---|---|
| 시간 트리거 | 매주 월요일 보고서 생성 | Scheduled task |
| 지원되는 App 이벤트 | GitHub PR review, comment, commit update, merge. Gmail/Slack 등 이미 지원되는 이벤트 | Automation / Team Task. 현재 커넥터 메뉴를 기준으로 함 |
| 임의의 저장소/시스템 이벤트 | 사용자 지정 webhook, 임의의 push pipeline | CI, GitHub Actions, webhook 또는 SDK |

## 이 문서 모음의 시작점

- [예약 작업 전체 안내](/ko/skills/automations/scheduled-tasks/): 실행 방식 선택, 오래 사용할 프롬프트 작성, 권한과 검수 설정

## 공식 출처

- [OpenAI: Scheduled tasks](https://learn.chatgpt.com/docs/automations)
- [OpenAI: What’s new](https://learn.chatgpt.com/docs/whats-new)
