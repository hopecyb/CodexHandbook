---
title: Câu hỏi thường gặp
description: Tìm bước tiếp theo theo cài đặt, đăng nhập, thực thi, kết quả, quyền, chi phí và quyền riêng tư qua 30 câu trả lời ngắn.
contentType: reference
editorialStatus: review
verification:
  kind: source-checked
  checkedAt: "2026-11-30"
  summary: Đã đọc đối chiếu các chuyên đề cài đặt, xác thực, tài khoản, quyền và kiểm chứng trên trang; đây là trang điều hướng câu hỏi, không khẳng định giá cố định hay quyền mặc định, chưa thử thực tế tài khoản, cài đặt và giao diện ứng dụng.
  evidence:
    - label: Cài CLI
      href: /guide/getting-started/install-cli/
    - label: Đăng nhập và xác thực
      href: /guide/getting-started/sign-in-and-authentication/
    - label: Tài khoản, gói và truy cập
      href: /guide/getting-started/account-plans-and-access/
    - label: Kiểm chứng và rà soát thủ công
      href: /guide/foundations/verification-and-human-review/
sidebar:
  order: 20
locale: vi
source_locale: zh-CN
source_revision: 'ad6a8ea'
translation_status: draft
translated_at: 2026-11-30
---

Trang này đưa các câu hỏi rời rạc đến trang có thẩm quyền tương ứng, không thay thế hướng dẫn thao tác đầy đủ. Tìm triệu chứng trước, rồi mở liên kết trong câu trả lời ngắn; nếu có lỗi đầy đủ, xem thẳng [Tham khảo lỗi và thông báo](/vi/guide/reference/error-reference/).

![Một chùm tín hiệu lỗi đi qua đĩa phân luồng, lần lượt vào hộp dụng cụ, lỗ khóa và kính lúp, chỉ kênh tương ứng sáng lên](/illustrations/vi/e-faq-routing.webp)

## Không cài được

**1. Lần đầu nên cài ứng dụng nào?**

Chọn theo nơi làm việc: quản lý tác vụ trên máy tính, chạy lệnh trong đầu cuối, cộng tác trong trình biên tập hay tác vụ kho trên Cloud. Xem [Chọn ứng dụng](/vi/guide/choose-your-client/), không cần cài mọi kênh cùng lúc.

**2. Đầu cuối báo `command not found: codex`, có nên đăng nhập lại không?**

Kiểm tra cài đặt và `PATH` của shell hiện tại trước; khi chưa tìm thấy lệnh, xác thực không phải mục kiểm tra đầu tiên. Xem [Cài CLI](/vi/guide/getting-started/install-cli/).

**3. Có thể dùng một lệnh cài trên mạng cho mọi hệ điều hành không?**

Đừng sao chép giữa các hệ điều hành. Chọn kênh cài chính thức theo hệ điều hành và cách quản lý gói, rồi kiểm tra phiên bản. Xem [Cài CLI](/vi/guide/getting-started/install-cli/).

**4. Không mở được phần mở rộng IDE có giống cài CLI thất bại không?**

Kiểm tra trình biên tập, phần mở rộng và trạng thái đăng nhập theo kênh thực tế trước, không cần cài lại mọi ứng dụng. Xem [Xử lý sự cố IDE](/vi/guide/ide/troubleshooting/); vấn đề ứng dụng máy tính xem [Xử lý sự cố ứng dụng máy tính](/vi/guide/desktop-app/troubleshooting/).

## Không đăng nhập được

**5. Có thể hiểu lẫn đăng nhập ChatGPT và đăng nhập API key không?**

Hai cách có ranh giới tính phí và quản lý khác nhau. Xác nhận danh tính và kênh hiện tại trước, rồi đối chiếu trang tài khoản. Xem [Đăng nhập và xác thực](/vi/guide/getting-started/sign-in-and-authentication/).

**6. Vì sao có tài khoản vẫn không vào được chức năng đích?**

Đăng nhập không đồng nghĩa có toàn bộ quyền truy cập; tiếp tục kiểm tra gói, không gian làm việc, suất sử dụng, vai trò và chính sách quản trị viên. Xem [Tài khoản, gói và truy cập](/vi/guide/getting-started/account-plans-and-access/).

**7. Đăng nhập thành công nhưng giống như dùng tài khoản khác, nên xem đâu trước?**

Đối chiếu tài khoản đang hoạt động, không gian làm việc hoặc API organization trước, không lẫn không gian cá nhân với không gian nhóm dùng cùng email. Xem [Đăng nhập và xác thực](/vi/guide/getting-started/sign-in-and-authentication/).

**8. API key dùng được cục bộ nhưng Cloud không dùng được, có phải lỗi không?**

Chưa chắc. Trang xác thực của sổ tay nêu Cloud yêu cầu đăng nhập ChatGPT; còn cần đối chiếu gói và quyền không gian làm việc; yêu cầu hiện tại lấy theo tài liệu chính thức. Xem [Tài khoản và truy cập](/vi/guide/getting-started/account-plans-and-access/).

## Không chạy được

**9. Khởi động được nhưng luôn báo không tìm thấy tệp, nên sửa prompt trước không?**

Xác nhận thư mục làm việc thực tế, đường dẫn tương đối và sự tồn tại của tệp đầu vào trước, không để Agent đoán nội dung thiếu. Xem [Xử lý sự cố CLI](/vi/guide/cli/troubleshooting/).

**10. Tác vụ dài càng trò chuyện càng chậm, quên điều kiện trước đó thì làm gì?**

Tóm tắt mục tiêu, kết luận đã xác nhận và bước còn lại thành bàn giao ngắn, thu hẹp đầu vào lượt sau. Xem [Giữ ngữ cảnh tập trung](/vi/guide/context/keep-context-focused/) và [Nén ngữ cảnh](/vi/guide/context/compaction/).

**11. Tác vụ Cloud kẹt ở chuẩn bị môi trường, kiểm tra ở đâu?**

Xem nhật ký giai đoạn chuẩn bị môi trường trước, phân biệt vấn đề phụ thuộc, truy cập kho và giai đoạn thực thi. Xem [Xử lý sự cố Cloud](/vi/guide/web-and-cloud/troubleshooting/), không kết luận ngay là mô hình thất bại.

**12. Tùy chọn mô hình không dùng được, có cần đổi ứng dụng không?**

Đối chiếu quyền truy cập tài khoản hiện tại, kênh và hướng dẫn mô hình trước, không đoán mức hỗ trợ theo tên. Xem [Chọn mô hình](/vi/guide/reference/model-selection/); tùy chọn có sẵn lấy theo tài liệu chính thức và trang tài khoản.

**13. Có thể đưa thẳng tác vụ tương tác vào CI không?**

Viết đủ đầu vào, phạm vi cho phép, đầu ra và điều kiện thất bại trước, rồi thiết kế quyền chạy không giám sát. Xem [Chế độ không tương tác](/vi/guide/cli/non-interactive-mode/), không nhét nguyên đoạn trò chuyện vào.

## Kết quả sai

**14. Codex nói “hoàn thành” có nghĩa kiểm thử đã đạt không?**

Không. Phải xem lệnh thực tế, trạng thái thoát, đầu ra và diff; kiểm tra chưa chạy phải liệt kê riêng. Xem [Kiểm chứng và rà soát thủ công](/vi/guide/foundations/verification-and-human-review/).

**15. Sửa tệp không nên sửa thì khôi phục thế nào?**

Dừng mở rộng phạm vi sửa trước, giữ diff, phân biệt công việc sẵn có với thay đổi lần này rồi hoàn tác có mục tiêu. Xem [Hoàn tác và khôi phục](/vi/guide/getting-started/undo-and-recover/), không xóa sạch cả không gian làm việc.

**16. Prompt quá rộng, có cách viết lại tối thiểu không?**

Đổi “giúp tôi sửa cho xong” thành “đọc các tệp chỉ định, chỉ sửa phạm vi chỉ định, nghiệm thu bằng lệnh chỉ định và báo cáo mục chưa kiểm chứng”. Xem [Cấu trúc tác vụ tốt](/vi/prompts/task-anatomy/) và [Gỡ lỗi prompt](/vi/prompts/prompt-debugging/).

**17. `AGENTS.md` không có hiệu lực, dán lại toàn bộ có hữu ích không?**

Kiểm tra thư mục khởi chạy, tệp áp dụng, quy tắc ghi đè và xung đột trước; sau khi sửa chỉ dẫn, dùng phiên mới để kiểm chứng nguồn. Xem [Phạm vi và thứ tự ưu tiên](/vi/guide/customization/agents-md/scope-and-precedence/).

**18. Vì sao kết quả thay đổi khi chuyển quy tắc từ công cụ khác?**

Có thể chuyển nội dung quy tắc, nhưng không nên mặc định cách nạp, quyền và trạng thái phiên là tương đương. Xem [Chuyển từ công cụ khác](/vi/guide/reference/migrate-from-other-tools/); chuyển một quy tắc trước rồi kiểm thử nhanh.

## Bị chặn bởi quyền

**19. Phê duyệt và Sandbox có phải cùng một thứ không?**

Không. Phê duyệt quyết định khi nào hỏi, Sandbox ràng buộc ranh giới thực thi; còn phải xét môi trường và chính sách tổ chức. Xem [Quyền và phê duyệt](/vi/guide/foundations/permissions-and-approvals/) cùng [Sandbox và mạng](/vi/guide/foundations/sandbox-and-network/).

**20. Viết “cho phép mọi thao tác” thì sẽ không còn bị chặn sao?**

Chỉ dẫn dự án không thay thế cấu hình quyền thực tế và không gỡ được giới hạn môi trường được quản lý. Xem [AGENTS.md là gì](/vi/guide/customization/agents-md/what-is-agents-md/).

**21. Ghi được tệp nhưng mạng bị từ chối có bất thường không?**

Truy cập tệp và mạng là hai ranh giới khác nhau. Xác nhận trước bước nào cần mạng và miền đích. Xem [Sandbox và mạng](/vi/guide/foundations/sandbox-and-network/), riêng Cloud xem [Truy cập Internet](/vi/guide/web-and-cloud/internet-access/).

**22. Công cụ MCP không xuất hiện, cấp toàn quyền có giải quyết được không?**

Kiểm tra theo bốn lớp cấu hình, khởi động, xác thực và gọi công cụ trước. Kết nối Model Context Protocol (MCP) còn chịu ảnh hưởng từ quyền dịch vụ ngoài. Xem [Xử lý sự cố MCP](/vi/skills/mcp/debugging-mcp/).

## Mức sử dụng và chi phí

**23. Thuê bao ChatGPT có bằng hạn mức API không?**

Đừng coi hai hóa đơn là một nguồn hạn mức chung; xác nhận cách đăng nhập và tính phí lần này trước, quyền lợi cụ thể lấy theo trang tài khoản. Xem [Tài khoản, gói và truy cập](/vi/guide/getting-started/account-plans-and-access/).

**24. Hiện mỗi tháng bao nhiêu tiền, dùng được bao nhiêu lần?**

Trang này không cố định giá và hạn mức; xem [Chọn gói và nguồn giá](/chatgpt-pricing/) rồi đối chiếu [Trang giá chính thức hiện tại](https://learn.chatgpt.com/docs/pricing) và trang tài khoản của mình.

**25. Cài lại có giúp khi gặp giới hạn sử dụng không?**

Đối chiếu danh tính hiện tại, mức sử dụng và cửa sổ hạn mức trước, không xử lý vấn đề hạn mức như lỗi cài đặt. Xem [Tài khoản và truy cập](/vi/guide/getting-started/account-plans-and-access/), thời điểm khôi phục lấy theo thông báo tài khoản.

**26. Giảm tiêu thụ vô ích thế nào?**

Thu hẹp tác vụ, xác nhận đầu vào và điều kiện nghiệm thu trước, rồi chọn mô hình theo tác vụ; không hứa tỷ lệ tiết kiệm cố định. Xem [Mức sử dụng, thời gian và lựa chọn mô hình](/vi/guide/quality/usage-time-and-model-choice/).

## Dữ liệu và quyền riêng tư

**27. Chạy trên máy có nghĩa toàn bộ dữ liệu ở lại máy không?**

Không thể suy ra toàn bộ luồng dữ liệu từ vị trí chạy; còn phải đối chiếu dịch vụ mô hình, mạng và công cụ ngoài. Xem [Sandbox và mạng](/vi/guide/foundations/sandbox-and-network/) cùng [Bảo mật nhóm](/vi/guide/team-enterprise/security/).

**28. Có thể dán tệp đăng nhập hay API key vào phiếu hỗ trợ không?**

Đừng gửi hay dán thông tin xác thực. Khử dữ liệu nhạy cảm trong nhật ký trước, chỉ giữ lỗi và giai đoạn xảy ra. Xem [Bảo mật thông tin xác thực trong Đăng nhập và xác thực](/vi/guide/getting-started/sign-in-and-authentication/).

**29. Dữ liệu dự án có dùng để huấn luyện không, lưu bao lâu?**

Đừng suy từ tên ứng dụng; đối chiếu theo cách đăng nhập, thiết lập dữ liệu tài khoản và chính sách tổ chức, lấy tài liệu chính thức cùng trang tài khoản làm chuẩn. Xem [Kênh chính thức về xác thực và chính sách dữ liệu](https://learn.chatgpt.com/docs/auth) và [Chính sách sử dụng chấp nhận được của nhóm](/vi/guide/team-enterprise/governance/acceptable-use/).

**30. Sau khi kết nối Plugin hay MCP, có cần kiểm tra dữ liệu đi đâu không?**

Có. Kiểm tra từng nguồn kết nối, phạm vi cấp quyền và thao tác bên ngoài, không coi đã cài là đã rà soát. Xem [Rủi ro Plugin và MCP](/vi/guide/team-enterprise/security/plugin-and-mcp-risk/).

## Hỏi thế nào khi vẫn chưa giải quyết được

Ví dụ tối thiểu: “CLI hiển thị được trợ giúp nhưng không tìm thấy tệp đầu vào. Thư mục hiện tại là bản sao bài tập, đường dẫn tương đối đầu vào là `starter/input.md`.” Biên bản đầy đủ bổ sung phiên bản ứng dụng, hệ điều hành, lệnh và nhật ký đã khử dữ liệu nhạy cảm, kết quả mong đợi và thực tế, một thay đổi đã thử.

Ví dụ sai: “Hỏng hết rồi, cài lại một lần.” Viết lại: “Giữ cấu hình hiện tại, xác định trước lỗi xảy ra ở cài đặt, xác thực hay thực thi; mỗi lần chỉ đổi một biến, kiểm tra kết quả rồi tiếp tục.”

Khi kiểm chứng, kiểm tra kết quả thực tế theo trang chuyên đề, không phán đoán từ giọng điệu câu trả lời. Sau thất bại, giữ bằng chứng gốc, hoàn tác thử nghiệm không hiệu quả, rồi trở về [Chỉ mục xử lý sự cố](/vi/guide/reference/troubleshooting/) để chọn lộ trình tiếp theo.
