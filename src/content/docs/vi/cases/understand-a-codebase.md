---
caseCategory: development
directoryOrder: 60
contentType: case
title: "Hiểu cơ sở mã: vẽ đường đi chính của yêu cầu có thể đối chiếu"
description: "Khám phá chỉ đọc dự án Python giả lập 20 tệp, kiểm chứng bản đồ từ yêu cầu đến phản hồi bằng dòng mã, đầu vào/đầu ra và chỉnh sai bằng phản ví dụ."
audiences: [developer, beginner]
task: codebase-tour
casePreparation: repository
level: beginner
estimatedMinutes: 60
outputs: [markdown]
editorialStatus: review
verification:
  kind: run-tested
  checkedAt: "2026-11-30"
  summary: "Đã đối chiếu cục bộ dự án giả lập 20 tệp, bản đồ tham khảo, 3 trích dẫn bắt buộc và 8 kiểm thử yêu cầu; chưa kiểm chứng kho thật, triển khai mạng hoặc tỷ lệ hiểu đúng của mô hình."
  environment: "Darwin / arm64, Python 3.12.11; mô phỏng yêu cầu ngoại tuyến bằng thư viện chuẩn, không có phụ thuộc bên thứ ba."
  evidence:
    - label: Xem biên bản chạy thực tế của trang này
      href: "#实际运行记录"
prev:
  link: /vi/cases/
  label: "Chọn tác vụ thực hành"
next:
  link: /vi/cases/workflows/explore-plan-execute-verify/
  label: "Khám phá—lập kế hoạch—thực thi—kiểm chứng"
assets:
  - path: /downloads/codebase-tour/codebase-tour-1.0.0.zip
    purpose: Dự án giả lập 20 tệp, bản đồ đường đi tham khảo, tập lệnh đối chiếu trích dẫn và phản ví dụ
    license: CC0-1.0
    version: 1.0.0
locale: vi
source_locale: zh-CN
source_revision: '30b5b78'
translation_status: draft
translated_at: 2026-11-30
---

Khi mới tiếp nhận dự án, cây thư mục cho biết “có những tệp nào” nhưng không chứng minh “yêu cầu đi qua những tệp nào”. Trang này dùng dự án nhỏ giả lập 20 tệp để luyện khám phá chỉ đọc, bàn giao bản đồ đường đi chính từ yêu cầu đến phản hồi để người khác theo mã kiểm tra lại, thay vì tin một đoạn giới thiệu kiến trúc nghe hợp lý.

Đối tượng là nhà phát triển đọc được chút Python nhưng chưa quen dự án này. Thời gian 45–75 phút do biên tập viên ước tính, chưa bấm giờ với người đọc. Chạy lệnh tham khảo cần Python 3.10+; không cài phụ thuộc, không kết nối mạng, cũng không cần hiểu mọi tệp trước.

![Kính lúp theo dấu đường đi của quả bóng qua các mô-đun nối nhau, các mô-đun không kết nối bên cạnh vẫn tối](/illustrations/vi/a1-codebase-path.webp)

## Ví dụ tối thiểu

Mở `examples/complete-workflows/developer/codebase-tour/starter/mini-service/`, chạy trong thư mục đó:

```sh
printf '%s\n' '{"method":"GET","path":"/tasks","query":{"owner":"team-a"}}' | PYTHONDONTWRITEBYTECODE=1 python3 -m app
```

Lệnh mô phỏng yêu cầu truy vấn tác vụ. Đầu vào từ đầu vào chuẩn, đầu ra là một dòng JSON, nội dung phải có `T01` “检查灯塔” và `T04` “整理索引”, trạng thái nghiệp vụ `status` là `200`, tiến trình thoát `0`. Lệnh không mở trình duyệt, lắng nghe cổng hay khởi động dịch vụ HTTP thật.

`PYTHONDONTWRITEBYTECODE=1` tránh việc Python ghi bộ nhớ đệm bytecode vào dự án đầu vào. “Chỉ đọc” ở đây không chỉ là không sửa hàm, mà còn không bổ sung cấu hình, cài phụ thuộc hoặc tạo tệp tạm trong dự án gốc. Viết bản đồ của mình ở `my-output/` trong gói bài tập, không ghi lại vào `starter/`.

Câu hỏi tối thiểu của bài này: vì sao `team-a` nhận T01, T04 nhưng không nhận T02, T03? Chỉ trả lời “vì tầng dịch vụ phụ trách xử lý” thì chưa đủ để định hướng sửa đổi. Câu trả lời đạt yêu cầu cần chỉ ra biểu thức lọc, nguồn dữ liệu, bên gọi và vị trí trả đầu ra.

## Tài liệu và quy ước bàn giao

[Xem README tài liệu](https://github.com/hopecyb/CodexHandbook/blob/main/examples/complete-workflows/developer/codebase-tour/README.md). Bạn cũng có thể [tải toàn bộ gói bài tập v1.0.0 (ZIP)](/downloads/codebase-tour/codebase-tour-1.0.0.zip). Mọi yêu cầu, tiêu đề tác vụ và mô-đun đều được giả lập để giảng dạy, xem giấy phép trong `LICENSE.md` của tài liệu.

```text
codebase-tour/
├── README.md、LICENSE.md、brief.md
├── starter/mini-service/       # Đúng 20 tệp dự án
│   ├── app/                   # Điểm vào, định tuyến, xử lý, nghiệp vụ, truy cập dữ liệu
│   ├── data/tasks.json
│   ├── tests/test_flow.py
│   └── README.md
├── prompts/01-explore.md、02-map.md、03-verify.md、04-correct.md
├── solution/map.md、wrong-map.md
└── validation/check.py、anchors.json、input-manifest.json、record.md
```

`starter/mini-service/` mới là ranh giới kho mã chưa quen, không coi `solution/` của giáo trình là triển khai dự án. Hoàn thành bản đồ của mình rồi mới đọc đáp án tham khảo. Khi cần chạy lệnh, xác nhận thư mục hiện tại; lệnh trong dự án khác với lệnh kiểm tra tại gốc gói bài tập.

Bàn giao `my-output/map.md`, gồm điểm vào, đường đi chính khoảng bảy bước, tệp và dòng, lọc dữ liệu, nhánh thất bại, nhánh phụ và câu hỏi chưa xác nhận. Số dòng tính từ `starter/mini-service/`, chẳng hạn `app/router.py:10`. Đừng dùng số dòng để trang trí: mỗi chuyển tiếp quan trọng phải định vị được lời gọi hoặc lệnh import thật.

## Bài tập đầy đủ

### 1. Tìm điểm vào từ cách chạy, không đoán từ tên thư mục

Đưa `prompts/01-explore.md` cho Codex hoặc dùng prompt ngắn sau:

```text
Chỉ đọc starter/mini-service, không đọc solution, trước tiên liệt kê 20 tệp.
Tìm điểm vào thật từ python3 -m app trong README, lần theo yêu cầu đã cho đến phản hồi JSON.
Đưa thứ tự đọc trước, rồi đường đi chính tối đa 8 bước, mỗi cạnh gọi kèm tệp:dòng và đoạn mã ngắn.
Chưa thấy lời gọi thì đánh dấu cần xác nhận, không nối thêm vì tên handler, memory, audit.
Không sửa mã nguồn, cài phụ thuộc hoặc khởi động dịch vụ mạng, chỉ viết bản đồ trong my-output.
```

Cách chạy của ví dụ là `python3 -m app`. Điểm vào mô-đun `app/__main__.py:1` import `cli.main`, dòng 3 chạy `raise SystemExit(main())`. Sự kiện này quyết định điểm bắt đầu khám phá rõ hơn việc “dự án có một tệp tên handler”.

Tiếp theo đọc `app/cli.py`: nó đọc JSON từ đầu vào chuẩn, gọi `parse_request`, rồi `dispatch`, cuối cùng tuần tự hóa phản hồi. Thấy định nghĩa hàm không có nghĩa đã xác nhận đường đi chính; phải quay lại lời gọi để đối chiếu đối số và giá trị trả về, nếu không bản đồ có thể nối cả mã cũ cùng thư mục vào.

Đọc thư mục giúp định vị, nhưng vòng đầu không cần tóm tắt từng tệp. Thu hẹp câu hỏi vào đầu vào đã cho, theo đường thực sự thực thi trước rồi bổ sung nhánh ngoại lệ. Như vậy giảm việc nhầm “thành phần có thể dùng về sau” thành “thành phần hiện đang chạy”.

### 2. Bàn giao bản đồ có thể kiểm tra lại từng cạnh

Tiếp tục dùng `prompts/02-map.md`:

```text
Viết đường đi chính của yêu cầu đã cho vào my-output/map.md, không sửa dự án đầu vào.
Bao phủ điểm vào, phân tích, phân phối, kiểm tra owner, lọc nghiệp vụ, đọc dữ liệu, đóng gói phản hồi và tuần tự hóa.
Mỗi cạnh gọi ghi tệp:dòng, đoạn ngắn, đầu vào và đầu ra; đường đi chính tối đa 8 bước.
Giải thích giữ T01/T04 và loại T02/T03, nêu ít nhất hai nhánh thất bại.
Tách sự kiện đã đọc, suy luận, mục cần xác nhận; kiểm tra legacy_handler, audit có thực sự được gọi không.
```

Đường đi chính tham khảo gồm bảy bước. Bảng dưới không phải bảng trách nhiệm thư mục, mà lấy các vị trí yêu cầu lần này thực sự đi qua làm khung:

| Bước | Vị trí bằng chứng | Đầu vào hoặc trạng thái thay đổi thế nào |
|---|---|---|
| Điểm vào | `app/__main__.py:3` | Gọi `main()`, cuối cùng trả mã thoát tiến trình |
| Phân tích | `app/cli.py:11`, `app/http.py:12` | Văn bản JSON thành đối tượng `Request` |
| Phân phối | `app/cli.py:15`, `app/router.py:10` | Đường dẫn và phương thức được chấp nhận rồi vào `list_tasks` |
| Kiểm tra trường | `app/handlers/tasks.py:8`, `app/validation.py:5` | owner trong query bị giới hạn ở hai giá trị đã biết |
| Đọc dữ liệu | `app/services/task_service.py:5`, `app/repositories/memory.py:7` | Đọc danh sách tác vụ từ JSON cục bộ do cấu hình trỏ tới |
| Lọc và phép chiếu | `app/services/task_service.py:6`, `:7` | Loại owner khác và mục lưu trữ, sắp theo ID, chỉ giữ id/title |
| Đầu ra | `app/responses.py:2`, `app/cli.py:16` | Từ điển đóng gói trạng thái và nội dung, rồi tuần tự hóa ra đầu ra chuẩn |

Đặc biệt phân biệt hai tầng trả về: `responses.response` trả từ điển Python, `cli.main` mới chuyển thành chuỗi JSON. Viết “trả từ điển” thành “đã gửi phản hồi mạng” sẽ phóng đại triển khai thực tế của ví dụ.

Bản đồ tham khảo đầy đủ `solution/map.md` bổ sung đoạn gọi và nguồn cho từng bước. Nó không yêu cầu chép từng chữ, mà thể hiện mật độ bằng chứng: người khác nhìn bản đồ phải theo được đối số một lượt, không phải tự tưởng tượng kết nối giữa vài tên mô-đun.

### 3. Giải thích quy tắc nghiệp vụ bằng bản ghi cụ thể

`data/tasks.json` có bốn tác vụ giả lập: T01 và T04 thuộc `team-a`, chưa lưu trữ; T02 cũng thuộc `team-a` nhưng đã lưu trữ; T03 thuộc `team-b`, chưa lưu trữ.

Biểu thức quan trọng trên đường đi chính ở `app/services/task_service.py:6`:

```python
visible = [task for task in tasks if task["owner"] == owner and not task["archived"]]
```

Với yêu cầu này, `owner` là `team-a`, nên T02 bị loại vì đã lưu trữ, T03 vì owner khác. Dòng kế tiếp sắp kết quả theo ID rồi chiếu về hai trường id/title; “phép chiếu” ở đây là chỉ giữ trường cần đưa cho bên gọi, không trả nguyên mọi trường gốc.

Mô-đun truy cập dữ liệu tuy tên `memory.py` nhưng mỗi lần đều dùng `DATA_FILE.read_text` đọc JSON. `app/config.py:3` quyết định vị trí tệp; không có chữ database trong tên không chứng minh không có cơ sở dữ liệu, có memory cũng không chứng minh có bộ nhớ đệm, phải đọc triển khai thật.

### 4. Bổ sung nhánh lỗi làm thay đổi đường đi

Bản đồ chỉ có đường thành công có thể là điểm khởi đầu, nhưng chưa đủ chỉ ra nơi bắt đầu xử lý sự cố. Dự án này cần phân biệt ít nhất các trường hợp sau:

| Đầu vào | Vị trí quyết định trong mã | Trạng thái nghiệp vụ / mã thoát tiến trình |
|---|---|---|
| JSON không phân tích được hoặc query không phải đối tượng | Nhánh ngoại lệ tại `app/cli.py:12` | `400` / `2` |
| Thiếu owner hoặc giá trị owner không hợp lệ | Nhánh ngoại lệ tại `app/handlers/tasks.py:9` | `400` / `0` |
| Đường dẫn không phải `/tasks` | `app/router.py:6–7` | `404` / `0` |
| `/tasks` dùng phương thức khác GET | `app/router.py:8–9` | `405` / `0` |

Trạng thái nghiệp vụ thể hiện kết quả yêu cầu, mã thoát tiến trình thể hiện lệnh lần này của bộ mô phỏng có xử lý bình thường theo cấu trúc đầu vào hay không. Đừng nói mọi `400` đều khiến chương trình thoát `2`. Điều này cũng cho thấy “chạy không báo lỗi” không chứng minh nghiệp vụ thành công.

Thất bại khi đọc dữ liệu chưa được bắt lỗi thân thiện. Nếu tệp dữ liệu hỏng, triển khai hiện tại có thể ném ngoại lệ rồi thoát; bản đồ tham khảo liệt kê đây là vấn đề độ vững cần xác nhận, không bịa bộ xử lý phản hồi `500` chưa tồn tại. Phát hiện khoảng trống ở giai đoạn tìm hiểu thì ghi lại, không tiện tay tái cấu trúc trong tác vụ này.

## Ví dụ sai và cách viết lại

`solution/wrong-map.md` là phản ví dụ do tác giả thiết kế, không phải hội thoại mô hình thật:

> Lệnh vào legacy_handler trước rồi qua audit ghi nhật ký; memory đọc tác vụ từ cơ sở dữ liệu, router trả tác vụ của mọi owner.

Vấn đề không phải “chưa đủ chi tiết”, mà các kết nối cốt lõi không có căn cứ mã nguồn. `legacy_handler.py` định nghĩa bộ xử lý cũ, nhưng `router.py` import `handlers.tasks.list_tasks`. `audit.py` có hàm định dạng nhưng chưa nối vào đường đi chính hiện tại. Đọc mã nguồn cũng không tìm thấy kết nối cơ sở dữ liệu.

| Khẳng định sai | Bằng chứng cần xem | Sửa lại |
|---|---|---|
| legacy_handler là điểm vào | Import và lời gọi trong `__main__.py`, `cli.py` | Điểm vào gọi `cli.main` |
| Mỗi yêu cầu đều ghi nhật ký kiểm toán | Định nghĩa audit và tham chiếu trong dự án | Tệp tồn tại, đường đi chính hiện tại không gọi |
| memory đọc cơ sở dữ liệu | `repositories/memory.py:7` và `config.py:3` | Thực tế đọc JSON cục bộ |
| Trả tác vụ của mọi owner | `services/task_service.py:6` | Lọc đồng thời theo owner và archived |

Prompt chỉnh hướng ở `prompts/04-correct.md`, cách cốt lõi là quay về bằng chứng lời gọi, không để mô hình diễn giải tùy hứng lần nữa:

```text
Bản đồ này coi tên tệp là quan hệ thực thi. Hãy theo lại lời gọi thật từ app/__main__.py.
Tìm bằng chứng lần lượt cho bốn khẳng định legacy_handler, audit, cơ sở dữ liệu và “mọi owner”.
Xuất “khẳng định cũ / tệp:dòng và đoạn ngắn / sửa lại”; rút hoặc liệt kê cần xác nhận nếu không có bằng chứng.
Chỉ viết lại my-output/map.md, không bổ sung mã nguồn để biến bản đồ cũ thành đúng; giữ mẫu sai.
```

Nếu muốn xóa “tệp vô dụng”, đó là tác vụ thay đổi khác. Trang này chỉ yêu cầu nói đường đi này không qua chúng; không được từ việc một yêu cầu không gọi mà suy ngay rằng chúng vô nghĩa với mọi mục đích tương lai.

## Cách kiểm chứng

Đối chiếu ba dòng cụ thể trước, thay vì hỏi Codex chung chung “bản đồ này đúng không”:

1. Mở `app/__main__.py:3`, đối chiếu `raise SystemExit(main())`, rồi kiểm tra phía trên main được import từ `cli`. Việc này kiểm tra điểm vào và nguồn mã thoát tiến trình.
2. Mở `app/router.py:10`, đối chiếu `return list_tasks(request)`, rồi xem đích import thực sự là `handlers.tasks`. Việc này kiểm tra một cạnh gọi thật trên bản đồ.
3. Mở `app/services/task_service.py:6`, đối chiếu toàn bộ điều kiện kết hợp, đồng thời xem nguồn dữ liệu dòng 5, phép chiếu trả về dòng 7. Việc này kiểm tra quy tắc lọc, không chỉ tên hàm.

Dùng `prompts/03-verify.md`, chạy trong `starter/mini-service/`:

```sh
PYTHONDONTWRITEBYTECODE=1 python3 -m unittest discover -s tests -v
```

8 kiểm thử bao phủ đường thành công team-a, team-b, thiếu owner, owner lạ, trường truy vấn bổ sung, sai tuyến và phương thức, JSON hỏng và cấu trúc yêu cầu hỏng. Tuyến và phương thức mỗi loại gửi một yêu cầu trong cùng kiểm thử; số kiểm thử không phải số yêu cầu.

Quay lại gốc gói bài tập rồi chạy:

```sh
python3 validation/check.py
python3 validation/check.py --map my-output/map.md
```

Lệnh đầu đối chiếu bản đồ tham khảo; lệnh sau kiểm tra bản đồ của bạn chứa ba điểm neo và đoạn mã bắt buộc, tất cả số dòng trích dẫn tìm thấy đều trong phạm vi tệp, đồng thời chạy lại yêu cầu cố định, kiểm thử và đối chiếu băm 20 tệp.

Bộ kiểm tra này không phải trọng tài hiểu ngôn ngữ tự nhiên. Nó không chứng minh mũi tên giữa hai trích dẫn đúng chắc chắn đúng, cũng không phát hiện mọi khẳng định sai thiếu trích dẫn. Ngay cả khi đạt, vẫn cần người đọc từng cạnh tại lời gọi và chuyển kết luận “bộ nhớ đệm, xác thực, triển khai” thiếu bằng chứng sang phần cần xác nhận.

## Khôi phục khi thất bại

| Hiện tượng | Kiểm tra trước | Bước tiếp theo |
|---|---|---|
| `No module named app` | Có ở `starter/mini-service/` không | Sửa thư mục hiện tại, không vội cài gói bên thứ ba |
| `400` nhưng thoát `0` | Lỗi trường nghiệp vụ hay cấu trúc JSON | Đối chiếu nhánh bộ xử lý, không tự sửa mã thoát |
| Số dòng không khớp | Có đọc phiên bản khác hoặc tệp cùng tên ở thư mục khác không | Quay lại mã trong gói, định vị và cập nhật bản đồ của mình |
| Băm đầu vào đổi | Có sửa mã, bổ sung tệp hoặc tạo bộ nhớ đệm không | So diff, chuyển tệp tự tạo ra khỏi bản sao bài tập rồi đọc lại tài liệu gốc |
| Kiểm tra bản đồ sai thất bại | Có thiếu điểm neo vào, định tuyến, lọc không | Theo lại bằng prompt chỉnh hướng, không dán máy móc ba đoạn mã vào đáp án |
| Ngoại lệ sau khi tệp dữ liệu hỏng | Triển khai có thực sự bắt ngoại lệ không | Ghi là nhánh chưa xử lý, không bịa cơ chế khôi phục trên bản đồ |

Nếu bản đồ sai, giữ phiên bản trước và biên bản chỉnh hướng, vẽ lại trong sản phẩm mới; giữ nguyên dự án nguồn. Nếu đã lỡ sửa dự án nguồn, xác nhận diff trước rồi khôi phục tệp bài này từ bản sao tài liệu sạch, không chạy lệnh đặt lại toàn kho ảnh hưởng công việc khác.

<span id="实际运行记录"></span>

## Biên bản chạy thực tế

Ngày 2026-11-30, trên Darwin / arm64, Python 3.12.11 đã thực sự chạy yêu cầu hợp lệ, 8 unittest và kiểm tra độc lập. Đầu ra kiểm tra tham khảo:

```text
result: PASS (20 files; 3 anchors; 32 citations in range; 8 tests; source hashes unchanged)
```

Tiến trình thoát `0`. Yêu cầu hợp lệ trả T01 và T04; băm 20 tệp của dự án đầu vào giữ nguyên trước và sau chạy. Biên bản thực thi và đầu ra máy thu được lưu ở `validation/record.md` và `validation/run-output.json` trong tài liệu.

Ba dòng then chốt và lời gọi lân cận của bản đồ tham khảo đã đối chiếu mã nguồn; phản ví dụ dùng để dạy chỉnh sai, không đại diện lỗi thật của mô hình nào. Chưa thử máy chủ mạng, cơ sở dữ liệu, đồng thời, xác thực danh tính thật hoặc tỷ lệ hoàn thành của người đọc; không lấy một lần tập lệnh đạt thay các kết luận đó.

## Điều kiện hoàn thành và bước tiếp theo

- Bản đồ bắt đầu từ điểm vào chạy thật, mỗi cạnh gọi quan trọng có vị trí kiểm tra lại được.
- Giải thích được hai bản ghi giữ lại và hai bản ghi loại ra, phân biệt trạng thái nghiệp vụ và mã thoát tiến trình.
- Nhánh phụ được đánh dấu rõ là không đi qua, không coi tên tệp là bằng chứng thực thi.
- Đã đối chiếu ba trích dẫn, một yêu cầu thành công và nhánh lỗi, băm đầu vào không đổi.
- Sự kiện đã đọc, thực thi thật, suy luận và mục cần xác nhận đều có chỗ riêng, không tự bổ sung năng lực hệ thống.

Giữ `map.md` của mình, trước lần thay đổi sau hãy cập nhật đường liên quan rồi thu hẹp thành một thay đổi kiểm chứng được. Đọc tiếp [mẫu tìm hiểu](/vi/prompts/templates/understand/) hoặc [khám phá—lập kế hoạch—thực thi—kiểm chứng](/vi/cases/workflows/explore-plan-execute-verify/), dùng bản đồ nhận thức làm bằng chứng lập kế hoạch, không bỏ thẳng giai đoạn khám phá để sửa mã.
