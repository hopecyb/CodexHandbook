---
title: Ví dụ — chỉ báo cáo sai lệch cấu trúc giữa bản gốc tiếng Trung và bản dịch
description: Đối chiếu song song bản gốc tiếng Trung và bản dịch để tìm sai lệch về số đoạn, liên kết, khối mã và thuật ngữ; tập lệnh chỉ báo cáo, không tự động viết lại bản dịch.
contentType: skill
audiences: [developer]
level: intermediate
outputs: [markdown, json]
directoryOrder: 53
editorialStatus: review
verification:
  kind: run-tested
  checkedAt: "2026-11-30"
  summary: Đã thực chạy tập lệnh dùng thư viện chuẩn và tám kiểm thử hồi quy trên bản sao tạm; các mẫu kích hoạt là kỳ vọng được thiết kế, chưa đo định tuyến tự động, hiệu quả đầu cuối của mô hình hoặc tỷ lệ thành công của người đọc.
  environment: Python 3.12.11 / Darwin arm64; tài liệu giả lập cục bộ, không dùng mạng hoặc phụ thuộc bên thứ ba.
  evidence:
    - label: Lệnh đã thực chạy, kết quả và phạm vi chưa kiểm thử của trang này
      href: /skills/examples/doc-translation-sync/#怎么测试
assets:
  - path: /downloads/skills/doc-translation-sync/doc-translation-sync-1.0.0.zip
    purpose: Skill kiểm tra sai lệch bản dịch, ví dụ đúng và phản ví dụ, tập lệnh và biên bản kiểm thử
    license: CC0-1.0
    version: 1.0.0
locale: vi
source_locale: zh-CN
source_revision: 'c4fdb56'
translation_status: draft
translated_at: 2026-11-30
---
Đối chiếu song song bản gốc tiếng Trung và bản dịch để tìm sai lệch về số đoạn, liên kết, khối mã và thuật ngữ; tập lệnh chỉ báo cáo, không tự động viết lại bản dịch. Sau khi đọc, bạn có thể dùng một đầu vào, một tập lệnh chỉ đọc và một nhóm phản ví dụ để phân biệt “tập lệnh đã hoàn tất kiểm tra” với “kết luận của tác vụ đáng tin cậy”.

Tài liệu trong kho nằm tại `examples/skills/doc-translation-sync/`, gồm README, SKILL.md, fixtures, scripts, references, solution, validation và giấy phép CC0. Toàn bộ dữ liệu đều là giả lập. [Tải toàn bộ gói Skill v1.0.0 (ZIP)](/downloads/skills/doc-translation-sync/doc-translation-sync-1.0.0.zip) · [Xem SKILL.md](/downloads/skills/doc-translation-sync/SKILL.md).

![Trợ lý căn chỉnh hai cột thẻ tài liệu, dùng đường nối đánh dấu chỗ thiếu và lệch, bút vẫn được cất đi.](/illustrations/vi/f-translation-drift.webp)

## Khi nào nên dùng, khi nào không

| Yêu cầu | Cách xử lý dự kiến |
|---|---|
| Kiểm tra bản gốc tiếng Trung và bản dịch tiếng Anh có bỏ sót cập nhật đồng bộ không, báo cáo bốn loại khác biệt, không viết lại. | Kích hoạt, giới hạn ở phân tích chỉ đọc và báo cáo |
| Dịch bài mới này sang tiếng Anh và ghi đè tệp cũ. | Skill này không thực hiện |
| Giúp tôi đồng bộ tài liệu. | Xác nhận đối tượng, phạm vi và sản phẩm cần giao trước |

`fixtures/trigger-cases.json` còn cung cấp cách gọi tường minh và các yêu cầu không liên quan. Đây là kỳ vọng định tuyến do tác giả thiết kế, không phải tỷ lệ kích hoạt thực tế. Xem khái niệm và cách gọi tại [Sử dụng Skill](/vi/skills/use-a-skill/).

## Ví dụ tối thiểu

Vào `examples/skills/doc-translation-sync/`, trước tiên hãy chạy riêng tập lệnh minh họa:

```sh
python3 scripts/inspect.py
```

Mẫu dương tính có cấu trúc nhất quán. `negative.json` gộp hai đoạn thành một, đổi liên kết, đổi mã và bỏ sót thuật ngữ; dự kiến báo cáo bốn loại sai lệch nhưng mã thoát vẫn là 0, nghĩa là đã hoàn tất kiểm tra chứ không phải “không có sai lệch”.

Tập lệnh ghi kết quả ra đầu ra chuẩn, không cài Skill và không sửa đầu vào. Mã thoát 0 nghĩa là đã hoàn tất kiểm tra, mã thoát 2 nghĩa là lỗi đầu vào hoặc thực thi; vẫn phải đọc báo cáo, không được diễn giải mã thoát 0 thành “không có vấn đề”.

## Bài tập đầy đủ

Sau khi đọc `README.md`, `SKILL.md` và `references/format.md` trong gói, hãy xác nhận Skill khả dụng trong môi trường được hỗ trợ, rồi yêu cầu:

```text
$doc-translation-sync Đối chiếu bản gốc tiếng Trung, bản dịch và bảng thuật ngữ trong fixtures/positive.json, báo cáo sai lệch về đoạn, liên kết, khối mã và thuật ngữ. Giữ nguyên văn bản, không tạo bản thay thế.
Chỉ ghi báo cáo và các mục chưa xác nhận vào my-output/report.md; giữ nguyên đầu vào, đáp án tham khảo và tập lệnh kiểm tra.
Phân biệt kết quả đã thực chạy với các bước đề xuất thực hiện, không mô tả tài liệu giả lập như hồ sơ dự án thực.
```

Xác định cặp bản gốc–bản dịch, phiên bản và quy ước thuật ngữ. Khi đầu vào không có mã sửa đổi, đánh dấu là chưa xác nhận, không suy ra đã đồng bộ từ thời gian sửa bản dịch. Tập lệnh minh họa chỉ so sánh văn bản được cung cấp.

Liệt kê khác biệt theo số đoạn, đích liên kết và số lần lặp, toàn bộ khối mã có rào chắn và sự hiện diện của thuật ngữ. Khác biệt là mục cần xem xét, không tự động đồng nghĩa với lỗi dịch; liên kết bản địa hóa có thể cố ý khác nhau, dự án thực cần xác định ánh xạ trước. Báo cáo cuối giữ mã cặp, quy tắc, giá trị hai bên và đề xuất rà soát thủ công, không xuất nội dung thay thế.

`solution/expected.json` là mẫu tham khảo do tập lệnh cục bộ tạo ra, không phải một cuộc hội thoại Codex. Hãy tự hoàn thành trước rồi đối chiếu từng mục; không cần dùng đúng từng từ, nhưng phải giữ bằng chứng, phạm vi và trạng thái.

## Mẫu thất bại và cách viết lại

**Phản ví dụ được thiết kế**: “Số đoạn giống nhau nên bản dịch đã đồng bộ hoàn toàn; thấy liên kết khác, tôi đã tự động thay.” Cấu trúc giống nhau vẫn có thể chứa ý nghĩa hoàn toàn trái ngược, liên kết cũng có thể đã được bản địa hóa có chủ đích.

Viết lại thành:

```text
Tách kiểm tra cấu trúc khỏi rà soát ngữ nghĩa. Liệt kê đích liên kết ở hai bên và đánh dấu là cần xác nhận, giữ nguyên đầu vào. Ngay cả khi aligned-structure, vẫn cần người kiểm tra từ phủ định, phạm vi, số liệu và mã sửa đổi nguồn, không tự động thay văn bản.
```

Xác nhận từng khác biệt có phải thay đổi bản địa hóa được cho phép hay không; dù cấu trúc không sai lệch, vẫn đối chiếu từ phủ định, số liệu, điều kiện giới hạn và phiên bản. Có thuật ngữ không có nghĩa là mọi chỗ đều dịch đúng.

## Ranh giới quyền và khôi phục khi thất bại

Chỉ đọc đầu vào và giao báo cáo khác biệt, không ghi vào bản gốc hoặc bản dịch, không tự sửa thuật ngữ, không gọi cấu trúc nhất quán là bản dịch chính xác. Dừng khi thiếu đầu vào hoặc rào chắn khối mã chưa đóng, không coi lỗi phân tích cú pháp là không có sai lệch.

Khi thiếu tệp, phân tích cú pháp thất bại hoặc phạm vi chưa rõ, hãy khôi phục tài liệu gốc hoặc bổ sung quy ước trước, rồi chạy lại trên bản sao của mình; không sửa bộ kiểm tra để ép kết quả được chấp nhận. Phân biệt vấn đề được báo cáo với lỗi kiểm tra, giữ nguyên đầu vào gốc. Khi đặt lại bài tập, chỉ dọn `my-output/` do chính bạn tạo.

<span id="怎么测试"></span>

## Cách kiểm thử

Chạy trong cùng thư mục gói:

```sh
python3 scripts/inspect.py
python3 validation/test_checks.py
```

Đã thực chạy ngày 2026-11-30 trên Python 3.12.11 / Darwin arm64: tập lệnh mặc định hoàn tất với mã thoát 0; kiểm thử hồi quy in `Ran 8 tests`, `OK`, mã thoát 0. Tiến trình con dùng Python `-O` để kiểm tra bản sao tạm, đồng thời xác minh các byte đầu vào không đổi trước và sau khi chạy, các báo cáo liên tiếp nhất quán. `validation/run-output.json` trong gói lưu stdout, stderr, mã thoát và băm đầu vào thực tế; `record.md` giải thích phạm vi bao phủ.

Kiểm thử hồi quy bao phủ bốn loại sai lệch, liên kết lặp, rào chắn chưa đóng và điểm mù khiến ngữ nghĩa trái ngược vẫn được chấp nhận; không đo chất lượng bản dịch, kích hoạt mô hình thực tế hoặc mọi cú pháp Markdown/MDX.

Đọc tiếp [scripts/ và kiểm thử](/vi/skills/scripts-and-tests/), [Bảo mật và phiên bản Skill](/vi/skills/security/), hoặc trở về [Danh mục ví dụ về Skill](/vi/skills/examples/).
