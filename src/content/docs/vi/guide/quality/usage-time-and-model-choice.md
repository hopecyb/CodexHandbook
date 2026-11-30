---
title: Mức sử dụng, thời gian và lựa chọn mô hình
description: Ghi riêng hạn mức thuê bao, phí API, thời gian chờ và làm lại; chọn mô hình qua các tác vụ có thể so sánh, không coi mức tiêu thụ là chất lượng.
contentType: guide
audiences: [beginner, creator, developer, team]
level: intermediate
outputs: [csv]
editorialStatus: review
verification:
  kind: source-checked
  checkedAt: "2026-09-18"
  summary: Đã đối chiếu hướng dẫn chính thức về mức sử dụng, giá API và tính phí suy luận; mẫu ghi chép và ước tính là thiết kế giảng dạy, chưa đo thực tế tốc độ, phí hay tỷ lệ tiết kiệm của mô hình.
  evidence:
    - label: Mức sử dụng và giá Codex chính thức
      href: https://learn.chatgpt.com/docs/pricing
    - label: Giá API chính thức
      href: https://developers.openai.com/api/docs/pricing
    - label: Hướng dẫn mô hình suy luận
      href: https://developers.openai.com/api/docs/guides/reasoning
assets:
  - path: /downloads/usage-log/usage-log-1.0.0.zip
    purpose: Hai mẫu ghi chi phí và thời gian chạy, ảnh chụp hạn mức cùng thông tin nguồn
    license: CC0-1.0
    version: 1.0.0
locale: vi
source_locale: zh-CN
source_revision: 'b859055'
translation_status: draft
translated_at: 2026-11-30
---

Trước tiên hãy xác định bạn đang ghi điều gì: hạn mức còn lại trong tài khoản, chi phí một lần gọi API, thời gian chờ hay thời gian con người làm lại. Các mục này có đơn vị khác nhau và không thể thay thế nhau.

[Tải mẫu ghi chép](/downloads/usage-log/usage-log-1.0.0.zip) · [Hướng dẫn điền](/downloads/usage-log/README.md)

## Ghi riêng bốn sổ

| Chỉ số | Căn cứ ghi chép | Hiểu lầm thường gặp |
|---|---|---|
| Hạn mức thuê bao | Cửa sổ, tỷ lệ còn lại và thời điểm đặt lại hiển thị trên giao diện hiện tại | Quy đổi thẳng phần trăm còn lại thành USD hoặc số tác vụ cố định |
| Phí API | Mức sử dụng thực tế, mô hình và giá áp dụng của lần gọi; đối chiếu hóa đơn | Dùng giá thuê bao thay giá API, hoặc coi ước tính là khoản trừ thực tế |
| Thời gian chờ | Bắt đầu, kết thúc, xếp hàng và thử lại của cùng tác vụ | Chỉ ghi lượt thành công cuối cùng, bỏ thời gian thất bại |
| Công sức con người | Đo riêng thời gian rà soát và làm lại | Coi toàn bộ thời gian chờ mô hình là nhân lực tiết kiệm được |

Hướng dẫn giá chính thức nêu rằng mức sử dụng của tác vụ chịu ảnh hưởng từ mô hình, ngữ cảnh, suy luận, công cụ và bộ nhớ đệm; ước tính số tin nhắn không phải giới hạn cố định. Hạn mức hiện tại lấy theo bảng mức sử dụng; phiên CLI có thể xem bằng `/status`; sử dụng API key được tính theo giá API. [Hướng dẫn chính thức](https://learn.chatgpt.com/docs/pricing)

Ảnh chụp hạn mức có thể lẫn tác vụ khác và việc đặt lại cửa sổ. Đừng dùng “trước sau giảm 5%” để khẳng định tác vụ này luôn tiêu thụ 5%, càng không dùng để hứa với người đọc còn chạy được bao nhiêu lần.

## Xác nhận cách tính phí trước khi ước tính API

Tra giá tương ứng theo mô hình, nhóm đầu vào/bộ nhớ đệm/đầu ra và điều kiện dịch vụ, rồi tính bằng mức sử dụng thực tế; nếu có khoản phí khác thì ghi riêng. Bài này không duy trì một bảng giá mô hình cố định khác. [Giá API](https://developers.openai.com/api/docs/pricing)

Token suy luận được tính phí như Token đầu ra; khi thống kê, kiểm tra trường đã bao gồm phần suy luận chưa để tránh cộng trùng. Các mức suy luận tùy chọn cũng phải đối chiếu theo hỗ trợ của mô hình tương ứng. [Hướng dẫn mô hình suy luận](https://developers.openai.com/api/docs/guides/reasoning)

Phép tính minh họa: giả sử 10000 Token đầu vào, 2000 Token đầu ra, không có bộ nhớ đệm hay phí khác, dùng mức giá **giả định** 2 USD mỗi triệu Token đầu vào và 10 USD mỗi triệu Token đầu ra, ước tính là 0,04 USD. Ví dụ chỉ minh họa đổi đơn vị, không tương ứng báo giá mô hình hay hóa đơn thực tế nào.

## So sánh thiết lập bằng cùng một nhóm tác vụ

Chọn trước một nhóm tác vụ có điều kiện nghiệm thu rõ ràng, dùng thiết lập hiện có làm đường cơ sở. Giữ nguyên đầu vào, quyền công cụ, hướng dẫn dự án và cách đánh giá; mỗi lần chỉ thay đổi một yếu tố chính trong mô hình hoặc thiết lập suy luận.

So sánh từng mục về tính đúng, ranh giới, bằng chứng và việc làm lại, không chỉ so tốc độ phản hồi. Nếu thiết lập nhẹ hơn không đáp ứng nghiệm thu ổn định, hãy xem lỗi do thiếu tài liệu, phạm vi không rõ hay suy luận chưa đủ rồi mới quyết định tăng thiết lập. Thiết lập cao hơn không thay thế được việc đối chiếu nguồn và kiểm thử.

Đây là đề xuất đánh giá của sổ tay, không phải kết luận thực nghiệm rằng một mô hình chắc chắn thắng. Bạn có thể dùng ngay [tài liệu đối chiếu ba nhóm prompt](/vi/prompts/comparison-lab/) và [mẫu đánh giá quy trình](/vi/guide/quality/workflow-evaluation/) để ghi quan sát riêng.

## Ghi điều kiện lấy mẫu

[Bảng lần chạy](/downloads/usage-log/runs.csv) ghi băm đầu vào, nhãn mô hình thực tế, ứng dụng, thiết lập suy luận, hình thức tính phí, thời gian, lần thử lại, kết quả và bằng chứng chi phí. [Bảng ảnh chụp hạn mức](/downloads/usage-log/allowance-snapshots.csv) ghi riêng cửa sổ và thời điểm đặt lại.

Giữ cả lần thất bại và gián đoạn; ghi riêng rà soát thủ công và làm lại. Để trống trường chưa biết và giải thích, không điền 0 để giả như không tiêu thụ. Dùng bí danh tài khoản; tài liệu công khai không chứa khóa, tài khoản hay nhật ký riêng tư.

Bảng tải về hiện không có dòng đo thực tế nào. Không có đường cơ sở thủ công tương ứng thì không tính tỷ lệ tiết kiệm; không có mẫu lặp thì không tuyên bố lợi thế tốc độ ổn định. Dù thời gian chờ mô hình ngắn hơn, nếu phải làm lại nhiều hơn thì vẫn chưa chắc đáng dùng.

## Xử lý khi gần chạm giới hạn

Trước tiên lưu kết quả hiện tại, mục chưa giải quyết và điểm tiếp tục, kiểm tra tác vụ có đang thử lại lặp đi lặp lại hay đọc tài liệu không liên quan không. Thu hẹp phần không thiết yếu theo mục tiêu, giữ nghiệm thu chất lượng và bảo mật, không bỏ kiểm tra quan trọng để chạy kịp trước khi hết hạn mức.

Khi cần chạy tiếp, đối chiếu hạn mức và hình thức tính phí hiện tại của mình rồi lựa chọn. Bài này không tự chuyển sang tính phí API, mua hạn mức hay chỉnh thiết lập tài khoản. Lựa chọn của nhóm có thể kết hợp [lộ trình thí điểm hai tuần](/vi/guide/learning-paths/team/) để ghi lý do áp dụng và điều kiện quay lui.

Xem mô hình hiện tại, khác biệt giữa các kênh và gợi ý tác vụ: [Chọn mô hình: tìm điểm bắt đầu theo tác vụ](/vi/guide/reference/model-selection/).

Nhóm triển khai có thể đọc tiếp [Giới hạn kiểm soát chi phí và mức sử dụng](/vi/guide/team-enterprise/cost-and-usage-guardrails/) để nối nhật ký với ngân sách tác vụ, điều kiện dừng và quyết định báo cáo tuần; vấn đề quy tắc được rà soát theo [Bảo trì chỉ dẫn dùng chung và Skill](/vi/guide/team-enterprise/shared-instructions-maintenance/).
