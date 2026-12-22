---
legacyVerification: {"status": "verified", "products": "CLI", "basis": "Tài liệu nhập môn CLI hiện tại trên OpenAI Help Center vẫn phân biệt biên đọc/ghi, thực thi lệnh và Sandbox/mạng theo approval modes; trang này tập trung khái niệm phê duyệt và Sandbox, khác biệt rủi ro giữa tương tác và không người canh — không viết văn bản nút hay tên chế độ cụ thể thành sự thật cố định.", "checkedAt": "2026-11-19"}
title: Phê duyệt và Sandbox
description: Chiến lược phê duyệt yêu cầu shell, ghi đĩa và mạng trong CLI, và Sandbox hạn chế hành vi Agent thế nào.
locale: vi
source_locale: zh-CN
source_revision: 'c5fe36a'
translation_status: draft
translated_at: '2026-12-22'
sidebar:
  order: 60
---

Trong CLI, Agent có thể **đọc tệp, ghi tệp, chạy shell, có thể lên mạng** — phê duyệt và Sandbox là van an toàn giữa bạn và tự động hóa. Cấu hình sai dẫn tới: tương tác thì popup liên tục, hoặc CI không người canh thì rủi ro mất kiểm soát.

## Nội dung trang

- Popup phê duyệt đang hỏi gì, nên chọn thế nào
- Mức Sandbox ảnh hưởng tệp và mạng ra sao
- Nhóm đồng bộ chiến lược giữa CLI và `AGENTS.md` thế nào

## Phê duyệt và Sandbox mỗi thứ quản gì

Có thể nhớ:

- **Phê duyệt** hỏi bạn: «Bước này có tiếp tục không?»
- **Sandbox** hạn chế nó: «Dù tiếp tục, tối đa chạm tới đâu?»

Hai thứ phối hợp sẽ ảnh hưởng trực tiếp CLI dùng nghiêng bảo thủ hay biên mở quá rộng.

Nền khái niệm: [Quyền và phê duyệt](/vi/guide/foundations/permissions-and-approvals/) · [Sandbox và mạng](/vi/guide/foundations/sandbox-and-network/)

## Hiểu tổ hợp mặc định hiện tại thế nào

Tổ hợp Auto thường gặp là `workspace-write + on-request`: đọc ghi thông thường và lệnh cục bộ trong không gian làm việc có thể tự chạy; chỉ khi vượt ra ngoài không gian làm việc, truy cập mạng hoặc chạm tới năng lực bị hạn chế khác, nó mới yêu cầu phê duyệt theo chính sách. Chính sách do tổ chức quản lý, dự án không được tin cậy và chế độ bạn chọn rõ ràng có thể nghiêm ngặt hơn.

| preset / tổ hợp | Đọc ghi và lệnh thông thường trong không gian làm việc | Hành động bị hạn chế như ngoài không gian làm việc, mạng |
|---|---|---|
| Auto (thường là `workspace-write + on-request`) | Thường tự chạy | Yêu cầu phê duyệt hoặc từ chối theo chính sách |
| Read-only | Hành động chỉ đọc được chạy; ghi bị chặn | Yêu cầu quyền rộng hơn hoặc từ chối |
| Full access | Biên của tệp, lệnh và mạng được nới rộng đáng kể | Thường không còn dựa vào phê duyệt từng bước, chỉ nên dùng trong môi trường tin cậy |
| Cấu hình do tổ chức quản lý | Theo thiết lập của quản trị viên, có thể nghiêm ngặt hơn các dòng trên | Người dùng không thể vượt qua giới hạn tối thiểu của tổ chức |

Các lựa chọn trong popup phê duyệt và phạm vi hiệu lực của chúng thay đổi theo phiên bản, quy tắc và chính sách tổ chức. **Đừng chọn cho phép lâu dài với lệnh bạn chưa hiểu hoặc tiền tố quá rộng.** Hành động đã được phép trong sandbox hiện tại thường không bật thêm popup, vì vậy “không có popup” không đồng nghĩa với “không có tác dụng phụ”.

## Mức Sandbox (khái niệm)

| Ý đồ mức | Phù hợp |
|---|---|
| `read-only` | Rà mã không đáng tin, kiểm tra chỉ đọc |
| `workspace-write` | Kho phát triển hàng ngày; giới hạn việc ghi trong không gian làm việc |
| Full access / danger-full-access | Chỉ môi trường tin cậy và tác vụ thật sự cần, đồng thời khớp chính sách công ty |

Sandbox có thể hạn chế:

- Phạm vi thư mục được ghi
- Có được truy cập dự án khác trong `$HOME` không
- Năng lực tiến trình con và mạng

Lối vào cấu hình: [Cấu hình CLI](/vi/guide/cli/configuration/) · Ma trận: [Ma trận quyền](/vi/guide/reference/permission-matrix/)

## Tương tác vs không tương tác

| Chế độ | Đặc điểm phê duyệt |
|---|---|
| Tương tác `codex` | Người có mặt, phán từng dòng được |
| Không tương tác `exec` | Không có bạn — phải thắt Sandbox trước + Prompt cố định |

CI bắt buộc đọc: [Chế độ không tương tác](/vi/guide/cli/non-interactive-mode/) · [Mẫu phê duyệt thủ công](/vi/cases/workflows/human-approval-patterns/)

Nguyên tắc CI khuyến nghị:

- Chỉ đọc hoặc giới hạn đường dẫn ghi
- Cấm `curl` tùy ý tải nội dung kho lên
- Thất bại thì thoát khác 0, giữ nhật ký

## Với quy tắc allow/deny

Rules đang thử nghiệm có thể dùng trong [Quy tắc cho phép và từ chối](/vi/guide/customization/rules/allow-and-deny-patterns/) để kiểm soát lệnh khi ra khỏi sandbox là allow, prompt hay forbidden. Rules không đảm nhiệm toàn bộ quyền về đường dẫn, mạng hay MCP, cũng không thay thế sandbox.

## Lỗi thường gặp

- Trên máy local «tự phê duyệt mọi shell» rồi xử lý kho khách hàng
- Lỡ bấm qua lệnh kiểu `sudo`, xóa DB, sửa `~/.ssh`
- CI dùng cùng cấu hình nới như máy phát triển
- Tưởng Sandbox thay được code review — nó chống thao tác nhầm, không chống prompt injection độc hại

## Hiểu nhầm thường gặp

### Popup nhiều không nhất thiết nghĩa cấu hình sai

Nếu mới học CLI, phê duyệt hơi nhiều thường an toàn hơn — vì ép bạn hiểu từng bước đang làm gì.

Điều thật sự đáng cảnh giác: bạn bắt đầu không xem nội dung mà bấm qua — chứ không phải nó hỏi nhiều.

### Nới một lần không nghĩa về sau đều an toàn

Có người lần đầu vì tiện đã nới quy tắc rất rộng, rồi mang cùng bộ cài sang kho khác, tác vụ khác.

Vấn đề: biên an toàn phải theo rủi ro tác vụ — không nên vì lần trước tiện mà mặc định lần này cũng ổn.

## Danh sách nghiệm thu

- [ ] Giải thích được lần phê duyệt gần nhất đang làm gì
- [ ] Biết chỗ đổi mức Sandbox và mở lại phiên
- [ ] Tài liệu nhóm ghi rõ: lệnh nào cấm, lệnh nào dự kiến tự qua

Giai đoạn đầu chỉnh phê duyệt và Sandbox CLI nghiêng bảo thủ thường ổn hơn. Khi thật sự biết mình đang nới gì, từ từ nới cũng chưa muộn.

## Nguồn tham khảo
- [OpenAI: Sandboxing](https://learn.chatgpt.com/docs/sandboxing)
- [OpenAI: Agent approvals & security](https://learn.chatgpt.com/docs/agent-approvals-security)
