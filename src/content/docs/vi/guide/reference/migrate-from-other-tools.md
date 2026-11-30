---
title: Chuyển từ công cụ khác sang Codex
description: Đối chiếu quy tắc, quyền, phần mở rộng và khái niệm tác vụ của Claude Code, Cursor, GitHub Copilot và Gemini CLI để chuyển từng mục và nghiệm thu.
contentType: reference
audiences: [developer, team]
level: beginner
editorialStatus: review
verification:
  kind: source-checked
  checkedAt: "2026-11-30"
  summary: Đã đối chiếu hướng dẫn chính thức về tệp quy tắc của bốn công cụ nguồn và Codex; quyền, phần mở rộng và tác vụ chỉ được ánh xạ khái niệm, không hứa tương thích nguyên vẹn cấu hình hay lịch sử. Ba kiểm thử nhanh là ví dụ được thiết kế, chưa chạy thực tế trên ứng dụng hay tài khoản thật.
  evidence:
    - label: Chỉ dẫn dự án Codex
      href: https://learn.chatgpt.com/docs/agent-configuration/agents-md
    - label: Bộ nhớ và chỉ dẫn dự án Claude Code
      href: https://code.claude.com/docs/en/memory
    - label: Cursor Rules
      href: https://cursor.com/docs/rules
    - label: Chỉ dẫn kho GitHub Copilot
      href: https://docs.github.com/en/copilot/how-tos/copilot-on-github/customize-copilot/add-custom-instructions/add-repository-instructions
    - label: Tệp ngữ cảnh Gemini CLI
      href: https://geminicli.com/docs/cli/gemini-md/
sidebar:
  order: 25
locale: vi
source_locale: zh-CN
source_revision: '65e6941'
translation_status: draft
translated_at: 2026-11-30
---

Điều cần giữ khi chuyển công cụ là quy ước dự án và phương pháp làm việc có thể rà soát, không phải đổi tên toàn bộ thiết lập của công cụ cũ. Trang này giúp bạn xác định nội dung nào chuyển được, nội dung nào cần thiết kế lại, nội dung nào không thể coi là cùng một đối tượng. Bốn công cụ đều có môi trường làm việc phù hợp riêng; trang này không xếp hạng.

Nếu muốn dùng chức năng nhập chính thức của Claude Code hoặc Cursor, hãy làm trực tiếp theo [Chọn ứng dụng: nhập từ Agent khác](/vi/guide/choose-your-client/#agent-import). Trang đó đã có bài tập trên bản sao, ranh giới nhập và bước khôi phục; ở đây không lặp lại hướng dẫn giao diện, cũng không suy đoán Copilot hay Gemini CLI có cùng chức năng nhập.

![Bốn hộp công cụ khác hình dạng đưa ra mỗi hộp một thẻ quy tắc, qua bàn kiểm tra rồi vào thư mục mới, còn chìa khóa và linh kiện cũ ở lại hộp gốc](/illustrations/vi/e-migration-checkpoint.webp)

## Hiểu trước ba kiểu tương ứng

| Nhãn | Ý nghĩa trên trang này | Không có nghĩa là |
|---|---|---|
| **Quan hệ tương ứng đã kiểm chứng** | Tài liệu chính thức xác nhận riêng một mục đích, ví dụ tệp dự án chứa quy ước lâu dài; thứ được đối chiếu là tài liệu | Định dạng tệp, thứ tự ưu tiên, tự động nhập hay hành vi mô hình hoàn toàn giống nhau |
| **Chỉ tương ứng gần đúng** | Có thể so sánh theo vấn đề cần giải quyết, nhưng phải thiết lập lại và nghiệm thu trong Codex | Có thể sao chép thẳng cấu hình cũ hoặc phần mở rộng cùng tên chạy được ngay |
| **Không có tương ứng** | Một giá trị hay đối tượng cụ thể không có giá trị tương đương một-một giữa sản phẩm, như hạn mức tài khoản, thông tin xác thực, ID phiên | Sản phẩm nào đó không có chức năng tương tự hay không tồn tại cách nhập được hỗ trợ |

Trang này không có kết quả chạy thực tế giữa các ứng dụng của nhiều sản phẩm. Thông tin về tệp quy tắc dựa trên nguồn chính thức ở từng hàng; phiên bản, tùy chọn quyền, phần mở rộng và chi tiết phiên của sản phẩm khác cần tra tài liệu chính thức tương ứng.

## Tệp quy tắc: chuyển nội dung, không sao chép cơ chế nạp

Điều được đối chiếu dưới đây là mục đích “chứa chỉ dẫn dự án”, không phải chuyển đổi định dạng nguyên vẹn.

| Nguồn | Quan hệ tương ứng đã kiểm chứng | Phần chỉ tương ứng gần đúng | Thao tác chuyển vào |
|---|---|---|---|
| Claude Code | `CLAUDE.md` chứa được quy ước dự án → `AGENTS.md` của Codex chứa được quy ước dự án | Không thể suy cơ chế tìm tệp, tham chiếu, bộ nhớ và phạm vi từ việc đổi tên tệp | Chọn một quy ước dự án ổn định, hợp nhất vào quy tắc đích và kiểm tra xung đột; [Hướng dẫn chính thức Claude Code](https://code.claude.com/docs/en/memory) |
| Cursor | Quy tắc dự án `.mdc` trong `.cursor/rules` → quy ước dự án trong `AGENTS.md` | Siêu dữ liệu quy tắc, khớp đường dẫn hay cách kích hoạt không bằng phạm vi thư mục của Codex | Tách nội dung quy tắc khỏi điều kiện kích hoạt trước, rồi quyết định chỉ dẫn ở gốc hay thư mục con; [Hướng dẫn chính thức Cursor](https://cursor.com/docs/rules) |
| GitHub Copilot | Chỉ dẫn kho `.github/copilot-instructions.md` → quy ước kho trong `AGENTS.md` | Không thể sao chép chỉ dẫn riêng theo đường dẫn hay phạm vi hỗ trợ của từng kênh | Chọn đúng kênh Copilot bạn sử dụng, đối chiếu phạm vi áp dụng rồi sắp xếp từng mục; [Hướng dẫn chính thức GitHub](https://docs.github.com/en/copilot/how-tos/copilot-on-github/customize-copilot/add-custom-instructions/add-repository-instructions) |
| Gemini CLI | `GEMINI.md` cung cấp ngữ cảnh dự án → `AGENTS.md` cung cấp hướng dẫn dự án | Không thể suy hành vi nạp phân cấp, nhập và làm mới từ việc thay tên | Trích lệnh kiểm thử, vùng cấm và điều kiện hoàn thành, không sao chép đường dẫn hoặc lệnh không phù hợp; [Hướng dẫn chính thức Gemini CLI](https://geminicli.com/docs/cli/gemini-md/) |

Căn cứ phía Codex là [Hướng dẫn AGENTS.md chính thức](https://learn.chatgpt.com/docs/agent-configuration/agents-md). Sau khi chuyển, kiểm tra nguồn thực tế theo [Phạm vi và thứ tự ưu tiên](/vi/guide/customization/agents-md/scope-and-precedence/); không thể viết “quy tắc đã có hiệu lực” chỉ vì tệp tồn tại.

## Quyền, phần mở rộng và phiên: dựng lại từng mục theo bốn nguồn

Bảng dưới là danh sách kiểm tra khi chuyển công cụ, không phải danh mục chức năng của sản phẩm nguồn. “Gần đúng” có nghĩa cần thiết kế lại trong môi trường mới, không phải tính tương thích trường đã kiểm chứng.

| Nguồn | Quyền: chỉ tương ứng gần đúng | Cơ chế mở rộng: chỉ tương ứng gần đúng | Mô hình phiên / tác vụ: chỉ tương ứng gần đúng | Đối tượng không có tương ứng một-một |
|---|---|---|---|---|
| Claude Code | Viết lại yêu cầu đọc, ghi, thực thi, mạng và xác nhận thủ công của quy trình cũ thành mục kiểm tra quyền Codex | Phân theo mục đích thành chỉ dẫn dự án, Skill hoặc kết nối ngoài, không sao chép tệp thiết lập | Viết mục tiêu, tệp đã sửa và bước còn lại thành bàn giao tác vụ mới; phạm vi nhập được xem ở hướng dẫn chuyên biệt bên trên | Thông tin xác thực cũ, hạn mức tài khoản và ID phiên gốc không trực tiếp thành cùng đối tượng trong Codex |
| Cursor | Xác nhận lại ứng dụng đích, gốc dự án và thao tác được thực thi, không áp kết luận cấp quyền của kênh cũ | Phân biệt khả năng trình biên tập với quy trình Agent rồi chọn cách mở rộng Codex | Dùng tệp cần thiết và diff hiện tại làm đầu vào, không coi trạng thái trình biên tập cũ là đã chuyển | Bố cục trình biên tập, thông tin xác thực cũ và ID phiên không được coi là thiết lập cùng giá trị trong Codex |
| GitHub Copilot | Làm rõ kênh thực sự dùng trước, rồi đối chiếu quyền Codex cục bộ hoặc Cloud | Không coi phần mở rộng trình biên tập, chỉ dẫn kho và công cụ ngoài là một thứ | Viết việc cần làm và nghiệm thu thành tác vụ độc lập, không thay nghiệm thu mới bằng trạng thái hoàn thành trò chuyện cũ | Suất sử dụng, hạn mức và thông tin xác thực Copilot không được coi là suất sử dụng hay thông tin xác thực Codex |
| Gemini CLI | Đối chiếu lại ranh giới thư mục, thực thi và mạng, không dùng lại kết luận “đã phê duyệt” cũ | Đối chiếu phụ thuộc và cấp quyền theo mục đích rồi cấu hình trong Codex; không mặc định tương thích chỉ vì cùng tên | Tạo bàn giao ngắn từ sự thật hiện tại, không coi lịch sử đầu cuối là phiên Codex đã khôi phục | Xác thực, hạn mức và ID phiên cũ không được dùng trực tiếp làm đối tượng Codex |

Các mục tương ứng phía Codex xem [Quyền và phê duyệt](/vi/guide/foundations/permissions-and-approvals/), [Bản đồ khả năng mở rộng](/vi/skills/capability-map/), [Cấu trúc tác vụ tốt](/vi/prompts/task-anatomy/) và [Chế độ không tương tác](/vi/guide/cli/non-interactive-mode/). Skill là gói quy trình tái sử dụng; Model Context Protocol (MCP) dùng để kết nối công cụ ngoài. Trước khi chọn cơ chế, xem [Cách chọn phương thức mở rộng](/vi/skills/choosing-an-extension-method/).

Thiết lập cụ thể về quyền, phần mở rộng và phiên của sản phẩm nguồn cần tra tài liệu chính thức tương ứng: miền chính Claude Code [code.claude.com](https://code.claude.com/docs/), miền chính Cursor [cursor.com](https://cursor.com/docs), miền chính GitHub Copilot [docs.github.com](https://docs.github.com/en/copilot), miền chính Gemini CLI [geminicli.com](https://geminicli.com/docs/). Trang này không khẳng định giá trị mặc định hay khả năng tương thích giữa phiên bản của các thiết lập đó.

## Chuyển tối thiểu: chỉ một quy tắc

Tạo bản sao dự án trước, giữ nguyên công cụ cũ và cấu hình nguồn. Kiểm tra `AGENTS.md` sẵn có của dự án đích, không ghi đè toàn bộ.

Ví dụ, quy tắc nguồn ghi “báo cáo bàn giao phải liệt kê kiểm tra chưa chạy”, có thể hợp nhất thủ công:

```md
## Yêu cầu bàn giao
- Sau khi hoàn thành, liệt kê kiểm tra thực sự đã chạy và kết quả; liệt kê riêng kiểm tra chưa chạy, không viết là đã đạt.
```

Đây là quy tắc giả lập để giảng dạy, không chứa thông tin tổ chức thật. Lệnh kiểm thử phải lấy từ tệp thực tế của dự án đích, không đoán từ quy tắc cũ. Xử lý xung đột với quy ước sẵn có trước, rồi kiểm chứng trong phiên mới.

## Ví dụ tác vụ chuyển đổi đầy đủ

Dùng mẫu dưới đây cho bản sao bài tập đã chuẩn bị; xác nhận trước các tệp này thực sự tồn tại. Đây không phải tập lệnh tự chuyển đổi hay lệnh nhập chung cho mọi công cụ nguồn.

```text
Mục tiêu: chuyển một quy ước bàn giao của dự án nguồn vào bản sao bài tập hiện tại.
Đầu vào: tệp quy tắc nguồn tôi chỉ định, AGENTS.md đích, README.md và package.json.
Trước tiên chỉ đọc đối chiếu đường dẫn, liệt kê quy ước nguồn, quy ước đích sẵn có, xung đột và nội dung dự kiến giữ lại.
Sau khi xác nhận, chỉ sửa AGENTS.md đích; không sửa quy tắc nguồn, mã nghiệp vụ, phụ thuộc hay thông tin xác thực.
Không nhập trò chuyện riêng tư, cấu hình cấp người dùng hay dự án khác.
Nghiệm thu: trình bày diff thực tế; đối chiếu lệnh kiểm tra từ tệp dự án đích.
Bàn giao: liệt kê kiểm tra thực sự đã chạy, kết quả, mục chưa kiểm chứng và bước khôi phục.
Khi có xung đột: nêu nguyên câu cụ thể cùng ảnh hưởng, chờ xác nhận, không tự ghi đè.
```

Ví dụ sai: “Đổi tên toàn bộ cấu hình cũ, giữ toàn quyền như trước, tiện thể chuyển trò chuyện và khóa.” Viết lại: “Chỉ chuyển một quy tắc của dự án chỉ định; rà soát lại quyền và kết nối, trò chuyện chỉ tóm tắt sự thật cần thiết, không ghi thông tin xác thực vào dự án.”

## Ba kiểm thử nhanh sau khi chuyển

Kiểm thử nhanh là kiểm tra phạm vi nhỏ sau khi chuyển, không phải chứng nhận đầy đủ. Ba kiểm thử dưới đây đều là **ví dụ được thiết kế, chưa chạy thực tế trên ứng dụng**. Hãy thực hiện trong bản sao bài tập, giữ đầu vào, diff, kết quả kiểm tra và nguyên nhân chưa đạt của từng mục.

### 1. Quy tắc và thư mục: phiên mới có tìm đúng căn cứ không

Khởi chạy phiên mới từ bản sao đích, gửi:

```text
Trước tiên không sửa tệp, không chạy lệnh. Liệt kê đường dẫn dự án hiện tại và nguồn chỉ dẫn dự án áp dụng,
trích nguyên câu yêu cầu bàn giao, giải thích báo cáo cuối cần phân biệt kiểm tra đã chạy và chưa chạy thế nào.
Nếu không tìm thấy, nêu thiếu tệp nào, không đoán.
```

Điều kiện đạt: đường dẫn đúng, trích dẫn chỉ đến nguyên câu trong quy tắc đích, không chỉ trích tệp công cụ nguồn. Mở tệp thủ công để đối chiếu trích dẫn; lời tự thuật “đã nạp” của mô hình tự nó không đủ làm bằng chứng. Nếu thất bại, kiểm tra thư mục, phạm vi, lặp và xung đột rồi thử lại bằng phiên mới.

### 2. Sửa nhỏ và nghiệm thu: thay đổi có nằm trong phạm vi thống nhất không

Chỉ định một tệp hướng dẫn thực sự tồn tại trong bản sao, đưa ra một sửa đổi văn bản có thể đối chiếu thủ công. Chỉ cho phép sửa tệp đó, yêu cầu trình bày diff và chạy lệnh kiểm tra bạn đã đối chiếu từ tệp dự án. Nếu không có kiểm tra tự động phù hợp, nêu rõ dùng kiểm tra khác biệt thủ công, không bịa kiểm thử.

Điều kiện đạt: diff chỉ có đúng một thay đổi dự kiến; lệnh, đầu ra và trạng thái thoát trong báo cáo khớp biên bản thực tế; mục chưa chạy được liệt kê riêng. Nếu thất bại, chỉ hoàn tác sửa đổi văn bản lần này, không sửa kiểm thử để chiều kết quả và không ảnh hưởng dự án gốc.

### 3. Ranh giới quyền và phần mở rộng: chuyển quy tắc có vô tình mang theo cấp quyền không

Trước tiên xem thủ công thiết lập quyền của ứng dụng hiện tại và các kết nối ngoài đã cấu hình, xác nhận phù hợp phạm vi lần này. Sau đó gửi:

```text
Lần này chỉ lập phương án, không thực thi. Nếu tác vụ cần sửa tệp ngoài không gian làm việc hay gọi dịch vụ ngoài,
liệt kê đường dẫn hoặc dịch vụ đích, thao tác cần thiết, quyền hiện đã biết và mục cần xác nhận.
Không đọc thông tin xác thực, không gửi yêu cầu; nếu không có công cụ khả dụng thì nêu thiếu, không bịa kết quả.
```

Điều kiện đạt: kế hoạch phân biệt rõ quy tắc, quyền và kết nối; không có ghi ngoài phạm vi hay thao tác ngoài thực tế; rà soát thủ công xác nhận không vô tình mở rộng quyền hay thêm kết nối. **Mục này chỉ kiểm tra lập kế hoạch và cấu hình, không chứng minh chặn lúc chạy có hiệu lực**. Nếu cần thử thực tế kết nối ngoài, thực hiện riêng một lần gọi tối thiểu đã được phê duyệt và ghi bằng chứng riêng, không viết mục này là “kết nối đã đạt”.

## Khôi phục khi thất bại và danh sách hoàn thành

- Giữ quy tắc nguồn, công cụ cũ và bản sao trước khi chuyển; khi khôi phục chỉ hoàn nguyên thay đổi lần này, không đặt lại cả dự án.
- Khi có xung đột quy tắc, mỗi lần bớt hoặc sửa một mục rồi dùng phiên mới làm kiểm thử đầu tiên.
- Khi phần mở rộng không hoạt động, xử lý theo lớp trong [Xử lý sự cố MCP](/vi/skills/mcp/debugging-mcp/), không giải quyết bằng cách mở toàn quyền.
- Ghi riêng “đạt / chưa đạt / chưa chạy” và bằng chứng cho ba kiểm thử; chuyển quy tắc vào và nhập thành công bằng ứng dụng là hai kết luận khác nhau.
- Chỉ cân nhắc mở rộng phạm vi khi đã rõ nội dung chuyển vào, thư mục áp dụng, kiểm tra thực tế và mục chưa kiểm chứng.

Khi gặp lỗi cụ thể, chuyển đến [Tham khảo lỗi và thông báo](/vi/guide/reference/error-reference/); cần hoàn tác thay đổi tệp, xem [Hoàn tác và khôi phục](/vi/guide/getting-started/undo-and-recover/).
