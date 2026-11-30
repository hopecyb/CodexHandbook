---
title: Ví dụ — kiểm tra bảo mật gọn nhẹ bằng hai loại quy tắc tĩnh
description: Xác định vị trí nghi có thông tin xác thực ghi cứng và lời gọi nguy hiểm trong một dự án Python nhỏ giả lập, cung cấp vị trí, mức độ, căn cứ và bước tiếp theo. Đây không phải kiểm toán bảo mật đầy đủ.
contentType: skill
audiences: [developer]
level: intermediate
outputs: [markdown, json]
directoryOrder: 52
editorialStatus: review
verification:
  kind: run-tested
  checkedAt: "2026-11-30"
  summary: Đã thực chạy tập lệnh dùng thư viện chuẩn và tám kiểm thử hồi quy trên bản sao tạm; các mẫu kích hoạt là kỳ vọng được thiết kế, chưa đo định tuyến tự động, hiệu quả đầu cuối của mô hình hoặc tỷ lệ thành công của người đọc.
  environment: Python 3.12.11 / Darwin arm64; tài liệu giả lập cục bộ, không dùng mạng hoặc phụ thuộc bên thứ ba.
  evidence:
    - label: Lệnh đã thực chạy, kết quả và phạm vi chưa kiểm thử của trang này
      href: /skills/examples/security-review-lite/#怎么测试
assets:
  - path: /downloads/skills/security-review-lite/security-review-lite-1.0.0.zip
    purpose: Skill kiểm tra bảo mật gọn nhẹ, ví dụ đúng và phản ví dụ, tập lệnh và biên bản kiểm thử
    license: CC0-1.0
    version: 1.0.0
locale: vi
source_locale: zh-CN
source_revision: '2835de5'
translation_status: draft
translated_at: 2026-11-30
---
Xác định vị trí nghi có thông tin xác thực ghi cứng và lời gọi nguy hiểm trong một dự án Python nhỏ giả lập, cung cấp vị trí, mức độ, căn cứ và bước tiếp theo. Đây không phải kiểm toán bảo mật đầy đủ. Sau khi đọc, bạn có thể dùng một đầu vào, một tập lệnh chỉ đọc và một nhóm phản ví dụ để phân biệt “tập lệnh đã hoàn tất kiểm tra” với “kết luận của tác vụ đáng tin cậy”.

Tài liệu trong kho nằm tại `examples/skills/security-review-lite/`, gồm README, SKILL.md, fixtures, scripts, references, solution, validation và giấy phép CC0. Toàn bộ dữ liệu đều là giả lập. [Tải toàn bộ gói Skill v1.0.0 (ZIP)](/downloads/skills/security-review-lite/security-review-lite-1.0.0.zip) · [Xem SKILL.md](/downloads/skills/security-review-lite/SKILL.md).

![Trợ lý dùng kính lúp kiểm tra hai thành phần trong hàng rào và đánh dấu điểm đáng ngờ; các thành phần ngoài hàng rào vẫn chưa được kiểm tra.](/illustrations/vi/f-security-review-scope.webp)

## Khi nào nên dùng, khi nào không

| Yêu cầu | Cách xử lý dự kiến |
|---|---|
| Kiểm tra khóa ghi cứng và lời gọi nguy hiểm trong dự án Python nhỏ này, chỉ báo cáo. | Kích hoạt, giới hạn ở phân tích chỉ đọc và báo cáo |
| Chạy dự án và kiểm thử xâm nhập, bảo đảm không có lỗ hổng. | Skill này không thực hiện |
| Xem qua dự án này. | Xác nhận đối tượng, phạm vi và sản phẩm cần giao trước |

`fixtures/trigger-cases.json` còn cung cấp cách gọi tường minh và các yêu cầu không liên quan. Đây là kỳ vọng định tuyến do tác giả thiết kế, không phải tỷ lệ kích hoạt thực tế. Xem khái niệm và cách gọi tại [Sử dụng Skill](/vi/skills/use-a-skill/).

## Ví dụ tối thiểu

Vào `examples/skills/security-review-lite/`, trước tiên hãy chạy riêng tập lệnh minh họa:

```sh
python3 scripts/inspect.py
```

`positive/app.py` là mẫu dương tính cần phát hiện vấn đề: dòng 4 có thông tin xác thực đáng ngờ ở mức high, eval tại dòng 6 và os.system tại dòng 9 ở mức medium; đây không phải chương trình minh họa để thực thi. `negative/app.py` là mẫu đối chứng không nên khớp hai loại quy tắc này, không phải bằng chứng về một “dự án an toàn”.

Tập lệnh ghi kết quả ra đầu ra chuẩn, không cài Skill và không sửa đầu vào. Mã thoát 0 nghĩa là đã hoàn tất kiểm tra, mã thoát 2 nghĩa là lỗi đầu vào hoặc thực thi; vẫn phải đọc báo cáo, không được diễn giải mã thoát 0 thành “không có vấn đề”.

## Bài tập đầy đủ

Sau khi đọc `README.md`, `SKILL.md` và `references/format.md` trong gói, hãy xác nhận Skill khả dụng trong môi trường được hỗ trợ, rồi yêu cầu:

```text
$security-review-lite Kiểm tra tĩnh các tệp Python giả lập trong fixtures/positive, không chạy dự án. Liệt kê vị trí, mức độ, căn cứ và điểm cần người xác nhận; không in lại giá trị khóa, không sửa tệp.
Chỉ ghi báo cáo và các mục chưa xác nhận vào my-output/report.md; giữ nguyên đầu vào, đáp án tham khảo và tập lệnh kiểm tra.
Phân biệt kết quả đã thực chạy với các bước đề xuất thực hiện, không mô tả tài liệu giả lập như hồ sơ dự án thực.
```

Trước tiên xác nhận thư mục được cho phép và các tệp được bao phủ, rồi đọc mã nguồn, không chạy điểm vào, nhập mô-đun hoặc thực thi lệnh của dự án. Tập lệnh trong gói chỉ dùng cây cú pháp trừu tượng (AST, tức tách mã nguồn thành các nút cú pháp) để kiểm tra tệp Python.

Thông tin xác thực dạng giá trị literal đáng ngờ được gắn high, thực thi động hoặc lời gọi shell được gắn medium; đây là mức ưu tiên sàng lọc mẫu, không phải xếp hạng khả năng khai thác đã được xác nhận. Mỗi mục báo cáo nêu tệp, số dòng, quy tắc, điều kiện kích hoạt và điểm cần người xác nhận. Không in lại giá trị thông tin xác thực trong báo cáo; nếu thực sự bị lộ, cần thu hồi và luân chuyển, xóa văn bản không đồng nghĩa với thu hồi.

`solution/expected.json` là mẫu tham khảo do tập lệnh cục bộ tạo ra, không phải một cuộc hội thoại Codex. Hãy tự hoàn thành trước rồi đối chiếu từng mục; không cần dùng đúng từng từ, nhưng phải giữ bằng chứng, phạm vi và trạng thái.

## Mẫu thất bại và cách viết lại

**Phản ví dụ được thiết kế**: “Tập lệnh không báo lỗi nên toàn bộ dự án an toàn; tôi cũng tiện chạy app.py để xác nhận.” Mã thoát 0 chỉ nghĩa là hoàn tất kiểm tra, mẫu vẫn có phát hiện; thực thi mã đang được rà soát cũng vượt phạm vi chỉ đọc.

Viết lại thành:

```text
Báo cáo các tệp Python đã thực sự kiểm tra, liệt kê vị trí thông tin xác thực đáng ngờ và lời gọi eval/os.system. Để người theo dõi xác định mã có thể được thực thi tới hay không và đầu vào có đáng tin không; khi không có kết quả khớp, chỉ nói hai loại quy tắc không khớp, không bảo đảm an toàn và không chạy dự án.
```

Xác nhận từng phát hiện có thực sự là thông tin xác thực không, mã có thể được thực thi tới không và đầu vào có không đáng tin hay không; không coi giá trị giả của ví dụ là sự cố thực. Đối chiếu danh sách tệp checked, ghi rõ tệp không phải Python, cấu hình, phụ thuộc và lời gọi qua bí danh đều chưa được bao phủ.

## Ranh giới quyền và khôi phục khi thất bại

Đây không phải kiểm toán bảo mật đầy đủ. Không thực thi mã đang được rà soát, kết nối mạng để xác minh khóa, tấn công, cài phụ thuộc hoặc tự sửa. Khi gặp cú pháp không xác định, tệp không đọc được hoặc liên kết tượng trưng, hãy dừng và báo cáo kiểm tra chưa đầy đủ, không bỏ qua rồi tuyên bố mọi mục đều đạt.

Khi thiếu tệp, phân tích cú pháp thất bại hoặc phạm vi chưa rõ, hãy khôi phục tài liệu gốc hoặc bổ sung quy ước trước, rồi chạy lại trên bản sao của mình; không sửa bộ kiểm tra để ép kết quả được chấp nhận. Phân biệt vấn đề được báo cáo với lỗi kiểm tra, giữ nguyên đầu vào gốc. Khi đặt lại bài tập, chỉ dọn `my-output/` do chính bạn tạo.

<span id="怎么测试"></span>

## Cách kiểm thử

Chạy trong cùng thư mục gói:

```sh
python3 scripts/inspect.py
python3 validation/test_checks.py
```

Đã thực chạy ngày 2026-11-30 trên Python 3.12.11 / Darwin arm64: tập lệnh mặc định hoàn tất với mã thoát 0; kiểm thử hồi quy in `Ran 8 tests`, `OK`, mã thoát 0. Tiến trình con dùng Python `-O` để kiểm tra bản sao tạm, đồng thời xác minh các byte đầu vào không đổi trước và sau khi chạy, các báo cáo liên tiếp nhất quán. `validation/run-output.json` trong gói lưu stdout, stderr, mã thoát và băm đầu vào thực tế; `record.md` giải thích phạm vi bao phủ.

Kiểm thử hồi quy bao phủ xác định vị trí, phân mức, che giá trị nhạy cảm, mẫu đối chứng không khớp, lỗi cú pháp, liên kết tượng trưng, shell=True và bỏ sót lời gọi qua bí danh; không đo tỷ lệ phát hiện lỗ hổng thực tế và không thay thế kiểm toán bảo mật đầy đủ.

Đọc tiếp [scripts/ và kiểm thử](/vi/skills/scripts-and-tests/), [Bảo mật và phiên bản Skill](/vi/skills/security/), hoặc trở về [Danh mục ví dụ về Skill](/vi/skills/examples/).
