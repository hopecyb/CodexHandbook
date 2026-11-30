---
caseCategory: creation
directoryOrder: 85
contentType: case
level: beginner
audiences: [creator, team]
outputs: [markdown]
editorialStatus: review
verification:
  kind: editorial
  checkedAt: "2026-11-30"
  summary: "Đã đối chiếu từng ô trong đáp án mẫu với bảy đoạn trích giả lập. Chưa kiểm thử đầu ra của mô hình hay đo tỷ lệ hoàn thành của người đọc độc lập."
assets:
  - path: /downloads/competitive-feature-matrix/competitive-feature-matrix-1.0.0.zip
    purpose: "Ba tài liệu giả lập có ngày tháng, bảng trống sáu ô, đáp án mẫu và ghi chú kiểm tra căn cứ."
    license: CC0-1.0
    version: 1.0.0
title: "Case: bảng so sánh tính năng đối thủ"
description: "So sánh khả năng bình luận, lịch sử phiên bản và xuất dữ liệu của hai sản phẩm giả định. Dẫn nguồn từng ô, tách kết luận có căn cứ khỏi vấn đề cần xác minh."
locale: vi
source_locale: zh-CN
source_revision: "f57773f"
translation_status: reviewed
translated_at: "2026-11-30"
reviewed_at: "2026-11-30"
---

Nhóm của bạn đang chọn công cụ quản lý công việc. Khách có thể bình luận không? Phiên bản cũ được lưu bao nhiêu ngày? Danh sách công việc có xuất trực tiếp sang CSV được không? Thứ cần bàn giao không phải bảng xếp hạng mà là **bảng gồm hai sản phẩm và ba câu hỏi**, để đồng nghiệp kiểm tra được từng câu trả lời và biết cần hỏi nhà cung cấp điều gì.

[Tải bộ bài tập ngoại tuyến (ZIP)](/downloads/competitive-feature-matrix/competitive-feature-matrix-1.0.0.zip) · [Xem các đoạn trích](/downloads/competitive-feature-matrix/starter/sources.md) · [Mở bảng trống](/downloads/competitive-feature-matrix/starter/matrix.md)

## 1. Chuẩn bị bảng làm việc

Giải nén, sao chép `starter/` thành thư mục mới `work/` và chỉ mở `work/`. Trong đó có `sources.md` (bảy đoạn trích có mã từ ba tài liệu) và `matrix.md` (bảng trống). Chưa mở đáp án mẫu. Bạn có thể tự điền bằng trình soạn thảo hoặc nhờ Codex; bài tập chính không cần kết nối mạng.

Bộ tài liệu tiếng Trung lấy mốc 2026-11-30. Chỉ so sánh bản dành cho nhóm của hai sản phẩm giả định **纸桥 2.0** và **页舟 3.1**. Ngày tài liệu mới hơn hay khả năng chuyển đổi định dạng tệp chỉ là manh mối, không phải cam kết về tính năng.

## 2. Điền một ô rồi áp dụng cùng tiêu chí cho năm ô còn lại

Q1 cho biết khách được mời có quyền bình luận nhưng không được sửa nội dung công việc. Vì vậy, ô đầu tiên của 纸桥 có thể ghi **“Đã xác nhận: khách được mời có thể bình luận nhưng không thể sửa nội dung công việc [Q1]”**. Viết “khách có thể sửa công việc” vẫn sai dù mã trích dẫn đúng.

| Tình trạng bằng chứng | Nội dung cần điền |
|---|---|
| Có câu trả lời rõ cho đúng phiên bản và vai trò | Ghi “Đã xác nhận”, nêu có, không hoặc con số; kèm mã đoạn và điều kiện áp dụng. |
| Hai tài liệu trả lời khác nhau cho cùng câu hỏi | Ghi “Nguồn mâu thuẫn — cần xác minh”, nêu cả hai ý và hai mã. Không đoán theo ngày tài liệu. |
| Tài liệu nhắc đến tính năng liên quan nhưng không trả lời câu hỏi | Ghi “Thiếu thông tin — cần xác minh”, nêu điều còn thiếu và dẫn đoạn gần nhất. |

Trong `work/`, bạn có thể giao việc như sau:

```text
Chỉ đọc sources.md và chỉ điền matrix.md. So sánh bản dành cho nhóm của 纸桥 2.0 và 页舟 3.1; không truy cập mạng hoặc đọc đáp án mẫu.
Mỗi ô phải có trạng thái, kết luận hoặc thông tin còn thiếu, và mã đoạn trích. Giữ rõ các điều kiện như khách, quản trị viên, xuất trực tiếp.
Nếu nguồn mâu thuẫn, trích cả hai câu cùng mã. Nếu tài liệu không cho biết số ngày thì không tự điền số.
Bên dưới bảng, viết một câu hỏi cụ thể cho nhà cung cấp về mỗi ô chưa xác minh được.
```

## 3. Lần ngược từng trích dẫn trước khi bàn giao

Từ từng ô trong sáu ô, tìm lại câu gốc trong `sources.md`. Khả năng khôi phục phiên bản cũ có chứng minh được thời hạn lưu không? “Chỉ có XLSX” và “tài liệu không nhắc tới CSV” có dẫn đến cùng một kết luận không? Khi hai văn bản nói khác nhau về cùng một phiên bản, bạn có giữ cả hai căn cứ không?

Bây giờ hãy mở [đáp án mẫu và giải thích từng ô](/downloads/competitive-feature-matrix/solution/matrix.md). Kết quả gồm **4 ô đã xác nhận, 1 ô có nguồn mâu thuẫn và 1 ô thiếu thông tin**. Đúng số lượng vẫn chưa đủ: mỗi kết luận phải được đoạn trích hỗ trợ, và mỗi vấn đề chưa rõ đều cần một câu hỏi cụ thể. Nếu bạn đã biến “không thấy đề cập” thành “không hỗ trợ”, hãy sửa riêng ô đó và ghi rõ câu gốc chứng minh điều gì.

Giữ tệp `work/matrix.md` của chính bạn để bàn giao, không nộp đáp án mẫu. Bài tập kiểm tra cách dẫn nguồn và suy luận chứ không chọn sản phẩm thắng cuộc.

## Tùy chọn: thử với sản phẩm thực

Xác định phiên bản, gói dịch vụ, vai trò và ngày tra cứu. Thay đoạn trích giả lập bằng nguồn chính thức, lưu URL và tên mục cho từng đoạn. Ghi nhận kết quả dùng thử nội bộ riêng với tài liệu công khai; giữ nguyên các câu hỏi còn mở cho tới khi nhà cung cấp trả lời. Để tái sử dụng bảng bằng chứng, xem [Skill nghiên cứu có nguồn](/vi/skills/examples/research-skill/) và [hướng dẫn kiểm tra nguồn](/vi/guide/quality/validate-sources/).
