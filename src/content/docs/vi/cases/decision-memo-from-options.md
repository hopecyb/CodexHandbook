---
caseCategory: office
directoryOrder: 90
title: "Từ ba phương án đến bản ghi nhớ quyết định có thể kiểm tra căn cứ"
description: "Trang này giải quyết vấn đề đã đọc hết tài liệu phương án nhưng chỉ chọn bằng chứng có lợi khi đề xuất."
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
      href: /cases/decision-memo-from-options/#verification
assets:
  - path: /downloads/decision-memo-from-options/decision-memo-from-options-1.0.0.zip
    purpose: Tài liệu ba phương án giả lập, bản ghi nhớ tham khảo, tập lệnh đối chiếu độc lập và phản ví dụ
    license: CC0-1.0
    version: 1.0.0
locale: vi
source_locale: zh-CN
source_revision: '31845b5'
translation_status: draft
translated_at: 2026-11-30
---

Trang này giải quyết vấn đề “đã đọc hết tài liệu phương án nhưng chỉ chọn bằng chứng có lợi khi đề xuất”. Sau khi đọc, bạn có thể đặt ba phương án giả lập lên cùng tiêu chuẩn, viết bản ghi nhớ quyết định có bằng chứng phản đối, rủi ro và điều kiện thay đổi đề xuất.

Bạn cần cung cấp được tài liệu cục bộ cho Codex; đọc và đối chiếu thủ công không cần lập trình, chạy tập lệnh tham khảo trong gói cần Python 3.10+. Thời gian dự kiến do biên tập viên ước tính, chưa bấm giờ với người đọc.

![Bằng chứng của ba phương án đặt lên cùng một bàn cân, rủi ro của phương án được đề xuất vẫn được giữ lại](/illustrations/vi/b-balanced-evidence.webp)

## Ví dụ tối thiểu: đề xuất phải kèm bằng chứng phản đối

> Đề xuất B có điều kiện: B đáp ứng ngân sách, thời hạn, yêu cầu xuất dữ liệu và hỗ trợ bảo trì luân phiên; nhưng tốn hơn A 1.200 nhân dân tệ, chờ thêm 3 ngày, chưa biết giá gia hạn và chưa thực nghiệm xuất tệp đính kèm. Không thanh toán trước khi kiểm chứng và xác nhận báo giá.

Mục tiêu ở đây không phải làm đề xuất nghe chắc chắn, mà để đồng nghiệp hỏi được “tài liệu nào ủng hộ, thay đổi nào sẽ bác bỏ nó”. Đây là bài tập phương án cộng tác văn phòng giả lập, không phải tư vấn mua sắm thực tế.

## Tài liệu và cơ sở so sánh thống nhất

Thư mục tài liệu trong kho: `examples/complete-workflows/creator/decision-memo-from-options/`. Đầu vào, bài viết và mã đều là tài liệu giả lập nguyên gốc, công bố theo CC0 1.0; [tải toàn bộ gói bài tập v1.0.0 (ZIP)](/downloads/decision-memo-from-options/decision-memo-from-options-1.0.0.zip), hoặc chỉ xem [README](/downloads/decision-memo-from-options/README.md).

| Tài liệu | Mục đích |
|---|---|
| `input/criteria.md` | Điều kiện bắt buộc về ngân sách, thời gian, xuất dữ liệu; ưu tiên về quyền và luân phiên |
| `input/option-A.md` đến `option-C.md` | Ba phương án, mỗi bằng chứng có mã ổn định như A-1 |
| `brief.md`, `prompts/` | Phạm vi tác vụ và prompt ba bước |
| `solution/` | Ma trận tham khảo, bản ghi nhớ, tập lệnh tổ chức cố định và mẫu |
| `validation/` | Kiểm tra số liệu/nguồn độc lập, phản ví dụ thiên lệch, danh sách thủ công và biên bản |

Điều kiện bắt buộc phải được đáp ứng: phí cố định năm đầu ≤2.400 nhân dân tệ, thiết lập ≤7 ngày, hỗ trợ xuất CSV. Ưu tiên là tiện ích chỉ so sánh sau khi đáp ứng điều kiện: quyền theo vai trò và bảo trì luân phiên. Không tạo “điểm tổng hợp 98” vô căn cứ, cũng không gọi phí cố định năm đầu là tổng chi phí dài hạn.

## 1. Lập ma trận trước, đừng vội đề xuất

```text
Đọc brief.md và toàn bộ tài liệu input/, không xem solution.
Lập matrix.csv trước: option,cost_cny,setup_days,csv_export,eligible,evidence.
So sánh thống nhất phí cố định năm đầu, thời gian thiết lập, xuất CSV; xét điều kiện bắt buộc trước rồi mới so ưu tiên.
Cột evidence giữ ba mã nguồn của mỗi phương án, phân cách bằng dấu chấm phẩy; eligible dùng yes/no.
Đặt kết quả vào my-output/ mới tạo, không sửa input, solution, validation.
Với mỗi phương án, nêu cả bằng chứng ủng hộ và phản đối; chưa biết thì ghi chưa biết, không bịa điểm hoặc lợi ích hiệu suất.
```

| Phương án | Phí cố định năm đầu | Thời gian thiết lập | Điều kiện bắt buộc |
|---|---:|---:|---|
| A | 600 nhân dân tệ | 2 ngày | Đạt |
| B | 1.800 nhân dân tệ | 5 ngày | Đạt |
| C | 3.600 nhân dân tệ | 10 ngày | Không đạt cả chi phí lẫn thời hạn |

Cả ba đều tuyên bố hỗ trợ xuất CSV, nhưng “hỗ trợ” không có nghĩa tính toàn vẹn tệp đính kèm đã được thử nghiệm. Trích dẫn phải chỉ tới tệp và mã bằng chứng, như `input/option-B.md, B-3`; “theo tài liệu” không đủ để kiểm tra lại.

## 2. Viết đề xuất cùng rủi ro và điều kiện tạm dừng

Tiếp tục dùng `prompts/02-produce.md` trong gói: viết `memo.md`, gồm đề xuất và điều kiện, so sánh mặt thuận/nghịch của ba phương án, đánh đổi, điểm chưa biết và bước tiếp theo.

Quyền và bảo trì luân phiên của B hợp ưu tiên của nhóm, nhưng đó không phải mức tăng năng suất đã đo được. Không được bỏ qua lợi thế giá thấp và thiết lập nhanh của A; C có quyền chi tiết vẫn không bù được vượt ngân sách và thời hạn. Giữ ưu điểm thật của phương án không được chọn giúp lộ rõ đề xuất phụ thuộc những điều kiện nào.

Đáp án tham khảo yêu cầu vai A thử xuất tệp đính kèm trước 2026-06-10, vai B xác nhận báo giá gia hạn trước khi mua; chưa hoàn thành thì không thanh toán. Khi B xuất thất bại, tạm dừng đề xuất, không mặc định A chắc chắn giải quyết được; khi ngân sách thu hẹp còn 1.000 nhân dân tệ, B không còn đáp ứng điều kiện, A cũng cần kiểm tra lại yêu cầu quyền.

Tập lệnh tham khảo chỉ tổ chức tài liệu cố định thành đáp án mẫu, không phải bộ máy quyết định tổng quát; đổi tài liệu thì không thể bê nguyên đề xuất B.

## 3. Sai do bị thuyết phục và cách viết lại

**Phản ví dụ được thiết kế, không phải bản ghi mô hình**, xem `validation/failures/biased-memo.md`:

> Đề xuất B. Quyền và luân phiên chứng tỏ nó phù hợp nhất, A ít chức năng, C giá cao; dùng B chắc chắn tăng hiệu suất, cứ thanh toán ngay.

Nó không tính sai mọi con số, mà lọc bỏ bằng chứng phản đối đề xuất, biến điều chưa biết thành chắc chắn. Ngay cả khi bảng so sánh đúng, bản viết này vẫn không đạt.

Viết lại: “Đề xuất B có điều kiện, giữ lợi thế giá thấp và thiết lập nhanh của A, nêu rõ giá gia hạn và rủi ro tệp đính kèm của B, không thanh toán trước khi kiểm chứng.” Không thể chỉ thêm vài mã nguồn ở phụ lục trong khi nội dung chính tiếp tục nói B không có rủi ro.

## 4. Đối chiếu và khôi phục khi thất bại

Chạy trong thư mục tài liệu:

```sh
python3 validation/check.py --output my-output
```

Kiểm tra độc lập trích báo giá và số ngày từ tài liệu gốc, xét lại điều kiện bắt buộc, kiểm tra ma trận, mã nguồn và điều kiện cần thiết. Kiểm thử âm giữ ma trận đúng, thay bằng bản ghi nhớ thiên lệch để xác nhận bị từ chối. **Có đủ mã không có nghĩa nội dung công bằng**, kiểm tra tự động không thay được đọc duyệt thủ công.

- [ ] Mỗi sự kiện quan trọng truy xuất được ba tài liệu, không bịa lợi ích hoặc chi phí dài hạn.
- [ ] Giữ bằng chứng phản đối phương án đề xuất, giữ ưu điểm phương án bị loại.
- [ ] Chênh chi phí 1.800 − 600 = 1.200 nhân dân tệ; chênh thời gian 5 − 2 = 3 ngày.
- [ ] Đủ điểm chưa biết, người chịu trách nhiệm xác nhận, hạn chót và điều kiện tạm dừng.
- [ ] Đọc ngược một lần: nếu muốn phản đối B, bản viết hiện tại có cung cấp bằng chứng trung thực không?

Khi điều kiện bắt buộc đổi, giữ ma trận cũ trước rồi xét lại, không chỉ sửa câu đề xuất. Khi nguồn mâu thuẫn, liệt kê xung đột và tạm dừng kết luận chắc chắn; kiểm tra thất bại thì chỉ sửa `my-output/`, không đổi tài liệu gốc để chiều kết luận. Đọc tiếp [kiểm chứng kết quả](/vi/guide/quality/), hoặc trở về [tình huống thực hành](/vi/cases/).

<a id="verification"></a>

## Biên bản chạy và phạm vi

Ngày 2026-11-30, tác giả chạy triển khai tham khảo, `python3 validation/check.py` và `python3 validation/test_failures.py` trên Darwin arm64 / Python 3.12.11, tất cả thoát 0. Đầu ra đối chiếu độc lập:

```text
CHECK PASS: A/B eligible; C excluded; evidence IDs and conditions present
```

Lệnh con kiểm tra hoặc thực thi trong mẫu thất bại thoát 1 như dự kiến; tập lệnh kiểm thử xác nhận việc từ chối rồi thoát 0. Xem lệnh đầy đủ, đầu ra nguyên văn và mã thoát ở `validation/record.md` trong tài liệu. SHA-256 đầu vào nằm ở `validation/input-manifest.json`.

Chưa chạy bản dựng trang, tác vụ trên ứng dụng thật hoặc bấm giờ người đọc; hình ảnh biểu đồ, đánh giá ngôn ngữ tự nhiên và minh họa còn chờ nghiệm thu thủ công. Tập lệnh đạt chỉ bao phủ tài liệu cố định và cấu trúc đã thỏa thuận của bài này.
