---
caseCategory: office
directoryOrder: 120
contentType: case
legacyVerification:
  status: "verified"
  products: "App / CLI / IDE / Cloud"
  basis: "Trang này là bài luyện tập nội bộ rủi ro thấp của sổ tay: giới hạn chỉ sửa một tệp, cấm mạng, yêu cầu đọc được diff và kiểm tra từng tiêu chí nghiệm thu; các chương tiền đề liên quan (cài đặt, dự án luyện tập, kiểm chứng) đã đối chiếu chéo; nội dung không phụ thuộc chi tiết phiên bản sản phẩm cụ thể."
  checkedAt: "2026-07-26"
title: Tác vụ đầu tiên
description: Dùng prompt rõ ràng để hoàn thành một thay đổi nhỏ và học cách kiểm tra kết quả.
locale: vi
source_locale: zh-CN
source_revision: '5d823cf'
translation_status: reviewed
translated_at: 2026-07-28
reviewed_at: "2026-11-30"
---


Ví dụ sau mặc định dùng **App máy tính**; CLI/IDE cũng có thể dùng cùng một đoạn prompt.

## Siêu dữ liệu

| Trường | Nội dung |
|---|---|
| Đối tượng | Người mới bắt đầu |
| Client | App máy tính (khuyến nghị) |
| Thời gian ước tính | 15–20 phút |

## 1. Mục tiêu và ngữ cảnh

**Mục tiêu:** Hoàn thành một lần chỉnh sửa tệp an toàn trong dự án luyện tập.

**Tiêu chí thành công:** Chỉ sửa tệp được chỉ định, kết quả khớp mô tả nghiệm thu, và bạn đọc được diff.

## 2. Chuẩn bị

- Đã cài client và đăng nhập
- Mở một thư mục thực hành có thể bỏ đi và kiểm tra xem có tệp `hello.md` bên trong không. Đây là tệp duy nhất bạn cho phép Codex sửa.

## 3. Prompt đề xuất

```text
Mục tiêu: Ở cuối hello.md, thêm một mục «Luyện tập hôm nay» với danh sách ba điểm chính.
Ràng buộc: Chỉ sửa hello.md; không xóa nội dung hiện có; không chạy yêu cầu mạng.
Nghiệm thu: Cuối tệp xuất hiện tiêu đề đó và đúng ba mục danh sách.
Nếu thiếu thông tin, hãy hỏi tôi trước; đừng đoán.
```

## 4. Thực thi và kiểm tra

1. Trước khi gửi tác vụ, kiểm tra thư mục làm việc và tên tệp. Giữ lại nội dung ban đầu để so sánh.
2. Thao tác ghi thông thường có thể chạy mà không hỏi. Nếu có yêu cầu phê duyệt, hãy kiểm tra xem nó có nằm trong phạm vi bài tập không. Xem các chế độ tại [Phê duyệt và Sandbox](/vi/guide/cli/approvals-and-sandbox/).
3. So sánh trước và sau: chỉ `hello.md` được thay đổi. Nội dung cũ phải còn nguyên; cuối tệp phải có tiêu đề đã yêu cầu và đúng ba mục trong danh sách.

## 5. Bước tiếp theo

- [Cơ bản về prompt](/vi/prompts/basics/)
- [Kiểm chứng](/vi/guide/quality/)
- [Bắt đầu từ đây](/vi/guide/start-here/)
