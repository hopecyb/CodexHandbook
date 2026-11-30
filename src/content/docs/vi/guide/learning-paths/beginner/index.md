---
title: "Lộ trình người mới"
description: "Dùng cùng một bộ tài liệu giả lập để hoàn thành thông báo, rà soát và khôi phục; cả năm bước đều có đầu vào và điều kiện hoàn thành."
contentType: "path"
audiences:
  - "beginner"
level: "beginner"
editorialStatus: "review"
sidebar:
  order: 40
prev: false
next:
  link: "/vi/guide/learning-paths/beginner/01-talk-to-codex/"
  label: "Tải tài liệu và bắt đầu bước đầu tiên"
verification:
  kind: "editorial"
  checkedAt: "2026-09-18"
  summary: "Sáu thao tác tệp trong thư mục tạm đã được kiểm tra thành công; đầu ra của mô hình, thời gian người đọc và khả năng tự hoàn thành chưa được thử nghiệm."
assets:
  - path: "/downloads/first-project/first-project-1.0.0.zip"
    purpose: "Ba tệp ban đầu, bản tham khảo của tác giả, mẫu lỗi và hai mẫu điền"
    license: "CC0-1.0"
    version: "1.0.0"
locale: "vi"
source_locale: "zh-CN"
source_revision: '1cd6d28'
translation_status: reviewed
translated_at: "2026-09-20"
reviewed_at: "2026-11-30"
---

Dùng một bộ tài liệu về sự kiện hư cấu để luyện từ đọc tệp đến bàn giao một thông báo có thể kiểm tra. Bạn không cần học Git, lập trình hay cài phụ thuộc trước.

[Tải trọn bộ bài tập](/downloads/first-project/first-project-1.0.0.zip) · [Mô tả tài liệu](/downloads/first-project/README.md)

Sau khi giải nén, sao chép starter thành thư mục work mới rồi mở work bằng Codex. Giữ nguyên bản gốc và bản tham khảo của tác giả; hoàn thành bài tập trước khi đối chiếu đáp án. Nếu gặp vấn đề khi cài đặt hoặc đăng nhập ứng dụng, hãy xem [Bắt đầu nhanh](/vi/guide/getting-started/) và [Khắc phục sự cố](/vi/guide/reference/troubleshooting/).

| Bước | Cần làm gì | Bằng chứng hoàn thành |
|---|---|---|
| [1. Trò chuyện với Codex](/vi/guide/learning-paths/beginner/01-talk-to-codex/) | Chỉ đọc ba tệp, giải thích mục đích và điều chưa biết | Phát hiện cần xác nhận cách đăng ký; tệp không thay đổi |
| [2. Làm việc với tệp](/vi/guide/learning-paths/beginner/02-work-with-files/) | Chỉ thêm chú thích trạng thái vào thông báo | Chỉ một tệp được thêm một dòng |
| [3. Giao tác vụ rõ ràng](/vi/guide/learning-paths/beginner/03-give-clear-tasks/) | Sắp xếp thông báo theo các sự thật đã có | Sự thật khớp, giữ lại điều chưa biết, phạm vi chính xác |
| [4. Xem xét kết quả](/vi/guide/learning-paths/beginner/04-review-results/) | Tìm lỗi trong mẫu sai và rà soát sản phẩm của mình | Xác định bốn lỗi và ghi lại việc rà soát thực tế |
| [5. Hoàn thành dự án nhỏ đầu tiên](/vi/guide/learning-paths/beginner/05-complete-first-project/) | Thử khôi phục trong bản sao và viết bàn giao | Tệp khôi phục khớp, nội dung bàn giao có thể truy lại |

## Trong bộ tài liệu có gì

Gói ZIP chứa `README.md`, `LICENSE.md` và ba thư mục tài liệu:

- `starter/`: dữ kiện, bản nháp thông báo và một ghi chú giả lập cần giữ nguyên. Chỉ sao chép thư mục này thành `work/`.
- `references/`: bài mẫu của tác giả và một thông báo cố ý viết sai. Hoàn thành bước tương ứng rồi mới đối chiếu.
- `templates/`: hai biểu mẫu trống để ghi kết quả kiểm tra và bàn giao.

Cả năm bước đều không cần script. Thư mục `validation/` mà tác giả dùng để tự kiểm tra không có trong gói công khai.

Mọi sự kiện và địa điểm đều hư cấu; tài liệu sử dụng CC0-1.0. Bài tập chỉ xử lý tệp cục bộ, không thực sự đăng ký, xuất bản hay gửi tin nhắn.

## Đã xác minh đến đâu

Tác giả đã chạy thao tác sao chép ban đầu, sửa một tệp, bảo vệ bản gốc, tạo lỗi và đối chiếu khôi phục trong thư mục tạm. Script không gọi mô hình; thông báo tham khảo do tác giả viết. Trang này chưa đo tỷ lệ thành công của mô hình, thời gian học hoặc việc người đọc tự hoàn thành. Bạn cần chứng minh việc hoàn thành bằng tệp và biên bản rà soát của chính mình.
