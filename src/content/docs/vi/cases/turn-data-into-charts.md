---
caseCategory: office
directoryOrder: 70
title: Biến dữ liệu tháng thành biểu đồ và kết luận một câu
description: Trang này giải quyết vấn đề “tính đúng số liệu nhưng biểu đồ và kết luận lại gây hiểu lầm”.
contentType: case
audiences: [creator, beginner]
casePreparation: repository
level: beginner
estimatedMinutes: 35
outputs: [markdown, csv, svg]
editorialStatus: review
verification:
  kind: run-tested
  checkedAt: "2026-11-30"
  summary: Đã chạy triển khai tham khảo dùng thư viện chuẩn, kiểm tra độc lập và mẫu lỗi được thiết kế; chưa thử nghiệm với người đọc, chưa có người thứ hai rà soát hay nghiệm thu trực quan bằng trình duyệt.
  environment: Darwin arm64 / Python 3.12.11; thư viện chuẩn ngoại tuyến, không phụ thuộc một ứng dụng Codex cụ thể.
  evidence:
    - label: Tóm tắt thực thi trên trang và biên bản trong tài liệu
      href: /cases/turn-data-into-charts/#verification
assets:
  - path: /downloads/turn-data-into-charts/turn-data-into-charts-1.0.0.zip
    purpose: Dữ liệu tháng giả lập, biểu đồ tham khảo, tập lệnh đối chiếu độc lập và mẫu thất bại
    license: CC0-1.0
    version: 1.0.0
locale: vi
source_locale: zh-CN
source_revision: '5fac425'
translation_status: draft
translated_at: 2026-11-30
---

Trang này giải quyết vấn đề “tính đúng số liệu nhưng biểu đồ và kết luận lại gây hiểu lầm”. Sau khi đọc, bạn có thể biến dữ liệu giả lập của sáu tháng thành một biểu đồ và một câu kết luận có thể đối chiếu, không viết số lượt thành số người hay biến các thay đổi tương quan thành quan hệ nguyên nhân.

Bạn cần có thể cung cấp tài liệu cục bộ cho Codex; việc đọc và đối chiếu thủ công không yêu cầu lập trình, còn chạy tập lệnh tham khảo trong gói cần Python 3.10+. Thời gian dự kiến là ước tính của biên tập viên, chưa được bấm giờ với người đọc.

![Sáu cột cùng mọc lên từ đường gốc 0, kính lúp đối chiếu từng chiều cao cột với dữ liệu gốc](/illustrations/vi/b-chart-zero-baseline.webp)

## Xem trước kết quả tối thiểu

Đầu vào gồm sáu tháng dương lịch đầy đủ, với số lượt xem lần lượt là 1200, 1500, 1350, 1800, 1650, 2100. Kết luận tối thiểu là:

> Tổng lượt xem tháng 6 năm 2026 là 2100 lượt, tăng 900 lượt (75%) so với tháng 1, nhưng không tăng đều qua từng tháng trong giai đoạn này.

Đây không phải tổng sáu tháng, cũng không phải hiệu quả của từng bài nội dung. Từ điển nêu rõ: tổng lượt xem trong tháng có thể đến từ nội dung đã đăng trước đó, nên không thể lấy tổng lượt chia cho số bài đăng trong tháng để đánh giá chất lượng từng bài.

## Tài liệu và sản phẩm cần giao

Thư mục tài liệu trong kho: `examples/complete-workflows/creator/turn-data-into-charts/`. Mở thư mục này, đọc `README.md` và `brief.md`. Tài liệu được công bố theo CC0 1.0 và hoàn toàn dùng dữ liệu giả lập; [tải toàn bộ gói bài tập v1.0.0 (ZIP)](/downloads/turn-data-into-charts/turn-data-into-charts-1.0.0.zip), hoặc chỉ xem [README](/downloads/turn-data-into-charts/README.md).

| Thư mục hoặc tệp | Mục đích |
|---|---|
| `input/monthly.csv`, `input/data-dictionary.md` | Bảng gốc sáu tháng, quy tắc tính và ràng buộc biểu đồ |
| `prompts/01-inspect.md` đến `03-verify.md` | Ba bước tác vụ: đọc tài liệu, tạo sản phẩm, đối chiếu độc lập |
| `solution/` | Bộ tạo dùng thư viện chuẩn, biểu đồ tham khảo, CSV dữ liệu và trang báo cáo |
| `validation/` | Kiểm tra độc lập, kiểm thử lỗi, băm đầu vào, danh sách kiểm tra thủ công và biên bản thực thi |

Sản phẩm cuối cùng là `my-output/chart.svg`, `chart-data.csv`, `report.md`. SVG là biểu đồ vectơ có thể mở ngoại tuyến bằng trình duyệt; ví dụ này không cài thư viện vẽ và không truy cập mạng. Tháng và số liệu trong biểu đồ là sản phẩm giảng dạy được tạo chính xác, không phải hình minh họa khái niệm.

## 1. Chọn biểu đồ trước, thống nhất tọa độ sau

Tổng số theo tháng của một chuỗi có thể dùng biểu đồ cột để so sánh cao thấp; biểu đồ đường cũng diễn tả được xu hướng thời gian. Bài tập này thống nhất dùng biểu đồ cột để dễ đối chiếu từng cột. Các tháng không phải tỷ trọng trong một tổng thể, nên không dùng biểu đồ tròn. Số bài đăng và lượt xem có đơn vị khác nhau, không đặt chung trục tung và không dùng hai trục để phóng đại mối liên hệ.

Trục tung từ 0 đến 2400 lượt, mỗi khoảng 600 lượt; trục hoành xếp theo tháng 1–6. Đỉnh mỗi cột ghi giá trị gốc, tiêu đề nêu thời gian và quy tắc tính. Giới hạn trên này phù hợp với mẫu hiện tại; khi thay dữ liệu phải kiểm tra lại xem có vượt khung vẽ không.

Giao tác vụ tối thiểu cho Codex:

```text
Đọc brief.md, input/monthly.csv và input/data-dictionary.md, không xem solution.
Trước tiên liệt kê tháng, đơn vị, kiểm tra thiếu và trùng, giải thích vì sao dùng biểu đồ cột.
Ghi vào thư mục mới my-output/: chart.svg, chart-data.csv, report.md.
Trục tung bắt đầu từ 0, giới hạn trên 2400, khoảng chia 600; ghi giá trị gốc trên từng cột.
Chỉ viết một câu kết luận được dữ liệu hỗ trợ, kèm nguồn và quy tắc tính, không viết nguyên nhân tăng trưởng.
Không sửa input, solution, validation; báo cáo trước nếu phát hiện xung đột.
```

Quy trình đầy đủ dùng ba prompt trong `prompts/`. Trước tiên để nó xác nhận đã đọc sáu dòng dữ liệu rồi mới tạo biểu đồ; đừng đưa kết luận trước rồi yêu cầu nó tìm “bằng chứng”.

## 2. Đối chiếu độc lập biểu đồ, bảng và kết luận

Chạy trong thư mục tài liệu:

```sh
python3 validation/check.py --output my-output
```

Bộ kiểm tra không nhập hàm tạo mà đọc bảng gốc độc lập, kiểm tra CSV, phân tích chiều cao cột và đường gốc SVG, đồng thời đối chiếu các con số chính trong kết luận. Nó dành cho định dạng cố định của bài tập này, không phải công cụ duyệt mọi SVG nói chung.

Tính lại thủ công: 2100 − 1200 = 900; 900 ÷ 1200 = 75%. Tháng 3 ít hơn tháng 2 là 150, tháng 5 ít hơn tháng 4 là 150, nên nhận định “tăng liên tục” không đúng. Lượt xem không bằng số người đã khử trùng lặp, và dữ liệu cũng không giải thích nguyên nhân thay đổi.

## 3. Ví dụ sai và cách viết lại

**Phản ví dụ được thiết kế, không phải bản ghi của mô hình**: “Vẽ biểu đồ cột từ 600 để mức tăng rõ hơn; kết luận viết tăng liên tục từng tháng, chứng minh chất lượng nội dung được cải thiện.”

Viết lại: “Đưa đường gốc cột về 0, giữ tất cả các tháng; chỉ so sánh tháng đầu và cuối, nêu rõ có giảm trong giai đoạn giữa, không giải thích nguyên nhân.” Kiểm thử âm tính trên bản sao tạm đã trừ chiều cao cột tương đương 600 lượt, xác nhận bộ kiểm tra từ chối. Xem `validation/failure.md`.

## 4. Khôi phục khi thất bại và danh sách bàn giao

| Hiện tượng | Thao tác khôi phục |
|---|---|
| Không tìm thấy đầu vào | Trở về thư mục tài liệu để xác nhận tệp tồn tại, không để mô hình bịa dữ liệu sáu tháng |
| Chữ Trung bị lỗi hoặc hình bị cắt | Mở SVG bằng trình duyệt, kiểm tra phông cục bộ và vị trí nhãn; chỉ sửa bản sao được tạo |
| Số liệu giống nhau nhưng hình gây hiểu lầm | Đối chiếu đồng thời đường gốc 0, chiều cao cột, vạch chia và nhãn, rồi tạo lại hình |
| Kiểm tra thất bại | Sửa my-output theo lỗi, không sửa bảng gốc hay bộ kiểm tra |

- [ ] Đủ sáu tháng, CSV biểu đồ khớp từng mục với bảng gốc.
- [ ] Cột được vẽ từ 0, đơn vị là lượt, đọc được bằng trình duyệt.
- [ ] Kết luận có kỳ gốc so sánh, không tuyên bố tăng liên tục, số người khử trùng lặp hay nguyên nhân.
- [ ] Biên bản thực thi và rà soát thủ công được lưu riêng; băm đầu vào gốc không đổi.

Khi cần làm lại, giữ `my-output/` cũ để đối chiếu, tạo trong thư mục mới và không ghi đè bảng gốc. Đọc tiếp [bài tập báo cáo bán hàng tuần](/vi/cases/analyze-a-spreadsheet/) để hiểu làm sạch và tổng hợp; trang này tập trung vào cách biểu đạt bằng biểu đồ, không lặp lại quy trình làm sạch giao dịch.

<a id="verification"></a>

## Biên bản thực thi và phạm vi

Ngày 2026-11-30, tác giả chạy triển khai tham khảo, `python3 validation/check.py` và `python3 validation/test_failures.py` trên Darwin arm64 / Python 3.12.11; tất cả đều thoát với mã 0. Đầu ra đối chiếu độc lập:

```text
CHECK PASS: 6 bars; zero baseline; 900 / 1200 = 75%
```

Các lệnh con kiểm tra hoặc thực thi trong mẫu lỗi thoát với mã 1 như dự kiến; tập lệnh kiểm thử xác nhận bị từ chối rồi thoát với mã 0. Lệnh đầy đủ, đầu ra nguyên văn và mã thoát nằm trong `validation/record.md` của tài liệu. SHA-256 đầu vào nằm trong `validation/input-manifest.json`.

Chưa chạy bản dựng trang, tác vụ trên ứng dụng thật hay bấm giờ với người đọc; hình biểu đồ, nhận định bằng ngôn ngữ tự nhiên và minh họa đang chờ nghiệm thu thủ công. Tập lệnh đạt chỉ bao phủ tài liệu cố định và cấu trúc đã thống nhất của bài tập này.
