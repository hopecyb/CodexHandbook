---
title: 데스크톱 App
description: 데스크톱 App의 설치, 인터페이스, 일상 워크플로.
sidebar:
  order: 10
locale: ko
source_locale: zh-CN
source_revision: 'd1a9007'
translation_status: reviewed
translated_at: 2026-07-28
reviewed_at: '2026-10-26'
legacyVerification:
  status: verified
  products: App
  basis: OpenAI Help Center 현행 《Moving to the new ChatGPT desktop app》와 《ChatGPT Work and Codex》는 데스크톱 앱에 Chat/Work와 Codex가 함께 포함되며 Codex는 독립 뷰를 유지한다고 명시합니다. 이 페이지는 데스크톱 App 장의 탐색용이며, 작업 입력·변경 확인·승인 세 가지 기본 동작에 초점을 둡니다.
  checkedAt: '2026-07-26'
---

데스크톱 App은 초보자의 기본 진입점입니다. 프로젝트, 작업, 차이, 승인을 시각적으로 다룰 수 있습니다.

명령줄이나 IDE 확장에 익숙하지 않은 사람에게도 비교적 시작하기 쉬운 인터페이스입니다.

단순히 “채팅할 수 있다”는 수준이 아니라, 프로젝트·변경·승인·검증을 같은 화면에서 볼 수 있게 모아 둡니다.

![일러스트: 데스크톱 관제 화면에 작업 카드와 진행 링이 나란히 있고, 그중 하나가 펼쳐져 좌우 비교 diff와 승인 스위치를 보여 준다](/illustrations/ko/desktop-app.webp)

## 이 장의 내용

- 데스크톱 App에서 먼저 익혀야 할 동작
- 초보자가 먼저 쓸 기능과, 나중에 배워도 되는 기능
- 변경·승인·문제 해결 시 어디를 볼지

## 먼저 이 세 가지를 구분하세요

모든 기능을 한 번에 배울 필요는 없습니다.  
먼저 다음 세 가지 핵심 동작을 구분하세요.

1. 작업을 입력하는 곳
2. 변경을 확인하는 곳
3. 작업을 승인하거나 거부하는 곳

이 세 단계를 통과하면 기본 작업의 한 사이클을 완료할 수 있습니다.

## 흔한 오해

### 1. 데스크톱 App은 CLI의 GUI 껍데기에 불과하다?

협업 과정의 핵심 단계를 다음과 같이 펼쳐 보여 줍니다.

- 현재 작업
- 계획과 도구 호출
- 파일 변경
- 승인 동작
- 결과 검토

### 2. 모든 버튼을 이해해야 시작할 수 있다?

처음에는 이것만 알면 충분합니다.

- 작업을 입력하는 위치
- diff를 보는 위치
- 승인/거부하는 위치

### 3. 초보자용이라 실무에는 맞지 않다?

많은 실무 작업도 데스크톱 App에서 처리할 수 있습니다. 특히 시각적 검토와 과정 투명성을 중시할 때 그렇습니다.

## 시작 순서

데스크톱 App을 처음 쓸 때는 다음 순서를 권합니다.

1. 설치하고 화면을 익힌다
2. 올바른 프로젝트를 고른다
3. 작은 작업을 시작한다
4. 변경을 확인한다
5. 승인·거부를 익힌다
6. 그다음에 병렬 Agent, 작업 트리, Cloud 작업 같은 고급 기능을 배운다

처음부터 모든 기능을 파고드는 것보다 보통 더 수월합니다.

## 이 장

- [설치와 인터페이스](/ko/guide/desktop-app/installation-and-interface/)
- [프로젝트와 작업](/ko/guide/desktop-app/projects-and-tasks/)
- [병렬 Agent](/ko/guide/desktop-app/parallel-agents/)
- [작업 트리](/ko/guide/desktop-app/worktrees/)
- [diff, 댓글, 검토](/ko/guide/desktop-app/diffs-comments-and-review/)
- [통합 터미널](/ko/guide/desktop-app/integrated-terminal/)
- [로컬과 Cloud 작업](/ko/guide/desktop-app/local-and-cloud-tasks/)
- [알림](/ko/guide/desktop-app/notifications/)
- [설정](/ko/guide/desktop-app/settings/)
- [문제 해결](/ko/guide/desktop-app/troubleshooting/)

시작하기: [데스크톱 App 설치](/ko/guide/getting-started/install-desktop-app/)

데스크톱 App은 Codex와의 기본 협업 과정을 먼저 익히는 데 적합합니다. 그다음에 명령줄과 더 고급 워크플로를 보완하면 됩니다.
