---
title: Secrets와 환경 변수
description: Cloud의 direct environment variable과 network secret을 구분하고, 원래 값의 가시성, 프록시 치환, 네트워크 경계를 이해합니다.
locale: ko
source_locale: zh-CN
source_revision: 'dbcba7c'
translation_status: draft
translated_at: '2026-12-22'
sidebar:
  order: 30
legacyVerification:
  status: verified
  products: Cloud
  checkedAt: '2026-11-19'
---

Cloud는 현재 direct environment variable과 network secret을 구분합니다. 핵심은 더 이상 “setup 뒤에 일괄 삭제”가 아니라, 작업 안의 프로그램이 원래 값을 읽을 수 있는지, 프록시가 언제 치환하는지, 요청을 어디로 보낼 수 있는지입니다.

| 유형 | Agent/프로그램이 보는 것 | 단계 | 적합한 내용 |
|---|---|---|---|
| Environment variable | 환경 안의 프로그램이 원래 값을 읽을 수 있음 | 환경 설정에 따라 setup 단계와 작업 단계 | 민감하지 않은 설정. 또는 원래 값을 꼭 읽어야 하면서 권한이 아주 작은 임시 자격 증명 |
| Network secret | Agent는 placeholder를 보며, 네트워크 프록시가 일치하는 요청에서 실제 값으로 바꿈 | setup 단계와 작업 단계 모두 사용 가능 | 명확히 허용한 도메인으로 보내는 HTTPS 인증 요청 |

Network secret은 “작업 단계에는 존재하지 않는 것”도 아니고, 임의의 프로그램이 원래 값을 직접 읽게 하는 변수도 아닙니다. 프록시는 허용된 대상으로의 HTTPS 요청에서만 placeholder를 치환합니다. 그래도 도메인, 포트, 메서드, 자격 증명 권한은 최소로 좁혀야 합니다.

## 예시: 비공개 패키지 저장소 접근

network secret을 먼저 검토하세요. 비공개 registry 도메인만 허용하고, 패키지 매니저가 그 HTTPS 대상으로 요청을 보낼 때 프록시가 placeholder를 치환하게 합니다. 로그에 변수를 출력하지 말고, 무관한 도메인도 열지 마세요.

도구가 프로세스 안에서 token 원래 값을 반드시 읽어야 해서 네트워크 프록시로는 해결할 수 없는 경우에만 direct environment variable을 고려하고, 읽기 전용이며 수명이 짧고 범위가 가장 좁은 자격 증명을 사용하세요. 이때는 작업 안의 프로그램과 하위 프로세스가 원래 값에 접근할 수 있다는 점을 분명히 해야 하며, Agent 전에 자동으로 사라진다고 설명해서는 안 됩니다.

## 잘못된 예

```text
프로덕션 API_KEY를 일반 환경 변수로 설정한 뒤,
Agent에게 외부 API를 curl로 호출해 실제 주문을 검증하게 한다.
```

이렇게 하면 작업 프로그램이 민감한 값을 읽게 되고, 네트워크를 열었을 때 외부 유출이나 오작동 위험이 생깁니다. 테스트 fixture, mock, 권한이 아주 작은 임시 자격 증명으로 바꾸세요. 고정된 HTTPS 서비스에 인증만 하면 된다면 도메인 제한이 있는 network secret을 우선 사용하세요.

## 설정 점검

1. setup 단계와 작업 단계에 각각 정말 필요한 값을 나열합니다.
2. 고정된 HTTPS 대상에 인증만 하면 된다면 network secret을 우선합니다.
3. 프로그램이 원래 값을 반드시 읽어야 할 때만 direct environment variable을 쓰고, 자격 증명 권한을 줄입니다.
4. 값을 prompt, issue, PR, 저장소, `AGENTS.md`에 적지 않습니다.
5. secret scanner를 실행하고 setup 로그를 확인합니다.
6. 자격 증명을 정기적으로 교체하고 더 이상 쓰지 않는 것은 삭제합니다.

setup은 별도의 Bash 세션에서 실행되므로, 스크립트의 임시 `export`가 자동으로 환경 설정이 되지는 않습니다. 이후 작업에서 쓸 값은 환경 설정에 선언하고, 특정 setup shell의 임시 상태에 의존하지 마세요.

## CI와의 관계

GitHub Actions Secrets와 Codex Cloud Secrets는 서로 다른 저장 시스템이며 자동으로 동기화되지 않습니다. 문서화를 위해 변수 **이름**은 통일할 수 있지만, 작업에 필요한 범위를 넘는 권한이 있는 같은 프로덕션 token을 복사하지 마세요.

## 유출 후 조치

즉시 자격 증명을 폐기하거나 교체한 다음 로그, 채팅, issue, Git 기록에 노출된 내용을 정리하세요. 현재 파일에서만 지워서는 이미 퍼진 Secret을 되돌릴 수 없습니다.

## 공식 근거

- [Cloud environments: variables and secrets](https://learn.chatgpt.com/docs/environments/cloud-environments)
