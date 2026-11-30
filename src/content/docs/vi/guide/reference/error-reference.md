---
title: Tham khảo lỗi và thông báo
description: Phân luồng lỗi thường gặp bằng tái hiện tối thiểu, căn cứ chẩn đoán và sửa một biến; không duy trì bảng mã lỗi chưa được xác nhận.
contentType: reference
editorialStatus: review
verification:
  kind: source-checked
  checkedAt: "2026-11-30"
  summary: Đã đọc các chuyên đề xử lý sự cố trên trang và thực sự chạy codex --help, codex exec --help, codex --version (0.162.1) trên máy; chưa tái hiện sự cố xác thực, mạng, Cloud hay MCP, không coi tên triệu chứng là nguyên văn lỗi cố định.
  evidence:
    - label: Xử lý sự cố CLI
      href: /guide/cli/troubleshooting/
    - label: Chế độ không tương tác
      href: /guide/cli/non-interactive-mode/
    - label: Xử lý sự cố MCP
      href: /skills/mcp/debugging-mcp/
sidebar:
  order: 100
locale: vi
source_locale: zh-CN
source_revision: 'a2ed8d4'
translation_status: draft
translated_at: 2026-11-30
---

Trang này giúp bạn chọn bước kiểm tra tiếp theo từ biên bản thất bại. Ngoài thông báo đầu cuối được ghi rõ, các mục trong bảng đều là **phân loại triệu chứng, không phải nguyên văn lỗi được bảo đảm sẽ xuất hiện**; đừng dựa vào đó để đoán mã thoát cố định hay ý nghĩa lỗi máy chủ.

## Trước tiên giữ một trường hợp tái hiện tối thiểu

Ghi ứng dụng, phiên bản, hệ điều hành, thư mục làm việc, đầu vào, lỗi nguyên văn và kết quả mong đợi. Chỉ giữ tác vụ tối thiểu gây ra vấn đề; nhật ký phải loại bỏ thông tin xác thực và nội dung riêng tư.

Trên máy, trước tiên có thể kiểm tra trợ giúp mà không gọi mô hình:

```sh
codex --version
codex --help
codex exec --help
```

Trong lần biên tập này, ba lệnh trên đã thực sự chạy: đầu ra phiên bản là `codex-cli 0.162.1`, cả hai phần trợ giúp đều hiển thị cách dùng, tất cả mã thoát đều là 0. Sandbox còn xuất cảnh báo không thể tạo PATH aliases; trợ giúp thành công không chứng minh cài đặt, đăng nhập hay tác vụ mô hình đều bình thường. Các bước tái hiện lỗi dưới đây đều là **bước kiểm tra đề xuất, chưa gây sự cố trên tài khoản thật**.

## Cài đặt, thư mục, tham số và cấu hình

| Thông báo hoặc triệu chứng | Tái hiện tối thiểu / đầu vào kiểm tra | Căn cứ chẩn đoán | Sửa và kiểm tra lại |
|---|---|---|---|
| `command not found: codex` | Mở đầu cuối mới, chạy `codex --help` | shell chưa tìm thấy lệnh, không phải tác vụ mô hình thất bại | Theo [Cài CLI](/vi/guide/getting-started/install-cli/) để đối chiếu cách cài và `PATH`, rồi chạy lại cùng lệnh trợ giúp |
| Trợ giúp dùng được nhưng không tìm thấy tệp hoặc sửa nhầm dự án | Trong bản sao bài tập, đối chiếu thư mục hiện tại và đường dẫn tương đối của một tệp đã biết | Thư mục khởi chạy có thật là dự án đích không; tệp có tồn tại không | Vào đúng thư mục; trợ giúp trên máy xác nhận `-C` / `--cd <DIR>` chỉ định được thư mục làm việc gốc. Xem [Xử lý sự cố CLI](/vi/guide/cli/troubleshooting/) |
| Tham số không được nhận diện | So lệnh gốc với `codex --help`, `codex exec --help` | Tham số thuộc kênh nào, phiên bản cục bộ có liệt kê không | Chỉ giữ tham số có trong trợ giúp cục bộ; không sao chép từ công cụ hay phiên bản khác. Xem [Chế độ không tương tác](/vi/guide/cli/non-interactive-mode/) |
| Khởi động hoặc nạp bất thường sau khi sửa cấu hình | Giữ bản sao trước khi sửa, chỉ so một thay đổi cấu hình gần nhất | Cấp tệp, cú pháp và mục được phiên bản hiện tại hỗ trợ có khớp không | Hoàn tác thay đổi đơn lẻ này, rồi thêm từng mục theo [Cơ bản về cấu hình](/vi/guide/customization/configuration/config-basics/); không xóa cả thư mục cấu hình |

Khung lệnh tối thiểu đã được trợ giúp cục bộ xác nhận như sau; **ở đây chỉ đối chiếu tham số, chưa chạy tác vụ mô hình bên dưới**. Dùng sau khi xác nhận thư mục hiện tại là bản sao bài tập:

```sh
codex exec --cd . --sandbox read-only "Đọc README.md, tóm tắt mục đích và trích nguyên câu; không sửa tệp, không truy cập mạng."
```

Câu “không sửa” bằng ngôn ngữ tự nhiên là ràng buộc tác vụ, còn `--sandbox read-only` là giới hạn thực thi; cả hai đều không có nghĩa là cắt mọi liên lạc với dịch vụ mô hình. Ranh giới mạng xem [Sandbox và mạng](/vi/guide/foundations/sandbox-and-network/).

## Xác thực, mức sử dụng và quyền

| Thông báo hoặc triệu chứng | Tái hiện tối thiểu / đầu vào kiểm tra | Căn cứ chẩn đoán | Sửa và kiểm tra lại |
|---|---|---|---|
| Đăng nhập hoặc xác thực thất bại | Theo trang xác thực để kiểm tra `codex login status`, ghi thông báo đã khử dữ liệu nhạy cảm | Lệnh đã được cài chưa; danh tính hiện tại có khớp kênh đích không | Xử lý theo [Đăng nhập và xác thực](/vi/guide/getting-started/sign-in-and-authentication/); không đưa Token vào nhật ký |
| Đăng nhập rồi vẫn không có quyền truy cập hoặc bị giới hạn sử dụng | Xem tài khoản, không gian làm việc, gói và thông báo sử dụng hiện tại | Đây có phải vấn đề truy cập hoặc hạn mức thay vì cài đặt không | Lấy trang tài khoản và chính sách quản trị viên làm chuẩn; xem [Tài khoản và truy cập](/vi/guide/getting-started/account-plans-and-access/), không cài lại liên tục |
| Ghi tệp hoặc gọi công cụ bị từ chối | Trong bản sao, giữ bước bị từ chối, đường dẫn đích và mô tả quyền hiện tại, không mở rộng phạm vi kiểm tra | Do ranh giới tệp, phê duyệt bị từ chối hay chính sách tổ chức | Thu hẹp vào đường dẫn cho phép hoặc dừng thao tác; xem [Quyền và phê duyệt](/vi/guide/foundations/permissions-and-approvals/) và [Phê duyệt và Sandbox CLI](/vi/guide/cli/approvals-and-sandbox/) |
| Truy cập mạng thất bại | Ghi miền mà thao tác thất bại cần và giai đoạn xảy ra, không thử trang không liên quan | Ghi được tệp không có nghĩa được truy cập mạng; còn phải phân biệt cục bộ, Cloud và dịch vụ ngoài | Xem [Sandbox và mạng](/vi/guide/foundations/sandbox-and-network/) hoặc [Truy cập Internet trên Cloud](/vi/guide/web-and-cloud/internet-access/), không tắt ngay mọi ranh giới |

Căn cứ cho `codex login status` là trang xác thực trên trang này; lần này chưa chạy lệnh đó và chưa đọc thông tin xác thực. Mã trạng thái dịch vụ trả về phải được đối chiếu cùng nội dung phản hồi với hướng dẫn chính thức; trang này không khẳng định một con số chỉ có một nguyên nhân.

## Cloud, phần mở rộng và kết quả tác vụ

| Thông báo hoặc triệu chứng | Tái hiện tối thiểu / đầu vào kiểm tra | Căn cứ chẩn đoán | Sửa và kiểm tra lại |
|---|---|---|---|
| Cloud không truy cập được kho | Chọn một đích lẽ ra có quyền, ghi nhật ký đã khử dữ liệu nhạy cảm ở giai đoạn cấp quyền kho | Kết nối kho hay chuẩn bị môi trường thất bại | Đối chiếu cấp quyền theo [Kết nối GitHub](/vi/guide/web-and-cloud/connect-github/), rồi xem [Xử lý sự cố Cloud](/vi/guide/web-and-cloud/troubleshooting/) |
| Cloud thiếu biến hoặc phụ thuộc | Đối chiếu tên biến cần cho tác vụ, giai đoạn thiết lập và nhật ký, không in giá trị biến | Tên, phạm vi hay chuẩn bị môi trường có không khớp không | Sửa một mục theo [Secrets và biến](/vi/guide/web-and-cloud/secrets-and-variables/), thử lại cùng tác vụ |
| Tạo PR hoặc đẩy thất bại | Giữ nhánh đích và thông báo từ chối gốc, không đẩy lặp lại | Có thể liên quan quyền kho, bảo vệ nhánh hoặc yêu cầu quy trình | Đối chiếu theo [Tạo Pull Request](/vi/guide/web-and-cloud/create-pull-requests/), không sửa quy tắc bảo vệ để xóa lỗi |
| MCP không khởi động, thiếu công cụ hoặc hết thời gian | Mỗi lần chỉ giữ một máy chủ cần kiểm tra, ghi đường dẫn lệnh, nhật ký khởi động và giai đoạn kết nối | Phân biệt lớp cấu hình, truyền tải, xác thực và thực thi công cụ | Kiểm chứng từng lớp theo [Xử lý sự cố MCP](/vi/skills/mcp/debugging-mcp/); thiếu phụ thuộc và công cụ hết thời gian không phải cùng lỗi |
| Ngữ cảnh rối hoặc bỏ sót ràng buộc | Mở tác vụ mới với một đầu vào và một mục tiêu rõ ràng | Tác vụ mới còn thất bại không, ngữ cảnh cũ có xung đột không | Viết bàn giao ngắn, xem [Giữ tập trung](/vi/guide/context/keep-context-focused/) và [Nén](/vi/guide/context/compaction/) |
| exec thoát khác 0, hoặc trả lời thành công nhưng kết quả không đạt | Lưu lệnh, trạng thái thoát, nhật ký và sản phẩm thực tế; rà soát bằng kiểm tra độc lập | Phân biệt tiến trình thất bại với nội dung không đạt nghiệm thu, không chỉ nhìn câu trả lời cuối | Xem [Chế độ không tương tác](/vi/guide/cli/non-interactive-mode/) và [Kiểm chứng và rà soát thủ công](/vi/guide/foundations/verification-and-human-review/), chỉ sửa một mục đã được bằng chứng định vị |

## Ví dụ biên bản đầy đủ và viết lại cách xử lý lỗi

Dưới đây là mẫu báo cáo giả lập, không phải nhật ký sự cố thật của lần này:

```text
Kênh và phiên bản: CLI, điền đầu ra thực tế của codex --version
Hệ điều hành và thư mục: điền hệ điều hành; thư mục hiện tại là bản sao bài tập
Đầu vào tối thiểu: README.md; chỉ tóm tắt mục đích, không ghi tệp
Lệnh: dán lệnh thực sự đã chạy, bỏ thông tin xác thực
Mong đợi: trích nguyên câu trong README.md
Thực tế: dán lỗi nguyên văn, trạng thái thoát, giai đoạn xảy ra; chưa khởi chạy thì ghi chưa khởi chạy
Thay đổi gần nhất: chỉ sửa thư mục khởi chạy
Kiểm tra lại: trở về đúng bản sao để thử lại; ghi kết quả, không viết “chắc sẽ đạt”
```

Ví dụ sai: “Thấy lỗi quyền thì chuyển sang chế độ toàn quyền, rồi đổi mô hình, cài lại, xóa cấu hình.” Viết lại: “Giữ lỗi, xác nhận trước đích bị từ chối và chính sách đang có hiệu lực; chỉ chỉnh phạm vi tác vụ, thử lại cùng đầu vào tối thiểu.”

## Nghiệm thu và khôi phục sau khi sửa

1. Thử lại với đầu vào tối thiểu cũ và cùng điều kiện, đối chiếu kết quả mong đợi, không chỉ xem lỗi đã biến mất chưa.
2. Ghi thay đổi duy nhất, lệnh, trạng thái thoát, sản phẩm và mục chưa kiểm chứng. Kiểm tra chưa chạy phải ghi “chưa chạy”.
3. Nếu không hiệu quả, khôi phục cấu hình vừa sửa hoặc bản sao bài tập, không ghi đè công việc sẵn có của người dùng; xem [Hoàn tác và khôi phục](/vi/guide/getting-started/undo-and-recover/) để khôi phục tệp.
4. Nếu vẫn chưa xác định được, mang biên bản đã khử dữ liệu nhạy cảm đến [Nguồn chính thức](/vi/guide/reference/official-resources/), hoặc trở về [Phân luồng theo triệu chứng](/vi/guide/reference/troubleshooting/).
