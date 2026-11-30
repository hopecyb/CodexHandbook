---
title: "Checklist an toàn cho người mới"
description: "Các mục kiểm tra an toàn nên xem trước lần dùng đầu tiên."
locale: "vi"
source_locale: "zh-CN"
source_revision: '86dc9e7'
translation_status: reviewed
translated_at: "2026-07-28"
reviewed_at: "2026-11-30"
sidebar:
  order: 120
legacyVerification:
  status: "verified"
  products: "App / CLI / IDE"
  basis: "Đã đối chiếu chéo với các chương phê duyệt, Sandbox và mạng, kiểm tra kết quả cùng hoàn tác/khôi phục đã được kiểm chứng trong cẩm nang hiện tại; trang này chỉ mô tả tiền đề an toàn và thực hành rủi ro thấp cần xác nhận trước lần dùng đầu tiên, không phụ thuộc chi tiết giao diện sản phẩm cụ thể."
  checkedAt: "2026-07-26"
---

Trước lần dùng đầu tiên, có thể tự hỏi một câu: «Nếu nó làm sai, tôi có phải trả giá quá lớn không?»

Checklist này nhằm hạ rủi ro của lần dùng đầu tiên.

Trước khi bắt đầu đánh dấu:

- [ ] Tôi đang dùng thư mục luyện tập có thể bỏ, không phải kho production
- [ ] Trong thư mục không có khóa thật, mật khẩu, dữ liệu riêng tư khách hàng
- [ ] Tôi đã kiểm tra thư mục làm việc và những tệp được phép sửa; tôi không dựa vào hộp thoại phê duyệt để tránh thao tác nhầm.
- [ ] Tôi sẽ không phê duyệt lệnh hoặc yêu cầu ra mạng mà tôi không hiểu
- [ ] Tôi định kiểm tra Diff rồi mới chấp nhận kết quả
- [ ] Tôi biết cách [hoàn tác](/vi/guide/getting-started/undo-and-recover/)

Bổ sung khái niệm: [Quyền và phê duyệt](/vi/guide/foundations/permissions-and-approvals/) · [Sandbox và mạng](/vi/guide/foundations/sandbox-and-network/).

## Hiểu nhầm thường gặp

### 1. Checklist an toàn chỉ dành cho người đặc biệt thận trọng

Nó chính là chuẩn bị cho người lần đầu bắt tay — vì lần đầu rất dễ đánh giá cao khả năng «mình lẽ ra hiểu hết mọi thứ».

### 2. Chỉ cần tôi không bấm lệnh nguy hiểm là đủ an toàn

Vấn đề phổ biến hơn lần đầu là:

- Dùng nhầm dự án
- Mang theo tệp nhạy cảm
- Không kiểm tra Diff
- Chưa nghĩ cách hoàn tác

### 3. Tôi vừa dùng vừa học, không cần xác nhận trước các mục này

Có thể vừa dùng vừa học — nhưng vài mục trong checklist này, duyệt qua trước khi bắt đầu sẽ ổn hơn.

Lần đầu dùng Codex, hạ chi phí lỗi trước — phía sau sẽ nhẹ hơn nhiều.
