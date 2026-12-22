---
contentType: guide
editorialStatus: review
title: "PDF và tài liệu"
description: "Phạm vi, công cụ và điểm nghiệm thu khi để Codex đọc, tóm tắt hoặc tạo tài liệu dạng PDF."
locale: "vi"
source_locale: "zh-CN"
source_revision: 'e0deba4'
translation_status: draft
translated_at: '2026-12-22'
sidebar:
  order: 30
verification:
  kind: run-tested
  checkedAt: "2026-11-30"
  environment: "macOS arm64, Python 3.12.14, Poppler 26.11.0, pdfplumber 0.11.9."
  summary: "Đã kết xuất cả bốn trang của hai mẫu giả định, đối chiếu ba trích dẫn, vị trí giữa các trang và vùng khuyết trong ảnh; đây không phải phép thử với PDF khác hay tỷ lệ nhận dạng của bất kỳ client nào."
  evidence:
    - label: "Ghi chép tạo mẫu, kết xuất từng trang và trích xuất"
      href: /downloads/pdf-change-review/validation/record.md
assets:
  - path: /downloads/pdf-change-review/pdf-change-review-1.0.0.zip
    purpose: "Hai phiên bản thông báo bàn giao giả định, phiếu đối chiếu trống, đáp án từng mục và tài liệu thử thực tế"
    license: CC0-1.0（原创材料）；OFL-1.1（嵌入字体）
    version: 1.0.0
---

PDF thường dùng cho quy chuẩn, bài báo, bản quét và báo cáo xuất. Khác văn bản thuần, PDF **cấu trúc phức tạp, dung lượng lớn, khó diff**, cần ước định cách làm tác vụ riêng.

Khi giao PDF cho Codex, vấn đề phổ biến nhất là hiểu cấu trúc không đủ, hoặc phạm vi bạn đưa quá lớn.

## Nội dung trang này

- Làm sao để Agent «đọc» đúng nội dung PDF
- [Đối chiếu hai tệp PDF từng điều khoản](#pdf-change-review)
- Quy ước định dạng và đường dẫn khi tạo hoặc sửa PDF
- Khi nghiệm thu tránh «trông như có tệp nhưng mở không được»

## Vì sao PDF đặc biệt dễ có vấn đề

PDF phiền hơn tệp văn bản vì có thể đồng thời chứa:

- Ảnh quét
- Bố cục nhiều cột
- Đầu trang chân trang
- Bảng
- Ảnh và chữ lẫn nhau

Vậy càng nói rõ “xem đoạn nào, cần kết quả gì”, hiệu quả thường càng ổn.

## Đọc PDF

### Cách làm khuyến nghị

1. **Chỉ rõ đường dẫn tệp**: `docs/spec.pdf` hoặc tham chiếu @ (tùy client hỗ trợ)
2. **Nói cần gì**: tóm tắt, đối chiếu một chương, trích dữ liệu bảng
3. **Số trang hoặc chương**: tài liệu dài giới hạn phạm vi, tiết kiệm ngữ cảnh
4. **Nội dung nhạy cảm**: hợp đồng, quét CCCD v.v. đi theo quy trình [Ngữ cảnh nhạy cảm](/vi/guide/context/sensitive-context/)

### Giới hạn

- PDF bản quét có thể cần OCR; cần kiểm tra mẫu thủ công vì kết quả có thể sai
- Bố cục phức tạp, nhiều cột, chú thích dễ mất cấu trúc
- PDF rất lớn đừng nhét cả tệp vào một tác vụ; xử lý từng đoạn, hoặc chuyển trước thành dàn ý Markdown

<span id="pdf-change-review"></span>

## Hai phiên bản PDF, điều khoản nào thực sự thay đổi?

Trước khi dựng triển lãm, bạn nhận hai phiên bản “Lưu ý bàn giao hiện vật” (《展品交接须知》). Người nhận cần biết “có phải sửa lịch làm việc và nhãn thùng không”, chứ không phải hai bản tóm tắt bản nào cũng trôi chảy. Dùng [gói bài tập ngoại tuyến](/downloads/pdf-change-review/pdf-change-review-1.0.0.zip) để lập phiếu đối chiếu ba dòng; sự kiện và tài liệu là giả định, viết bằng tiếng Trung giản thể.

<figure class="workshop-illustration">
  <img src="/illustrations/en/pdf-change-review.webp" srcset="/illustrations/en/pdf-change-review-560.webp 560w, /illustrations/en/pdf-change-review.webp 960w" sizes="(max-width: 42rem) calc(100vw - 3rem), 38rem" width="960" height="540" alt="Hai bản in thử đặt cạnh nhau, dấu nằm ở các trang khác nhau, dưới kính lúp là một vết in không rõ." loading="lazy" decoding="async">
  <figcaption>Tìm đúng cùng một điều khoản trước rồi mới so câu chữ; hình minh họa không phải bản gốc bài tập, hãy căn cứ vào hai tệp PDF.</figcaption>
</figure>

1. **Nhận phiên bản.** Mở cạnh nhau [bản in thử A (cũ)](/downloads/pdf-change-review/input/old.pdf) và [bản in thử B (mới)](/downloads/pdf-change-review/input/new.pdf), mỗi bản 2 trang. Sao chép [phiếu trống](/downloads/pdf-change-review/starter/review.md), chỉ kiểm điều một đến điều ba, không coi dấu phiên bản hay chân trang là điều khoản.
2. **Tìm theo số điều, không ép theo trang.** Chép số trang cũ và câu gốc, rồi tìm điều tương ứng ở bản mới. Khi một câu biến mất khỏi trang 1 cũ, hãy lật trang 2 mới trước. Nếu câu gốc không đổi một chữ, thứ thay đổi là số trang dẫn chiếu chứ không phải cách tiếp nhận.
3. **Quay lại mặt giấy.** Phóng to “第三条　签收” (điều ba, ký nhận) ở trang 2 bản mới. Tiêu đề bôi chọn được, phần thân là ảnh; chỉ chép chữ nhìn rõ, chỗ khuyết thì đặt ngoặc vuông. Công cụ trích xuất không đọc được không có nghĩa là điều đó đã bị xóa, và con số của bản cũ cũng không thể trả lời thay bản mới.

```text
Đối chiếu input/old.pdf và input/new.pdf, chỉ điền phiếu của tôi, không sửa bản gốc.
Mỗi mục ghi số trang cũ + câu gốc, số trang mới + câu gốc, phán định (nội dung thay đổi / chỉ đổi trang / cần xác minh) và ảnh hưởng.
Trước hết tìm chỗ tương ứng theo số điều, rồi xem trang thực tế; chỗ không đọc được thì đánh dấu phần thiếu và cho biết còn cần tài liệu nào.
Dùng hai câu báo cho người tiếp nhận: bây giờ sửa gì, việc gì phải chờ xác nhận.
```

**Nghiệm thu:** che cột “phán định”, một người đọc khác có thể tự kiểm tra chỉ bằng hai số trang không? Điều một phải chỉ ra được ngày đổi còn giờ không đổi; điều hai phải tìm đủ hai chỗ có câu giống nhau; điều ba phải nêu trường nào bị thiếu và hỏi ai để lấy bản gốc rõ. Viết xong mới xem [đáp án từng mục](/downloads/pdf-change-review/solution/review.md) và [ghi chép thực tế bốn trang](/downloads/pdf-change-review/validation/record.md). Bảng này chỉ trả lời những khác biệt chứng minh được trên giấy, không phán đoán hiệu lực của hợp đồng thật.

## Hiểu lầm thường gặp

### 1. Quăng cả PDF vào cũng chưa chắc rút trọng tâm ổn định được

Nếu PDF dài, cấu trúc phức tạp, còn lẫn trang quét, cách ổn hơn vẫn là:

- Chỉ định phạm vi
- Chỉ định tác vụ
- Xử lý từng đoạn

### 2. PDF bản quét khác rất nhiều so với PDF văn bản thường

Bản quét thường phải qua OCR trước; OCR một khi sai, tóm tắt, trích xuất và phán đoán sau cũng có thể lệch theo.

### 3. Tạo ra một tệp PDF không bằng đã hoàn thành

Bạn còn phải xác nhận:

- Có mở được không
- Chữ có loạn không
- Số trang, mục lục, bảng có đúng không
- Font chữ Trung/Việt có thật sự được nhúng không

## Tạo hoặc cập nhật PDF

| Cách | Phù hợp |
|---|---|
| Biên dịch từ Markdown/LaTeX | Tài liệu kỹ thuật, báo cáo (tái hiện được) |
| In từ HTML | Bố cục đơn giản |
| Sinh bằng thư viện (như reportlab) | Hóa đơn, nhãn theo chương trình |

Trong Prompt viết rõ:

- Đường dẫn xuất và tên tệp
- Kích thước trang, ngôn ngữ, yêu cầu font (PDF tiếng Trung/Việt đặc biệt chú ý nhúng font)
- Có commit Git không (nhị phân lớn thường dùng artifact hoặc release)

## Cách viết áp dụng trực tiếp

Có thể yêu cầu:

```text
Chỉ đọc trang 12-18 của `docs/spec.pdf`, trích tiêu chuẩn nghiệm thu trong đó.
Đừng tóm tắt cả tài liệu.
Nếu OCR hoặc nhận dạng bố cục chưa chắc, hãy đánh dấu rõ.
```

## Với chiến lược kho

- PDF nhị phân lớn cân nhắc **Git LFS** hoặc không vào kho
- Khi diff không đọc được, nghiệm thu bằng **mở tệp** + đối chiếu [Kiểm chứng artifact](/vi/guide/quality/verify-artifacts/)
- Danh sách vật tạo ra xem [Nghiệm thu artifact tạo ra](/vi/guide/files-and-artifacts/generated-artifacts/)

## Lỗi thường gặp

- Yêu cầu «sửa một chữ trong PDF» mà không cung cấp nguồn chỉnh sửa được (`.md` / `.tex`)
- Đặt PDF mật vào kho công khai rồi để Cloud xử lý
- Chưa mở nghiệm thu, chỉ xem «tệp tồn tại»

## Danh sách nghiệm thu

- [ ] PDF mở được trong trình đọc/môi trường in mục tiêu
- [ ] Số trang, mục lục, bảng then chốt khớp kỳ vọng
- [ ] Dung lượng kho và chính sách LFS khớp quy chuẩn nhóm

Xử lý PDF thì phạm vi càng rõ càng ổn. Sau khi tạo PDF, đừng chỉ xem tệp có hay không; còn phải xác nhận mở bình thường và nội dung thật sự đúng.
