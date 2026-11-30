---
legacyVerification:
  status: "verified"
  products: "Phiên bản tổ chức / tính năng nhóm (tùy gói)"
  basis: "Trung tâm trợ giúp hiện hành của OpenAI và tài liệu về Plugin/ứng dụng vẫn nhấn mạnh rằng triển khai Codex/ChatGPT cho nhóm cần các năng lực quản trị như quyền truy cập theo vai trò, bật Plugin, phê duyệt hành động, ranh giới dữ liệu và trách nhiệm kiểm toán. Trang này chỉ điều hướng chương về nhóm và doanh nghiệp, tập trung vào mô hình quản trị và thứ tự đọc, không gắn với một đường dẫn quản trị cụ thể."
  checkedAt: "2026-07-26"
title: Nhóm và doanh nghiệp
description: Áp dụng, tiêu chuẩn, quản lý và quản trị bảo mật để triển khai Codex ở quy mô lớn mà vẫn kiểm soát được.
sidebar:
  order: 70
locale: vi
source_locale: zh-CN
source_revision: '62b8606'
translation_status: draft
translated_at: 2026-11-30
---

Chương **Nhóm và doanh nghiệp** dành cho người phụ trách kỹ thuật, nhóm nền tảng và nhóm bảo mật, với trọng tâm là đưa Codex từ công cụ cá nhân có thể dùng được thành hệ thống nhóm có thể quản lý, kiểm toán và rút kinh nghiệm. Khi đọc cùng [Lộ trình học · Nhóm](/vi/guide/learning-paths/team/), chương này tập trung hơn vào quản trị và triển khai thực tế.

Nếu hiện tại bạn vẫn dùng một mình hoặc đang làm quen với cách sử dụng cơ bản, có thể để chương này đọc sau. Nội dung chủ yếu bàn về cách làm rõ ranh giới, quy trình và trách nhiệm khi nhiều người cùng sử dụng.

Chương này tập trung vào các câu hỏi:

- Ai được dùng
- Được thao tác trong phạm vi nào
- Truy vết thế nào khi có vấn đề
- Phê duyệt các phần mở rộng rủi ro cao ra sao

![Minh họa: nhóm và nhiều Agent cộng tác quanh bộ quy tắc chung, có hàng rào bảo vệ bao quanh và bàn rà soát do con người ký xác nhận](/illustrations/vi/team-guardrails.webp)

## Nội dung chương

- [Bảo trì chỉ dẫn dùng chung và Skill](/vi/guide/team-enterprise/shared-instructions-maintenance/): rà soát, phiên bản, ngừng dùng và thu hồi, cùng kiểm tra hằng quý.
- [Giới hạn kiểm soát chi phí và mức sử dụng](/vi/guide/team-enterprise/cost-and-usage-guardrails/): ngân sách tác vụ, điều kiện dừng và báo cáo tuần của nhóm.

- Lộ trình từ thử nghiệm trong nhóm nhỏ đến áp dụng toàn tổ chức
- Bảo mật, tuân thủ và rủi ro của phần mở rộng (Plugin/MCP)
- Tham chiếu chéo đến các chương khác của sổ tay

## Đối tượng nên đọc

| Vai trò | Nên đọc trước |
|---|---|
| EM / người phụ trách | [Mô hình đe dọa](/vi/guide/team-enterprise/security/threat-model/) · [Sử dụng chấp nhận được](/vi/guide/team-enterprise/governance/acceptable-use/) |
| Kỹ sư nền tảng | [Quy tắc nhóm](/vi/guide/customization/rules/team-rules/) · [Hooks](/vi/skills/hooks/hooks-overview/) |
| Bảo mật | [Rủi ro của Plugin và MCP](/vi/guide/team-enterprise/security/plugin-and-mcp-risk/) · [Chèn Prompt](/vi/guide/team-enterprise/security/prompt-injection/) |

## Mô hình quản trị (khái niệm)

```text
Chính sách (do tổ chức quản lý, AUP)
    ↓
Tiêu chuẩn (AGENTS.md, danh sách phần mở rộng đã phê duyệt)
    ↓
Thực thi (quy tắc, Sandbox, Hooks, CI)
    ↓
Quan sát (kiểm toán, chỉ số, rút kinh nghiệm)
```

## Điều hướng chương (khởi đầu)

| Chủ đề | Trang |
|---|---|
| Bảo mật | [Mô hình đe dọa](/vi/guide/team-enterprise/security/threat-model/) · [Rủi ro Plugin/MCP](/vi/guide/team-enterprise/security/plugin-and-mcp-risk/) · [Chèn Prompt](/vi/guide/team-enterprise/security/prompt-injection/) |
| Quản trị | [Chính sách sử dụng chấp nhận được](/vi/guide/team-enterprise/governance/acceptable-use/) |

Lộ trình sẽ bổ sung các mục chi tiết như adoption, administration, deployment-patterns; xem [chapter-outline](https://github.com/hopecyb/CodexHandbook/blob/main/docs/planning/chapter-outline.md) (tài liệu quy hoạch trong kho mã).

## Quan hệ với cấu hình cá nhân hóa

- Lớp do tổ chức quản lý trong [Thứ tự ưu tiên của AGENTS.md](/vi/guide/customization/agents-md/scope-and-precedence/)
- [Chính sách quy tắc nhóm](/vi/guide/customization/rules/team-rules/)

## Lỗi thường gặp

- Chỉ mua suất sử dụng mà không đào tạo hoặc xây dựng tiêu chuẩn
- Coi việc nới lỏng Sandbox cá nhân là mặc định của tổ chức
- Phê duyệt mọi Plugin cộng đồng mà không có danh sách quản lý

## Danh sách nghiệm thu

- [ ] Có AUP bằng văn bản hoặc chính sách tương đương
- [ ] Phần mở rộng rủi ro cao có quy trình phê duyệt
- [ ] Có đầu mối xử lý sự cố rõ ràng (bảo mật/nền tảng)

## Hiểu lầm thường gặp

### 1. Tôi đang dùng một mình, có cần đọc chương này không?

Chưa nhất thiết phải đọc kỹ ngay.  
Nhưng bạn nên biết rằng khi Codex từ công cụ cá nhân trở thành hệ thống nhóm, vấn đề cần giải quyết không chỉ là cách viết Prompt.

### 2. Vì sao chương này luôn nói về kiểm toán, quản trị và chính sách?

Trong môi trường nhóm, rủi ro lớn hơn nằm ở việc ranh giới ngày càng mờ đi khi nhiều người cùng sử dụng lâu dài.

### 3. Lần đầu chỉ muốn nắm khái niệm thì nên đọc gì trước?

Bạn có thể bắt đầu với:

- [Rủi ro của Plugin và MCP](/vi/guide/team-enterprise/security/plugin-and-mcp-risk/)
- [Chính sách sử dụng chấp nhận được](/vi/guide/team-enterprise/governance/acceptable-use/)

Nếu hiện tại bạn chủ yếu quan tâm đến việc bắt đầu dùng cho cá nhân, có thể để chương này đọc sau; hãy quay lại khi bắt đầu triển khai cho nhóm, quản lý quyền hoặc kiểm soát rủi ro.
