---
verification:
  kind: run-tested
  checkedAt: "2026-11-30"
  environment: "macOS arm64 / Python 3.12.11; mẫu cục bộ đi kèm."
  summary: "Trên mẫu cố định, đối chiếu theo mã 20 phản hồi và 14 người dùng khác nhau; không suy rộng ra tổng thể hay nguyên nhân kỹ thuật."
  evidence:
    - label: "Mẫu, tiêu chí nghiệm thu và cách chạy lại"
      href: /downloads/feedback-evidence/README.md
assets:
  - path: /downloads/feedback-evidence/feedback-evidence-1.0.0.zip
    purpose: "20 phản hồi, bảng trống, đáp án phân nhóm và script kiểm tra"
    license: CC0-1.0
    version: 1.0.0
title: Nghiên cứu và học
description: Lối vào case khảo sát, so sánh và học có nguồn — trọng tâm truy xuất, trích dẫn và ranh giới kết luận.
locale: vi
source_locale: zh-CN
source_revision: '40f2b17'
translation_status: draft
translated_at: '2026-12-22'
---

Khác biệt lớn nhất giữa tác vụ nghiên cứu và «hỏi-đáp» thường là:

> **Bạn không chỉ muốn một câu trả lời, còn muốn biết câu trả lời đến từ đâu và đáng tin đến đâu.**

## Lối vào nhóm này

- [Bảng so sánh tính năng đối thủ](/vi/cases/use-cases/research-and-learning/competitive-feature-matrix/) — Tải các đoạn trích và bảng trống của hai sản phẩm giả định, điền đủ sáu ô rồi đối chiếu từng kết luận với câu gốc.

<span id="feedback-evidence"></span>

## Sắp xếp 20 phản hồi người dùng thành bảng vấn đề

“Tải lên bị kẹt ở bước cuối” và “thanh toán kẹt chờ đối soát thủ công” đều dùng chữ “kẹt”: có phải cùng một vấn đề không? [Tải gói bài tập phản hồi người dùng (ZIP)](/downloads/feedback-evidence/feedback-evidence-1.0.0.zip). Đầu vào là `starter/feedback.csv`: mỗi dòng có mã phản hồi, mã người dùng và nguyên văn. Đầu ra là bảng vấn đề cho phép lần theo mã để tìm lại nguyên văn. Tài liệu viết bằng tiếng Trung giản thể.

<figure class="workshop-illustration">
  <img src="/illustrations/en/feedback-evidence.webp" srcset="/illustrations/en/feedback-evidence-560.webp 560w, /illustrations/en/feedback-evidence.webp 960w" sizes="(max-width: 42rem) calc(100vw - 3rem), 38rem" width="960" height="540" alt="Nhiều phiếu phản hồi có cùng dấu được kẹp lại với nhau, một phiếu có dấu riêng được giữ tách ra." loading="lazy" decoding="async">
  <figcaption>Một người có thể viết nhiều phản hồi; ý kiến chỉ xuất hiện một lần cũng phải được giữ lại và tra được.</figcaption>
</figure>

```text
Theo tiêu đề cột của starter/issues-template.csv, sắp xếp starter/feedback.csv thành my-issues.csv. Gom nhóm theo đúng khâu và hiện tượng; mỗi phản hồi chỉ thuộc một vấn đề chính. Ghi riêng số phản hồi và số người dùng khác nhau trong nhóm, liệt kê đủ mã phản hồi (cách nhau bằng dấu cách), mỗi nhóm trích một câu nguyên văn kèm mã. Ý kiến chỉ một người nêu cũng giữ lại, còn nguyên nhân chưa được chứng minh thì viết lại thành câu hỏi cần xác minh. Giữ tên cột tiếng Trung giản thể của bảng gốc, trích nguyên văn từng chữ, không chuyển đổi kiểu chữ. Báo thêm tổng số người không trùng của cả bảng.
```

**Cách đối sổ:** F01 và F08 là cùng một người báo lỗi tải lên hai lần, tính 2 phản hồi, 1 người; F02 nói về thanh toán, không gộp vào lỗi tải lên. F06 chỉ một người nêu nhưng liên quan đến việc người dùng trình đọc màn hình có tìm được lối vào không, đừng vùi nó vào mục “Khác”.

Đối chiếu với `solution/issues.csv`: 6 vấn đề gồm tổng cộng 20 phản hồi, cả bảng có 14 người dùng khác nhau. Cộng số người theo nhóm sẽ ra 15 vì U03 xuất hiện ở hai nhóm. Dùng `python3 scripts/check.py my-issues.csv` để kiểm mỗi mã được dùng đúng một lần và trích dẫn khớp từng chữ; mức độ nghiêm trọng vẫn phải đánh giá riêng.

## Trọng tâm nhóm này

- Cách yêu cầu nguồn và trích dẫn
- Cách biến «tôi nghĩ» thành «bằng chứng tôi tra được»
- Cách hạn chế kết luận không vượt quá những gì tư liệu tự hỗ trợ được
