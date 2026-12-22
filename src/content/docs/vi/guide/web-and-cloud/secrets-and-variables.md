---
legacyVerification:
  status: "verified"
  products: "Cloud"
  checkedAt: "2026-11-19"
title: Secrets và biến môi trường
description: Phân biệt biến môi trường trực tiếp và network secret trong Cloud, hiểu khả năng thấy giá trị gốc, cơ chế thay thế qua proxy và ranh giới mạng.
locale: vi
source_locale: zh-CN
source_revision: 'dbcba7c'
translation_status: draft
translated_at: '2026-12-22'
sidebar:
  order: 30
---

Cloud hiện phân biệt direct environment variable và network secret. Điểm mấu chốt không còn là “sau setup thì xóa hết”, mà là chương trình trong tác vụ có đọc được giá trị gốc không, proxy thay thế khi nào và yêu cầu được phép gửi tới đâu.

| Loại | Agent/chương trình thấy gì | Giai đoạn | Nội dung phù hợp |
|---|---|---|---|
| Environment variable | Chương trình trong môi trường đọc được giá trị gốc | setup và giai đoạn tác vụ, tùy cấu hình môi trường | Cấu hình không nhạy cảm; hoặc thông tin xác thực tạm thời quyền rất nhỏ khi thật sự buộc phải đọc giá trị gốc |
| Network secret | Agent thấy placeholder; proxy mạng thay giá trị thật trong yêu cầu khớp | Dùng được ở cả giai đoạn setup và tác vụ | Yêu cầu xác thực HTTPS gửi tới tên miền được phép rõ ràng |

Network secret không phải là “không tồn tại ở giai đoạn tác vụ”, cũng không phải biến để chương trình bất kỳ đọc trực tiếp giá trị gốc. Proxy chỉ thay placeholder trong yêu cầu HTTPS tới đích được phép; vẫn nên thu nhỏ tối đa tên miền, cổng, phương thức và quyền của thông tin xác thực.

## Ví dụ: truy cập registry gói riêng tư

Ưu tiên đánh giá network secret: chỉ cho phép tên miền của registry riêng, để proxy thay placeholder khi trình quản lý gói gửi yêu cầu tới đích HTTPS đó. Đừng in biến ra log, cũng đừng mở tên miền không liên quan.

Chỉ khi công cụ bắt buộc đọc giá trị gốc của token ngay trong tiến trình và không thể hoàn tất qua proxy mạng, mới cân nhắc direct environment variable, đồng thời dùng thông tin xác thực chỉ đọc, ngắn hạn, phạm vi nhỏ nhất. Lúc này phải nói rõ: chương trình và tiến trình con trong tác vụ có thể chạm tới giá trị gốc, không được mô tả là sẽ tự biến mất trước khi Agent chạy.

## Ví dụ sai

```text
Đặt API_KEY sản xuất thành biến môi trường thông thường,
rồi để Agent dùng curl gọi giao diện bên ngoài để kiểm tra đơn hàng thật.
```

Cách này khiến giá trị nhạy cảm bị chương trình của tác vụ đọc được, và khi mở mạng sẽ tạo rủi ro gửi ra ngoài hoặc thao tác nhầm. Thay vào đó hãy dùng test fixture, mock, thông tin xác thực tạm thời quyền cực nhỏ; nếu chỉ cần xác thực với một dịch vụ HTTPS cố định, ưu tiên network secret có giới hạn tên miền.

## Kiểm tra cấu hình

1. Liệt kê những giá trị mà giai đoạn setup và tác vụ thật sự cần;
2. Khi chỉ cần xác thực tới đích HTTPS cố định, ưu tiên network secret;
3. Chỉ dùng direct environment variable khi chương trình bắt buộc đọc giá trị gốc, và thu hẹp quyền của thông tin xác thực;
4. Không ghi giá trị vào prompt, issue, PR, kho mã hoặc `AGENTS.md`;
5. Chạy secret scanner và kiểm tra nhật ký setup;
6. Định kỳ xoay vòng và xóa thông tin xác thực không còn dùng.

setup chạy trong phiên Bash riêng, `export` tạm thời trong script không tự trở thành cấu hình môi trường. Giá trị cần dùng ở tác vụ sau phải được khai báo qua cấu hình môi trường, đừng phụ thuộc vào trạng thái tạm thời của shell setup nào đó.

## Quan hệ với CI

GitHub Actions Secrets và Codex Cloud Secrets là hai kho lưu trữ khác nhau, không tự đồng bộ. Có thể dùng cùng **tên** biến cho dễ ghi tài liệu, nhưng đừng sao chép cùng một token sản xuất có quyền rộng hơn nhu cầu tác vụ.

## Khi bị lộ

Lập tức thu hồi hoặc xoay vòng thông tin xác thực, rồi xử lý nội dung đã lộ trong nhật ký, cuộc trò chuyện, issue và lịch sử Git. Chỉ xóa tệp hiện tại không thể thu hồi Secret đã lan truyền.

## Nguồn chính thức

- [Cloud environments: variables and secrets](https://learn.chatgpt.com/docs/environments/cloud-environments)
