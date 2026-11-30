---
caseCategory: office
directoryOrder: 80
title: "Xem trước rồi mới sắp xếp tài liệu hàng loạt"
description: "Trang này giải quyết vấn đề một loạt tài liệu có tên, định dạng và trường không thống nhất, làm sao chuẩn hóa mà không mất bản gốc."
contentType: case
audiences: [creator, beginner]
casePreparation: repository
level: beginner
estimatedMinutes: 40
outputs: [markdown, csv]
editorialStatus: review
verification:
  kind: run-tested
  checkedAt: "2026-11-30"
  summary: "Đã chạy triển khai tham khảo dùng thư viện chuẩn, kiểm tra độc lập và mẫu thất bại được thiết kế; chưa có người đọc thử nghiệm, người thứ hai rà soát hoặc nghiệm thu hình ảnh trên trình duyệt."
  environment: "Darwin arm64 / Python 3.12.11; thư viện chuẩn ngoại tuyến, không phụ thuộc ứng dụng Codex cụ thể."
  evidence:
    - label: Tóm tắt chạy trên trang này và biên bản trong tài liệu
      href: /cases/batch-clean-documents/#verification
assets:
  - path: /downloads/batch-clean-documents/batch-clean-documents-1.0.0.zip
    purpose: Tài liệu giả lập lộn xộn, tập lệnh xem trước và hoàn tác, kết quả tham khảo và mẫu thất bại
    license: CC0-1.0
    version: 1.0.0
locale: vi
source_locale: zh-CN
source_revision: '03b75ef'
translation_status: draft
translated_at: 2026-11-30
---

Trang này giải quyết vấn đề “một loạt tài liệu có tên, định dạng và trường không thống nhất, làm sao chuẩn hóa mà không mất bản gốc”. Sau khi đọc, bạn có thể duyệt bản xem trước rồi chuẩn hóa ba tài liệu văn bản thuần giả lập thành các bản sao và bảng trường, đồng thời hoàn tác kết quả tạo trong lần này.

Bạn cần cung cấp được tài liệu cục bộ cho Codex; đọc và đối chiếu thủ công không cần lập trình, chạy tập lệnh tham khảo trong gói cần Python 3.10+. Thời gian dự kiến do biên tập viên ước tính, chưa bấm giờ với người đọc.

![Tài liệu lộn xộn đi qua cổng xem trước rồi thành các bản sao ngay ngắn, bản gốc nằm ở khay riêng](/illustrations/vi/b-document-preview-gate.webp)

## Khác gì với bài tập “sắp xếp tệp”

[Sắp xếp tệp, xử lý thế nào khi trùng tên](/vi/guide/context/file-and-folder-context/#organize-files) luyện ngữ cảnh thư mục và xử lý trùng tên. Trang này không di chuyển một loạt tệp nữa, mà xử lý tên trường tương đương, định dạng ngày và cấu trúc **bên trong tệp**, đồng thời xuất bảng trường truy xuất được nguồn.

Phạm vi là ba tệp văn bản thuần UTF-8, không gồm kiểu Word, bố cục PDF hoặc nhận dạng bản quét. Chuẩn hóa tên tệp chỉ là một phần bàn giao; txt gốc luôn được giữ lại.

## Ví dụ tối thiểu và tài liệu

`日期：2026/06/03`, `主题：选题会` trong `零散记录 甲.txt` được chuyển thành `documents/2026-06-03_DOC-01.md`, bảng trường ghi `DOC-01,2026-06-03,选题会,角色甲`. Nội dung chỉ được bỏ khoảng trắng bên ngoài, không biên tập lại “确认两篇草稿”.

Thư mục tài liệu trong kho: `examples/complete-workflows/creator/batch-clean-documents/`. Mọi vị trí tên người đều là vai giả lập, tài liệu theo CC0 1.0. [Tải toàn bộ gói bài tập v1.0.0 (ZIP)](/downloads/batch-clean-documents/batch-clean-documents-1.0.0.zip), hoặc chỉ xem [README](/downloads/batch-clean-documents/README.md).

| Tài liệu | Nội dung |
|---|---|
| `brief.md`, `input/rules.md` | Phạm vi sửa, tên trường tương đương, quy tắc ngày và đặt tên |
| `input/*.txt` | Ba tài liệu giả lập có tên và dấu hai chấm không thống nhất |
| `prompts/` | Đọc trước, rồi xem trước và thực thi, cuối cùng đối chiếu |
| `solution/clean.py`, `solution/preview.json`, `solution/reference/` | Công cụ tham khảo dùng thư viện chuẩn, bản xem trước và bản sao bàn giao |
| `validation/` | Giá trị kỳ vọng độc lập, băm đầu vào, kiểm thử thất bại/hoàn tác và biên bản |

## 1. Phải xem trước khi thực thi

```text
Đọc brief.md, input/rules.md và ba txt, không xem solution.
Liệt kê tên nguồn, tên đích, mã, ngày, tiêu đề, người phụ trách và quyết định xử lý nội dung.
Thống nhất ngày theo YYYY-MM-DD; ánh xạ ID/编号, 主题/标题, 内容/正文 theo quy tắc.
Xuất preview.json trước, không ghi tài liệu cuối, đợi tôi kiểm tra ba ánh xạ.
Thiếu trường, ID trùng, trường lạ hoặc ngày không hợp lệ thì dừng, không đoán.
Giữ nguyên bản gốc, chỉ ghi kết quả vào my-output/ mới tạo.
```

Kiểm tra thủ công từng tên đích và ngày, đồng thời xem nội dung có bị xóa hoặc sửa ngoài ý muốn không. Xem trước không chỉ là số đếm “sẽ xử lý 3 tệp”. `prompts/02-produce.md` trong gói yêu cầu dừng ở đây để xác nhận, không tự nối xem trước với thực thi bằng một chỉ dẫn.

Lệnh xem trước của công cụ tham khảo như sau. Chạy trong thư mục tài liệu, cần Python 3.10+:

```sh
python3 solution/clean.py preview --plan preview.json
```

Lệnh không tạo tài liệu cuối; bản xem trước chứa SHA-256 của tệp nguồn (dấu vân tay để kiểm tra byte có đổi không) và toàn bộ trường. Nếu đã có bản xem trước cùng tên, công cụ từ chối ghi đè; sau khi kiểm tra hãy chọn tên mới.

## 2. Tạo bản sao và bảng trường sau khi xác nhận

Sau khi xác nhận bản xem trước, chạy riêng:

```sh
python3 solution/clean.py apply --plan preview.json --output my-output
python3 validation/check.py --output my-output
```

Bàn giao gồm ba tệp `documents/*.md`, `fields.csv`, `execution.json`. Công cụ đọc lại bản gốc, so sánh toàn bộ bản xem trước với nội dung hiện tại; đầu vào đổi hoặc bản xem trước bị sửa tay thì dừng. Thư mục đầu ra phải chưa tồn tại; nếu đã có thì không ghi đè hay tự thêm hậu tố.

Bộ kiểm tra độc lập không gọi hàm làm sạch, dùng ba bộ giá trị kỳ vọng cố định để kiểm tra tên, nội dung, trường và băm bản gốc. Mở lại ba tài liệu bằng tay: mã, ngày và người phụ trách phải tương ứng từng mục với bản gốc. Đúng số tệp không có nghĩa đúng nội dung.

## 3. Ví dụ sai và cách viết lại

**Phản ví dụ được thiết kế**: “Đổi tất cả tài liệu về một định dạng, trùng tên thì ghi đè, thiếu người phụ trách thì tự bổ sung.” Cách này nhầm lẫn trùng tên với trùng nội dung và còn bịa bản ghi.

Viết lại: “Thiếu trường thì liệt kê vấn đề, không điền tên người; duyệt ba ánh xạ trước; thư mục mới đã có thì dừng. Giữ bản gốc, thống nhất cấu trúc trên bản sao.” Kiểm thử âm đã thực sự bao phủ bản xem trước lỗi thời, bản xem trước bị sửa, thực thi lặp và hoàn tác sau khi chỉnh sửa; đây không phải bản ghi hội thoại mô hình.

## 4. Hoàn tác mà không mất sửa đổi về sau

Chỉ hoàn tác kết quả tạo trong lần này chưa bị chỉnh sửa:

```sh
python3 solution/clean.py rollback --output my-output
```

Hoàn tác xóa **toàn bộ thư mục sản phẩm của lần này**, giữ nguyên bản gốc; trước khi chạy, xác nhận còn cần sản phẩm không, lưu bản sao riêng nếu cần. Công cụ đối chiếu danh sách thực thi, băm tệp và tệp/thư mục bổ sung. Nếu kết quả đã bị sửa, bản gốc đổi hoặc có thêm tệp trong thư mục, nó từ chối xóa, giữ nguyên hiện trạng để kiểm tra thủ công, không ép dọn sạch.

| Hiện tượng | Bước tiếp theo |
|---|---|
| Đầu vào đổi, bản xem trước lỗi thời | Đọc diff, tạo lại bằng tên bản xem trước mới rồi xác nhận |
| Đầu ra đã tồn tại | Giữ thư mục cũ, dùng đường dẫn đích mới còn trống |
| Thiếu trường hoặc ID trùng | Quay lại tài liệu gốc để đối chiếu, không sửa bộ kiểm tra để lách |
| Hoàn tác bị từ chối | Xem danh sách thực thi và sửa đổi về sau, lưu riêng nội dung cần giữ rồi quyết định thủ công |

- [ ] Xác nhận thủ công ba bản xem trước, không chỉ xác nhận số lượng.
- [ ] Ba tài liệu và bảng trường tương ứng từng mục, nội dung không bị viết lại.
- [ ] Băm đầu vào không đổi, danh sách thực thi truy xuất được nguồn.
- [ ] Thử từ chối và hoàn tác trên bản sao tạm; thư mục bàn giao cuối vẫn được giữ.

Đọc tiếp [kiểm chứng kết quả](/vi/guide/quality/). Cơ chế hoàn tác trong ví dụ này đến từ “không sửa bản gốc”, không phải cam kết khôi phục mọi tệp đã bị ghi đè.

<a id="verification"></a>

## Biên bản chạy và phạm vi

Ngày 2026-11-30, tác giả chạy triển khai tham khảo, `python3 validation/check.py` và `python3 validation/test_failures.py` trên Darwin arm64 / Python 3.12.11, tất cả thoát 0. Đầu ra đối chiếu độc lập:

```text
CHECK PASS: 3 names, bodies, fields; input hashes unchanged
```

Lệnh con kiểm tra hoặc thực thi trong mẫu thất bại thoát 1 như dự kiến; tập lệnh kiểm thử xác nhận việc từ chối rồi thoát 0. Xem lệnh đầy đủ, đầu ra nguyên văn và mã thoát ở `validation/record.md` trong tài liệu. SHA-256 đầu vào nằm ở `validation/input-manifest.json`.

Chưa chạy bản dựng trang, tác vụ trên ứng dụng thật hoặc bấm giờ người đọc; hình ảnh biểu đồ, đánh giá ngôn ngữ tự nhiên và minh họa còn chờ nghiệm thu thủ công. Tập lệnh đạt chỉ bao phủ tài liệu cố định và cấu trúc đã thỏa thuận của bài này.
