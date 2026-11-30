---
title: Ví dụ — liệt kê phạm vi ảnh hưởng và điểm khôi phục trước khi nâng cấp phụ thuộc
description: Chia yêu cầu “nâng cấp lên phiên bản này” thành danh sách ảnh hưởng, các mốc kiểm chứng và điểm khôi phục có thể rà soát, tránh nhầm bản kế hoạch với việc đã hoàn tất nâng cấp.
contentType: skill
audiences: [developer]
level: intermediate
outputs: [markdown, json]
directoryOrder: 50
editorialStatus: review
verification:
  kind: run-tested
  checkedAt: "2026-11-30"
  summary: Đã thực chạy tập lệnh dùng thư viện chuẩn và tám kiểm thử hồi quy trên bản sao tạm; các mẫu kích hoạt là kỳ vọng được thiết kế, chưa đo định tuyến tự động, hiệu quả đầu cuối của mô hình hoặc tỷ lệ thành công của người đọc.
  environment: Python 3.12.11 / Darwin arm64; tài liệu giả lập cục bộ, không dùng mạng hoặc phụ thuộc bên thứ ba.
  evidence:
    - label: Lệnh đã thực chạy, kết quả và phạm vi chưa kiểm thử của trang này
      href: /skills/examples/dependency-upgrade-planner/#怎么测试
assets:
  - path: /downloads/skills/dependency-upgrade-planner/dependency-upgrade-planner-1.0.0.zip
    purpose: Skill lập kế hoạch nâng cấp chỉ đọc, ví dụ đúng và phản ví dụ, tập lệnh và biên bản kiểm thử
    license: CC0-1.0
    version: 1.0.0
locale: vi
source_locale: zh-CN
source_revision: '44c359e'
translation_status: draft
translated_at: 2026-11-30
---
Chia yêu cầu “nâng cấp lên phiên bản này” thành danh sách ảnh hưởng, các mốc kiểm chứng và điểm khôi phục có thể rà soát, tránh nhầm bản kế hoạch với việc đã hoàn tất nâng cấp. Sau khi đọc, bạn có thể dùng một đầu vào, một tập lệnh chỉ đọc và một nhóm phản ví dụ để phân biệt “tập lệnh đã hoàn tất kiểm tra” với “kết luận của tác vụ đáng tin cậy”.

Tài liệu trong kho nằm tại `examples/skills/dependency-upgrade-planner/`, gồm README, SKILL.md, fixtures, scripts, references, solution, validation và giấy phép CC0. Toàn bộ dữ liệu đều là giả lập. [Tải toàn bộ gói Skill v1.0.0 (ZIP)](/downloads/skills/dependency-upgrade-planner/dependency-upgrade-planner-1.0.0.zip) · [Xem SKILL.md](/downloads/skills/dependency-upgrade-planner/SKILL.md).

![Trợ lý lần theo các đường nối giữa những khối phụ thuộc để kiểm tra vị trí chịu ảnh hưởng, đồng thời giữ bản sao ở vị trí cũ trước khi di chuyển khối.](/illustrations/vi/f-dependency-upgrade-plan.webp)

## Khi nào nên dùng, khi nào không

| Yêu cầu | Cách xử lý dự kiến |
|---|---|
| Trước khi nâng cấp sample-kit, liệt kê vị trí tham chiếu, bước kiểm chứng và điểm khôi phục, không cài đặt. | Kích hoạt, giới hạn ở phân tích chỉ đọc và báo cáo |
| Thêm nút lọc vào trang danh sách. | Skill này không thực hiện |
| Giúp tôi xử lý phụ thuộc. | Xác nhận đối tượng, phạm vi và sản phẩm cần giao trước |

`fixtures/trigger-cases.json` còn cung cấp cách gọi tường minh và các yêu cầu không liên quan. Đây là kỳ vọng định tuyến do tác giả thiết kế, không phải tỷ lệ kích hoạt thực tế. Xem khái niệm và cách gọi tại [Sử dụng Skill](/vi/skills/use-a-skill/).

## Ví dụ tối thiểu

Vào `examples/skills/dependency-upgrade-planner/`, trước tiên hãy chạy riêng tập lệnh minh họa:

```sh
python3 scripts/inspect.py
```

Mẫu dương tính tìm thấy kết quả trong `src/app.js` và `tests/app.test.js`, được gắn nhãn `major-change`. `negative.json` yêu cầu một phụ thuộc không có trong tệp kê khai, dự kiến thoát với mã 2 thay vì âm thầm tự tạo phụ thuộc đó.

Tập lệnh ghi kết quả ra đầu ra chuẩn, không cài Skill và không sửa đầu vào. Mã thoát 0 nghĩa là đã hoàn tất kiểm tra, mã thoát 2 nghĩa là lỗi đầu vào hoặc thực thi; vẫn phải đọc báo cáo, không được diễn giải mã thoát 0 thành “không có vấn đề”.

## Bài tập đầy đủ

Sau khi đọc `README.md`, `SKILL.md` và `references/format.md` trong gói, hãy xác nhận Skill khả dụng trong môi trường được hỗ trợ, rồi yêu cầu:

```text
$dependency-upgrade-planner Đọc fixtures/positive.json, viết kế hoạch nâng cấp sample-kit từ ^1.2.0 lên 2.0.0. Chỉ phân tích ảnh chụp trạng thái đã cung cấp, không kết nối mạng hoặc cài đặt.
Chỉ ghi báo cáo và các mục chưa xác nhận vào my-output/report.md; giữ nguyên đầu vào, đáp án tham khảo và tập lệnh kiểm tra.
Phân biệt kết quả đã thực chạy với các bước đề xuất thực hiện, không mô tả tài liệu giả lập như hồ sơ dự án thực.
```

Đọc tệp kê khai phụ thuộc, phiên bản đích, tệp khóa và các tham chiếu liên quan; khi người dùng chỉ cung cấp ảnh chụp trạng thái, hãy nêu rõ phạm vi, không coi đó là toàn bộ kho. Liệt kê tham chiếu trực tiếp, kiểm thử, cấu hình và tài liệu còn thiếu. Thay đổi phiên bản chính chỉ là tín hiệu cần kiểm tra, không thể khẳng định tính tương thích chỉ dựa vào số phiên bản.

Với từng phụ thuộc, cung cấp phiên bản hiện tại và đích, vị trí chịu ảnh hưởng, các mục di chuyển cần đối chiếu, lệnh kiểm chứng đề xuất, tiêu chí đạt và điểm khôi phục. Khi chưa có tài liệu di chuyển, đánh dấu là cần đối chiếu, không bịa hành vi của phiên bản mới. Kết quả khớp văn bản của tập lệnh không phải đồ thị nhập mô-đun; phải nêu khả năng bỏ sót nhập động và phụ thuộc bắc cầu.

`solution/expected.json` là mẫu tham khảo do tập lệnh cục bộ tạo ra, không phải một cuộc hội thoại Codex. Hãy tự hoàn thành trước rồi đối chiếu từng mục; không cần dùng đúng từng từ, nhưng phải giữ bằng chứng, phạm vi và trạng thái.

## Mẫu thất bại và cách viết lại

**Phản ví dụ được thiết kế**: “Cùng phiên bản chính nên cứ nâng cấp; thất bại thì khôi phục tệp kê khai.” Cách này vừa coi tín hiệu phiên bản là bảo đảm tương thích, vừa bỏ sót tệp khóa.

Viết lại thành:

```text
Giữ tín hiệu phiên bản chính nhưng ghi tính tương thích là chưa xác nhận; liệt kê tài liệu di chuyển cần tra cứu và các kiểm thử hiện có. Trước tiên lưu tệp kê khai và tệp khóa ở cùng một trạng thái cơ sở, nêu trong kế hoạch rằng sẽ khôi phục cả cặp khi thất bại, hiện chưa thực hiện.
```

Đối chiếu từng vị trí tham chiếu, việc thực sự đã đọc tài liệu di chuyển hay chưa, tiêu chí đạt của kiểm thử có quan sát được không và việc khôi phục có bao gồm cả tệp kê khai lẫn tệp khóa không. Ghi nguồn của nhãn phiên bản; không mô tả lệnh chưa chạy là “đã đạt”.

## Ranh giới quyền và khôi phục khi thất bại

Không cài đặt, chạy tập lệnh vòng đời của trình quản lý gói, dựng, tạo commit hoặc khôi phục tệp. Các lệnh trong kế hoạch nâng cấp là đề xuất; việc thực thi cần một tác vụ riêng rõ ràng. Để khôi phục, phải lưu tệp kê khai và tệp khóa ở cùng một trạng thái cơ sở, không chỉ khôi phục package.json.

Khi thiếu tệp, phân tích cú pháp thất bại hoặc phạm vi chưa rõ, hãy khôi phục tài liệu gốc hoặc bổ sung quy ước trước, rồi chạy lại trên bản sao của mình; không sửa bộ kiểm tra để ép kết quả được chấp nhận. Phân biệt vấn đề được báo cáo với lỗi kiểm tra, giữ nguyên đầu vào gốc. Khi đặt lại bài tập, chỉ dọn `my-output/` do chính bạn tạo.

<span id="怎么测试"></span>

## Cách kiểm thử

Chạy trong cùng thư mục gói:

```sh
python3 scripts/inspect.py
python3 validation/test_checks.py
```

Đã thực chạy ngày 2026-11-30 trên Python 3.12.11 / Darwin arm64: tập lệnh mặc định hoàn tất với mã thoát 0; kiểm thử hồi quy in `Ran 8 tests`, `OK`, mã thoát 0. Tiến trình con dùng Python `-O` để kiểm tra bản sao tạm, đồng thời xác minh các byte đầu vào không đổi trước và sau khi chạy, các báo cáo liên tiếp nhất quán. `validation/run-output.json` trong gói lưu stdout, stderr, mã thoát và băm đầu vào thực tế; `record.md` giải thích phạm vi bao phủ.

Kiểm thử hồi quy bao phủ thay đổi phiên bản chính, cùng phiên bản chính, định dạng phiên bản không xác định, phụ thuộc không xác định, thiếu đầu vào và tính chỉ đọc; không chứng minh phiên bản đích tồn tại, nâng cấp tương thích hoặc kích hoạt tự động thành công.

Đọc tiếp [scripts/ và kiểm thử](/vi/skills/scripts-and-tests/), [Bảo mật và phiên bản Skill](/vi/skills/security/), hoặc trở về [Danh mục ví dụ về Skill](/vi/skills/examples/).
