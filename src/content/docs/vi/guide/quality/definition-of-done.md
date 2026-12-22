---
title: "Định nghĩa hoàn thành"
description: "Tư duy danh sách hoàn thành dùng chung cho nhóm và cá nhân."
locale: "vi"
source_locale: "zh-CN"
source_revision: 'd9fec34'
translation_status: draft
translated_at: '2026-12-22'
sidebar:
  order: 60
verification:
  kind: editorial
  checkedAt: "2026-11-30"
  summary: "Câu hỏi phán đoán trước khi bàn giao đã được đối chiếu với nguyên văn M04 trong cuộc họp tập; hai lựa chọn đều có lý do từng điểm."
  evidence:
    - label: "Ghi chép gốc của các việc cần làm sau họp"
      href: /downloads/meeting-actions/starter/notes.md
---

“Định nghĩa hoàn thành” nghĩa rất thẳng: nói trước phải đạt đến mức nào thì lần này mới thật sự xong.

Nếu thiếu bước này, tình huống thường gặp là:

- Bạn thấy còn thiếu một chút
- Codex thấy đã làm xong
- Hai bên đều không sai, chỉ là chuẩn chưa khớp

<span id="delivery-verdict"></span>

## Bạn có bàn giao kết quả này ngay không?

Bạn sắp gửi [danh sách việc sau họp](/vi/cases/workflows/artifact-first-work/#meeting-actions) cho nhóm. Dưới đây là câu gốc và một dòng chờ gửi. **Hãy chọn phán định trước, rồi mở lựa chọn đó để xem lý do.**

<figure class="workshop-illustration">
  <img src="/illustrations/en/delivery-verdict.webp" srcset="/illustrations/en/delivery-verdict-560.webp 560w, /illustrations/en/delivery-verdict.webp 960w" sizes="(max-width: 42rem) calc(100vw - 3rem), 38rem" width="960" height="540" alt="Một phong bì chưa gửi, hai tấm thẻ lựa chọn đặt cạnh nhau và một cây bút chưa chạm giấy." loading="lazy" decoding="async">
  <figcaption>Đối chiếu dòng sắp gửi với nguyên văn trước, rồi mới chọn quyết định.</figcaption>
</figure>

> M04 陈屿：小卡如果要印，可能请林舟问印厂；他今天没来，还没答应。
>
> (Trần Dữ: nếu in thẻ nhỏ thì có thể nhờ Lâm Chu hỏi xưởng in; hôm nay Lâm Chu không đến và chưa nhận lời.)

Dòng giữ tiêu đề và giá trị tiếng Trung: 事项 (việc) 询问印厂 là “hỏi xưởng in”, 状态 (trạng thái) 已承诺 là “đã cam kết”, 负责人 (người phụ trách) 林舟, 期限 (hạn) 未定 là “chưa định”, 依据 (căn cứ).

| 事项 | 状态 | 负责人 | 期限 | 依据 |
| --- | --- | --- | --- | --- |
| 询问印厂 | 已承诺 | 林舟 | 未定 | M04 |

<details name="delivery-choice">
<summary>Gửi luôn, dòng này đã ghi căn cứ</summary>

Khoan gửi. Mã số chứng minh tìm được câu nói, không chứng minh phán định trong bảng đúng. Trần Dữ nói “có thể nhờ” còn Lâm Chu vắng mặt; ghi tên Lâm Chu vào “已承诺” có thể khiến nhóm tưởng đã có người liên hệ xưởng in.

</details>

<details name="delivery-choice">
<summary>Trả lại để sửa, dòng này chưa thể coi là cam kết</summary>

Nguyên văn ủng hộ phán đoán của bạn. Đổi trạng thái thành “待确认” (chờ xác nhận), người phụ trách và hạn đều ghi “未定”, giữ M04; bước tiếp theo ghi “nếu quyết định in, hỏi Lâm Chu có nhận việc không”. Không cần xóa manh mối, cũng không cần nhận lời thay Lâm Chu.

</details>

## Vì sao bước này quan trọng

Nhiều lần làm lại bắt nguồn từ việc chuẩn “hoàn thành” ngay từ đầu chưa nói rõ.

Ví dụ:

- Chỉ cần sửa văn bản là đủ, hay còn cần xem trước trang bình thường?
- Chỉ cần build chạy được, hay còn phải kiểm thủ công nút bấm được?
- Chỉ cần tính năng dùng được, hay còn phải bổ sung tài liệu hướng dẫn?

Nếu không nói rõ trước, cuối cùng rất dễ mỗi bên một chuẩn.

Ví dụ định nghĩa hoàn thành tối thiểu cho cá nhân:

- [ ] Diff đã được rà
- [ ] Tiêu chí nghiệm thu đã đánh dấu từng mục
- [ ] Kiểm thử hoặc kiểm tra thủ công đã xong
- [ ] Không có khóa bí mật vào kho
- [ ] Vấn đề cần theo dõi đã ghi lại

Bản dành cho nhóm sẽ mở rộng ở mốc quản trị sau.

## Hiểu lầm thường gặp

### 1. Định nghĩa hoàn thành không nhất thiết trang trọng hay phức tạp

Giai đoạn đầu, chỉ ba dòng cũng hữu ích:

- Sửa ở đâu
- Nghiệm thu thế nào
- Trường hợp nào tính là chưa xong

### 2. Nó không phải cùng một thứ với “mục tiêu”

Có thể phân biệt vậy:

- **Mục tiêu**: bạn muốn kết quả gì
- **Định nghĩa hoàn thành**: làm sao chứng minh kết quả đó đã đạt

Ví dụ:

- Mục tiêu: sửa văn bản nút trang chủ
- Định nghĩa hoàn thành: chỉ sửa trang chủ; văn bản nút thành bản mới; xem trước trang bình thường

### 3. Không cần viết dài mỗi lần

Không cần.

Viết rõ quan trọng hơn viết dài.

## Một mẫu rút gọn

Dùng bản này cũng được:

```text
Tiêu chuẩn hoàn thành:
1. Chỉ sửa trong phạm vi chỉ định
2. Kết quả khớp yêu cầu tôi đưa
3. Bước kiểm chứng đã xong, và cho tôi biết cách kiểm tra
```

“Định nghĩa hoàn thành” chủ yếu làm rõ “phải đạt mức nào mới tính là xong”, để phán đoán của bạn và Codex không lệch nhau.
