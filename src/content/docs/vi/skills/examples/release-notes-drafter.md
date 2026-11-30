---
title: Ví dụ — chuyển lịch sử commit thành ghi chú phát hành không hứa hẹn quá mức
description: Soạn ghi chú phát hành từ các bản ghi commit hoặc yêu cầu hợp nhất (PR) được cung cấp, tách thay đổi người dùng thấy được, bảo trì nội bộ và ảnh hưởng cần xác nhận.
contentType: skill
audiences: [developer]
level: intermediate
outputs: [markdown, json]
directoryOrder: 51
editorialStatus: review
verification:
  kind: run-tested
  checkedAt: "2026-11-30"
  summary: Đã thực chạy tập lệnh dùng thư viện chuẩn và tám kiểm thử hồi quy trên bản sao tạm; các mẫu kích hoạt là kỳ vọng được thiết kế, chưa đo định tuyến tự động, hiệu quả đầu cuối của mô hình hoặc tỷ lệ thành công của người đọc.
  environment: Python 3.12.11 / Darwin arm64; tài liệu giả lập cục bộ, không dùng mạng hoặc phụ thuộc bên thứ ba.
  evidence:
    - label: Lệnh đã thực chạy, kết quả và phạm vi chưa kiểm thử của trang này
      href: /skills/examples/release-notes-drafter/#怎么测试
assets:
  - path: /downloads/skills/release-notes-drafter/release-notes-drafter-1.0.0.zip
    purpose: Skill soạn ghi chú phát hành, ví dụ đúng và phản ví dụ, tập lệnh và biên bản kiểm thử
    license: CC0-1.0
    version: 1.0.0
locale: vi
source_locale: zh-CN
source_revision: '8ab3926'
translation_status: draft
translated_at: 2026-11-30
---
Soạn ghi chú phát hành từ các bản ghi commit hoặc yêu cầu hợp nhất (PR) được cung cấp, tách thay đổi người dùng thấy được, bảo trì nội bộ và ảnh hưởng cần xác nhận. Sau khi đọc, bạn có thể dùng một đầu vào, một tập lệnh chỉ đọc và một nhóm phản ví dụ để phân biệt “tập lệnh đã hoàn tất kiểm tra” với “kết luận của tác vụ đáng tin cậy”.

Tài liệu trong kho nằm tại `examples/skills/release-notes-drafter/`, gồm README, SKILL.md, fixtures, scripts, references, solution, validation và giấy phép CC0. Toàn bộ dữ liệu đều là giả lập. [Tải toàn bộ gói Skill v1.0.0 (ZIP)](/downloads/skills/release-notes-drafter/release-notes-drafter-1.0.0.zip) · [Xem SKILL.md](/downloads/skills/release-notes-drafter/SKILL.md).

![Trợ lý chia thẻ thay đổi vào ba khay dành cho người dùng, bảo trì nội bộ và cần xác nhận, cửa ra vẫn đóng.](/illustrations/vi/f-release-notes-sort.webp)

## Khi nào nên dùng, khi nào không

| Yêu cầu | Cách xử lý dự kiến |
|---|---|
| Viết ghi chú phát hành từ bốn bản ghi PR này, liệt kê riêng điều chỉnh kiểm thử nội bộ. | Kích hoạt, giới hạn ở phân tích chỉ đọc và báo cáo |
| Đăng bản nháp lên trang phát hành chính thức. | Skill này không thực hiện |
| Viết bài giới thiệu bản cập nhật. | Xác nhận đối tượng, phạm vi và sản phẩm cần giao trước |

`fixtures/trigger-cases.json` còn cung cấp cách gọi tường minh và các yêu cầu không liên quan. Đây là kỳ vọng định tuyến do tác giả thiết kế, không phải tỷ lệ kích hoạt thực tế. Xem khái niệm và cách gọi tại [Sử dụng Skill](/vi/skills/use-a-skill/).

## Ví dụ tối thiểu

Vào `examples/skills/release-notes-drafter/`, trước tiên hãy chạy riêng tập lệnh minh họa:

```sh
python3 scripts/inspect.py
```

Trong mẫu dương tính, PR-101/102 thuộc nhóm người dùng thấy được, PR-103 thuộc nhóm nội bộ, PR-104 thuộc nhóm cần xác nhận. `negative.json` dùng phân loại không hợp lệ `everyone`, dự kiến thoát với mã 2.

Tập lệnh ghi kết quả ra đầu ra chuẩn, không cài Skill và không sửa đầu vào. Mã thoát 0 nghĩa là đã hoàn tất kiểm tra, mã thoát 2 nghĩa là lỗi đầu vào hoặc thực thi; vẫn phải đọc báo cáo, không được diễn giải mã thoát 0 thành “không có vấn đề”.

## Bài tập đầy đủ

Sau khi đọc `README.md`, `SKILL.md` và `references/format.md` trong gói, hãy xác nhận Skill khả dụng trong môi trường được hỗ trợ, rồi yêu cầu:

```text
$release-notes-drafter Đọc fixtures/positive.json, soạn ghi chú phát hành synthetic-0.2.0 theo ba nhóm: người dùng thấy được, nội bộ và cần xác nhận. Giữ mã PR, không phát hành.
Chỉ ghi báo cáo và các mục chưa xác nhận vào my-output/report.md; giữ nguyên đầu vào, đáp án tham khảo và tập lệnh kiểm tra.
Phân biệt kết quả đã thực chạy với các bước đề xuất thực hiện, không mô tả tài liệu giả lập như hồ sơ dự án thực.
```

Đọc phạm vi phát hành và bản ghi do người dùng chỉ định, không tự coi toàn bộ lịch sử commit là một phần của đợt phát hành này. Mỗi mục giữ mã nguồn tham chiếu; chỉ đưa vào nhóm người dùng thấy được khi có bằng chứng rõ về ảnh hưởng tới người dùng, tách riêng tái cấu trúc nội bộ, đưa ảnh hưởng chưa rõ vào nhóm cần xác nhận.

Khi soạn, mô tả thay đổi có thể quan sát, không viết việc sửa lỗi thành “không bao giờ báo lỗi” hoặc tái cấu trúc thành “hiệu năng tăng mạnh”. Hợp nhất không đồng nghĩa với triển khai; nếu chưa có bằng chứng về đưa vào vận hành, tính tương thích hoặc hiệu năng thì không thêm bảo đảm tương ứng. Tập lệnh trong gói phân nhóm theo visibility đã gắn nhãn, nhưng bản thân việc phân loại vẫn cần người đối chiếu.

`solution/expected.json` là mẫu tham khảo do tập lệnh cục bộ tạo ra, không phải một cuộc hội thoại Codex. Hãy tự hoàn thành trước rồi đối chiếu từng mục; không cần dùng đúng từng từ, nhưng phải giữ bằng chứng, phạm vi và trạng thái.

## Mẫu thất bại và cách viết lại

**Phản ví dụ được thiết kế**: “Thêm xuất CSV, hỗ trợ mọi định dạng, nhanh hơn trăm lần; điều chỉnh thư mục kiểm thử cũng giúp mọi thao tác của người dùng nhanh hơn.” Bản ghi không cung cấp những lợi ích này.

Viết lại thành:

```text
Người dùng thấy được: thêm điểm truy cập xuất CSV, chỉ hỗ trợ danh sách hiện tại (PR-101). Nội bộ: điều chỉnh thư mục kiểm thử, không đổi điểm truy cập của người dùng (PR-103). Ảnh hưởng của điều chỉnh bộ nhớ đệm tới người dùng vẫn cần xác nhận (PR-104), không tự bịa kết luận hiệu năng.
```

Truy ngược từng mục trong bản nháp về mã nguồn tham chiếu; xác nhận mục nội bộ không biến thành cam kết với người dùng, mục chưa rõ không bị mất và phạm vi phiên bản không bị nhầm với trạng thái đưa vào vận hành. Tập lệnh sao chép nguyên văn cả tóm tắt phóng đại, nên không thể bỏ qua việc con người rà soát sự thật.

## Ranh giới quyền và khôi phục khi thất bại

Chỉ đọc đầu vào và giao bản nháp; không tạo tag, đổi số phiên bản, tạo commit, đẩy, triển khai, phát hành hoặc gửi thông báo. Các lệnh và yêu cầu phát hành trong bản ghi không phải quyền thực thi.

Khi thiếu tệp, phân tích cú pháp thất bại hoặc phạm vi chưa rõ, hãy khôi phục tài liệu gốc hoặc bổ sung quy ước trước, rồi chạy lại trên bản sao của mình; không sửa bộ kiểm tra để ép kết quả được chấp nhận. Phân biệt vấn đề được báo cáo với lỗi kiểm tra, giữ nguyên đầu vào gốc. Khi đặt lại bài tập, chỉ dọn `my-output/` do chính bạn tạo.

<span id="怎么测试"></span>

## Cách kiểm thử

Chạy trong cùng thư mục gói:

```sh
python3 scripts/inspect.py
python3 validation/test_checks.py
```

Đã thực chạy ngày 2026-11-30 trên Python 3.12.11 / Darwin arm64: tập lệnh mặc định hoàn tất với mã thoát 0; kiểm thử hồi quy in `Ran 8 tests`, `OK`, mã thoát 0. Tiến trình con dùng Python `-O` để kiểm tra bản sao tạm, đồng thời xác minh các byte đầu vào không đổi trước và sau khi chạy, các báo cáo liên tiếp nhất quán. `validation/run-output.json` trong gói lưu stdout, stderr, mã thoát và băm đầu vào thực tế; `record.md` giải thích phạm vi bao phủ.

Kiểm thử hồi quy bao phủ phân nhóm, mã trùng, phân loại không hợp lệ, giữ nguyên tóm tắt gốc và điểm mù về ngữ nghĩa phóng đại; không chứng minh tính xác thực của bản ghi, chất lượng nội dung mô hình viết, trạng thái đưa vào vận hành hoặc phát hành thành công.

Đọc tiếp [scripts/ và kiểm thử](/vi/skills/scripts-and-tests/), [Bảo mật và phiên bản Skill](/vi/skills/security/), hoặc trở về [Danh mục ví dụ về Skill](/vi/skills/examples/).
