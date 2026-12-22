---
title: Cập nhật và sửa lỗi của cẩm nang
description: Xem thay đổi nội dung, bài thực hành bị ảnh hưởng, giới hạn xác minh và cách báo lỗi gắn với một trang cụ thể.
contentType: reference
editorialStatus: review
verification:
  kind: editorial
  checkedAt: "2026-11-30"
  summary: Tổng hợp từ nội dung kho mã và nhật ký chạy hiện tại. Đây là lịch sử thay đổi của cẩm nang, không phải thông báo sản phẩm OpenAI hay bằng chứng rằng website đã triển khai công khai.
locale: vi
source_locale: zh-CN
source_revision: 'dc211fe'
translation_status: draft
translated_at: '2026-12-22'
---

Trang này ghi cẩm nang đã thay đổi gì, tác vụ nào bị ảnh hưởng và đã xác minh đến đâu. Ngày tháng là ngày chuẩn bị nội dung; tình trạng xuất bản thực tế phụ thuộc vào phiên bản website bạn đang xem. Với thay đổi khả năng sản phẩm, hãy xem nguồn chính thức được dẫn trong bài hướng dẫn tương ứng.

<span id="twelve-topics"></span>

## 2026-11-30: đọc 12 mục mới thế nào?

Không cần đọc từ đầu đến cuối. Mới bắt đầu thì xem ba mục đầu; đã có tệp cần xử lý thì chọn theo bài. Sáu gói bài tập mới nằm trong bài tương ứng, không cần đăng nhập hay tải tài liệu của mình lên.

| Loại | Vấn đề bạn gặp | Đọc hoặc làm xong có gì |
|---|---|---|
| Sơ đồ nguyên lý | [Đóng cuộc trò chuyện rồi, còn lại gì?](/vi/guide/foundations/threads-tasks-and-projects/#state-after-close) | Một hình phân biệt lịch sử chat, thư mục làm việc, commit Git và kết quả trên đám mây |
| Hướng dẫn quyết định | [Giao Codex, viết script, hay tự làm?](/vi/guide/start-here/what-is-codex/#choose-human-script-or-codex) | Tách bước cần giao theo hậu quả, khả năng kiểm chứng và tần suất |
| Tra cứu phiên bản | [Trước đây dùng thế này, giờ có phải đổi?](/vi/guide/updates/#migration-quick-reference) | Cách nói cũ, client áp dụng và cách xác nhận không cần chạy việc thật |
| Phát triển | [Sửa lỗi giỏ hàng trên Windows](/vi/cases/use-cases/software-development/fix-a-bug-with-verification/#powershell-cart) | Kiểm tra đỏ và xanh trên bản làm việc bằng PowerShell |
| Tài liệu | [Bản dịch cũ, liên kết hỏng, hay nghĩa đã đổi?](/vi/cases/use-cases/content-creation/refactor-docs-with-review/#translation-drift) | Bản ghi sửa đổi tách kiểm tra máy và phán đoán của người |
| Đọc | [Hai bản PDF, điều khoản nào thực sự đổi?](/vi/guide/files-and-artifacts/pdf-and-documents/#pdf-change-review) | Liệt kê riêng thay đổi thật, chỉ đổi trang và thiếu bằng chứng |
| Chuyển đổi | [Từ Claude Code hoặc Cursor sang Codex](/vi/guide/choose-your-client/#agent-import) | Chuyển một mục và kiểm tra nó có hiệu lực ở client mới |
| Bài tập tệp | [Dọn tệp, gặp trùng tên thì sao?](/vi/guide/context/file-and-folder-context/#organize-files) | Phương án xem trước được, không ghi đè, kèm bước khôi phục |
| Bài tập cộng tác | [Biến lời nói trong họp thành việc cần làm](/vi/cases/workflows/artifact-first-work/#meeting-actions) | Phân biệt cam kết, đề xuất, việc bỏ ngỏ; không nhận thay người khác |
| Bài tập nghiên cứu | [20 phản hồi là của ai?](/vi/cases/use-cases/research-and-learning/#feedback-evidence) | Khử trùng theo người dùng, giữ phản hồi cùng lời khác nguyên nhân và ý thiểu số |
| Bài tập web | [Nghiệm thu trang sự kiện không dùng chuột](/vi/cases/build-a-website/#keyboard-event) | Đường đi bàn phím lặp lại được và ghi chép tiêu điểm trước, sau khi sửa |
| Phán đoán bàn giao | [Bạn có bàn giao kết quả này ngay không?](/vi/guide/quality/definition-of-done/#delivery-verdict) | Quyết định trước, rồi đối chiếu các trường chính với nguyên văn |

<span id="migration-quick-reference"></span>

## Trước đây dùng thế này, giờ có phải đổi?

Trước hết xem thay đổi đến từ **phiên bản sản phẩm** hay **đính chính của sổ tay**. Bảng dưới được đối chiếu tính đến 2026-11-30; không có nghĩa mọi tính năng ra mắt hôm đó. Với CLI, chạy `codex --version` rồi so với phần trợ giúp của client. Chỉ để tra cách dùng thì không cần gửi việc hay đổi quyền.

<figure class="workshop-illustration">
  <img src="/illustrations/en/migration-quick-reference.webp" srcset="/illustrations/en/migration-quick-reference-560.webp 560w, /illustrations/en/migration-quick-reference.webp 960w" sizes="(max-width: 42rem) calc(100vw - 3rem), 38rem" width="960" height="540" alt="Hai bản vẽ cơ khí khác phiên bản đặt cạnh nhau, bên tay là dưỡng đo để đối chiếu bản mới." loading="lazy" decoding="async">
  <figcaption>Đối chiếu phiên bản như soát bản vẽ: tách riêng cách nói cũ, cách dùng mới và môi trường của bạn.</figcaption>
</figure>

| Cách dùng hoặc cách nói cũ | Giờ làm thế nào | Lối vào bị ảnh hưởng | Cách xác nhận |
|---|---|---|---|
| Script cũ viết `codex exec --full-auto` | CLI 0.147.0 đã bỏ tham số này. Cần ghi trong workspace thì dùng `--sandbox workspace-write` theo ghi chú phát hành; chính sách phê duyệt kiểm tra riêng, đừng đổi sang bỏ qua phê duyệt. | Script CLI không tương tác; ứng dụng desktop không có dòng lệnh để chép. | Xem tùy chọn sandbox trong `codex exec --help` tại môi trường chạy thật, không truyền việc. Xem [ghi chú 0.147.0](https://github.com/openai/codex/releases/tag/rust-v0.147.0). |
| Đổi công cụ thì phải chuyển tay toàn bộ cấu hình | Phiên bản hỗ trợ nhập cho phép chỉ chọn mục cần; thử trước một quy tắc không chứa thông tin nhạy cảm. | Import của ứng dụng desktop và `/import` của CLI không phải cùng một giao diện. | Xem nguồn và loại trong bản xem trước khi nhập; không có lối vào thì giữ cấu hình cũ. Xem [cập nhật ngày 11/8](https://learn.chatgpt.com/docs/changelog) và [các bước chuyển đổi](/vi/guide/choose-your-client/#agent-import). |
| “Đổi tên chat bằng `/title`”, “xem hàng đợi bằng `codex queue`” | Lệnh đầu đặt tiêu đề terminal, tên chat dùng `/rename`; lệnh sau gửi tin nhắn đến phiên đã có, không phải truy vấn chỉ đọc. | Lệnh tương tác CLI và lệnh con terminal; không phải nút trên web. **Đây là đính chính của sổ tay.** | Gõ `/` trong ô nhập để đọc mô tả; ở terminal chỉ xem `--thread` và `--message` trong `codex queue --help`, đừng gửi thử. Xem [bảng lệnh chính thức](https://learn.chatgpt.com/docs/developer-commands?surface=cli). |
| Chờ hộp phê duyệt để làm bằng chứng tệp đã ghi | Workspace và cấu hình quyền quyết định có cần phê duyệt thêm không. Hãy xem tệp hoặc diff thật, đừng phán đoán qua hộp thoại. | CLI cục bộ / ứng dụng desktop; môi trường được quản lý còn theo chính sách tổ chức. **Đây cũng là đính chính.** | Xem chế độ và thư mục hiện tại trước; xong việc thì xem tệp đích ở chế độ chỉ đọc. Xem [tài liệu phê duyệt chính thức](https://learn.chatgpt.com/docs/agent-approvals-security) và [việc đầu tiên](/vi/guide/getting-started/run-your-first-task/). |

## 2026-11-30 · Phê duyệt, thư mục thực hành và bảng so sánh tính năng

- Ở [tác vụ đầu tiên](/vi/guide/getting-started/run-your-first-task/), kiểm tra thư mục và tệp trước khi gửi yêu cầu, rồi xem phần thay đổi sau khi chạy. Không phải lần ghi tệp nào cũng hiện hộp thoại phê duyệt. Xem các chế độ trong [phê duyệt và sandbox](/vi/guide/cli/approvals-and-sandbox/).
- [Bài sửa lỗi giỏ hàng](/vi/cases/use-cases/software-development/fix-a-bug-with-verification/) và [lộ trình cho lập trình viên](/vi/guide/learning-paths/developer/) đều bắt đầu ở thư mục gốc của bài tập: sao chép `starter/` thành `work/` và chạy `work/cart.test.js` cả trước lẫn sau khi sửa. Nếu đã làm bài cũ, hãy giữ các thay đổi của mình và bắt đầu từ bản sao sạch, không ghi đè thư mục hiện có.
- [Danh mục tình huống](/vi/cases/) ghi cách chuẩn bị; [lộ trình nhập môn](/vi/guide/learning-paths/beginner/) chỉ liệt kê những gì có trong gói tải xuống. Bài [so sánh prompt](/vi/prompts/comparison-lab/) phân biệt 12 lượt chạy được ghi lại với kết luận chung về hiệu quả.
- [Bảng so sánh tính năng](/vi/cases/use-cases/research-and-learning/competitive-feature-matrix/) có tài liệu ngoại tuyến, bảng trống và đáp án tham khảo. Trong sáu ô, một ô có bằng chứng mâu thuẫn và một ô thiếu thông tin. Hãy chỉ rõ cần hỏi thêm gì để giải quyết từng trường hợp.
- [Tra cứu lệnh CLI](/vi/guide/reference/commands/) phân biệt gửi tin nhắn với truy vấn hàng đợi; [lệnh dấu gạch chéo](/vi/guide/reference/slash-commands/) phân biệt tiêu đề terminal với tên cuộc trò chuyện. Bài [review PR](/vi/cases/review-a-pr/) dùng đúng tên Skill trong gói: `$scoped-review`.

## 2026-09-18: tài liệu có thể làm theo và giới hạn xác minh

| Thay đổi | Ý nghĩa với người đọc | Hồ sơ xác minh |
|---|---|---|
| [Báo cáo doanh số hằng tuần](/vi/cases/analyze-a-spreadsheet/) có đủ đầu vào và sản phẩm | Tải 46 dòng dữ liệu tổng hợp để thực hành hoàn tiền, loại trùng và so sánh giữa các kỳ | [Kiểm tra phép tính độc lập](/downloads/sales-weekly-report/record.md) |
| [Bài viết có nguồn](/vi/cases/write-an-article/) có bảng ánh xạ dữ kiện và tài liệu mâu thuẫn | Luyện giữ lại điểm chưa biết, không coi phỏng vấn tổng hợp là lời chứng thật | [Kiểm tra nguồn và cấu trúc](/downloads/source-backed-article/validation/record.md) |
| [Bộ slide](/vi/cases/create-a-slide-deck/) có PPTX, PDF và bản xem trước tám trang | Kiểm tra văn bản chỉnh sửa được và hình thức trang; không bảo đảm tương thích mọi phần mềm | [Hồ sơ phần mềm và kết xuất](/downloads/article-to-slides/validation/record.md) |
| [Lộ trình nhà sáng tạo](/vi/guide/learning-paths/creator/) và [lộ trình lập trình viên](/vi/guide/learning-paths/developer/) đi theo sản phẩm tạo ra | Mỗi bước có tài liệu, tiêu chí nghiệm thu và bước kế tiếp; lập trình viên có thể ghi kiểm thử đỏ rồi xanh | [Hồ sơ chạy lại cho lập trình viên](/downloads/developer-path/run-record.json) |
| [Bốn loại Skill](/vi/skills/examples/) có gói tải xuống hoàn chỉnh | Rà soát, viết, nghiên cứu và tự động hóa đều có tài liệu tham chiếu và phép kiểm tra; mẫu kích hoạt không phải phép đo định tuyến | “Môi trường và bằng chứng xác minh” trên các trang chi tiết |
| [Phân loại Issue](/vi/cases/use-cases/team-automation/issue-triage-suggestions/) sửa schema và ngưỡng triển khai | Không còn dùng “ba mẫu, tỷ lệ đồng thuận 80%” làm căn cứ triển khai; vẫn khuyên có người rà soát | [Hồ sơ chạy thử](/downloads/issue-triage/validation/record.md) |
| [Kiểm tra liên kết](/vi/cases/use-cases/team-automation/scheduled-link-check/) và [khôi phục lỗi](/vi/guide/reference/troubleshooting/failure-recovery-lab/) có tài liệu chạy thật | Tái hiện lỗi cục bộ và cách khôi phục; liên kết ngoài, lịch chạy thật và lỗi đăng nhập chưa được kiểm thử | [Hồ sơ khôi phục](/downloads/failure-recovery/validation/record.md) |

## 2026-09-18: lọc tình huống và điều hướng lộ trình

[Danh mục tình huống](/vi/cases/) cho phép lọc theo loại tác vụ và từ khóa, tạo URL lọc có thể chia sẻ. Thẻ lấy sản phẩm và trạng thái xác minh từ siêu dữ liệu của tình huống. Trong bản tiếng Trung giản thể và phồn thể, thanh bên lộ trình chỉ hiển thị lộ trình hiện tại, các bước và trợ giúp liên quan; trang tổng quan cho người mới nằm trên cùng và năm bước được đánh số. Có thể đặt lại bộ lọc khi không có kết quả. Nếu không chạy script, vẫn đọc được tất cả tình huống.

## 2026-09-18: mười hai lần chạy so sánh prompt

[Ba bộ so sánh prompt](/vi/prompts/comparison-lab/) hiện có sản phẩm thực tế, thời gian và điểm theo từng tiêu chí từ hai lần chạy A/B cho mỗi việc: báo cáo doanh số, bài viết có nguồn và sửa lỗi. [Gói kết quả](/downloads/prompt-comparison-results/prompt-comparison-results-1.0.0.zip) giữ lỗi công cụ, trường nhật ký còn thiếu và hash đường dẫn đã ẩn thông tin. Agent chính rà soát không làm mù nhãn, model thực tế chưa biết, nên không kết luận tỷ lệ thành công chung hoặc thời gian tiết kiệm.

## 2026-09-18: bài thực hành website hoàn chỉnh

[Tạo website](/vi/cases/build-a-website/) bổ sung yêu cầu cố định, trang HTML ban đầu, kết quả tham chiếu, mẫu nghiệm thu và lỗi neo của nút bấm. Trang tham chiếu đã được kiểm tra trên desktop và màn hình rộng 375px; các sửa chữa thực tế cùng nhật ký liên kết được giữ lại. Không có tuyên bố về triển khai, đăng ký người dùng hay hiệu quả model.

## 2026-09-18: điểm vào bản tiếng Trung gọn hơn

Trang chủ được tổ chức theo làm tác vụ, lộ trình vai trò, tra cứu vấn đề và tài liệu dùng lại, bỏ các đoạn giới thiệu vị trí và khả năng lặp lại. Điều hướng chính của bản giản thể và phồn thể nhấn mạnh tác vụ, lộ trình và mục tham khảo. Lộ trình phát triển chuyển vào menu tài nguyên; giao diện di động dùng cùng các điểm vào.

## 2026-09-18: tài liệu cố định cho người mới và bài phục hồi

[Lộ trình năm bước cho người mới](/vi/guide/learning-paths/beginner/) dùng cùng một bộ tài liệu sự kiện tổng hợp, thông báo tham chiếu, bốn mẫu lỗi và mẫu rà soát, bàn giao. Bài thực hành đi từ chỉ đọc, sửa một tệp đến khôi phục bản sao thật. Nhật ký script của tác giả chỉ chứng minh quy trình thao tác tệp; chưa có đánh giá model độc lập hoặc bằng chứng người đọc hoàn thành.

## 2026-09-18: ngày tháng trên lộ trình và bài tập thực tế

[Lộ trình ứng dụng AI](/vi/ai-roadmap/) giờ phân biệt bài nghiên cứu, công bố sản phẩm, bài kỹ thuật và chủ đề dự án không được sắp theo ngày đầu tiên xuất hiện. Mỗi chủ đề có nguồn cụ thể và điểm vào thực hành. Ngày của một bài viết không còn đại diện cho thời điểm phổ biến toàn ngành, và phép kiểm tra cấu trúc gói Skill không được gọi là đo kích hoạt trong ứng dụng khách. URL cũ vẫn giữ; tháng năm lịch sử không phải ngày của sự kiện hiện tại. Mỗi trang chủ đề cung cấp liên kết nguồn và giới hạn áp dụng ngay trong nội dung.

## 2026-09-18: sửa các giải thích dễ gây hiểu nhầm

- Điểm vào giá đổi thành “Tham khảo giá”. Bản ghi giá tại một thời điểm có nguồn, theo đồng tiền gốc được tách khỏi dữ liệu chưa biết; ước tính không còn dùng để xếp giá cao thấp toàn cầu. Trước khi mua, hãy kiểm tra giá thực tế hiển thị ở kênh bán.
- Các trang liên quan hiện giải thích trực tiếp trong nội dung về nguồn, giới hạn áp dụng và phạm vi chạy thực tế. “Đã chạy” chỉ bao gồm script và môi trường được liệt kê, không phải tỷ lệ tin cậy của đầu ra model.
- [Thứ tự ưu tiên chỉ dẫn](/vi/guide/context/context-priority/) phân biệt vai trò thông điệp, quy tắc tìm hướng dẫn dự án và quyền thực thi, tránh khẳng định chung rằng chỉ dẫn mới hơn hoặc nghiêm hơn luôn ưu tiên.
- [SDK](/vi/guide/developer-platform/sdk-overview/) và [Webhook](/vi/guide/developer-platform/webhooks/overview/) phân biệt chạy cục bộ, dịch vụ tự vận hành và thiết kế callback; giao diện được đề xuất không được mô tả như hợp đồng chính thức.
- [Phân cấp tác vụ](/vi/prompts/ask-for-a-plan/) phân biệt thực hiện ngay, lập kế hoạch trước và phê duyệt hành động, không dừng ở mọi bước một cách máy móc.

Các trang liên quan mô tả nguồn và giới hạn ngay trong nội dung. Bản tóm tắt cập nhật này không phải tài liệu giao diện đầy đủ.

## Khi phát hiện vấn đề trên trang

Mỗi trang trong sổ tay đều có liên kết đã bản địa hóa ở chân trang để báo vấn đề bằng bản nháp GitHub. Liên kết chỉ điền tiêu đề và đường dẫn trang rồi mở một bản nháp Issue công khai chưa được gửi. Hãy kiểm tra trước khi tự gửi; cần có tài khoản GitHub.

Nêu rõ phần liên quan, nội dung mong đợi và hiện tại, môi trường cần thiết cùng căn cứ công khai. Xóa khóa API, dữ liệu tài khoản, đường dẫn riêng tư, dữ liệu khách hàng và nhật ký chưa ẩn danh. Bản nháp không thu thập dữ liệu tác vụ và không chứa chuỗi truy vấn của trang.

Nếu không có tài khoản GitHub, hãy sao chép đường dẫn và mô tả vấn đề vào ghi chú cục bộ rồi nhờ cộng tác viên có quyền gửi. Không có cam kết về thời gian phản hồi và không có tin nhắn nào được gửi tự động.

## Cách người duy trì xử lý

Sau khi tái hiện hoặc đối chiếu nguồn, hãy ghi lý do tiếp nhận, sửa hoặc chưa thể xác nhận. Khi thay đổi thông tin thực tế về sản phẩm, hãy cập nhật nội dung và bằng chứng tương ứng mà không đánh dấu các trang không liên quan là đã cập nhật. Khi thay bài thực hành, đồng bộ tài liệu nguồn, gói tải và nội dung bài. Nếu kết luận cũ không còn đúng, giải thích tác động của cách làm cũ và các bước chuyển đổi, thay vì chỉ viết “đã tối ưu nội dung”.

Khi cập nhật trang này, hãy liên kết đến các trang bị ảnh hưởng và nguồn công khai, đồng thời nêu rõ phần chưa được kiểm thử. Đây là lịch sử thay đổi của sổ tay cộng đồng, không phải nhật ký phát hành chính thức của OpenAI.
