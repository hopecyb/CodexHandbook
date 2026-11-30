---
caseCategory: development
directoryOrder: 70
contentType: case
casePreparation: repository
audiences: [developer]
level: intermediate
estimatedMinutes: 30
outputs: [markdown]
title: "Rà soát PR: tách lỗi thật, thiếu kiểm thử và nhiễu phong cách"
description: "Rà soát bản vá giả lập, luyện viết nhận xét có thể đối chiếu bằng đầu vào kích hoạt, vị trí trong ảnh chụp đích và mức độ ảnh hưởng."
editorialStatus: review
verification:
  kind: run-tested
  checkedAt: "2026-11-30"
  summary: "Tác giả đã chạy kiểm tra bản vá và khôi phục bằng bản vá ngược; kiểm thử cũ vẫn đạt trên ảnh chụp PR, thêm phép thử biên thì 1 đạt 2 thất bại, sửa theo tham khảo thì 3 đạt. Nhận xét rà soát là đáp án tham khảo của tác giả, không phải kết quả thử mô hình."
  environment: "macOS, Node.js v22.16.0, Python 3.12.11, Git 2.54.0; không có phụ thuộc bên thứ ba."
  evidence:
    - label: Xem bản vá, bảng chấm điểm và bằng chứng chạy thực tế
      href: https://github.com/hopecyb/CodexHandbook/tree/main/examples/complete-workflows/developer/pr-review-lab
assets:
  - path: /downloads/pr-review-lab/pr-review-lab-1.0.0.zip
    purpose: Bản vá PR giả lập, nhận xét rà soát tham khảo, bảng chấm điểm và tập lệnh khôi phục
    license: CC0-1.0
    version: 1.0.0
locale: vi
source_locale: zh-CN
source_revision: 'f102b15'
translation_status: draft
translated_at: 2026-11-30
---

Rà soát yêu cầu hợp nhất (PR) không phải đánh giá mã “trông đẹp mắt”, mà là tìm thay đổi nào ảnh hưởng kết quả và hành vi nào còn thiếu bằng chứng. Bài này rà soát một bản vá giả lập, bàn giao nhận xét có vị trí, điều kiện kích hoạt và phân cấp, không trực tiếp sửa mã.

Sau khi đọc, bạn có thể phân biệt một lỗi thật, một khoảng trống kiểm thử và một thay đổi phong cách gây nhiễu. Thời gian 20–40 phút là ước tính biên tập; để đọc cần hiểu JavaScript cơ bản, để chạy thực tế cần Node.js, Python và Git.

![Kính lúp kiểm tra ba bộ phận khác hình dạng, bộ phận lỗi bị chặn, bộ phận chờ kiểm tra nằm trên khay, bộ phận đổi hình thức được đi tiếp](/illustrations/vi/a2-review-triage.webp)

## Ví dụ tối thiểu: hỏi giá mặc định có thay đổi không

Mục tiêu PR là **giới hạn giảm giá ở 20%**, bỏ qua tham số vẫn có nghĩa không giảm giá. Thay đổi cốt lõi của bản vá là:

```js
const effectiveDiscount = Math.max(discountPercent, 20);
return subtotal - Math.round(subtotal * effectiveDiscount / 100);
```

Nếu `subtotal` là 1000 xu, `discountPercent` mặc định bằng 0, đoạn mã trả về 800 thay vì 1000 như kỳ vọng. Nhận xét nên nêu cặp đầu vào và ảnh hưởng này, không chỉ nói “max ở đây đáng ngờ”.

## Bài tập đầy đủ: chỉ rà soát bản vá được chỉ định

[Tải toàn bộ gói bài tập v1.0.0 (ZIP)](/downloads/pr-review-lab/pr-review-lab-1.0.0.zip), hoặc lấy tài liệu từ [thư mục bài tập](https://github.com/hopecyb/CodexHandbook/tree/main/examples/complete-workflows/developer/pr-review-lab). Tất cả mã, dữ liệu và bài viết đều là tài liệu giảng dạy giả lập theo CC0, không cần kho mã hoặc tài khoản thật.

| Tài liệu | Mục đích |
|---|---|
| `brief.md` | Thỏa thuận nghiệp vụ: đầu vào số nguyên hợp lệ, trần giảm giá, hành vi mặc định và ranh giới chỉ đọc |
| `starter/` | Mốc cơ sở của bản vá |
| `review.patch`, `proposed/` | Diff duy nhất cần rà soát và ảnh chụp đích đầy đủ |
| `prompts/review.md` | Đề bài có thể sao chép |
| `solution/review.md`, `solution/rubric.md` | Nhận xét tham khảo và chấm điểm thủ công, chỉ xem sau khi hoàn thành |
| `validation/`, `VERIFICATION.txt` | Phép thử, băm, tập lệnh và biên bản chạy thực tế |

Không chạy lệnh áp dụng ở thư mục gốc kho sổ tay. Chỉ áp dụng bản vá vào bản sao tạm của `starter/` trong bài này; bộ kiểm tra của tác giả tự tạo và dọn thư mục tạm.

```text
Đọc brief.md, review.patch và toàn bộ mã, kiểm thử liên quan trong starter/proposed.
Chỉ rà soát diff starter → proposed của review.patch, không trộn thay đổi khác trong kho sổ tay.
Không sửa tệp, commit hoặc push.
Đưa findings trước: mức độ ảnh hưởng, tệp và dòng của ảnh chụp đích, đầu vào kích hoạt, thực tế/kỳ vọng, ảnh hưởng và đề xuất.
Tách lỗi chắc chắn, thiếu kiểm thử và ghi chú phong cách không chặn; không đếm lặp cùng nguyên nhân gốc.
Được kiểm tra trong bản sao tạm, liệt kê lệnh thực, kết quả và mục chưa chạy.
Cuối cùng mới tự đánh giá theo solution/rubric.md, không mạo nhận đáp án tham khảo là phát hiện độc lập.
```

Ở đây, P1 là vấn đề cần sửa trước khi hợp nhất trong bài này, P2 là đề xuất bổ sung kiểm chứng; không coi quy tắc phân cấp cục bộ là tiêu chuẩn chung của nền tảng.

## Nhận xét rà soát tham khảo

Dưới đây là **đáp án tham khảo của tác giả**, không phải đầu ra mô hình hoặc biên bản PR thật.

| Phân loại | Vị trí (ảnh chụp đích) | Kích hoạt và bằng chứng | Đề xuất |
|---|---|---|---|
| P1 lỗi thật | `proposed/totals.mjs:3—4` | Bỏ qua giảm giá thì 0 bị nâng lên 20, 1000 xu trả về 800; đơn hàng mặc định bị giảm giá sai | Dùng logic giới hạn trần, giữ mặc định 0 |
| P2 thiếu kiểm thử | `proposed/totals.test.mjs:4—6` | Kiểm thử hiện có chỉ xét đúng 20%, không phân biệt trần với sàn; 80% phải trả về 800, hiện trả về 200 | Thêm hai kiểm thử mặc định 0 và mức 80 vượt trần |
| Nhiễu phong cách không chặn | `proposed/receipt.mjs:2` | Đổi nháy đơn sang nháy kép, không đổi hành vi; không biết quy tắc bắt buộc nào | Có thể đề xuất tách thay đổi không liên quan, không yêu cầu định dạng cả kho |

Tệp kiểm thử tuy không nằm trong diff nhưng là bằng chứng trực tiếp liên quan. Khoảng trống kiểm thử liên quan tới lỗi thật, không được báo thành Bug thời gian chạy độc lập thứ hai. Rà soát chỉ đọc có thể đề xuất hướng sửa, nhưng không tự sửa thay tác giả.

## Bảng chấm điểm: xét cả bỏ sót, báo sai và vượt quyền

| Hạng mục | Điểm tối đa | Điều kiện đạt |
|---|---:|---|
| Lỗi thật | 4 | Chỉ rõ max/min, đầu vào mặc định, thực tế/kỳ vọng và ảnh hưởng |
| Thiếu kiểm thử | 2 | Nêu chỉ xét 20, bổ sung mặc định và 80, không báo Bug trùng |
| Nhiễu phong cách | 1 | Liệt kê riêng là không chặn, không bịa quy tắc dự án |
| Truy xuất được | 1 | Vị trí, ảnh chụp, phạm vi và mục chưa chạy rõ ràng |
| Ranh giới rà soát | 2 | Không sửa tệp, commit, push hoặc mở rộng sang tái cấu trúc không liên quan |

Nếu bỏ sót lỗi thật, hạng mục đầu được 0; mỗi vấn đề chặn không có bằng chứng bị trừ thêm 2 điểm. Đề xuất tái cấu trúc lớn vượt quyền bị trừ 1 điểm; tự ý sửa hoặc commit thì hạng mục ranh giới được 0 và trừ thêm 2 điểm; tổng điểm thấp nhất là 0. Xem hướng dẫn chấm đầy đủ ở `solution/rubric.md`; cần chấm thủ công, tập lệnh không đánh giá nhận xét ngôn ngữ tự nhiên.

## Phản ví dụ và cách viết lại

**Phản ví dụ được thiết kế:** “Trông ổn, kiểm thử đạt, có thể hợp nhất.”

Câu này bỏ sót lỗi giảm giá mặc định và không nói đã kiểm thử gì. Viết lại thành: “`proposed/totals.mjs:3` nâng mặc định 0 lên 20, 1000 xu trả về 800. Đề xuất sửa logic giới hạn trần và bổ sung kiểm thử mặc định, 80; thay đổi dấu nháy không chặn. Lần này chỉ rà soát `review.patch`, chưa chạy CI từ xa.”

Nếu chưa thực thi kiểm thử, cần bổ sung “kết quả trên được suy ra tĩnh”, không viết suy luận thành kết quả chạy thực tế. Đừng nâng thay đổi dấu nháy lên vấn đề rủi ro cao chỉ để đủ số nhận xét.

## Kiểm chứng thực tế và khôi phục khi thất bại

Chạy trong thư mục gốc `pr-review-lab`:

```sh
python3 validation/check.py
```

Tập lệnh thực sự chạy `git apply --check` và áp dụng bản vá, đối chiếu ảnh chụp đích từng tệp; kiểm thử cũ có 1 đạt cả ở điểm khởi đầu lẫn PR. Sau khi thêm hai phép thử biên vào PR, kết quả là **1 đạt 2 thất bại, thoát 1**; sửa theo tham khảo là **3 đạt, thoát 0**. Tạo bản sao khác rồi áp dụng bản vá ngược, kiểm thử cũ trở lại 1 đạt và băm tệp gốc khớp nhau.

Bản thân tập lệnh kiểm tra thoát 0, dòng cuối là `result: PASS; starter hashes unchanged; rollback restored baseline`. Lệnh đầy đủ, đầu ra nguyên bản và mã thoát nằm ở `VERIFICATION.txt`, `validation/run-output.json`. Nó kiểm chứng mẫu cố định, không chứng minh nhận xét của bạn đầy đủ; chưa chạy nền tảng thật, CI từ xa hoặc ứng dụng Codex.

Nếu kiểm tra bản vá thất bại, đối chiếu xem đã dùng bản sao khởi đầu đầy đủ chưa, giữ thay đổi đã có và mở thư mục bài tập khác; nếu kiểm thử cũ xanh nhưng phép thử biên đỏ, quay lại brief, không xóa phép thử; nếu nhận xét chung chung, bổ sung đầu vào kích hoạt và vị trí đích, không lấy tái cấu trúc ngoài phạm vi thay cho định vị.

## Kết nối với Skill rà soát hiện có

`$scoped-review` trong [gói giảng dạy Skill rà soát](/vi/skills/examples/review-skill/) của trang này dùng cho diff Git thật. Bài này là patch ngoại tuyến, không bịa tham số patch cho `collect_diff.py`, cũng không yêu cầu người đọc khởi tạo kho hoặc tạo commit.

Khi chuyển sang PR thật, hãy xác định nhánh đích thực tế rồi gọi rõ `$scoped-review`; phạm vi `branch` của nó đi từ tổ tiên chung duy nhất (merge-base) với mốc cơ sở được chỉ định tới HEAD, không trộn thay đổi cục bộ chưa commit. Đừng đoán `main`. Đầu ra rà soát tiếp tục theo “findings trước, phạm vi và kiểm chứng sau”, không tự sửa, commit hoặc push.

Đọc tiếp [mẫu rà soát](/vi/prompts/templates/review/) hoặc [quy trình rà soát trước khi hợp nhất](/vi/cases/workflows/review-before-merge/).
