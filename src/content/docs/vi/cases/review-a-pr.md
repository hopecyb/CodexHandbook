---
caseCategory: development
casePreparation: own-input
directoryOrder: 70
contentType: case
outputs: [markdown]
legacyVerification:
  status: "verified"
  products: "App / CLI / IDE / Cloud"
  basis: "Use cases Codex hiện tại trên OpenAI Developers vẫn gồm “Review GitHub pull requests”, nhấn mạnh bắt hồi quy và vấn đề tiềm ẩn trước review thủ công; ví dụ trang này chỉ yêu cầu review diff có cấu trúc, xuất P0/P1 và đường dẫn tệp, không phụ thuộc giao diện hay lệnh cố định."
  checkedAt: "2026-07-26"
title: Review PR
description: Dùng Codex để review diff có cấu trúc trước khi merge.
locale: vi
source_locale: zh-CN
source_revision: '632adcb'
translation_status: reviewed
translated_at: 2026-07-28
reviewed_at: "2026-11-30"
---


## Siêu dữ liệu

| Trường | Nội dung |
|---|---|
| Đối tượng | Nhà phát triển / nhóm |
| Client | CLI / IDE / Cloud |
| Thời gian ước tính | 20–40 phút |

## 1. Mục tiêu và ngữ cảnh

**Mục tiêu:** Trước merge, phát hiện phạm vi lan rộng, rủi ro bảo mật và thiếu test.

**Tiêu chí thành công:** Đầu ra review truy được về tệp/dòng cụ thể; P0 đã xử lý hoặc chặn merge.

## 2. Prompt đề xuất

```text
Xác định nhánh đích thực tế của PR này. Chỉ review phần thay đổi đã commit từ tổ tiên chung của nhánh đích và nhánh hiện tại đến HEAD. Bỏ qua các thay đổi cục bộ chưa commit và không chỉnh sửa mã:
1. Có vượt phạm vi issue không
2. Có rủi ro bảo mật rõ (bí mật, injection, quyền) không
3. Có thiếu test hoặc tài liệu không
Xuất checklist, gắn P0/P1, kèm đường dẫn tệp.
```

## 3. Đóng gói cho nhóm

- Sau khi cài [Skill review của sổ tay](/vi/skills/examples/review-skill/), hãy gọi đích danh `$scoped-review` và nêu nhánh đích thực tế của PR. Chỉ dùng `main` nếu đó đúng là nhánh đích.
- Tích hợp CI xem [tự động hóa code review](/vi/guide/developer-platform/ci-cd/code-review-automation/)

## 4. Liên quan

- [Mẫu review](/vi/prompts/templates/review/)
- [Review trước khi merge](/vi/cases/workflows/review-before-merge/)
