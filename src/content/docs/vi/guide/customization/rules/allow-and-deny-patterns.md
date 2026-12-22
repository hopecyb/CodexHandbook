---
legacyVerification: {"status": "verified", "products": "CLI / App", "basis": "Đã đối chiếu tài liệu Rules đang thử nghiệm hiện tại, xác minh `.rules`, `prefix_rule`, ba loại decision, lớp cấu hình đang hoạt động và `codex execpolicy check`; đường dẫn và mạng không còn bị viết nhầm thành năng lực của Rules.", "checkedAt": "2026-11-19"}
title: Quy tắc cho phép và từ chối
description: Dùng prefix_rule đang thử nghiệm để kiểm soát lệnh nào được chạy ngoài sandbox, lệnh nào cần phê duyệt hoặc bị cấm.
locale: vi
source_locale: zh-CN
source_revision: '4d26d48'
translation_status: draft
translated_at: '2026-12-22'
sidebar:
  order: 10
---

**Rules (quy tắc)** là chính sách đang thử nghiệm cho các lệnh ra khỏi sandbox. Tệp `.rules` dùng `prefix_rule` để quyết định khi một lệnh yêu cầu chạy ngoài sandbox thì nên `allow`, `prompt` hay `forbidden`. Nó không phải hệ thống allow/deny chung cho đường dẫn, mạng hay công cụ bất kỳ.

## Nội dung

- `allow` / `prompt` / `forbidden` hoạt động thế nào
- Quan hệ với Sandbox, hộp thoại phê duyệt, `AGENTS.md`
- Ví dụ quy tắc nhóm

## Quy tắc thật sự đang làm gì

Có thể hiểu quy tắc là: khi Codex muốn cho một lệnh vượt khỏi sandbox hiện tại, quyết định trước là cho phép ngay, hỏi mỗi lần hay chặn.

Giá trị chính có hai loại:

- Giảm thao tác rủi ro thấp vốn xảy ra mỗi ngày nhưng luôn phải xác nhận lặp
- Chặn trước thao tác rủi ro cao không nên xảy ra tự động

## Loại quy tắc (khái niệm)

| decision | Hành vi |
|---|---|
| `allow` | Lệnh khớp được chạy ngoài sandbox, không hỏi nữa |
| `prompt` | Mỗi lần khớp đều yêu cầu phê duyệt |
| `forbidden` | Chặn luôn, không bật phê duyệt |

Quy tắc chỉ khớp tiền tố tham số của lệnh. Phạm vi đọc ghi đường dẫn do sandbox kiểm soát; mạng do sandbox, phê duyệt hoặc chính sách tổ chức kiểm soát; MCP và công cụ khác cũng có quyền riêng. Khi đối chiếu với [Ma trận quyền](/vi/guide/reference/permission-matrix/), đừng gộp các lớp này thành một cơ chế.

## Phân tầng khuyến nghị

```text
Chính sách do tổ chức quản lý (không ghi đè được)
    ↓
rules của lớp cấu hình đang hoạt động + AGENTS.md (trách nhiệm khác nhau)
    ↓
rules cấp người dùng (ví dụ ~/.codex/rules/default.rules)
    ↓
Ràng buộc trong prompt của từng tác vụ
```

## Hiểu lầm thường gặp

### Quy tắc không chỉ để ít bật hộp thoại

Nhiều người lần đầu nghe allowlist, bản năng nghĩ mục tiêu là ít hộp thoại, ít ngắt.

Ít hộp thoại chỉ là một phần; quan trọng hơn là thông thao tác rủi ro thấp, chặn thao tác rủi ro cao.

### Quy tắc không bằng Sandbox

Sandbox giới hạn “tối đa chạm được tới đâu”; Rules chỉ quyết định lệnh khớp có được ra khỏi sandbox hay không. Ranh giới đường dẫn và mạng vẫn phải đặt trong sandbox, permissions và managed config.

Hai thứ tốt nhất dùng cùng nhau, chứ không chọn một thay cái kia.

### Giới hạn tối thiểu của nhóm không được chỉ nằm trên máy một người

Nếu chỉ quy tắc trên máy bạn biết “cấm push”, “cấm đụng `.env`”, người khác vẫn có thể dẫm vào.

Giới hạn tối thiểu của nhóm nên được đặt trong cấu hình có quản lý hoặc cấu hình dự án đáng tin cậy, và qua review. `<repo>/.codex/rules/` trong dự án chỉ được nạp khi lớp cấu hình dự án đó được tin cậy.

## Ví dụ nhóm (minh họa, không copy dùng ngay)

**Cho phép:**

- Trình quản lý gói cài dependency **trong dự án**
- Chạy script kiểm thử trong tài liệu

**Từ chối:**

- `git push`, `git reset --hard`
- Đọc/ghi `.env*` (trừ tác vụ tường minh)
- POST công cộng chứa nội dung kho

Quy tắc nên viết trong tệp nhóm review được, không chỉ ước định miệng; xem cú pháp thật tại [Quy tắc lệnh](/vi/guide/customization/rules/command-rules/).

## Lỗi thường gặp

- Allowlist quá rộng (khớp thẳng shell wrapper có thể khuếch đại rủi ro)
- Chỉ deny không allow, phê duyệt vẫn quá nhiều
- Quy tắc mâu thuẫn `AGENTS.md`
- Dùng Rules thay cho cấu hình quyền về đường dẫn, mạng hoặc MCP

## Gợi ý khởi đầu

Khi mới gom quy tắc, không cần làm chiến lược đầy đủ ngay. Hai bước này đã đủ dùng:

1. Liệt kê rõ 3 đến 5 lệnh chạy thường mỗi ngày, rủi ro thấp
2. Liệt kê rõ vài hành động rủi ro cao tuyệt đối không muốn tự thực thi

Chạy thông ranh giới tối thiểu trước, rồi dần tinh chỉnh.

## Ranh giới an toàn

- Quy tắc **không** thay code review và bảo vệ nhánh
- Rules vẫn là tính năng thử nghiệm, sau khi nâng cấp phải chạy lại kiểm thử quy tắc
- Prompt độc hại có thể dụ Agent thử vòng quy tắc — giữ Sandbox mặc định nghiêm
- Thay đổi quy tắc đi PR, đối xử như sửa CI

Quy tắc allow/deny tốt là nói rõ trước hành động nào hợp lý, hành động nào không nên xảy ra.

## Nguồn chính thức

- [OpenAI: Rules](https://learn.chatgpt.com/docs/agent-configuration/rules)
