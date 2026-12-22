---
title: "Thread, tác vụ và dự án"
description: "Làm rõ quan hệ giữa phiên hội thoại, tác vụ và không gian làm việc dự án."
locale: "vi"
source_locale: "zh-CN"
source_revision: '46569b4'
translation_status: draft
translated_at: '2026-12-22'
sidebar:
  order: 60
legacyVerification:
  status: "verified"
  products: "App / CLI / IDE / Cloud"
  basis: "Đã đối chiếu trợ giúp cục bộ của CLI về tiếp tục phiên và tài liệu Cloud chính thức; tệp cục bộ, commit và kết quả từ xa được nghiệm thu riêng."
  checkedAt: '2026-11-30'
---

Từ ngữ trên các sản phẩm có thể hơi khác; cẩm nang này thống nhất hiểu như sau:

- **Dự án / không gian làm việc**: thư mục hoặc gốc kho mà Codex gắn vào
- **Thread / phiên**: một đoạn hội thoại liên tục; ngữ cảnh sẽ tích lũy
- **Tác vụ**: một lần làm việc có mục tiêu rõ (có thể gồm nhiều lần gọi công cụ)

Nhiều người trộn các từ này thành một cục — vấn đề phổ biến nhất vì thế là:

- Vì sao nó vẫn nhớ lời tôi nói trước đó
- Vì sao tôi đã đổi câu hỏi rồi mà nó vẫn đi theo hướng cũ
- Vì sao «cùng một dự án» vẫn khuyên tôi mở Thread mới

Dự án quyết định nó làm việc ở đâu; Thread quyết định nó tiếp tục theo đoạn hội thoại nào; tác vụ quyết định lần này bạn thực sự muốn nó làm gì. Tách ba tầng này ra, nhiều thói quen dùng sẽ rõ hơn nhiều.

![Minh họa: hình cắt lớp một hộp dự án lớn chứa nhiều thư mục nhiệm vụ, mỗi thư mục có vài luồng hội thoại](/illustrations/vi/threads-tasks-projects.webp)

## Tách quan hệ ba tầng trước

- **Dự án / không gian làm việc**: bạn đưa nó vào kho hoặc thư mục nào
- **Thread / phiên**: đoạn chat liên tục hiện tại giữa bạn và nó
- **Tác vụ**: một mục tiêu cụ thể trong đoạn chat đó

Cùng một dự án có thể có nhiều Thread.
Cùng một Thread cũng có thể đã làm hơn một tác vụ.
Vấn đề thường nằm ở đây: tác vụ đã đổi, nhưng Thread vẫn mang ngữ cảnh cũ.

<span id="state-after-close"></span>

## Đóng cuộc trò chuyện rồi, còn lại gì?

Giả sử bạn cùng Codex sửa một thông báo sự kiện, đóng cửa sổ, và hôm sau đồng nghiệp nói “tôi chưa nhận được”. Đừng vội bảo Codex làm lại. **Đóng cửa sổ không hoàn tác những gì đã ghi xuống đĩa, và lưu trên máy bạn không phải là gửi cho đồng nghiệp.** Hãy lần theo những việc bạn thực sự đã làm hôm qua:

<figure class="state-map">
  <figcaption><strong>Một thông báo, bốn nơi có thể tìm dấu vết</strong> · Mỗi mũi tên đều cần một hành động tương ứng; đây không phải bốn bản sao tự đồng bộ.</figcaption>
  <img src="/illustrations/en/state-after-close.webp" srcset="/illustrations/en/state-after-close-560.webp 560w, /illustrations/en/state-after-close.webp 960w" sizes="(max-width: 42rem) calc(100vw - 3rem), 38rem" width="960" height="540" alt="Trên bàn có bong bóng thoại, thư mục và xấp thẻ đóng gáy, cùng một khay hình đám mây treo tách riêng." loading="lazy" decoding="async">
  <ol>
    <li><strong>Đã trao đổi trong phiên</strong><span aria-hidden="true"> → </span>Lịch sử trò chuyện: tìm lại được yêu cầu lúc đó; chữ “đã xong” không phải là tệp.</li>
    <li><strong>Đã ghi nội dung vào tệp</strong><span aria-hidden="true"> → </span>Thư mục làm việc thực tế: mở thông báo ra mới kiểm được nội dung đã lưu.</li>
    <li><strong>Đã chọn thay đổi và commit</strong><span aria-hidden="true"> → </span>Lịch sử Git cục bộ: commit ghi các thay đổi đã chọn, chưa chắc gồm thông báo này.</li>
    <li><strong>Đã giao riêng cho Cloud</strong><span aria-hidden="true"> → </span>Trang tác vụ đám mây: kiểm tra diff từ xa; xem diff không làm thư mục cục bộ được cập nhật.</li>
  </ol>
</figure>

| Mở lại rồi, bạn muốn tìm gì? | Xem ở đâu trước | Thấy gì mới coi là tìm được? |
|---|---|---|
| Hạn chót đã thống nhất hôm qua | Phiên gốc trong client gốc; CLI có `codex resume` để chọn trong các phiên đã lưu | Tìm thấy câu đã thống nhất. Mở một cuộc trò chuyện trống không phải là khôi phục cuộc cũ. |
| Thông báo đã sửa hôm qua | Thư mục nơi tác vụ chạy; nếu dùng worktree riêng thì xem ở đó, không chỉ thư mục chính | Mở tệp thật và đối chiếu ngày. Trong kho Git, `git status --short` cho biết trạng thái chưa commit; không có đầu ra không có nghĩa là tệp không tồn tại. |
| Phiên bản có thể bàn giao cho người khác | Ví dụ `notice.md` ở gốc kho: chạy `git show HEAD:notice.md` trên nhánh đích để đọc bản đó; tệp khác thì thay bằng đường dẫn tương đối từ gốc | Nội dung và ngày đúng như mong đợi. Ghi lại phiên bản bằng `git rev-parse --short HEAD`; nếu đồng nghiệp lấy từ remote, đối chiếu thêm mã commit của nhánh từ xa hoặc PR. |
| Việc chạy nền khởi tạo trên web | Tác vụ Cloud tương ứng: xem trạng thái trước, rồi nhật ký và diff | “Đang chờ nhập”, “đã hoàn thành” và “đã hợp nhất” là các trạng thái khác nhau. Muốn dùng kết quả trên máy, bạn vẫn phải lấy về hoặc áp dụng thay đổi theo quy trình đã chọn. |

**Tự kiểm tra một phút:** trong một thư mục luyện tập mới tạo, nhờ Codex chỉ viết một dòng thông báo giả định, không commit. Ghi lại đường dẫn, đóng khung trò chuyện, mở lại tệp bằng trình quản lý tệp. Đọc được dòng đó chỉ chứng minh tệp đã lưu; không chứng minh đã commit, đã push, hay có tác vụ nền nào vẫn đang chạy. Bộ đệm chưa lưu trong trình soạn thảo cũng chưa được ghi xuống đĩa.

Muốn tiếp tục trên CLI, hãy kiểm tra `codex resume --help` trước; về nơi thực thi trên đám mây, xem [tài liệu Cloud của OpenAI](https://learn.chatgpt.com/docs/cloud). Để người khác tiếp nhận vào ngày mai, hãy đưa **vị trí tệp, phiên bản và mục chưa kiểm chứng tiếp theo**, thay vì câu “xem cuộc trò chuyện hôm qua”.

## Gợi ý thực hành

- Chủ đề đổi thì **mở Thread mới**, tránh ngữ cảnh cũ gây nhiễu
- Tác vụ dài hãy viết rõ giai đoạn và điểm kiểm tra — xem [Prompt cho tác vụ dài](/vi/prompts/long-running-tasks/)
- Khi cần tiếp tục xuyên phiên, làm tóm tắt bàn giao — xem [Bàn giao và khôi phục](/vi/guide/agent-work/handoff-and-resume/)

## Hiểu nhầm thường gặp

### 1. Cùng một kho thì phải luôn dùng cùng một Thread?

Không nhất thiết.
Kho không đổi không có nghĩa tác vụ không đổi.
Một khi tác vụ đổi chủ đề, Thread cũ có thể bắt đầu mang nhiễu.

### 2. Mở Thread mới bằng mất hết ngữ cảnh?

Đó không hoàn toàn là chuyện xấu.
Nhiều khi bạn chính là cần «bỏ ngữ cảnh không liên quan», chỉ giữ phần thật sự liên quan tới tác vụ lần này.

### 3. Tác vụ và Thread là một nghĩa?

Hai khái niệm không giống nhau.
Thread như một container; tác vụ là một lần làm việc cụ thể trong container đó.

Dự án quyết định nó làm việc ở đâu; Thread quyết định nó nhớ lịch sử nào; tác vụ quyết định lần này cần hoàn thành gì.
