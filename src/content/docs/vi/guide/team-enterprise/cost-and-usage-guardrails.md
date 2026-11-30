---
title: Giới hạn kiểm soát chi phí và mức sử dụng
description: Phân biệt mức sử dụng trong gói thuê bao với hóa đơn API; dùng ngân sách tác vụ, điều kiện dừng và báo cáo tuần của nhóm để tránh chạy lại không giới hạn.
contentType: guide
audiences: [team]
level: intermediate
outputs: [markdown, csv]
sidebar:
  order: 50
editorialStatus: review
verification:
  kind: run-tested
  checkedAt: "2026-11-30"
  summary: Đã đối chiếu nguồn chính thức về tính phí và chạy thực tế việc đánh giá ngân sách, tổng hợp cùng các nhánh bất thường trên nhật ký giả lập; chưa đọc tài khoản, hóa đơn thật hoặc chạy mô hình. Điều kiện dừng do nhóm thiết kế, không phải hạn mức cứng của nền tảng.
  environment: Darwin / arm64, Python 3.12.11, thư viện chuẩn.
  evidence:
    - label: Thực thi tài liệu giả lập và giới hạn kiểm chứng
      href: /guide/team-enterprise/shared-instructions-maintenance/#验证固定材料不把静态检查当成行为保证
    - label: Hướng dẫn chính thức về mức sử dụng Codex
      href: https://learn.chatgpt.com/docs/pricing
    - label: ChatGPT và API được tính phí riêng
      href: https://help.openai.com/en/articles/9039756-managing-billing-for-chatgpt-and-the-api-platform
    - label: Bảng giá API chính thức
      href: https://developers.openai.com/api/docs/pricing
locale: vi
source_locale: zh-CN
source_revision: '98caa29'
translation_status: draft
translated_at: 2026-11-30
---

Kiểm soát tổn thất cho nhóm không phải là yêu cầu “rẻ hơn nữa”, mà là nói rõ trước khi bắt đầu tác vụ: sau bao lâu chưa nghiệm thu thì dừng, được làm lại bao nhiêu và ai có thể phê duyệt chạy tiếp. Sau trang này, bạn có thể đặt ngân sách cho tác vụ và dùng báo cáo tuần có cả các lần thất bại để quyết định tiếp tục, thu hẹp hay tạm dừng.

Cách ghi chép và so sánh mô hình cho cá nhân nằm ở [Mức sử dụng, thời gian và lựa chọn mô hình](/vi/guide/quality/usage-time-and-model-choice/); tiếp tục dùng [Mẫu nhật ký mức sử dụng](/downloads/usage-log/README.md) để ghi nhận. Lịch thử nghiệm nằm ở [Lộ trình hai tuần cho nhóm](/vi/guide/learning-paths/team/). Trang này chỉ bổ sung lớp ra quyết định của nhóm, không lặp lại bảng xếp hạng mô hình hoặc bảng giá.

![Khay tác vụ di chuyển trên đường ray; cổng cạnh đồng hồ cát đóng khi ngân sách chạm ngưỡng, tài liệu chưa hoàn thành nằm trong hộp lưu giữ](/illustrations/vi/c-task-budget-stop.webp)

## Trước hết, xác định tiền và mức sử dụng được ghi vào sổ nào

Các thông tin sản phẩm dưới đây được đối chiếu vào **2026-11-30**; giá, hạn mức, quyền tài khoản và lối truy cập khả dụng có thể thay đổi, hãy lấy trang tài khoản làm căn cứ.

| Hình thức | Cần xác nhận | Không suy diễn như sau |
|---|---|---|
| Mức sử dụng Codex đi kèm thuê bao | Cửa sổ sử dụng, lượng còn lại và thời điểm đặt lại của tài khoản hiện tại | Cam kết số tác vụ cố định từ số tin nhắn, hoặc đổi thẳng tỷ lệ còn lại thành số tiền API |
| Credit bổ sung hoặc tính phí theo không gian làm việc | Quy tắc áp dụng cho gói hiện tại và bản ghi đã đối chiếu | Coi mọi tiêu hao Codex là cùng một loại hạn mức thuê bao |
| Sử dụng API key | Tổ chức API, mô hình và tính năng thực tế, chi tiết sử dụng và hóa đơn | Dùng phí thuê bao thay đơn giá API, hoặc coi ước tính là khoản trừ thực tế |
| Chưa rõ hình thức | Người được phép xem tài khoản xác nhận | Điền số không vào chỗ trống, hoặc tự chuyển hình thức để chạy tiếp |

Hướng dẫn chính thức yêu cầu xem bảng mức sử dụng để xác nhận giới hạn và thời điểm đặt lại hiện tại; sử dụng API key được tính phí theo đơn giá API. Bài này không đưa ra hạn mức cố định hay khuyến nghị mua. [Hướng dẫn mức sử dụng Codex](https://learn.chatgpt.com/docs/pricing)

ChatGPT và nền tảng API dùng các hệ thống tính phí riêng; credit gắn với tổ chức API cũng không phải là số dư credit trong ChatGPT. Phí API phụ thuộc vào mô hình, mức sử dụng Token và các hạng mục áp dụng như công cụ hoặc lưu trữ. Hãy đối chiếu theo bảng giá và hóa đơn hiện tại, không mặc định thuê bao bao gồm chi phí API. [Hướng dẫn tính phí chính thức](https://help.openai.com/en/articles/9039756-managing-billing-for-chatgpt-and-the-api-platform), [Bảng giá API](https://developers.openai.com/api/docs/pricing)

Không yêu cầu người thực hiện chia sẻ tài khoản hoặc thông tin xác thực. Báo cáo tuần dùng bí danh tài khoản và tham chiếu bằng chứng đã khử thông tin nhạy cảm; người được phép đối chiếu bản ghi gốc. Khi thông tin hiển thị không đầy đủ, ghi “hãy lấy trang tài khoản làm căn cứ”.

## Ngân sách tối thiểu: kiểm tra trước mỗi lần chạy lại

Ghi ngân sách vào bản mô tả tác vụ. Ngân sách là thỏa thuận của nhóm, không tự trở thành giới hạn cứng của nền tảng chỉ vì được viết vào Prompt; với lần chạy dài, người thực hiện vẫn phải kiểm tra tiến độ và người phụ trách phải xác nhận trạng thái dừng thực tế.

```text
Mục tiêu: giao kết quả tác vụ có thể đối chiếu; không hạ tiêu chuẩn nghiệm thu vì thiếu ngân sách.
Phạm vi được phép: <đầu vào, tệp được sửa, hành động được phép>.
Ngân sách: tổng thời gian chờ mô hình <giây>; tổng thời gian con người làm lại <phút>; tối đa <số lần> chạy lại ngoài lần đầu.
Sau mỗi vòng, lưu kết quả, lý do thất bại, thời gian thực tế và ngân sách còn lại.
Khi bất kỳ ngân sách nào chạm ngưỡng hoặc chưa rõ hình thức tính phí, ngừng chạy thêm, giao sản phẩm hiện có và điểm tiếp tục.
Kết thúc khi nghiệm thu đạt; muốn tiếp tục cần người phụ trách xác nhận lý do, ranh giới mới và ngân sách, không tự mua thêm hoặc chuyển hình thức tính phí.
```

Ghi riêng thời gian chờ, rà soát thủ công và làm lại; nếu còn quan tâm đến hạn giao, hãy đặt thêm thời hạn theo thời gian thực từ lúc bắt đầu đến lúc giao. Thời gian chờ có thể trùng với thời gian con người làm việc, nên không thể cộng đơn giản thành tổng giờ công. Thời lượng các tác vụ song song cũng không thể cộng trực tiếp để diễn giải là thời gian thực đã trôi qua.

## Ví dụ đầy đủ: ba tác vụ không thử lại vô hạn vì “sắp xong rồi”

Tài liệu dùng chung thư mục `examples/complete-workflows/team/shared-instructions/` với [Bảo trì quy tắc dùng chung](/vi/guide/team-enterprise/shared-instructions-maintenance/). Đọc `brief.md`, `starter/budgets.json` và `starter/runs.csv`, dùng `prompts/03-budget-review.md` để tạo báo cáo tuần của bạn. Mọi dòng chạy đều được dựng thủ công, không phải số đo thời gian Codex.

Ngân sách giả lập gồm tổng thời gian chờ **900 giây**, làm lại **10 phút** và tối đa **1 lần chạy lại** ngoài lần đầu; đây là tham số bài tập, không phải giá sản phẩm, hạn mức hay khuyến nghị chung. Dừng ngay khi chạm ngưỡng thời gian hoặc làm lại; khi đã dùng hết số lần chạy lại, không bắt đầu vòng tiếp theo.

| Tác vụ | Quan sát | Quyết định |
|---|---|---|
| T01 | Cả hai vòng đều thất bại, tổng thời gian chờ 900 giây, đã chạy lại 1 lần | Ngừng chạy thêm; kiểm tra nguyên nhân thất bại trước, không mở vòng thứ ba |
| T02 | Một vòng được chấp nhận, chờ 240 giây, không làm lại | Kết thúc sau nghiệm thu, không tiếp tục trau chuốt chỉ vì còn ngân sách |
| T03 | Một vòng tạm dừng, hình thức tính phí là unknown | Ngừng chạy thêm; người phụ trách xác nhận hình thức trước, không ghi thành chi phí bằng không |

Bốn bản ghi có tổng thời gian chờ 1320 giây, rà soát thủ công 8 phút và làm lại 9 phút. Tài liệu không có ảnh chụp trạng thái tài khoản, hóa đơn API hoặc mốc so sánh làm thủ công, nên không có kết luận về số tiền, hạn mức còn lại, tỷ lệ tiết kiệm hay hiệu suất mô hình.

Chạy trong thư mục tài liệu:

```sh
python3 validation/check.py
# PASS: rules=6 active=3; T01=stop T02=accepted T03=stop
python3 validation/check.py --self-test
# In thêm SELF-TEST: PASS (15 cases)
```

Tập lệnh đối chiếu tổng hợp nhật ký cố định, quyết định dừng và các nhánh giá trị chưa rõ/không hợp lệ; nó không giám sát tác vụ đang chạy, cũng không chủ động ngắt Codex. `solution/weekly-report.md` là bản tham khảo, phần diễn giải vẫn cần con người đối chiếu. Khi sửa ngân sách của mình, phải điều chỉnh đồng thời phép kiểm tra và kết quả kỳ vọng; không coi việc vượt qua kiểm tra mẫu cố định là bằng chứng mọi quy tắc doanh nghiệp đều đúng.

## Điều kiện dừng phải nêu rõ người tiếp nhận

| Điều kiện | Người thực hiện lưu gì | Người phụ trách xác nhận gì trước khi tiếp tục |
|---|---|---|
| Chạm ngưỡng thời gian, ngân sách làm lại hoặc hết số lần chạy lại | Phiên bản đầu vào, sản phẩm hiện tại, đầu ra thất bại và số liệu cộng dồn | Thất bại do thiếu tài liệu, phạm vi hay phương pháp; có thu hẹp tác vụ hoặc chuyển sang làm thủ công không |
| Cùng lỗi lặp lại mà không có bằng chứng mới | Mẫu tái hiện tối thiểu và khác biệt trước/sau | Khắc phục điểm chặn trước, không gửi lại nguyên Prompt cũ |
| Chưa rõ hình thức tính phí, hạn mức hoặc bằng chứng chi phí | Nhật ký đã khử thông tin nhạy cảm và mục chưa rõ | Người được phép xác nhận thông tin tài khoản, phê duyệt lại ngân sách |
| Bất thường về quyền, ranh giới dữ liệu hoặc hành động bên ngoài | Tác vụ đang hoạt động, hàng đợi và ảnh hưởng đã có | Xử lý theo [phương án khôi phục khi bất thường](/vi/guide/learning-paths/team/) hiện hành, không nới quy tắc để tiết kiệm thời gian |

Sau khi ngừng gửi thêm yêu cầu, còn phải kiểm tra xem tiến trình, tác vụ Cloud và hàng đợi hiện có có đang chạy hay không. Lưu sản phẩm không đồng nghĩa với hoàn tác ảnh hưởng bên ngoài đã xảy ra; bài tập giả lập này không có bằng chứng về việc dừng tiến trình thật hoặc chặn trần chi phí.

## Cách đọc nhật ký: xem thất bại trước, tổng lượng sau

Tiếp tục dùng cấu trúc mỗi lần chạy một dòng trong `usage-log/runs.csv`, dùng `task_id` để nhóm cùng một tác vụ và `retry_of` để liên kết lần chạy lại; không đổi mỗi lần thất bại thành một tác vụ thành công độc lập mới. `starter/runs.csv` trong tài liệu là bảng rút gọn để luyện tập, không thay thế mẫu đầy đủ.

Khi tổng kết tuần, lọc thất bại, gián đoạn, chạy lại và hình thức chưa rõ trước, rồi đánh giá khả năng so sánh theo phiên bản đầu vào, độ khó, nhãn mô hình và phiên bản quy tắc. Xem riêng số tiền API theo tiền tệ và điều kiện tính phí; không gộp giá trị đã đối chiếu, ước tính và chưa rõ thành một tổng. Với ảnh chụp trạng thái thuê bao, cần xem cả việc đặt lại cửa sổ và tác vụ song song; không thể quy trực tiếp chênh lệch giữa hai ảnh chụp cho một tác vụ duy nhất.

**Ví dụ sai:** “Tuần này thành công ba lần, hạn mức giảm một chút, chi phí rất thấp; cứ chạy lại các lần thất bại cho đến khi thành công.” Cách này làm mất mẫu số bao gồm thất bại, bằng chứng tính phí và ranh giới dừng.

**Viết lại:** “Tuần này có ba tác vụ, bốn vòng chạy: một vòng được chấp nhận, hai vòng thất bại và một vòng tạm dừng. T01 chạm ngưỡng nên dừng, T03 chờ đối chiếu hình thức; không có bằng chứng chi phí nên không báo cáo số tiền. Tuần sau chỉ bổ sung mẫu tái hiện thất bại, không mở rộng quyền và phạm vi mẫu.”

## Mẫu báo cáo tuần của nhóm và quyết định tiếp tục

```markdown
# Báo cáo tuần về mức sử dụng · <ngày bắt đầu/kết thúc và múi giờ>
- Người phụ trách, phạm vi tác vụ và phiên bản đầu vào/quy tắc:
- Số tác vụ / lần chạy / lần chạy lại / được chấp nhận / thất bại / gián đoạn:
- Tiêu chí nghiệm thu và mẫu không thể so sánh:
- Giây chờ / phút rà soát thủ công / phút làm lại:
- Cửa sổ thuê bao, đặt lại, tác vụ song song và bằng chứng ảnh chụp trạng thái:
- Số tiền API đã đối chiếu và tiền tệ / giả định ước tính / mục chưa rõ:
- Điều kiện dừng đã chạm, sản phẩm hiện tại, xác nhận dừng tác vụ đang hoạt động:
- Phân loại nguyên nhân và mục chưa giải quyết, điểm tiếp tục:
- Tuần sau tiếp tục/thu hẹp/tạm dừng, một điều chỉnh, người phụ trách và ngày tổng kết:
- Mục chưa đo và phần thiếu của mốc so sánh làm thủ công:
```

Tiếp tục không có nghĩa là tăng ngân sách: trước hết để người phụ trách đọc bằng chứng thất bại, chọn bổ sung tài liệu, sửa quy tắc, chia tác vụ hoặc hoàn thành thủ công, rồi xác định ngân sách mới, người rà soát và điểm dừng. Nếu xác nhận vấn đề nằm ở chỉ dẫn dùng chung, hãy rà soát thay đổi theo [quy trình bảo trì chỉ dẫn dùng chung](/vi/guide/team-enterprise/shared-instructions-maintenance/), không thêm tạm một ngoại lệ vào từng tác vụ.
