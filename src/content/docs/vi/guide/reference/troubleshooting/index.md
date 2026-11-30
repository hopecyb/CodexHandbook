---
title: Chỉ mục xử lý sự cố
description: Chọn lộ trình xử lý theo triệu chứng, giai đoạn thất bại và bằng chứng quan sát được.
contentType: reference
editorialStatus: review
verification:
  kind: source-checked
  checkedAt: "2026-11-30"
  summary: Đã đọc đối chiếu các trang xử lý sự cố CLI, xác thực, quyền, Cloud và MCP trên trang; đây là điều hướng theo triệu chứng, không khẳng định đã tái hiện lỗi tài khoản hay ứng dụng.
  evidence:
    - label: Xử lý sự cố CLI
      href: /guide/cli/troubleshooting/
    - label: Đăng nhập và xác thực
      href: /guide/getting-started/sign-in-and-authentication/
    - label: Xử lý sự cố Cloud
      href: /guide/web-and-cloud/troubleshooting/
    - label: Xử lý sự cố MCP
      href: /skills/mcp/debugging-mcp/
sidebar:
  order: 110
locale: vi
source_locale: zh-CN
source_revision: '2532231'
translation_status: draft
translated_at: 2026-11-30
---

Khi gặp vấn đề nhưng chưa biết nên kiểm tra ở App, CLI, IDE hay Cloud, dùng bảng này để chọn trang tiếp theo. Tìm **giai đoạn thất bại sớm nhất** trước: cài đặt, đăng nhập, khởi động, thực thi hay nghiệm thu; đừng đồng thời cài lại, sửa cấu hình và đổi mô hình.

## Triệu chứng → Trang cần xem

| Triệu chứng | Bằng chứng cần xác nhận trước | Trang cần xem | Tạm thời đừng làm |
|---|---|---|---|
| Không cài được hoặc không tìm thấy lệnh | Ứng dụng, hệ điều hành, cách cài; CLI có hiển thị trợ giúp không | [Cài CLI](/vi/guide/getting-started/install-cli/) · [Xử lý sự cố ứng dụng máy tính](/vi/guide/desktop-app/troubleshooting/) · [Xử lý sự cố IDE](/vi/guide/ide/troubleshooting/) | Cài lại mọi ứng dụng cùng lúc |
| Không đăng nhập được hoặc xác thực thất bại | Danh tính hiện tại, không gian làm việc, lỗi đã khử dữ liệu nhạy cảm và giai đoạn xảy ra | [Đăng nhập và xác thực](/vi/guide/getting-started/sign-in-and-authentication/) | Dán tệp đăng nhập hay khóa |
| Đã đăng nhập nhưng mô hình hoặc chức năng không dùng được | Quyền truy cập tài khoản, gói, vai trò, mức sử dụng và chính sách quản trị viên | [Tài khoản và truy cập](/vi/guide/getting-started/account-plans-and-access/) · [Chọn mô hình](/vi/guide/reference/model-selection/) | Coi giới hạn truy cập là cài đặt thất bại |
| CLI khởi động hoặc cấu hình bất thường | Phiên bản, đầu ra trợ giúp, một thay đổi cấu hình gần nhất | [Xử lý sự cố CLI](/vi/guide/cli/troubleshooting/) · [Cơ bản về cấu hình](/vi/guide/customization/configuration/config-basics/) | Xóa toàn bộ cấu hình |
| Không tìm thấy tệp, sửa nhầm thư mục | Thư mục làm việc thực tế và đường dẫn tương đối đầu vào | [Xử lý sự cố CLI](/vi/guide/cli/troubleshooting/) | Để Agent tạo lại đầu vào thiếu |
| Ghi tệp hoặc thao tác công cụ bị từ chối | Đích, thao tác bị từ chối và thiết lập quyền | [Quyền và phê duyệt](/vi/guide/foundations/permissions-and-approvals/) · [Phê duyệt và Sandbox CLI](/vi/guide/cli/approvals-and-sandbox/) | Mở toàn quyền để xóa thông báo |
| Đọc ghi được nhưng mạng thất bại | Miền cần kết nối, vị trí chạy và giai đoạn thất bại | [Sandbox và mạng](/vi/guide/foundations/sandbox-and-network/) · [Truy cập Internet trên Cloud](/vi/guide/web-and-cloud/internet-access/) | Suy quyền mạng từ quyền tệp |
| Cloud nhân bản kho hoặc chuẩn bị môi trường thất bại | Cấp quyền kho và nhật ký giai đoạn chuẩn bị | [Kết nối GitHub](/vi/guide/web-and-cloud/connect-github/) · [Xử lý sự cố Cloud](/vi/guide/web-and-cloud/troubleshooting/) | Sửa ngay mã nghiệp vụ |
| Cloud thiếu biến hoặc PR thất bại | Tên và phạm vi biến, nhánh đích và thông báo gốc | [Secrets và biến](/vi/guide/web-and-cloud/secrets-and-variables/) · [Tạo PR](/vi/guide/web-and-cloud/create-pull-requests/) | In secret hay bỏ bảo vệ nhánh |
| MCP không khởi động, công cụ không xuất hiện hoặc hết thời gian | Cấu hình, khởi động, xác thực và gọi công cụ thất bại ở lớp nào | [Xử lý sự cố MCP](/vi/skills/mcp/debugging-mcp/) | Cập nhật mọi máy chủ cùng lúc |
| Tác vụ dài quên ràng buộc, ngữ cảnh rối | Mục tiêu hiện tại, tệp cần thiết, chỉ dẫn xung đột hoặc lặp lại | [Giữ tập trung](/vi/guide/context/keep-context-focused/) · [Nén ngữ cảnh](/vi/guide/context/compaction/) | Tiếp tục dồn cả đoạn trò chuyện cũ vào |
| Chạy xong nhưng kết quả sai hoặc exec thất bại | Diff thực tế, trạng thái thoát, sản phẩm và kiểm tra độc lập | [Kiểm tra kết quả](/vi/guide/getting-started/review-the-result/) · [Chế độ không tương tác](/vi/guide/cli/non-interactive-mode/) · [Gỡ lỗi prompt](/vi/prompts/prompt-debugging/) | Chấp nhận kết quả chỉ vì câu “hoàn thành” |
| Làm hỏng tệp hoặc sửa ngoài phạm vi | Trạng thái trước thay đổi, công việc sẵn có và diff lần này | [Hoàn tác và khôi phục](/vi/guide/getting-started/undo-and-recover/) | Đặt lại cả không gian làm việc |
| Quy tắc mất hiệu lực hoặc quyền thay đổi sau khi chuyển công cụ | Quy tắc nguồn, quy tắc đích, phạm vi và khác biệt khi chuyển | [Chuyển từ công cụ khác](/vi/guide/reference/migrate-from-other-tools/) | Mặc định đổi tên là tương thích hoàn toàn |
| Không biết chọn kênh nào hoặc tính phí thế nào | Vị trí làm việc, cách đăng nhập và tính phí | [Chọn ứng dụng](/vi/guide/choose-your-client/) · [Câu hỏi thường gặp](/vi/guide/reference/faq/) | Coi chọn công cụ là sửa lỗi |

## Từ biên bản tối thiểu đến kiểm tra lại một biến

Ví dụ tối thiểu: “CLI hiển thị được trợ giúp; khi đọc `README.md` từ bản sao bài tập thì báo không tìm thấy tệp.” Đối chiếu thư mục trước, thay vì đăng nhập lại ngay.

Có thể sao chép mẫu này để ghi đầy đủ, trước tiên loại bỏ thông tin riêng tư:

```text
Ứng dụng và phiên bản:
Hệ điều hành và thư mục làm việc:
Tệp đầu vào và phạm vi được phép sửa:
Lệnh thực tế hoặc thao tác ngắn nhất:
Kết quả mong đợi:
Kết quả thực tế, trạng thái thoát và nhật ký đã khử dữ liệu nhạy cảm:
Giai đoạn thất bại sớm nhất:
Một mục duy nhất thay đổi trong lượt này:
Kết quả kiểm tra lại và mục chưa kiểm chứng:
```

Ví dụ sai: “Nó không chạy, đã đổi mô hình, mạng và cấu hình.” Viết lại: “Giữ lỗi gốc; cố định mô hình, đầu vào và mạng, chỉ sửa thư mục khởi chạy rồi thử lại.”

Khi kiểm chứng, so kết quả trước và sau của cùng đầu vào tối thiểu. Nếu không hiệu quả, hoàn tác thay đổi đơn lẻ lượt này và giữ bằng chứng; không ghi đè công việc sẵn có. Thao tác cụ thể xem [Tham khảo lỗi và thông báo](/vi/guide/reference/error-reference/), hỏi đáp ngắn xem [FAQ](/vi/guide/reference/faq/).

## Thực hành theo nhật ký

[Biên bản khôi phục năm kiểu thất bại](/vi/guide/reference/troubleshooting/failure-recovery-lab/) cung cấp đầu vào tải về và nhật ký lệnh thực tế, luyện sửa nhầm nguồn, số tham chiếu, gắn đầu vào đề xuất, phạm vi thư mục và hỏng trạng thái. Mỗi ví dụ có sửa một biến và biên bản khôi phục; đây là bài diễn tập được thiết kế cục bộ, không phải sự cố đăng nhập ứng dụng hay mạng.

## Khi vẫn chưa xác định được

Mang biên bản đã khử dữ liệu nhạy cảm ở trên để tra [Nguồn chính thức](/vi/guide/reference/official-resources/). Đừng viết nguyên nhân chưa biết thành lỗi sản phẩm đã xác nhận, cũng đừng viết bước khôi phục chưa thực hiện thành biên bản thành công.
