---
prev: false
next:
  link: /vi/prompts/basics/
  label: Cơ bản về prompt
title: Prompts
description: Học cách nêu rõ tác vụ, bối cảnh, đầu vào, ràng buộc và tiêu chí nghiệm thu.
locale: vi
source_locale: zh-CN
source_revision: '7cf021d'
translation_status: reviewed
translated_at: 2026-09-20
reviewed_at: "2026-11-30"
---

Phần prompt hướng dẫn cách diễn đạt tác vụ để Codex hiểu mục tiêu, bối cảnh, ranh giới và tiêu chí hoàn thành. Một prompt hữu ích cũng giúp làm rõ điều chưa chắc chắn trong lúc thực hiện, yêu cầu xác nhận khi cần và trả về kết quả có thể kiểm tra.

![Minh họa: bốn mảnh ghép — mục tiêu, bối cảnh, ràng buộc và tiêu chí hoàn thành — ghép thành một thẻ nhiệm vụ đầy đủ giao cho agent](/illustrations/vi/task-brief.webp)

## Thứ tự khuyến nghị

1. [Cơ bản về Prompt](/vi/prompts/basics/)
2. [Khi nào thực hiện ngay và khi nào lập kế hoạch trước](/vi/prompts/ask-for-a-plan/)
3. [Cấu trúc tác vụ](/vi/prompts/task-anatomy/)
4. [Mục tiêu và ngữ cảnh](/vi/prompts/goals-and-context/)
5. [Ràng buộc và ranh giới](/vi/prompts/constraints-and-boundaries/)
6. [Định nghĩa tiêu chí hoàn thành](/vi/prompts/define-done/)
7. [Prompt với hình ảnh](/vi/prompts/prompting-with-images/)
8. [Prompt cho tác vụ dài](/vi/prompts/long-running-tasks/)
9. [Gỡ lỗi Prompt](/vi/prompts/prompt-debugging/)
10. [Phản mẫu](/vi/prompts/anti-patterns/)
11. Dùng [mẫu Prompt](/vi/prompts/templates/) cho các tác vụ thường gặp

## Đối chiếu với đầu vào cố định

Bài [so sánh prompt cho ba tác vụ](/vi/prompts/comparison-lab/) dùng đầu vào A/B cố định và tiêu chí chấm chung cho báo cáo tuần, viết bài và sửa lỗi. Với mỗi tác vụ, từng phương án được chạy hai lần, tổng cộng 12 lượt. Bạn có thể xem [thời gian đã ghi](/downloads/prompt-comparison-results/runs.json) và [đánh giá theo từng tiêu chí](/downloads/prompt-comparison-results/review.md). Mẫu nhỏ và người đánh giá biết phương án nào đã được dùng, nên không thể kết luận prompt nào nhìn chung nhanh hơn hay tốt hơn.

## Tài liệu có thể tái sử dụng

- [Thư viện mẫu prompt](/vi/prompts/templates/): chọn theo loại tác vụ rồi thay các biến.
- [Danh sách kiểm tra cấu trúc tác vụ](/vi/prompts/task-anatomy/): kiểm tra mục tiêu, bối cảnh, đầu vào, ràng buộc và tiêu chí hoàn thành.
- [Cách gỡ lỗi prompt](/vi/prompts/prompt-debugging/): khi kết quả thiếu ổn định, xác định vấn đề nằm ở mục tiêu, bối cảnh hay ranh giới.
