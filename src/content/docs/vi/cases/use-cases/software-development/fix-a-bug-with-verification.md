---
caseCategory: development
casePreparation: repository
level: beginner
directoryOrder: 50
contentType: case
outputs: [code, tests, markdown]
legacyVerification:
  status: "verified"
  products: "CLI / IDE"
  basis: "Mã khởi đầu đã được kiểm chứng: 1 trong 3 phép thử thất bại như dự kiến. Đáp án tham khảo đã được kiểm chứng: cả 3 phép thử đều thành công. Trang trình bày chuỗi bằng chứng theo thứ tự phép thử thất bại, nguyên nhân gốc, bản sửa tối thiểu, phép thử thành công, kiểm thử hồi quy và xem xét thủ công."
  checkedAt: "2026-08-25"
title: "Tình huống: sửa lỗi có kiểm chứng"
description: Dùng lỗi tính chiết khấu có thể chạy thử để tái hiện phép thử thất bại, tìm nguyên nhân, sửa tối thiểu, chạy kiểm thử hồi quy và xem xét diff.
locale: vi
source_locale: zh-CN
source_revision: '7b2fd73'
translation_status: draft
translated_at: '2026-12-22'
---

Hãy thực hành trên bản sao của ví dụ giỏ hàng trong kho mã. Trước tiên, tái hiện phép thử thất bại; sau đó dùng chính bộ kiểm thử ấy để chứng minh bản sửa của bạn khắc phục được lỗi.

## Thông tin cơ bản

| Mục | Nội dung |
|---|---|
| Đối tượng | Lập trình viên |
| Công cụ | CLI hoặc IDE (kho lưu trữ trên máy) |
| Thời gian dự kiến | 25–45 phút |
| Kiến thức cần có | Chạy được một lệnh Node.js trong terminal và đọc được JavaScript cơ bản |
| Phụ thuộc | Node.js 22.16+, Git (Windows dùng Git for Windows được); không cần cài gói npm |
| Hồ sơ của ví dụ gốc | [Kết quả kiểm thử trước đây của mã ban đầu và lời giải tham khảo](/downloads/developer-path/run-record.json); bạn cần kiểm chứng riêng bản sao của mình. |

## 1. Mục tiêu và bối cảnh

**Bối cảnh nghiệp vụ:** Hàm `calculateTotal` của giỏ hàng nhận tỷ lệ chiết khấu theo phần trăm. Khi không có chiết khấu, kết quả đúng. Nhưng khi truyền `10` để chỉ mức giảm 10%, hàm lại dùng `10` như một hệ số nhân trực tiếp và cho ra tổng tiền âm.

**Mục tiêu:** Tìm lỗi tính chiết khấu, sửa ở mức tối thiểu và dùng cùng một bộ phép thử để chứng minh trạng thái chuyển từ thất bại sang thành công.

**Tiêu chí hoàn thành:**

- Bộ phép thử ban đầu luôn có 1 ca thất bại, với giá trị mong đợi là 36 và giá trị thực tế là -360.
- Sau khi sửa, cả 3 phép thử đều thành công.
- Bản sửa chỉ thay đổi cách quy đổi phần trăm chiết khấu, không viết lại API của giỏ hàng.
- Giải thích được vì sao phải lưu cả bằng chứng thất bại trước khi sửa lẫn kết quả thành công sau khi sửa.

**Ngoài phạm vi:** Thư viện xử lý độ chính xác tiền tệ, thuế, đổi tiền, nâng cấp phụ thuộc và giao diện người dùng.

![Quy trình sửa lỗi có kiểm chứng](/illustrations/vi/flow-bug-fix.webp)

Hai đường quay lại trong sơ đồ là quan trọng nhất: nếu phép thử liên quan vẫn thất bại, quay lại bản sửa tối thiểu; nếu kiểm thử hồi quy toàn bộ hoặc bước xem xét diff thất bại, quay lại phân tích nguyên nhân gốc. Đừng xóa các khẳng định kiểm thử hoặc mở rộng phạm vi sửa đổi chỉ để sớm có kết quả xanh.

<a id="powershell-cart"></a>

## 2. Chuẩn bị tài liệu

Lấy mã từ [thư mục bài tập trong kho](https://github.com/hopecyb/CodexHandbook/tree/main/examples/complete-workflows/developer/verified-bug-fix). Nếu đang ở thư mục gốc của kho, hãy chuyển vào thư mục bài tập:

```sh
cd examples/complete-workflows/developer/verified-bug-fix
```

Mở thư mục này bằng Codex; bạn sẽ thấy `brief.md` và `starter/`. Chạy mọi lệnh dưới đây tại đây. Trong lần đầu, hãy tạo bản sao để thực hành. Nếu đã tạo `work/` trong [lộ trình cho lập trình viên](/vi/guide/learning-paths/developer/), hãy dùng lại, đừng sao chép lần nữa.

**Bash (macOS / Linux):**

```bash
# Lần tập đầu; nếu thư mục đã tồn tại, dừng lại và kiểm tra ghi chép lần trước.
if [ ! -e work ] && [ ! -e evidence ]; then
  cp -R starter work && mkdir evidence &&
    git hash-object --no-filters starter/cart.js starter/cart.test.js > evidence/starter-before.txt
else
  echo 'work or evidence already exists; keep the previous run'
fi
```

**Windows PowerShell (thực hiện trong cùng một terminal):**

```powershell
if ((Test-Path work) -or (Test-Path evidence)) { throw "Keep the previous run; choose a fresh exercise folder." }
Copy-Item -LiteralPath starter -Destination work -Recurse -ErrorAction Stop
New-Item -ItemType Directory -Path evidence -ErrorAction Stop | Out-Null
$original = Get-FileHash starter/cart.js, starter/cart.test.js -Algorithm SHA256
$original.Hash | Set-Content evidence/starter-before.txt
```

| Thư mục | Mục đích |
|---|---|
| `starter/` | Mã gốc có lỗi. Giữ nguyên để đối chiếu. |
| `work/` | Bản sao của bạn: tái hiện lỗi, sửa mã và chạy kiểm thử tại đây. |
| `solution/` | Lời giải tham khảo của tác giả, chỉ xem ở cuối bài. Kiểm thử lời giải không thay thế kiểm thử bản sao của bạn. |

Đọc `brief.md` trước. Nếu `work/` đã có thay đổi và bạn muốn làm lại từ đầu, hãy lấy một bản mới của toàn bộ thư mục bài tập để giữ nguyên phần đã làm.

<figure class="workshop-illustration">
  <img src="/illustrations/en/powershell-cart.webp" srcset="/illustrations/en/powershell-cart-560.webp 560w, /illustrations/en/powershell-cart.webp 960w" sizes="(max-width: 42rem) calc(100vw - 3rem), 38rem" width="960" height="540" alt="Dấu giỏ hàng xuất hiện trên cùng một bộ thẻ kiểm thử; bản gốc được niêm phong, hai khe kiểm thử hiện dấu chéo và dấu tích." loading="lazy" decoding="async">
  <figcaption>Đỏ và xanh phải kiểm thử cùng một bản làm việc; đừng lấy đáp án tham khảo nộp thay cho bản sửa của mình.</figcaption>
</figure>

## 3. Bước 1: tái hiện phép thử thất bại

Từ thư mục gốc của bài tập, chạy kiểm thử trên bản sao chưa chỉnh sửa và lưu lại phần tóm tắt lỗi trong terminal:

**Bash:**

```bash
node --test work/cart.test.js > evidence/red.txt 2>&1
echo "red exit=$?"
cat evidence/red.txt
```

**Windows PowerShell:**

```powershell
node --test work/cart.test.js *> evidence/red.txt
"red exit=$LASTEXITCODE"
Get-Content evidence/red.txt
```

Kết quả mong đợi: lệnh thoát với mã khác 0; trong 3 phép thử có 1 phép thử thất bại. Bằng chứng chính có dạng:

```text
Expected values to be strictly equal:

-360 !== 36
```

Nếu không có phép thử nào thất bại, hãy dừng lại. Kiểm tra xem có chạy nhầm `solution/` không và so sánh mã triển khai cùng mã kiểm thử trong `work/` với `starter/`. Phải tái hiện được lỗi trước khi sửa.

## 4. Bước 2: khảo sát chỉ đọc

### Khảo sát

```text
Chưa sửa tệp nào. Hãy đọc:
- brief.md
- work/cart.js
- work/cart.test.js

Trình bày trong tối đa 6 ý:
1. Đầu vào nào gây ra lỗi;
2. Giá trị mong đợi và giá trị thực tế;
3. Sự khác nhau giữa phần trăm và hệ số tỷ lệ trong công thức;
4. Dòng nào cần sửa để thay đổi là nhỏ nhất;
5. Những hành vi công khai nào phải giữ nguyên;
6. Cần chạy những bước kiểm chứng nào sau khi sửa.
```

Một lời giải thích nguyên nhân gốc đạt yêu cầu phải chỉ ra rằng bên gọi truyền `10` với nghĩa 10%, nhưng phần triển khai lại tính trực tiếp `subtotal * 10`, thiếu bước chia cho `100`.

## 5. Bước 3: lên kế hoạch và thực hiện bản sửa tối thiểu

```text
Chỉ sửa phép quy đổi phần trăm chiết khấu trong work/cart.js.
Giữ nguyên starter/ và solution/.
Không thay tên hàm, tham số, khẳng định kiểm thử hay cấu trúc tệp; không thêm phụ thuộc.

Sau khi sửa, lần lượt:
1. Chạy node --test work/cart.test.js;
2. Hiển thị bản tóm tắt kết quả kiểm thử thực tế;
3. Tóm tắt dòng đã sửa và lý do;
4. Không commit hoặc push Git.
```

Cốt lõi của bản sửa tối thiểu là:

```js
const discount = subtotal * (discountPercent / 100);
```

Đừng đổi `36` trong phép thử thành `-360` để có kết quả xanh. Việc đó chỉ sửa giá trị mong đợi, không sửa quy tắc nghiệp vụ.

## 6. Bước 4: kiểm chứng phép thử thành công

Vẫn ở thư mục gốc của bài tập, chạy lại lệnh vừa thất bại và đối chiếu các tệp với bản gốc:

**Bash:**

```bash
node --test work/cart.test.js > evidence/green.txt 2>&1
echo "green exit=$?"
cat evidence/green.txt
diff -u starter/cart.js work/cart.js
echo "implementation diff exit=$?"
diff -u starter/cart.test.js work/cart.test.js
echo "test diff exit=$?"
node --test starter/cart.test.js > evidence/original.txt 2>&1
echo "original exit=$?"
git hash-object --no-filters starter/cart.js starter/cart.test.js > evidence/starter-after.txt
cmp evidence/starter-before.txt evidence/starter-after.txt && echo 'original unchanged'
```

**Windows PowerShell:**

```powershell
node --test work/cart.test.js *> evidence/green.txt
"green exit=$LASTEXITCODE"
Get-Content evidence/green.txt
git --no-pager diff --no-index -- starter/cart.js work/cart.js
"implementation diff exit=$LASTEXITCODE"
git --no-pager diff --no-index -- starter/cart.test.js work/cart.test.js
"test diff exit=$LASTEXITCODE"
node --test starter/cart.test.js *> evidence/original.txt
"original exit=$LASTEXITCODE"
$after = Get-FileHash starter/cart.js, starter/cart.test.js -Algorithm SHA256
if (Compare-Object (Get-Content evidence/starter-before.txt) $after.Hash -SyncWindow 0) { throw "Original changed" }
"original unchanged"
```

Hai lộ trình đọc cùng một mã. Xanh phải là **3 đạt, mã thoát 0**; diff phần cài đặt chỉ đổi phép quy đổi phần trăm (mã 1 nghĩa là có khác biệt), diff kiểm thử không in gì và thoát 0. Mở `evidence/original.txt`: chạy lại bản gốc vẫn phải **2 đạt 1 lỗi, mã 1**, dấu vân tay của hai tệp gốc cũng phải giống lúc đầu. Chỉ thấy tệp tồn tại hay nhìn mã thoát mà không đọc khẳng định và khác biệt thì chưa tính là đạt.

**Phạm vi kiểm chứng:** tác giả chạy chuỗi trên bằng macOS/Bash, chưa chạy trên Windows. Người dùng Windows có thể chạy `.\verify-windows.ps1` ở thư mục gốc bài tập (cần PowerShell, Node và Git). Script áp thay đổi tham khảo trong một thư mục tạm mới và kiểm lần lượt đỏ, xanh, diff và dấu vân tay bản gốc; script thành công không có nghĩa bản sửa của bạn đã đạt, vẫn phải giữ ghi chép thủ công ở trên.

Bản ghi kiểm chứng tối thiểu cần có:

| Bằng chứng | Câu hỏi cần trả lời |
|---|---|
| Lệnh thất bại trước khi sửa | Lỗi ban đầu có tái hiện ổn định không? |
| Khẳng định kiểm thử thất bại | Phép thử có thực sự bao phủ lỗi này không? |
| Diff của mã | Thay đổi có chỉ tác động đến nguyên nhân gốc không? |
| Phép thử liên quan sau khi sửa | Hành vi cũ nay đã đúng chưa? |
| Phép thử phạm vi rộng hơn | Các chức năng lân cận có bị ảnh hưởng không? |

Thư mục thực hành này chỉ có một bộ phép thử. Trong dự án thực tế, còn phải chạy lint, kiểm tra kiểu và toàn bộ phép thử theo `AGENTS.md`.

## 7. Bước 5: xem xét bản sửa

```text
Xem xét bản sửa này mà không chỉnh sửa tệp. Liệt kê phát hiện trước, rồi kết luận:
- Bản sửa có thực sự quy đổi phần trăm, thay vì nới lỏng phép thử không;
- Có thay đổi chữ ký hàm hoặc logic không liên quan không;
- Giỏ hàng trống, không chiết khấu và chiết khấu 10% đều được bao phủ chưa;
- Những rủi ro nào về độ chính xác tiền tệ vẫn nằm ngoài phạm vi tình huống này.
```

Người xem xét cũng cần xác nhận không có phụ thuộc mới, log gỡ lỗi, định dạng lại toàn bộ tệp hoặc thao tác Git ngoài yêu cầu.

## 8. Thất bại và cách khắc phục

| Vấn đề | Cách xử lý |
|---|---|
| Phép thử ban đầu không thất bại | Kiểm tra xem bạn đã chạy `work/cart.test.js` chưa. Giữ lại các thay đổi và bắt đầu lại trong một thư mục bài tập riêng lấy từ bản gốc chưa sửa. |
| Đổi phép thử rồi mới có kết quả xanh | Đối chiếu mã kiểm thử với bản gốc, khôi phục các điều kiện kiểm tra trong bản sao và chỉ sửa `work/cart.js`. |
| Phép thử liên quan vẫn thất bại | So sánh các giá trị thất bại và kiểm tra vị trí đặt `/ 100` |
| Toàn bộ bộ phép thử xuất hiện lỗi mới | Quay lại phân tích nguyên nhân gốc, hành vi công khai và phạm vi thay đổi |
| Phép thử thất bại không ổn định | Ổn định môi trường kiểm thử trước; một lần chạy xanh không đủ làm bằng chứng |

## 9. Áp dụng bài thực hành vào kho lưu trữ thực tế

Thay các đường dẫn ví dụ bằng tệp của bạn, nhưng giữ nguyên cấu trúc bằng chứng:

```text
Mục tiêu: sửa [hành vi sai có thể quan sát được].
Lệnh tái hiện: [lệnh chính xác]; lỗi hiện tại xảy ra ổn định ở [khẳng định kiểm thử quan trọng].
Phạm vi: chỉ sửa [tệp triển khai] và các phép thử cần thiết; không tái cấu trúc hoặc nâng cấp phụ thuộc.
Nghiệm thu: phép thử từng thất bại nay thành công; phép thử biên mới thành công; [lệnh chạy toàn bộ] thành công; diff không có thay đổi không liên quan.
Quyền hạn: không được push, phát hành hoặc sửa dữ liệu sản xuất; nếu cần thêm quyền, hãy dừng lại và giải thích.
Trước tiên chỉ đọc để xác định nguyên nhân gốc và rủi ro; chờ tôi xác nhận kế hoạch rồi mới sửa.
```

## 10. Đúc kết thành quy trình

- Nếu loại lỗi này lặp lại, hãy thêm một quy ước vào `AGENTS.md`.
- Có thể tạo Skill `regression-guard` để bắt buộc ghi lại bằng chứng thất bại, thành công và kiểm thử hồi quy.
- Đưa các phép thử biên thường gặp vào CI, thay vì chỉ giữ chúng trong cuộc trò chuyện.

## 11. Các chương liên quan

- [Chẩn đoán trước khi sửa](/vi/cases/workflows/diagnose-before-fixing/)
- [Lộ trình học dành cho lập trình viên](/vi/guide/learning-paths/developer/)
- [Chạy kiểm thử](/vi/guide/quality/run-tests/)
- [Xem xét diff](/vi/guide/quality/review-diffs/)
- [Định nghĩa tiêu chí hoàn thành](/vi/prompts/define-done/)
