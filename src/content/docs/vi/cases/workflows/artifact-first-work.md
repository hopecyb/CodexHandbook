---
verification:
  kind: run-tested
  checkedAt: "2026-11-30"
  environment: "macOS arm64 / Python 3.12.11; mẫu cục bộ đi kèm."
  summary: "Mẫu cố định gồm 4 mục; kiểm tra cam kết, đề xuất, người phụ trách và thời hạn, không chấm cách diễn đạt tự do."
  evidence:
    - label: "Mẫu, tiêu chí nghiệm thu và cách chạy lại"
      href: /downloads/meeting-actions/README.md
assets:
  - path: /downloads/meeting-actions/meeting-actions-1.0.0.zip
    purpose: "Nguyên văn cuộc họp, bảng việc trống, đáp án tham khảo và kiểm tra trường"
    license: CC0-1.0
    version: 1.0.0
title: Ưu tiên Artifact
description: Thỏa thuận hình thức và đường dẫn Artifact cuối trước, rồi suy ngược bước — phù hợp tài liệu, cấu hình, báo cáo và thành phẩm tương tự.
locale: vi
source_locale: zh-CN
source_revision: 'db770b2'
translation_status: draft
translated_at: '2026-12-22'
---

**Ưu tiên Artifact** là làm rõ hình thức và vị trí thành phẩm trước, rồi để Codex suy ngược bước. Phù hợp tài liệu Markdown, OpenAPI, script migration, dàn ý slide và tác vụ đầu ra rõ; cũng có thể kết hợp [làm việc theo đặc tả](/vi/cases/workflows/specification-driven-work/).

## Trọng tâm trang này

- Cách mô tả cấu trúc Artifact thay vì chi tiết quy trình
- Kiểm tra tính nhất quán khi Artifact nhiều tệp
- Khớp năng lực [tệp và Artifact](/vi/guide/files-and-artifacts/)

<span id="meeting-actions"></span>

## Biến biên bản họp thành đầu việc theo dõi được

Bảng gửi cho đồng nghiệp sau họp phải phân biệt “tôi phụ trách” với “có thể hỏi người đó”. [Tải gói bài tập đầu việc sau họp (ZIP)](/downloads/meeting-actions/meeting-actions-1.0.0.zip), giải nén rồi giao cho Codex 5 câu biên bản trong `starter/notes.md`. Bảng dùng ba trạng thái cố định của tài liệu tiếng Trung: `已承诺` (đã cam kết), `提议` (đề xuất) và `待确认` (chờ xác nhận).

<figure class="workshop-illustration">
  <img src="/illustrations/en/meeting-actions.webp" srcset="/illustrations/en/meeting-actions-560.webp 560w, /illustrations/en/meeting-actions.webp 960w" sizes="(max-width: 42rem) calc(100vw - 3rem), 38rem" width="960" height="540" alt="Một chiếc ghế trống cạnh bàn họp; trên bàn có thẻ việc đã có người ghi và mảnh giấy còn chờ người nhận." loading="lazy" decoding="async">
  <figcaption>Ghi lại ai nói gì, rồi mới xác định đó là cam kết, đề xuất hay việc còn chờ xác nhận.</figcaption>
</figure>

```text
Theo tiêu đề cột của starter/actions-template.csv, sắp xếp biên bản thành my-actions.csv, không sửa bản gốc. Mỗi mục ghi việc cần làm, trạng thái (dùng đúng nguyên văn ba trạng thái trong README.md), người phụ trách, thời hạn, mã câu gốc và nguyên văn, rồi ghi cách theo dõi tiếp. Chưa xác định người hoặc thời gian thì điền “未定”; không coi người đưa đề xuất là người thực hiện. Giữ nguyên tiêu đề, trạng thái và trích dẫn tiếng Trung giản thể của tài liệu, không chuyển đổi kiểu chữ. Thời hạn đã xác định viết theo YYYY-MM-DD HH:MM.
```

**Khi nghiệm thu đừng chỉ đếm số dòng.** Ở M02, 方晴 nhận viết nội dung trang đăng ký và nêu hạn chót; ở M05, 周禾 đồng ý rà soát lộ trình nhưng không cho ngày. Cả hai dòng đều là cam kết, chỉ dòng đầu điền được thời hạn. Kiểm thêm hai dòng: M03 là đề xuất, còn 林舟 được nhắc ở M04 chưa nhận việc.

Trước hết tự đọc lại kết quả bằng lời của mình, rồi đối chiếu `solution/actions.csv`, hoặc nhờ Codex chạy `python3 scripts/check.py my-actions.csv` trong thư mục bài tập để kiểm bốn trích dẫn và các trường chính. Tiếp theo có thể làm [câu hỏi phán định bàn giao](/vi/guide/quality/definition-of-done/#delivery-verdict).

## Cách làm tối thiểu dùng được

```text
Artifact mục tiêu:
- docs/api/auth.md (gồm 3 mục: tổng quan, endpoint, mã lỗi)
- Phong cách khớp @docs/api/users.md

Trước hết xuất dàn mục lục và điểm chính mỗi mục; chưa viết toàn văn;
Tôi xác nhận rồi mới sinh, và tự kiểm liên kết nội bộ còn hiệu lực.
```

## Quy trình đề xuất

```text
Định nghĩa danh sách Artifact (đường dẫn + định dạng + tham chiếu mẫu)
    → Dàn ý hoặc tệp khung
    → Người xác nhận
    → Điền nội dung + liên kết chéo
    → Kiểm chứng (lint, kiểm tra liên kết, xem trước)
```

Artifact trực quan có thể yêu cầu ảnh chụp hoặc mô tả xem trước; xem [kiểm chứng Artifact](/vi/guide/quality/verify-artifacts/).

## Lỗi thường gặp

- Đường dẫn Artifact lệch quy ước kho (đặt sai thư mục)
- Chỉ sinh một tệp, bỏ cập nhật điều hướng và index
- Không đối chiếu mẫu, phong cách đứt đoạn
- Artifact nhị phân (pptx/docx) không nói cách người mở để nghiệm thu

## Ranh giới an toàn

- Nếu thành phẩm chứa nội dung bản quyền bên thứ ba, cần người kiểm tra tuân thủ
- Không ghi đè đường dẫn cấu hình production; trước hết xuất trên nhánh hoặc dưới `draft/`

## Checklist nghiệm thu

- [ ] Mọi tệp đã khai báo tồn tại và mở được
- [ ] Định dạng khớp mẫu tham chiếu
- [ ] Liên kết / mục lục / Frontmatter hợp lệ
- [ ] Khớp [định nghĩa hoàn thành](/vi/prompts/define-done/)
