---
caseCategory: team
directoryOrder: 110
contentType: case
title: "Tự động hóa báo cáo ngày: từ ảnh chụp ngoại tuyến đến báo cáo đối chiếu được"
description: "Luyện tự động hóa báo cáo ngày với ảnh chụp commit, CI và PR giả lập, có triển khai tham khảo, dữ liệu rỗng, dấu thời gian lỗi ký tự, kiểm tra độc lập và quy trình khôi phục."
audiences: [team, developer]
task: daily-report
casePreparation: repository
level: beginner
estimatedMinutes: 75
outputs: [markdown, python]
editorialStatus: review
verification:
  kind: run-tested
  checkedAt: "2026-11-30"
  summary: "Đã chạy triển khai Python tham khảo và kiểm tra độc lập, bao phủ 19 trường hợp CLI và băm đầu vào; chỉ kiểm chứng tài liệu giả lập ngoại tuyến, chưa thử kết nối nền tảng thật, chạy định kỳ hoặc thao tác của người đọc phổ thông."
  environment: "Darwin / arm64, Python 3.12.11; chỉ dùng thư viện chuẩn, không có mạng và phụ thuộc bên thứ ba."
  evidence:
    - label: Xem biên bản chạy thực tế của trang này
      href: "#实际运行记录"
prev:
  link: /vi/cases/
  label: "Chọn tác vụ thực hành"
next:
  link: /vi/skills/examples/automation-skill/
  label: "Đúc kết thành Skill tự động hóa"
assets:
  - path: /downloads/daily-report/daily-report-1.0.0.zip
    purpose: Ảnh chụp ngoại tuyến, tập lệnh báo cáo ngày tham khảo, tập lệnh kiểm tra và mẫu thất bại
    license: CC0-1.0
    version: 1.0.0
locale: vi
source_locale: zh-CN
source_revision: '93c71a3'
translation_status: draft
translated_at: 2026-11-30
---

Trang này giải quyết một việc lặp lại: tổng hợp báo cáo mỗi ngày từ commit, tích hợp liên tục (CI, quy trình tự động chạy kiểm tra) và yêu cầu hợp nhất (PR), nhưng không biến “không có bản ghi” thành “mọi thứ bình thường”. Sau khi đọc, bạn có thể bàn giao báo cáo ngày Markdown nêu rõ nguồn và quy tắc thống kê, đồng thời để cùng tập lệnh dừng rõ ràng khi gặp đầu vào lỗi.

Bài tập dùng kho hư cấu `sample-lantern`, không đọc kho sổ tay hiện tại và không cần tài khoản nền tảng thật. Thời gian 60–90 phút do biên tập viên ước tính, chưa bấm giờ với người đọc. Biết chạy lệnh terminal là có thể bắt đầu; triển khai tham khảo cần Python 3.10+, không cần cài gói bên thứ ba.

![Ba nhóm bản ghi qua phễu có cổng kiểm soát để hợp thành báo cáo, bản ghi bất thường nằm ngoài cổng chờ đối chiếu](/illustrations/vi/a1-daily-report-gate.webp)

## Ví dụ tối thiểu

Quan sát quan hệ giữa đầu vào và đầu ra đầy đủ trước, đừng vội kết nối chạy mỗi ngày. Mở `examples/complete-workflows/team/daily-report/` trong kho; mọi lệnh sau đều chạy tại đó:

```sh
python3 scripts/generate-daily.py starter/snapshot.json
```

Lệnh in Markdown ra đầu ra chuẩn, tức nơi terminal hiển thị kết quả, không tự lưu tệp. Các dòng chính của đầu ra bình thường là:

```text
提交数：2
运行数：2；成功：1；失败：1；待定：0
开放数：2
```

Ở đây CI có một lần thất bại nhưng mã thoát bộ tạo vẫn là `0`: nó đã báo cáo thành công trạng thái thất bại, không có nghĩa mọi kiểm thử đều đạt. Đầu vào, tạo báo cáo và kiểm tra dự án là ba tầng khác nhau, đừng dùng chung một chữ “thành công” để giải thích.

Bài tập chưa có bộ thu thập thời gian thực. “Ảnh chụp kho” là một tệp JSON chứa trạng thái commit, lần chạy CI và PR nhìn thấy tại thời điểm cố định. Nó do tập lệnh tạo giả lập, không phải kết quả chạy `git log`; nhờ vậy mọi bản tài liệu cùng phiên bản đều kiểm tra lặp lại được cùng dữ liệu biên.

## Tài liệu và quy ước bàn giao

[Xem README tài liệu](https://github.com/hopecyb/CodexHandbook/blob/main/examples/complete-workflows/team/daily-report/README.md). Bạn cũng có thể [tải toàn bộ gói bài tập v1.0.0 (ZIP)](/downloads/daily-report/daily-report-1.0.0.zip). Đừng nhầm các đường dẫn kho dưới đây là trang nội bộ trong trình duyệt.

```text
daily-report/
├── README.md、LICENSE.md、brief.md
├── starter/
│   ├── snapshot.json、data-dictionary.md
│   └── failures/empty.json、bad-timestamp.json
├── prompts/01-explore.md、02-implement.md、03-accept.md
├── scripts/make-fixtures.py、generate-daily.py
├── solution/daily.md、empty.md
└── validation/check.py、input-manifest.json、record.md
```

`brief.md` là đề bài; `starter/` là đầu vào gốc; `prompts/` tách khám phá, triển khai và nghiệm thu; `solution/` lưu đầu ra tham khảo tĩnh; `validation/` lưu kiểm tra độc lập và bằng chứng thực tế. Thư mục còn giữ diff trước/sau biên tập và tài liệu tự kiểm tra hoàn tác, xem README; chúng không phải phụ thuộc để chạy báo cáo ngày.

Khi luyện tập, chỉ viết triển khai và báo cáo của mình trong `my-output/`, giữ nguyên tài liệu tham khảo. Mọi đầu vào minh họa đều là dữ liệu giả lập, xem giấy phép ở `LICENSE.md`. Không cần sao chép lịch sử kho thật, nhật ký công việc hoặc thông tin xác thực nền tảng vào đây.

## Bài tập đầy đủ

### 1. Khám phá đầu vào trước, xác nhận báo cáo ngày thống kê gì

Đưa prompt sau cho Codex, để nó đọc tài liệu trước, không viết mã ngay:

```text
Đọc brief.md, starter/data-dictionary.md và starter/snapshot.json.
Chưa xem scripts, solution. Liệt kê đường dẫn đầu vào, trường, cửa sổ và ID được đưa vào/loại ra.
Phân biệt lọc thời gian commit, CI với quy tắc ảnh chụp PR.
Nêu cách xử lý riêng mảng rỗng, thiếu tệp, dấu thời gian lỗi.
Đưa các mục đầu ra và bảng mã thoát, không đoán nguyên nhân CI thất bại khi ảnh chụp không có.
```

Cửa sổ ảnh chụp là từ `2026-11-29T09:00:00+08:00` đến `2026-11-30T09:00:00+08:00` theo giờ Bắc Kinh, đóng bên trái, mở bên phải: gồm thời điểm bắt đầu, không gồm thời điểm kết thúc. Như vậy khi hai kỳ nối nhau, commit tại cận trên không bị đếm lặp.

| Dữ liệu | Cách đưa vào | Kết quả mẫu cố định |
|---|---|---|
| Commit | Thời gian commit nằm trong cửa sổ | `a100001`, `a100002`, tổng 2 bản ghi |
| CI | Thời gian chạy nằm trong cửa sổ, đếm riêng mỗi lần | `ci-101` thành công, `ci-102` thất bại |
| PR | `state=open` tại lúc chụp, gồm cả bản nháp | 21 chờ rà soát, 22 bản nháp, tổng 2 |

`a100003` sớm hơn lúc bắt đầu một giây; `a100004` đúng lúc kết thúc; cả hai đều bị loại. `ci-100` nằm trước cửa sổ, không lấy thành công của nó ghi đè thất bại trong cửa sổ. PR 20 đã đóng, không vào danh sách mở.

PR không có trường thời gian tạo nên báo cáo chỉ có thể nói “hiện đang mở”, không thể viết “hôm nay thêm hai PR”. Tương tự, ảnh chụp CI không có nhật ký, thời lượng hoặc liên kết commit, nên không thể viết “vấn đề chất lượng mã gây kiểm tra thất bại” hay “commit này đã qua kiểm thử”. Phải giữ khoảng trống dữ liệu, không lấp bằng câu chuyện trôi chảy.

### 2. Biến quy tắc thống kê thành chương trình chạy lặp lại được

Sau khi xác nhận quy tắc, dùng `prompts/02-implement.md`. Có thể sao chép yêu cầu cốt lõi:

```text
Chỉ dùng thư viện chuẩn Python, triển khai bộ tạo báo cáo ngày tại my-output/generate-daily.py.
Giao diện: python3 my-output/generate-daily.py starter/snapshot.json.
Kiểm tra mọi trường, kiểu, ID duy nhất và thời gian có múi giờ trước, rồi lọc cửa sổ đóng trái mở phải.
stdout xuất Markdown có các mục cố định, stderr xuất chẩn đoán; sai định dạng thì không xuất báo cáo dở dang.
Mã thoát 0: thành công, gồm mảng rỗng; 1: thiếu hoặc không đọc được đầu vào; 2: lỗi mã hóa/JSON/cấu trúc/thời gian.
Sắp xếp ổn định, giữ CI failure, PR nháp và giải thích nguồn dữ liệu.
Không sửa đầu vào, đáp án tham khảo hoặc bộ kiểm tra, không chạy git, kết nối mạng hoặc gửi tin nhắn.
```

Triển khai tham khảo ở `scripts/generate-daily.py`. Nó không để mô hình diễn giải lại dữ liệu mỗi ngày, mà giao quy tắc đã xác nhận cho mã xác định. Với đầu vào hoàn toàn giống nhau, byte đầu ra phải giống nhau để tiện đối chiếu và phát hiện thay đổi bất ngờ.

Kiểm tra xảy ra trước khi lọc. Dù ký tự lỗi nằm trong bản ghi ngoài cửa sổ, vẫn trả lỗi định dạng, không được bỏ đi trước rồi coi dữ liệu đầy đủ. Thời gian phải có múi giờ, chính xác tới giây; ngày cũng phải hợp lệ. Chương trình chấp nhận cách viết UTC tương đương nhưng không đoán “chín giờ hôm qua” thiếu múi giờ.

Trường văn bản phải là một dòng không rỗng, ký tự đặc biệt Markdown được escape để tránh tiêu đề vô tình thành liên kết hoặc bảng. Trường cấp cao nhất và từng dòng đầu vào phải khớp nghiêm ngặt với từ điển; khi trường thay đổi, cần sửa phiên bản và kiểm thử trước, không âm thầm bỏ trường mới.

### 3. Đối chiếu báo cáo tham khảo, không chỉ một tổng số

Đáp án `solution/daily.md` có năm phần: nguồn và cửa sổ, thay đổi, CI, PR mở, việc cần làm. Phần cần làm chỉ yêu cầu người xem nhật ký `ci-102`, nêu rõ ảnh chụp không có nguyên nhân thất bại; không tuyên bố đã định vị hoặc sửa lỗi.

Lưu đầu ra của mình vào thư mục độc lập:

```sh
mkdir -p my-output
python3 my-output/generate-daily.py starter/snapshot.json > my-output/daily.md
```

Nếu luyện tái hiện triển khai tham khảo trước, có thể thay chương trình trong lệnh thứ hai bằng `scripts/generate-daily.py`. Đừng ghi đè `solution/daily.md`, nếu không sẽ trộn “kết quả của tôi” với “đáp án tham khảo”, mất mốc cơ sở để so sánh.

Lưu ý: `>` trong terminal tạo hoặc cắt ngắn tệp đầu ra trước. Dù bộ tạo không xuất nội dung dở dang, lệnh thất bại vẫn có thể để lại tệp rỗng. Vì thế lệnh chuyển hướng này phù hợp thư mục luyện tập, không nên trực tiếp ghi đè báo cáo đã công bố. Quy trình chính thức cần kiểm tra kết quả tạm và mã thoát trước, rồi người xác nhận có thay phiên bản đã công bố không.

## Ví dụ sai và cách viết lại

### Phản ví dụ một: dữ liệu rỗng thành “hôm nay mọi kiểm thử đều đạt”

`starter/failures/empty.json` giữ tên kho và cửa sổ hợp lệ nhưng cả ba mảng đều rỗng. Đây là tình huống thất bại được thiết kế để giảng dạy, không phải hội thoại mô hình thật. Đầu vào hợp lệ, bộ tạo phải thoát `0`, báo ba số đếm bằng 0 và ghi “không có bản ghi CI, không suy ra kiểm thử đạt”.

```sh
python3 scripts/generate-daily.py starter/failures/empty.json
```

Cách sai là thoát `1`, hoặc sao chép commit và kết luận kiểm thử hôm qua để báo cáo trông đầy đặn. Cách đầu nhầm “không hoạt động” với “không có đầu vào”, cách sau tạo ra công việc không tồn tại.

Prompt chỉnh hướng:

```text
Mảng rỗng chỉ nói ảnh chụp hiện tại không có bản ghi, không chứng minh kiểm thử đạt hay dịch vụ bình thường.
Giữ cửa sổ gốc, xuất số đếm 0 và giải thích không có bản ghi; không dùng lại bản ghi kỳ trước.
Để “đầu vào có đầy đủ không” thành mục người xác nhận, không thêm tiến triển chưa được chứng thực.
```

Khi khôi phục, kiểm tra quá trình xuất có thật sự không có hoạt động không. Nếu thiếu dữ liệu nguồn, khâu thu thập phải cung cấp lại tệp; bộ tạo không có trách nhiệm tự bịa cho đủ. Đừng trực tiếp thay `empty.json` bằng ảnh chụp ngày khác chỉ để báo cáo có nội dung.

### Phản ví dụ hai: tự đoán dấu thời gian lỗi thành buổi sáng cùng ngày

`starter/failures/bad-timestamp.json` đổi một thời gian thành `昨日九点�`. Mã thoát kỳ vọng là `2`, đầu ra chuẩn rỗng, lỗi chuẩn là `ERROR format: invalid snapshot`.

```sh
python3 scripts/generate-daily.py starter/failures/bad-timestamp.json
```

Cách sai là xóa bản ghi lỗi rồi tiếp tục tạo báo cáo, hoặc đoán thời gian theo múi giờ hiện tại của máy. Điều này có thể đẩy một commit qua biên cửa sổ, còn người đọc không biết dữ liệu đã âm thầm được sửa.

Prompt chỉnh hướng:

```text
Không đoán hoặc xóa dấu thời gian hỏng, liệt kê trường lỗi và dừng tạo báo cáo.
Quay lại nguồn dữ liệu đối chiếu mã hóa, thời gian gốc và múi giờ, rồi cung cấp tệp ảnh chụp mới.
Giữ mẫu thất bại và tài liệu gốc trong thư mục bài tập, không mạo nhận mẫu đã sửa là đầu vào gốc.
```

Khi luyện khôi phục có thể chọn lại `starter/snapshot.json` hợp lệ; nếu muốn tái hiện việc tạo tài liệu, chạy `python3 scripts/make-fixtures.py --output my-output/regenerated` trong thư mục tạm. Nó tạo ba tệp, không gọi Git; đừng tái tạo mẫu thất bại để che lỗi thu thập thật.

## Cách kiểm chứng

Đưa `prompts/03-accept.md` cho Codex và thực sự chạy kiểm tra độc lập:

```sh
python3 validation/check.py
python3 validation/check.py --program my-output/generate-daily.py --report my-output/daily.md
```

Lệnh đầu kiểm tra triển khai và kết quả tham khảo trong gói, lệnh sau kiểm tra triển khai của mình. Khi đạt, in `result: PASS (19 CLI cases; fixture regeneration; input hashes unchanged)`, thoát `0`. Khi thất bại, đọc chẩn đoán, chỉ sửa triển khai của mình, không sửa đầu vào gốc hoặc đáp án tham khảo để chiều kiểm tra.

Bộ kiểm tra không import hàm thống kê của bộ tạo: nó đối chiếu độc lập kết quả đưa vào dựa trên danh sách ID của fixture cố định, rồi so toàn bộ Markdown, mã thoát, lỗi chuẩn và băm đầu vào. 19 trường hợp dòng lệnh gồm bình thường, dữ liệu rỗng, thiếu tệp, lỗi ký tự, JSON hỏng, mã hóa hỏng, ID trùng, trạng thái CI sai, kiểu bản nháp sai, cửa sổ không hợp lệ, cận dưới UTC tương đương và escape văn bản.

Vẫn cần đối chiếu thủ công ba chỗ: cận dưới `a100001` thực sự được đưa vào; cận trên `a100004` thực sự bị loại; PR 22 là bản nháp mở chứ không phải đã hợp nhất. Sau đó kiểm tra từng câu xem báo cáo có tự thêm đánh giá khối lượng việc, nguyên nhân thất bại hoặc người chịu trách nhiệm không. Kiểm tra mẫu cố định đạt không có nghĩa bộ tạo đã thích ứng mọi định dạng xuất dữ liệu doanh nghiệp.

## Khôi phục khi thất bại

| Hiện tượng | Đối chiếu trước | Hành động khôi phục |
|---|---|---|
| Thoát `1` | Có ở thư mục gốc bài tập, đọc được đầu vào không | Tìm tệp gốc và sửa đường dẫn, không để mô hình tạo lại dữ liệu “gần giống” |
| Thoát `2` | JSON, mã hóa, kiểu trường, định dạng thời gian | Giữ tệp lỗi, định vị vấn đề trên bản sao, xuất lại từ nguồn |
| Mảng rỗng thoát `0` | Có thật không có bản ghi, thu thập có đủ không | Giữ số đếm 0 và mục xác nhận tính đầy đủ, không kết luận toàn xanh |
| Đếm thừa một bản ghi | Có coi cận trên là đóng không | Sửa bộ lọc theo từ điển, chạy lại trường hợp biên |
| PR ghi là mới thêm hôm nay | Có bỏ qua quy tắc ảnh chụp không | Đổi thành “mở tại thời điểm chụp”, không bịa trường thời gian |
| Báo cáo kiểm tra thiếu hoặc không khớp | Lệnh thất bại có để lại tệp rỗng không | Kiểm tra mã thoát trước, rồi tạo lại đầu ra của mình |

Khi hoàn tác báo cáo ngày, giữ báo cáo trước đã đối chiếu, không thay bằng tệp rỗng hoặc sản phẩm dở dang. Bộ tạo tham khảo không có bước công bố, gửi hoặc xóa; đối tượng khôi phục chính trong bài tập là đầu ra của mình, không phải hệ thống nghiệp vụ.

<span id="实际运行记录"></span>

## Biên bản chạy thực tế

Ngày 2026-11-30, thực thi trên Darwin / arm64, Python 3.12.11:

| Lệnh (thư mục bài tập) | Kết quả |
|---|---|
| `python3 scripts/make-fixtures.py` | `fixtures: 3 written`, thoát `0` |
| `python3 scripts/generate-daily.py starter/snapshot.json` | Giống `solution/daily.md`, 2 / 2 / 2, thoát `0` |
| `python3 scripts/generate-daily.py starter/failures/empty.json` | Giống `solution/empty.md`, số đếm 0, thoát `0` |
| `python3 validation/check.py` | 19 trường hợp đạt, băm đầu vào không đổi, thoát `0` |

Lệnh đầy đủ, đầu ra chuẩn và lỗi nằm ở `validation/record.md`, `validation/run-output.json` trong tài liệu. Đây là tự kiểm tra tập lệnh cục bộ của tác giả, không phải đánh giá độ chính xác câu trả lời Codex; cũng chưa thực nghiệm nền tảng thật, gửi tin nhắn, bộ lập lịch hoặc thời gian người đọc.

## Điều kiện hoàn thành và bước tiếp theo

- Băm ảnh chụp gốc không đổi, đầu ra có cửa sổ, nguồn và ba quy tắc thống kê dữ liệu.
- Mẫu bình thường, rỗng và lỗi ký tự đều thoát theo quy ước, không đoán bổ sung dữ liệu.
- Toàn bộ báo cáo khớp kiểm tra độc lập, đối chiếu thủ công ba sự kiện biên.
- Ghi riêng phần thực sự thực thi và phần chưa kiểm chứng, không viết tạo báo cáo thành công thành dự án toàn xanh.

Khi quy trình ổn định, tham khảo [ví dụ Skill tự động hóa](/vi/skills/examples/automation-skill/) để đúc kết hợp đồng đầu vào, điểm vào tập lệnh, lệnh kiểm chứng và khôi phục thất bại. Skill ở đây là bộ hướng dẫn thao tác tái sử dụng, không tự làm dữ liệu thiếu trở nên đúng.

Khi chuẩn bị chạy đúng lịch, đọc tiếp [tác vụ theo lịch](/vi/skills/automations/scheduled-tasks/), xác nhận lại môi trường chạy thật, nguồn dữ liệu, múi giờ, xử lý thất bại và rà soát thủ công. Tình huống này chưa cấu hình tác vụ theo lịch nào; chứng minh chạy tay tin cậy trước rồi mới quyết định thu thập, lưu và công bố thế nào, tránh tự động lặp cùng lỗi mỗi ngày.
