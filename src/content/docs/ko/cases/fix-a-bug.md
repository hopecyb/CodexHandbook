---
title: "Bug 수정: 어디서 시작할까"
description: "진단, 재현, 병합 검토 중 시작점을 선택하세요. 전체 수정 사례는 검증을 포함한 Bug 수정 페이지에서 통합 관리합니다."
contentType: case
editorialStatus: review
verification:
  kind: editorial
  checkedAt: "2026-11-30"
  summary: "탐색 진입점으로 정리하고 기준이 되는 사례 경로를 확인했습니다. 이 페이지는 실행 자료를 중복 관리하지 않으며 기준 사례를 다시 검증했다고 주장하지 않습니다."
locale: ko
source_locale: zh-CN
source_revision: '677624e'
translation_status: draft
translated_at: 2026-11-30
---

이 페이지는 짧은 안내입니다. **기준이 되는 전체 사례는 [검증을 포함한 Bug 수정](/ko/cases/use-cases/software-development/fix-a-bug-with-verification/)**에 있습니다. 작업 개요, 시작 코드, 단계별 프롬프트, 실패·통과 테스트, 실패 복구를 그곳에서 통합 관리합니다. 이 페이지는 단계와 테스트 수치를 중복하지 않습니다.

## 현재 상태에 따라 시작점 선택

| 현재 상황 | 다음 단계 |
|---|---|
| “결과가 틀리다”는 것만 알고 안정적으로 재현하지 못함 | [수정 전 진단](/ko/cases/workflows/diagnose-before-fixing/) |
| 재현할 수 있고 위치 파악과 수정을 시작하려 함 | [검증을 포함한 Bug 수정: 기준이 되는 전체 사례](/ko/cases/use-cases/software-development/fix-a-bug-with-verification/) |
| 관련 모듈에 익숙하지 않음 | [코드베이스 이해](/ko/cases/understand-a-codebase/) |
| 테스트가 간헐적으로 실패하고 결과가 불안정함 | [테스트 실행](/ko/guide/quality/run-tests/) |
| 수정을 마치고 병합을 준비 중 | [PR 검토](/ko/cases/review-a-pr/) |

전체 사례로 이동한 뒤에는 원본을 보존하고 동일한 작업 사본에서 실패 재현, 최소 수정, 복구 검증을 수행하세요. 실패를 재현하지 못했다면 입력과 테스트부터 확인하고 한 번의 통과를 수정 증거로 삼지 마세요.
