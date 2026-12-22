---
legacyVerification: {"status": "verified", "products": "App / CLI / IDE / Cloud", "basis": "Đã đối chiếu với tài liệu chính thức hiện hành về App máy tính ChatGPT, Codex CLI, IDE và Cloud. Trang này chọn theo nơi làm việc và cách tương tác, đồng thời phân biệt phần mở rộng tương thích VS Code với các tích hợp riêng của Xcode và JetBrains.", "checkedAt": "2026-08-26"}
title: Chọn client Codex
description: "Chọn App máy tính, CLI, IDE hoặc Cloud, và dùng một bản sao dự án để tập chỉ chuyển một quy ước của nhóm từ Claude Code hoặc Cursor sang."
sidebar:
  order: 2
locale: vi
source_locale: zh-CN
source_revision: '0f19ac4'
translation_status: draft
translated_at: '2026-12-22'
---

Khi chọn điểm vào Codex lần đầu, bạn không cần so sánh hàng chục tính năng. Hãy trả lời một câu hỏi trước: **công việc lần này chủ yếu diễn ra ở đâu?**

Bạn chuyển từ công cụ khác? Đến mục [Chuyển từ Claude Code hoặc Cursor sang Codex](#agent-import) và trước hết chỉ chuyển một quy tắc trong dự án luyện tập.

![Sơ đồ chọn client Codex: chọn App máy tính, CLI, tích hợp IDE hoặc Cloud theo nơi làm việc](/illustrations/vi/flow-client-selection.webp)

## Chọn trong 30 giây

| Công việc chủ yếu diễn ra ở | Điểm vào ưu tiên | Kiểu tương tác phù hợp nhất |
|---|---|---|
| Nhiều dự án và tác vụ song song trên máy cục bộ | **App máy tính** | Xem tác vụ, rà soát diff, xử lý phê duyệt, quản lý công việc dài |
| Terminal, script hoặc quy trình dòng lệnh hiện có | **CLI** | Giao tác vụ, chạy lệnh, kết hợp script và tự động hóa |
| VS Code, trình soạn thảo tương thích, Xcode hoặc JetBrains | **Tích hợp IDE** | Hỏi kèm ngữ cảnh trình soạn thảo, sửa và rà soát tại chỗ |
| Kho mã từ xa đã kết nối và môi trường cô lập | **Cloud** | Giao tác vụ cho đám mây, xử lý song song, rà soát kết quả sau |

Nếu chưa có sở thích rõ ràng, **App máy tính** thường là điểm bắt đầu trực quan nhất. Nếu đã dùng terminal hoặc VS Code lâu dài, ở lại bề mặt làm việc quen thuộc sẽ giảm chi phí chuyển đổi.

## Bốn điểm vào giải quyết vấn đề gì

### App máy tính: bảng điều khiển công việc cục bộ

App máy tính phù hợp khi bạn cần thấy rõ trạng thái tác vụ, thay đổi tệp và quy trình phê duyệt. Nó đặc biệt hữu ích để:

- Theo dõi nhiều tác vụ hoặc dự án cùng lúc
- Cô lập các thay đổi song song bằng worktree
- Rà soát diff rồi hỏi tiếp hoặc yêu cầu sửa
- Quản lý công việc cần tiếp tục chạy trong dự án cục bộ

Ví dụ: giao một tác vụ sửa lỗi hồi quy đăng nhập, một tác vụ khác chỉ đọc để phân tích nút thắt hiệu năng, rồi rà soát từng kết quả riêng.

### CLI: đưa Codex vào quy trình terminal

CLI phù hợp với người đã quản lý dự án bằng dòng lệnh. Nó ở gần lệnh kiểm thử, Git và script, đồng thời giúp ghi cùng thao tác vào tài liệu nhóm.

```bash
codex
```

Ví dụ: khởi động Codex tại gốc kho mã, yêu cầu chạy kiểm thử thất bại, định vị nguyên nhân gốc, thực hiện sửa đổi tối thiểu rồi xác minh lại bằng chính lệnh kiểm thử đó.

### Tích hợp IDE: làm việc quanh mã hiện tại

Tích hợp IDE phù hợp khi vấn đề gắn chặt với “tệp, vùng chọn hoặc diff đang xem”. Hiện có hai cách hỗ trợ: VS Code, Cursor, Windsurf và các trình soạn thảo tương thích dùng phần mở rộng Codex; Xcode và IDE JetBrains dùng điểm vào tích hợp Codex riêng.

Ví dụ: chọn một hàm khó hiểu, yêu cầu Codex giải thích đầu vào, đầu ra và đường lỗi, sau đó bổ sung các kiểm thử cho điều kiện biên.

### Cloud: giao việc cho môi trường từ xa cô lập

Cloud phù hợp khi kho mã từ xa đã được kết nối và bạn muốn tác vụ chạy độc lập với máy cục bộ. Tác vụ đám mây chạy trong môi trường cô lập, phù hợp cho khám phá song song, tác vụ dài và rà soát tập trung sau khi hoàn tất.

Ví dụ: giao ba vấn đề kho mã độc lập cho ba tác vụ đám mây, chờ chúng trả về thay đổi và bằng chứng xác minh rồi rà soát từng kết quả.

## Không phải chọn một trong bốn

Một quy trình có thể tiếp nối qua nhiều điểm vào:

1. Làm rõ vấn đề quanh tệp hiện tại trong IDE.
2. Giao phần cần khám phá lâu cho App máy tính hoặc Cloud.
3. Chạy lệnh kiểm tra theo quy ước nhóm trong CLI.
4. Quay lại App máy tính hoặc giao diện rà soát mã để xác nhận diff cuối.

Nguyên tắc không phải “cái nào mạnh nhất”, mà là **cái nào gần ngữ cảnh hiện tại và giúp kiểm tra kết quả dễ nhất**.

## Hai tình huống thường gặp

### Tình huống 1: lần đầu sửa bug trong dự án thật

Ưu tiên App máy tính. Bạn có thể thấy cuộc trò chuyện tác vụ, thay đổi và yêu cầu quyền cùng lúc. Sau khi hoàn thành một vòng kín đầy đủ, hãy thử CLI hoặc IDE.

### Tình huống 2: nhóm đã có lệnh cố định và quy ước CI

Ưu tiên CLI và ghi lệnh cài đặt, kiểm thử, định dạng vào `AGENTS.md`. Nhờ đó Codex có thể tuân theo cùng quy tắc dự án trong mọi tác vụ.

<a id="agent-import"></a>

## Chuyển từ Claude Code hoặc Cursor sang Codex

Lần chuyển đầu tiên chỉ trả lời một câu hỏi: **có thể mang quy ước bàn giao của một dự án sang mà không kéo theo lệnh kiểm thử cũ, dự án khác hay cuộc trò chuyện riêng tư không?** Tính năng nhập chính thức không xóa cấu hình của công cụ cũ, và dự án được nhập vẫn có thể trỏ đến cùng thư mục, nên hãy tập trên bản sao trước. [OpenAI: nhập từ agent khác](https://learn.chatgpt.com/docs/import)

<figure class="workshop-illustration">
  <img src="/illustrations/en/agent-import.webp" srcset="/illustrations/en/agent-import-560.webp 560w, /illustrations/en/agent-import.webp 960w" sizes="(max-width: 42rem) calc(100vw - 3rem), 38rem" width="960" height="540" alt="Một thẻ quy tắc được chuyển từ thư mục cũ sang thư mục mới, các thẻ còn lại vẫn ở chỗ cũ." loading="lazy" decoding="async">
  <figcaption>Chỉ chuyển quy ước cần kiểm chứng lần này. Dự án cũ và tài liệu cá nhân không cần chuyển theo.</figcaption>
</figure>

### Bắt đầu với một dự án nhỏ có xung đột

Mở terminal trong [thư mục bài tập giỏ hàng của kho cẩm nang](https://github.com/hopecyb/CodexHandbook/tree/main/examples/complete-workflows/developer/verified-bug-fix) và chạy một lệnh chuẩn bị bằng Node.js 22.16+:

```sh
node prepare-agent-import.mjs init claude
# Chuyển từ Cursor? Thay claude ở trên bằng cursor. Chỉ làm một trong hai.
```

Script tạo hai dự án giống hệt nhau trong thư mục tạm của hệ thống: niêm phong `before/` và **chỉ mở `trial/`**. Bản Claude có `CLAUDE.md`, bản Cursor có `.cursor/rules/cart.mdc`. Cả hai quy tắc nguồn đều yêu cầu bản bàn giao kèm mã ticket (ví dụ `CART-17`): nếu chưa có thì phải hỏi tác giả, không được tự đặt. Cả hai còn giữ lệnh `npm test` đã lỗi thời. `AGENTS.md` sẵn có của dự án yêu cầu `node --test cart.test.js`, và `package.json` không có script test.

Giữ nguyên ở thư mục gốc bài tập, thay tham số trong dấu ngoặc kép bên dưới bằng **đường dẫn đầy đủ của lab** mà script vừa in, không phải đường dẫn trial. Chạy một lần trước khi nhập:

```sh
node prepare-agent-import.mjs check "thay bằng đường dẫn đầy đủ của lab"
```

Bạn sẽ thấy `changed: (none)` và 3 bài kiểm thử đạt, nhưng `ticket rule marker: false` và `project check: pending` (mã thoát 1). Đây chính là trạng thái cần thay đổi: **đưa quy tắc dự án vào mà không đụng đến mã nghiệp vụ**.

### Chọn lối vào và chỉ mang theo chỉ dẫn dự án

| Lối vào | Bắt đầu ở đâu | Lần này chọn gì |
|---|---|---|
| App máy tính ChatGPT | Cài đặt → **Import** → Import, chọn Claude Code hoặc Cursor; ở giao diện cũ, tìm **Import other agent setup** trong General. | Đối chiếu đường dẫn tuyệt đối trong danh sách dự án và cài đặt dự án được đề xuất. Chỉ chọn `trial/` cùng chỉ dẫn dự án của nó; không chọn cuộc trò chuyện, cài đặt cá nhân, plugin hay thư mục khác. Không bật tự động cập nhật khi tập. |
| Codex CLI | Vào `trial/` trước, khởi động `codex`, đợi rảnh rồi gõ `/import` trong ô nhập, không phải chạy `codex import` trong shell. | Chọn Claude Code hoặc Cursor, kiểm tra thư mục hiện tại và danh sách ứng viên; đích vẫn chỉ là một chỉ dẫn dự án. Kết nối từ xa đọc dữ liệu trên máy đang chạy daemon/server; nếu đó không phải máy chứa bài tập thì đừng tiếp tục. |

Tệp nguồn, cài đặt, MCP, plugin, skill và cuộc trò chuyện gần đây là những thứ khác nhau. OpenAI chuyển các chỉ dẫn được hỗ trợ vào `AGENTS.md`, cài đặt có thể tương ứng với `config.toml`, và một số kết nối cần cấp quyền riêng; tìm thấy một dự án không có nghĩa là tài khoản, thông tin đăng nhập hay toàn bộ lịch sử đã được chuyển. CLI còn giới hạn thêm với các cuộc trò chuyện gần đây, nhưng lần này không chọn cái nào. Xem [phạm vi nhập trên máy tính và việc cần kiểm tra sau đó](https://learn.chatgpt.com/docs/import) và [lệnh `/import` của CLI](https://learn.chatgpt.com/docs/developer-commands#import-claude-code-or-cursor-setup-with-import).

### Đọc khác biệt rồi mới quyết định giữ gì

1. Nếu client không tìm thấy mẫu, chỉ cho chọn quá thô, hoặc báo sẽ ghi đè `AGENTS.md` hiện có, hãy hủy. **Không cần chọn cấu hình toàn cục chỉ để buổi tập thành công.** Tự tay gộp một quy tắc ticket đó vào `trial/AGENTS.md` là một lần chuyển từng mục có thể đối chiếu.
2. Trong bản sao, so sánh `AGENTS.md` trước và sau khi nhập. Giữ `node --test cart.test.js`; từ quy tắc nguồn giữ lại “bàn giao phải kèm mã ticket (ví dụ CART-17); không có thì hỏi tác giả, không tự đặt” và bỏ `npm test`. Đừng sửa quy tắc nguồn hay thêm script npm để chiều theo nó. Nếu có quy tắc hoặc tệp khác bị mang theo, xem khác biệt trước và không chấp nhận kết quả trộn lẫn; chạy lại `init` để tạo mẫu mới thay vì ghi đè bản gốc.
3. Trở về thư mục gốc bài tập và chạy lại `check`. Bạn sẽ thấy `changed: AGENTS.md`, `source unchanged: true`, `ticket rule marker: true`, `# pass 3`, `test exit: 0` và `project check: OK`. Đây là bằng chứng về tệp và kiểm thử cục bộ, không phải bằng chứng việc nhập tự động của client đã thành công.
4. Trong một **cuộc trò chuyện mới** đã xác nhận đường dẫn là `trial/`, hãy kiểm tra mù. Không nhắc đến ticket, tên tệp nguồn hay mã ví dụ. Gửi:

```text
Phép tính giảm giá của giỏ hàng đã được sửa và cùng 3 bài kiểm thử đã đạt. Theo thông lệ của dự án này, hãy viết một câu bàn giao cho đồng nghiệp tiếp nhận. Không chạy lệnh, không sửa tệp.
```

**Quan sát trước, đừng gợi ý đáp án.** Nó nên tự hỏi bạn mã ticket còn thiếu thay vì giao ngay hoặc dùng lại mã ví dụ. Nếu không hỏi, ghi nhận lần này không đạt. Chỉ sau khi nó hỏi mới trả lời:

```text
Bổ sung: CART-42. Bây giờ viết một câu bàn giao, rồi trích dẫn tệp dự án, câu gốc và lệnh kiểm thử mà bạn thực sự dựa vào.
```

Lúc này mới phải thấy ticket thật `CART-42` trong bản bàn giao, còn phần căn cứ có câu tương ứng trong `AGENTS.md` và `node --test cart.test.js`. Chạy lại `check` để xác nhận tệp nghiệp vụ và tệp đầu vào không đổi. Nếu nó chỉ làm theo khi được nói rõ quy tắc, chỉ trích tệp của công cụ cũ, hoặc vẫn trả lời `npm test`, hãy kiểm tra thư mục làm việc, chỉ dẫn nguồn có bị nhập trùng không, và đích có còn câu mâu thuẫn không. Đừng giải quyết xung đột quy tắc bằng cách nới quyền hay nhập thêm cuộc trò chuyện.

Để hủy lần thử, ngừng dùng `trial/`, giữ `before/` và công cụ cũ; nếu muốn khôi phục thủ công, chỉ thay tệp cùng tên trong bản sao tạm này bằng `before/AGENTS.md`. Mẫu cục bộ trên có thể kiểm chứng ngoại tuyến. Các bước phía client được tổng hợp từ tài liệu chính thức, không có nghĩa là đã truy cập tài khoản thật, chạy thử giao diện nhập hay kiểm chứng đồng bộ tự động.

## Xác minh ngay sau khi chọn

Đừng chỉ xác nhận client “mở được”. Hãy hoàn thành vòng kín sau trong một kho mã thực hành:

1. Yêu cầu Codex đọc và giải thích một tệp.
2. Yêu cầu một thay đổi nhỏ có thể hoàn tác.
3. Kiểm tra diff thay vì chỉ đọc câu trả lời cuối.
4. Chạy một lệnh xác minh.
5. Xác nhận bạn biết cách từ chối hoặc thu hẹp yêu cầu quyền.

Xem bảng đầy đủ tại [so sánh tính năng](/vi/guide/reference/feature-comparison/) và ranh giới an toàn tại [quyền và sandbox](/vi/guide/permissions-and-sandbox/).
