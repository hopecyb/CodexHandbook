---
legacyVerification:
  status: "verified"
  products: "App / CLI / IDE / Cloud"
  basis: "Trang này chỉ giải thích định vị cơ bản của Codex, tác vụ phù hợp và cách cộng tác; liên kết nội bộ và cách diễn đạt khái niệm đã được rà lại, và nội dung không giữ giá trị mặc định sản phẩm chi tiết, dễ thay đổi."
  checkedAt: "2026-07-26"
title: Codex là gì
description: Giải thích bằng ngôn ngữ đời thường Codex làm được gì, không làm được gì, và các lối vào chính.
locale: vi
source_locale: zh-CN
source_revision: 'fd73011'
translation_status: draft
translated_at: '2026-12-22'
sidebar:
  order: 2
---

Codex là **Agent lập trình và làm việc bằng AI** do OpenAI cung cấp. Bạn đưa cho nó một mục tiêu; nó kết hợp tệp dự án, công cụ và sự phê duyệt của bạn để đọc, sửa, chạy lệnh, tạo kết quả, rồi giao quá trình và thay đổi cho bạn kiểm tra.

Nó giống một đồng nghiệp số biết dùng công cụ. Bạn chịu trách nhiệm nêu mục tiêu, ranh giới và tiêu chí chấp nhận; nó tìm tài liệu, sửa tệp, chạy các bước — nhưng quyết định cuối cùng vẫn thuộc về bạn.

Tài liệu sản phẩm chính thức lấy [OpenAI Codex](https://developers.openai.com/codex) làm chuẩn; cẩm nang này là hướng dẫn mã nguồn mở của cộng đồng, giúp học có hệ thống và bắt tay làm thực tế, không thay thế tài liệu chính thức.

![Minh họa: bạn giao cho Codex một thẻ nhiệm vụ, nó làm việc qua máy tính, tài liệu và terminal rồi đánh dấu từng bước](/illustrations/vi/what-is-codex.webp)

## Khác gì so với chat AI thông thường

Nhiều người mới thấy Codex hay hiểu nó như «AI chat mạnh hơn một chút». Khác biệt chính nằm ở khả năng thực thi.

| Thứ bạn thường dùng | Có thể hiểu như |
|---|---|
| Chatbot thông thường | Đưa lời khuyên, giải thích khái niệm, viết một đoạn văn |
| Codex | Ngoài trả lời, còn có thể **đọc tệp, sửa tệp, chạy lệnh, tạo sản phẩm đầu ra** |

Công cụ chat thông thường chủ yếu dừng ở trả lời; Codex trong phạm vi bạn cho phép sẽ trực tiếp làm việc.

## Tác vụ nào phù hợp giao cho nó

Nếu một tác vụ ngoài «trò chuyện» còn cần đọc tài liệu, sửa thứ gì đó, chạy các bước, tạo ra kết quả — rất phù hợp để làm cùng Codex.

Nếu chỉ hỏi một khái niệm, cần một câu cảm hứng, hay một lời khuyên chung chung, AI dạng chat thông thường cũng đủ.

<span id="choose-human-script-or-codex"></span>

## Việc này nên giao Codex, viết script, hay tự làm?

Giả sử ngày mai phải gửi thông báo sự kiện. Đổi ngày từ thứ Tư sang thứ Năm, tìm mã trùng trong bảng đăng ký, và biên soạn mười đoạn phỏng vấn thành lời giới thiệu trông đều là “xử lý chữ”, nhưng phần đáng giao đi lại khác nhau.

<figure class="workshop-illustration">
  <img src="/illustrations/en/choose-human-script-or-codex.webp" srcset="/illustrations/en/choose-human-script-or-codex-560.webp 560w, /illustrations/en/choose-human-script-or-codex.webp 960w" sizes="(max-width: 42rem) calc(100vw - 3rem), 38rem" width="960" height="540" alt="Ba bàn làm việc: viết tay lên một tờ giấy, đóng dấu theo khuôn cố định, và ghép các nguyên liệu khác nhau thành bản nháp." loading="lazy" decoding="async">
  <figcaption>Chỉnh sửa nhỏ thì tự làm, quy tắc chạy lặp lại hợp với script, còn bản nháp cần cân nhắc thì để người rà soát.</figcaption>
</figure>

| Tự hỏi theo thứ tự | Nếu câu trả lời là “có” | Nghiệm thu bằng gì |
|---|---|---|
| ① Sai thì có hiệu lực ra bên ngoài, hoặc không có cách đáng tin để biết đúng sai? | **Con người quyết định.** Có thể nhờ Codex trích bằng chứng hoặc soạn nháp, không để nó thay bạn chốt ngày, hứa hẹn hay gửi thông báo. | Người phụ trách đối chiếu lời gốc và người nhận; không xác minh được thì để ngỏ, không công bố. |
| ② Quy tắc rõ ràng và sẽ dùng lặp lại? | **Viết quy tắc thành script.** Ví dụ ngày nào cũng lọc trùng theo mã đăng ký; Codex có thể giúp viết, khỏi phải đoán lại quy tắc mỗi ngày. | Chuẩn bị hai mã giống nhau, một mã khác và một mã trống, so với kỳ vọng đã viết sẵn; xuất danh sách trên bản sao trước. |
| ③ Quy tắc khó liệt kê hết, nhưng chỉ ra được tài liệu nào là bằng chứng và hoàn tác được? | **Để Codex làm bản nháp rà soát được.** Ví dụ rút ba ý từ mười đoạn phỏng vấn, mỗi ý kèm số đoạn. | Tự mở các đoạn đó, kiểm tra có đúng ý gốc, có bỏ sót phản ví dụ không; giữ bản gốc. |
| ④ Không thuộc loại nào, hoặc giải thích và kiểm tra còn lâu hơn tự làm? | **Tự làm.** Chỉ sửa một ngày đã xác nhận thì không cần dựng tự động hóa. | Xem trước dòng đó trước khi công bố, đối chiếu lịch hoặc kế hoạch sự kiện. |

**Cùng một sản phẩm cũng có thể chia ra.** Số người đăng ký do script lọc trùng theo mã; Codex viết một đoạn theo kết quả và đánh dấu mã trống; người phụ trách quyết định có tính mã trống không, rồi có gửi không. Cách này tách “có kiểm chứng được không” khỏi “ai có quyền quyết định”: số liệu đúng cũng không đồng nghĩa được phép gửi thông báo thay người khác.

Phần giao cho Codex có thể viết như sau:

```text
Chỉ đọc bảng tổng hợp đăng ký và trích đoạn phỏng vấn, soạn một đoạn giới thiệu sự kiện. Mỗi con số ghi dòng trong bảng, mỗi ý kiến ghi số đoạn.
Gặp mã trống hoặc tài liệu mâu thuẫn thì liệt kê vào “Cần xác nhận”, không quyết định thay tôi. Lưu bản nháp riêng, không ghi đè bản gốc và không gửi đi.
```

## Có thể dùng cho những việc gì

Dù bạn không phải lập trình viên, vẫn có thể hiểu qua các tình huống sau:

- **Đọc và sắp xếp tài liệu**: tóm tắt tài liệu, biên bản họp, ảnh chụp màn hình, bảng biểu
- **Viết và chỉnh nội dung**: chỉnh văn, bổ sung mục lục, sửa tài liệu hướng dẫn
- **Làm dự án nhỏ**: dựng một trang, sửa cấu hình, bổ sung mẫu
- **Tìm và sửa vấn đề**: giúp định vị chỗ lỗi, bước tiếp theo nên xem gì
- **Tự động hóa việc lặp lại**: giao quy trình cố định cho nó chạy thử trước

Người biết viết mã có thể đưa nó vào quy trình phát triển; người không viết mã cũng có thể coi nó như trợ lý biết thực thi các bước.

## Làm được gì

- **Hiểu**: tóm tắt thông tin trong kho mã, tài liệu, bảng biểu và ảnh chụp
- **Tạo và sửa**: viết bản nháp, sửa mã, tạo trang và cấu hình
- **Thực thi**: chạy lệnh terminal, tìm kiếm và duyệt web trong phạm vi bạn ủy quyền
- **Cộng tác**: tiếp tục tác vụ giữa các lối vào App, CLI, IDE, Cloud
- **Mở rộng**: kết nối quy trình lặp lại và hệ thống ngoài qua Skills, Plugins, MCP, Hooks… (các chương nâng cao sẽ bổ sung sau)

## Không làm được gì (quan trọng)

- Không thay thế trách nhiệm cuối cùng của bạn về sự thật, an toàn và quyết định nghiệp vụ
- Không đảm bảo lần tạo đầu đã hoàn toàn đúng; kết quả phải kiểm tra được
- Không được vượt Sandbox, mạng hay chính sách tổ chức khi chưa được ủy quyền
- Không nên coi như «pipeline phát hành tự động không cần nghiệm thu»

## Phán đoán cơ bản khi dùng

Cứ coi Codex là trợ lý; đừng giao luôn trách nhiệm đi cùng.

Có thể để nó làm trước, tìm trước, sửa trước — cuối cùng vẫn phải tự xác nhận:

- Nó có sửa đúng chỗ không
- Nó có hiểu sai mục tiêu của bạn không
- Sự thật nó đưa ra có đáng tin không
- Thay đổi nó làm có gây tác dụng phụ không

## Quy trình thường gặp

Quy trình phổ biến thường như sau:

1. Bạn nêu một mục tiêu
2. Nó trả lời hoặc đưa kế hoạch trước
3. Nếu cần sửa tệp hoặc chạy lệnh, có thể yêu cầu phê duyệt của bạn
4. Xong việc, nó cho bạn biết đã thay đổi gì
5. Bạn kiểm tra kết quả có đúng kỳ vọng không

Ví dụ đầy đủ của quy trình này xem tại [Chạy tác vụ đầu tiên](/vi/guide/getting-started/run-your-first-task/).

## Các lối vào chính

| Lối vào | Phù hợp |
|---|---|
| Desktop App | Mặc định cho người mới; dự án, tác vụ, rà soát Diff trực quan |
| CLI | Người dùng terminal, script và tự động hóa |
| Phần mở rộng IDE | Làm việc trong trình soạn thảo với tệp đang mở và vùng chọn |
| Web / Cloud | Kết nối kho mã, môi trường đám mây và tác vụ dài |
| Di động và từ xa | Giám sát, phê duyệt và theo dõi nhẹ |

Bảng đối chiếu xem [So sánh tính năng](/vi/guide/reference/feature-comparison/). Quan hệ khái niệm xem [Bản đồ năng lực](/vi/guide/start-here/codex-capability-map/).

## Xem tiếp

Nếu chỉ muốn nhớ ba điểm trước, ghi các câu sau:

1. Codex không chỉ chat — sau khi được ủy quyền nó còn thực thi hành động
2. Tác vụ cần nói rõ mục tiêu, ranh giới và «thế nào là xong»
3. Mọi kết quả đều phải kiểm tra, đừng tin mù quáng

Các trang liên quan có thể xem tiếp:

1. [Chọn client Codex](/vi/guide/choose-your-client/)
2. [Thuật ngữ cho người mới](/vi/guide/start-here/terminology-for-beginners/)
3. [Chạy tác vụ đầu tiên](/vi/guide/getting-started/run-your-first-task/)
