---
legacyVerification: {"status": "verified", "products": "CLI / IDE", "basis": "Trang vào này chỉ duy trì phần chọn đường dẫn và vòng kỹ thuật ổn định. Các lệnh dự kiến thất bại và pass đã được chạy trong kho hiện tại.", "checkedAt": "2026-08-25"}
title: Sửa bug — bắt đầu từ đâu
description: Chọn cách tiếp cận phù hợp với lỗi hiện tại và chuyển đến bài thực hành đầy đủ có tài liệu chạy được.
locale: vi
source_locale: zh-CN
source_revision: "b62a6dc"
translation_status: reviewed
translated_at: 2026-08-26
reviewed_at: "2026-11-30"
---

Đây là trang vào ngắn. Các bước đầy đủ, mã có thể chạy, bằng chứng test đỏ/xanh và prompt theo từng giai đoạn được duy trì tập trung trong [Sửa bug có kiểm chứng](/vi/cases/use-cases/software-development/fix-a-bug-with-verification/) để hai trang không lệch nhau theo thời gian.

## Xác định bước còn thiếu

| Tình huống hiện tại | Bắt đầu tại đây |
|---|---|
| Bạn chỉ biết kết quả sai, chưa có cách tái hiện ổn định | [Chẩn đoán trước khi sửa](/vi/cases/workflows/diagnose-before-fixing/) |
| Đã có một test thất bại ổn định | [Sửa bug có kiểm chứng](/vi/cases/use-cases/software-development/fix-a-bug-with-verification/) |
| Bạn chưa quen module liên quan | [Hiểu codebase](/vi/cases/understand-a-codebase/) |
| Bản sửa đã xong và chuẩn bị merge | [Review PR](/vi/cases/review-a-pr/) |
| Chính test không ổn định | Đọc [Chạy test](/vi/guide/quality/run-tests/) trước; flaky test không phải bằng chứng sửa lỗi |

## Vòng bằng chứng tối thiểu

Trong bất kỳ ngôn ngữ hay framework nào, hãy giữ chuỗi bằng chứng này:

1. Tái hiện lỗi gốc một cách ổn định bằng một lệnh rõ ràng.
2. Lưu assertion thất bại, output lỗi và điều kiện đầu vào.
3. Giải thích nguyên nhân gốc trước khi thực hiện bản sửa nhỏ nhất.
4. Làm cho test thất bại ban đầu và các test biên mới đều pass.
5. Chạy các kiểm tra hồi quy rộng hơn.
6. Đọc diff thủ công và loại bỏ thay đổi không liên quan.

Chỉ có bước 4 mà thiếu bước 1 thì chưa chứng minh được test thật sự bao phủ lỗi gốc. Toàn bộ test xanh nhưng không review diff cũng chưa chứng minh được phạm vi thay đổi là đúng.

## Thực hành trực tiếp

Lấy mã từ [bài tập giỏ hàng](https://github.com/hopecyb/CodexHandbook/tree/main/examples/complete-workflows/developer/verified-bug-fix) và theo [hướng dẫn đầy đủ](/vi/cases/use-cases/software-development/fix-a-bug-with-verification/) để sao chép `starter/` thành `work/`. Từ thư mục gốc của bài tập, chạy `node --test work/cart.test.js` trên cùng bản sao trước và sau khi sửa: ban đầu 2 phép thử đạt và 1 thất bại; sau khi chỉ sửa `work/cart.js` thì cả 3 phải đạt. Cuối cùng mới xem `solution/` để đối chiếu.
