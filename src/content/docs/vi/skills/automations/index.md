---
legacyVerification:
  status: "verified"
  products: "ChatGPT Web / App di động / ứng dụng máy tính; CLI và IDE chỉ dùng để chuẩn bị, kiểm thử và không có giao diện quản lý"
  checkedAt: "2026-11-19"
title: Automations và Scheduled tasks
description: Chạy trong ChatGPT những tác vụ đã được kiểm chứng theo thời gian hoặc theo sự kiện App được hỗ trợ.
locale: vi
source_locale: zh-CN
source_revision: 'f31f352'
translation_status: draft
translated_at: '2026-12-22'
---

Automations có thể chạy theo thời gian, và với tài khoản đủ điều kiện cũng có thể được kích hoạt bởi sự kiện của App được hỗ trợ. Nó phù hợp với báo cáo định kỳ, theo dõi liên tục và luồng sự kiện có giới hạn; nó vẫn không phải webhook tùy ý hay tự động hóa CI dùng chung.

![Minh họa: băng chuyền vòng dưới chiếc đồng hồ và lịch lớn — thẻ nhiệm vụ đã kiểm chứng chạy theo lịch và tạo báo cáo, người duyệt xem rồi đồng ý và có thể tạm dừng bất cứ lúc nào](/illustrations/vi/automations-schedule.webp)

## Trước tiên, xem có phù hợp không

| Phù hợp | Không phù hợp |
|---|---|
| Nguồn đầu vào ổn định và đầu ra có thể rà soát | Mỗi lần chạy đều phải xác định lại vấn đề |
| Kích hoạt theo thời gian/khoảng lặp, hoặc sự kiện của App được hỗ trợ | webhook tùy chỉnh bất kỳ, sự kiện kho mã không được hỗ trợ |
| Kiểm tra chỉ đọc, tóm tắt và bản nháp | Tự động hợp nhất nhánh chính hoặc xóa hàng loạt mà không có người giám sát |
| Có điều kiện rõ ràng khi không có thay đổi và khi phải dừng | Thử lại vô hạn sau khi thất bại |

## Nơi quản lý hiện tại

- Tạo và quản lý tại lối vào hiện có trên ChatGPT Web, thiết bị di động hoặc App máy tính; lối vào cụ thể tùy tài khoản, gói và tiến độ phát hành.
- Codex CLI và tiện ích IDE không có giao diện quản lý Scheduled task; hãy dùng chúng để thử prompt, Skill hoặc script trước.
- Ứng dụng máy tính có thể chạy tác vụ với dự án cục bộ hoặc worktree tách biệt, nhưng máy phải bật, ứng dụng phải đang chạy và dự án vẫn còn trên đĩa.
- Tác vụ trên Web có thể dùng ngữ cảnh đã tải lên, công cụ đã kết nối, Skills và Plugins, nhưng không thể trực tiếp đọc thư mục cục bộ.

## Ba loại ranh giới kích hoạt

| Loại | Ví dụ | Lối vào phù hợp |
|---|---|---|
| Kích hoạt theo thời gian | Tạo báo cáo mỗi thứ Hai | Scheduled task |
| Sự kiện của App được hỗ trợ | GitHub PR review, comment, commit update, merge; các sự kiện đã hỗ trợ của Gmail/Slack… | Automation / Team Task, lấy menu connector hiện tại làm chuẩn |
| Sự kiện kho mã/hệ thống bất kỳ | webhook tùy chỉnh, pipeline cho mọi push | CI, GitHub Actions, webhook hoặc SDK |

## Các trang trong nhóm này

- [Hướng dẫn đầy đủ về tác vụ theo lịch](/vi/skills/automations/scheduled-tasks/): chọn cách chạy, viết prompt dùng lâu dài, đặt quyền và tiêu chí nghiệm thu.

## Nguồn chính thức

- [OpenAI: Scheduled tasks](https://learn.chatgpt.com/docs/automations)
- [OpenAI: What’s new](https://learn.chatgpt.com/docs/whats-new)
