---
verification:
  kind: run-tested
  checkedAt: "2026-11-30"
  environment: "macOS arm64 / Python 3.12.11; mẫu cục bộ đi kèm."
  summary: "Bản xem trước không ghi gì; bản sao tạm tập di chuyển, hoàn tác từng mục và từ chối khi xung đột."
  evidence:
    - label: "Mẫu, tiêu chí nghiệm thu và cách chạy lại"
      href: /downloads/file-organizer/README.md
assets:
  - path: /downloads/file-organizer/file-organizer-1.0.0.zip
    purpose: "Xem trước 6 tệp, 3 lượt di chuyển được duyệt và hoàn tác trên bản sao"
    license: CC0-1.0
    version: 1.0.0
title: Ngữ cảnh tệp và thư mục
description: Chỉ định tệp liên quan và tránh nhiễu không liên quan.
locale: vi
source_locale: zh-CN
source_revision: '102caf2'
translation_status: draft
translated_at: '2026-12-22'
sidebar:
  order: 20
---

Đừng chỉ nói «giúp tôi sửa một chút» — hãy bảo Codex xem những tệp nào, đừng xem những tệp nào.

Bạn có thể đã biết vấn đề nằm trong một thư mục, nhưng nếu phạm vi chưa rõ, Codex có thể kéo cả tệp không liên quan vào.

<span id="organize-files"></span>

## Dọn tệp lộn xộn: trước hết đưa ra danh sách xem trước

Trên màn hình nền có hai phiếu thu trùng tên, một tờ 36 tệ, một tờ 30 tệ. Bạn muốn phân loại tài liệu, chứ không để Codex đoán nên giữ tờ nào. [Tải gói bài tập dọn tệp (ZIP)](/downloads/file-organizer/file-organizer-1.0.0.zip), giải nén rồi mở thư mục bên trong. Tập trên 6 tệp trong gói, đừng dùng thư mục tải xuống của bạn. Tên và nội dung tệp là tiếng Trung giản thể.

<figure class="workshop-illustration">
  <img src="/illustrations/en/organize-files.webp" srcset="/illustrations/en/organize-files-560.webp 560w, /illustrations/en/organize-files.webp 960w" sizes="(max-width: 42rem) calc(100vw - 3rem), 38rem" width="960" height="540" alt="Hai phiếu thu đóng cùng một dấu tròn nằm ở hai nơi, trên bàn và trong ngăn hồ sơ, cạnh đó là danh sách sắp xếp có thể điều chỉnh." loading="lazy" decoding="async">
  <figcaption>Trùng tên không phải lý do để ghi đè. Hãy ghi vị trí hiện tại của cả hai vào bản xem trước rồi mới quyết định di chuyển gì.</figcaption>
</figure>

Gói có hai quy tắc đặt tên: `纪要-*.md` (biên bản) đưa vào `会议`, `票据-*.csv` (phiếu thu) đưa vào `账单`. Khớp theo tên tệp gốc, không chuyển đổi kiểu chữ.

**Trước hết chỉ đọc; gửi đoạn này cho Codex:**

```text
Trước tiên đọc quy tắc phân loại trong README.md, sau đó chỉ đọc starter/inbox và liệt kê cho mỗi tệp vị trí hiện tại, nơi dự định chuyển đến và lý do. Hai quy tắc tiền tố chỉ áp dụng cho thư mục gốc; tên thư mục đích giữ nguyên như trong gói; tệp đã nằm trong thư mục con thì để yên. Gặp trùng tên hoặc công dụng không rõ thì giữ nguyên chỗ và nêu câu cần hỏi tôi. Đưa bản xem trước vào cuộc trò chuyện rồi dừng ở đó, không di chuyển, không tạo mới, không xóa.
```

**Bạn là người duyệt:** đối chiếu với `solution/preview.csv` trong gói: 3 tệp được chuyển; phiếu thu trùng tên, phiếu đã lưu trữ và mảnh ghi chú không rõ công dụng đều ở nguyên. Nếu một trong hai phiếu trùng tên bị đánh dấu “ghi đè” hoặc “khử trùng lặp”, trả lại danh sách và không thực hiện.

Kiểm tra đúng rồi thì gửi: **“Tôi duyệt 3 mục này. Hãy chạy `python3 scripts/organize.py rehearse --approve` ở thư mục gốc của gói và cho tôi xem việc di chuyển thực tế cùng kết quả hoàn tác.”** Script chỉ sắp xếp một bản sao tạm mới tạo. Nghiệm thu hai điều: thứ được chuyển đúng là 3 mục trong danh sách; sau khi hoàn tác, mọi đường dẫn, thư mục và nội dung tệp đều giống lúc đầu.

## Vì sao phạm vi quan trọng

Phạm vi một khi quá lớn, các vấn đề thường gặp xuất hiện cùng lúc:

- Nó đọc nhiều tệp không liên quan
- Ngữ cảnh bị chiếm bởi thông tin thừa
- Nó coi một tệp tương tự khác cũng là mục tiêu
- Phạm vi thay đổi vượt kỳ vọng của bạn

Vậy ngữ cảnh tệp và thư mục chính là vẽ biên cho nó.

## Vì sao cần vẽ rõ phạm vi tệp

Có thể nghĩ như dẫn người vào văn phòng tìm tài liệu:

- Nếu bạn nói «đi tìm một chút», đối phương có thể lật cả nửa tầng
- Nếu bạn nói «chỉ xem thư mục xanh ở tủ thứ ba», hiệu suất cao hơn nhiều

Codex cũng vậy. Phạm vi bạn đưa càng rõ, nó càng ít phải đoán để bổ sung.

## Một ví dụ đơn giản

Chỉ rõ đường dẫn liên quan:

```text
Chỉ đọc src/components/Button.tsx và tệp kiểm thử của nó, đừng quét cả kho.
```

Câu này đồng thời nói:

- Xem ở đâu
- Đừng xem ở đâu
- Đừng tự mở rộng phạm vi

## Hiểu nhầm thường gặp

### 1. Tệp liên quan nói càng nhiều càng tốt?

Quá ít khiến nó đoán; quá nhiều khiến trọng tâm bị pha.
Cách hợp hơn: **chỉ đưa phần thật sự cần để hoàn thành tác vụ hiện tại.**

### 2. Tôi không biết tệp liên quan ở đâu — làm sao?

Có thể để nó giúp thu hẹp phạm vi trước, nhưng nêu rõ mục đích, ví dụ:

```text
Trước hết giúp tôi tìm tệp liên quan kiểu nút đăng nhập, chưa được sửa gì.
```

Định vị trước, thực thi sau — thường ổn hơn «quét cả kho rồi sửa luôn» ngay từ đầu.

### 3. Không chỉ phạm vi cũng được — nó tự tìm mà?

Nó có thể tìm, nhưng cái giá thường là:

- Đọc nhiều hơn
- Chậm hơn
- Dễ kéo thêm tệp tương tự
- Dễ sửa chỗ bạn không lường trước

### 4. Thư mục và tệp đều phải nói?

Không nhất thiết, nhưng càng cụ thể càng tốt.

- Đã biết tệp nào: chỉ thẳng tệp
- Chỉ biết vùng khoảng: chỉ thư mục trước
- Hoàn toàn chưa chắc: để nó chỉ định vị và giải thích trước

## Ba việc nên bổ sung trong Prompt

Nếu lo nó sửa nhiều, có thể bổ sung trực tiếp trong Prompt:

1. Chỉ xem những tệp hoặc thư mục nào
2. Đừng quét ở đâu
3. Trước khi sửa, nói trước sẽ ảnh hưởng những tệp nào

Trong IDE chú ý thư mục gốc không gian làm việc hiện tại có đúng không.

## Cách viết dùng ngay được

Có thể viết kiểu:

```text
Trước mắt chỉ xem `src/pages/home/` và `src/components/Hero.tsx`.
Đừng quét `backend/` và `scripts/`.
Nếu còn cần tệp khác, nói trước vì sao cần, rồi mới tiếp tục.
```

Chỉ phạm vi tệp cho Codex chính là giảm đoán, nhiễu và sửa nhầm.
