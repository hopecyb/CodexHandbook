---
caseCategory: team
directoryOrder: 115
contentType: case
casePreparation: repository
audiences: [developer]
level: intermediate
estimatedMinutes: 40
outputs: [code, tests, markdown]
title: "Phối hợp nhiều Agent: luyện chia việc và tổng hợp bằng ba tệp"
description: "Dùng dự án nhãn giả lập để luyện ranh giới tệp độc lập, nghiệm thu từng phần, kiểm tra tích hợp và khôi phục xung đột."
editorialStatus: review
verification:
  kind: run-tested
  checkedAt: "2026-11-30"
  summary: "Tác giả đã chạy mẫu cố định, ban đầu 4 thất bại, sửa theo tham khảo 4 đạt, khôi phục bằng bản vá ngược 4 thất bại; xung đột bản vá cùng tệp bị từ chối, sau khôi phục 4 đạt. Chưa thử nghiệm phân công song song cho mô hình."
  environment: "macOS, Node.js v22.16.0, Python 3.12.11, Git 2.54.0; không có phụ thuộc bên thứ ba."
  evidence:
    - label: Xem mã bài tập và biên bản chạy thực tế
      href: https://github.com/hopecyb/CodexHandbook/tree/main/examples/complete-workflows/developer/multi-agent-split
assets:
  - path: /downloads/multi-agent-split/multi-agent-split-1.0.0.zip
    purpose: Dự án giả lập với ranh giới ba tệp, mẫu chia việc, mẫu xung đột và tập lệnh khôi phục
    license: CC0-1.0
    version: 1.0.0
locale: vi
source_locale: zh-CN
source_revision: '65444d2'
translation_status: draft
translated_at: 2026-11-30
---

Ba người thực hiện đều nói “xong” không có nghĩa là kết hợp lại sẽ dùng được. Bài này dùng dự án nhãn giả lập gồm ba tệp để luyện chia tác vụ thành các thay đổi không ghi đè nhau, rồi tổng hợp theo cùng một thỏa thuận nghiệm thu.

Sau khi đọc, bạn có thể lập bảng chia việc kèm ranh giới tệp và lệnh nghiệm thu, đồng thời xử lý xung đột khi hai Agent sửa cùng một dòng. Thời gian 30–45 phút là ước tính biên tập; bạn cần biết sao chép tệp, chạy Node.js và Python. Một người có thể mô phỏng lần lượt trước, không phụ thuộc tính năng tự phân công của một ứng dụng cụ thể.

![Các bộ phận trên ba làn làm việc độc lập được kiểm tra riêng rồi đưa tới cùng một bàn lắp ráp](/illustrations/vi/a2-parallel-lanes.webp)

## Hoàn thành một tác vụ tối thiểu trước

[Tải toàn bộ gói bài tập v1.0.0 (ZIP)](/downloads/multi-agent-split/multi-agent-split-1.0.0.zip), hoặc lấy toàn bộ tài liệu từ [thư mục bài tập](https://github.com/hopecyb/CodexHandbook/tree/main/examples/complete-workflows/developer/multi-agent-split), chạy các lệnh Bash sau trong thư mục đó. Nếu đã có `work/`, hãy giữ biên bản cũ và lấy bản bài tập khác, không ghi đè sản phẩm đã có.

```sh
test ! -e work && cp -R starter work
cp validation/*.test.mjs work/
node --test work/normalize.test.mjs
```

Lệnh cuối **dự kiến thất bại** ở điểm khởi đầu. Trước tiên để một người chỉ sửa `work/normalize.mjs`; khi cùng kiểm thử đó đạt, mới luyện chia việc cho ba người. Đừng lấy trạng thái xanh của đáp án tham khảo làm bằng chứng mình đã hoàn thành.

## Tác vụ đầy đủ: cố định giao diện rồi mới chạy song song

Dự án làm sạch `[' B ', 'a', 'b', ' ']` thành `['b', 'a', 'b']`, rồi đếm, sắp xếp và xuất hai dòng `a: 1`, `b: 2`. Phải giữ phần tử trùng, nếu không số đếm sẽ thiếu một lần. Đầu vào chỉ gồm chữ cái ASCII và dấu cách, không xử lý dữ liệu sản xuất.

Tài liệu gồm `brief.md`, `starter/`, `prompts/`, `solution/`, `failures/` và `validation/`, tất cả theo CC0. Cùng đọc brief trước, cố định giao diện “mảng → đối tượng đếm → chuỗi”, rồi mới bắt đầu sửa.

| Người phụ trách | Tệp duy nhất được ghi | Lệnh nghiệm thu độc lập (thư mục gốc bài tập) | Kỳ vọng |
|---|---|---|---|
| A | `work/normalize.mjs` | `node --test work/normalize.test.mjs` | Bỏ phần tử rỗng, chuyển chữ thường, giữ trùng; 1 đạt |
| B | `work/summarize.mjs` | `node --test work/summarize.test.mjs` | Cộng dồn số lần; 1 đạt |
| C | `work/format.mjs` | `node --test work/format.test.mjs` | Sắp xếp và xuất; 1 đạt |
| Người tổng hợp | Nhận từng tệp bàn giao ở trên | `node --test work/*.test.mjs` | Cả 3 kiểm thử mô-đun và 1 kiểm thử tích hợp đều đạt |

Mẫu nằm ở `prompts/split-template.md`. Khi áp dụng vào tác vụ thật, hãy điền mốc cơ sở chung, phụ thuộc chỉ đọc, điều kiện chặn và nghiệm thu, không dùng ranh giới chung chung như “phụ trách backend”. Người tổng hợp sao chép kiểm thử từ trước; cả ba người thực hiện đều không sửa kiểm thử.

### Tác vụ con A: làm sạch

```text
Đọc brief.md và validation/normalize.test.mjs, không xem solution.
Chỉ sửa work/normalize.mjs: bỏ dấu cách đầu cuối, chuyển chữ thường, bỏ phần tử rỗng, giữ trùng.
Giữ giao diện, chỉ đọc tệp khác, không sửa kiểm thử, thêm phụ thuộc, commit hoặc push.
Chạy node --test work/normalize.test.mjs.
Bàn giao diff của tệp, đầu ra và mã thoát thực tế, mục chưa kiểm chứng; tạm dừng và báo cáo khi xung đột ranh giới.
```

### Tác vụ con B: đếm

```text
Đọc brief.md và validation/summarize.test.mjs, không xem solution.
Chỉ sửa work/summarize.mjs: cộng dồn nhãn trùng, mảng rỗng trả về đối tượng rỗng.
Giữ giao diện, chỉ đọc tệp khác, không sửa kiểm thử, thêm phụ thuộc, commit hoặc push.
Chạy node --test work/summarize.test.mjs.
Bàn giao diff của tệp, đầu ra và mã thoát thực tế, mục chưa kiểm chứng; tạm dừng và báo cáo khi xung đột giao diện.
```

### Tác vụ con C: định dạng

```text
Đọc brief.md và validation/format.test.mjs, không xem solution.
Chỉ sửa work/format.mjs: xuất tag: count theo nhãn ASCII tăng dần, nối bằng ký tự xuống dòng.
Đối tượng rỗng xuất chuỗi rỗng; giữ giao diện, chỉ đọc tệp khác, không sửa kiểm thử, thêm phụ thuộc, commit hoặc push.
Chạy node --test work/format.test.mjs.
Bàn giao diff của tệp, đầu ra và mã thoát thực tế, mục chưa kiểm chứng; tạm dừng và báo cáo khi xung đột ranh giới.
```

Có thể sao chép riêng ba prompt trong gói. Nếu cần đổi giao diện, người tổng hợp dừng các tác vụ liên quan, cập nhật thỏa thuận chung rồi phân công lại; không để mỗi người tự tương thích một giao diện riêng.

## Danh sách kiểm tra trước khi hợp nhất

- [ ] Mỗi phần bàn giao dựa trên cùng băm bản gốc và chỉ chứa tệp của mình.
- [ ] Giao diện ba mô-đun và ngữ nghĩa phần tử trùng không đổi.
- [ ] Có đủ lệnh, đầu ra thực tế và mục chưa kiểm chứng của từng bên.
- [ ] Bản tổng hợp nhận từng tệp, không thay cả thư mục ghi đè công việc người khác.
- [ ] Chạy đủ 4 kiểm thử trong bản tổng hợp; không ghép ba trạng thái xanh độc lập thành một kết luận.
- [ ] Đọc diff thủ công, không có xóa/sửa kiểm thử, phụ thuộc bổ sung hoặc định dạng ngoài phạm vi.

## Mẫu thất bại: hai Agent sửa cùng một tệp

**Phản ví dụ được thiết kế, không phải hội thoại mô hình thật.** `failures/agent-a.patch` giữ phần tử trùng; `agent-b.patch` thêm loại trùng trên cùng một dòng. Cả hai đều nghĩ mình đã hoàn thành “làm sạch”, nhưng B phá vỡ thỏa thuận đếm.

Tập lệnh của tác giả thực sự áp dụng A vào bản sao tạm trước, rồi chạy `git apply --check` kiểm tra B và nhận mã thoát 1; B áp dụng được trên mốc cơ sở ban đầu, chứng tỏ thất bại do mốc cơ sở bàn giao đã thay đổi. Hợp nhất được văn bản cũng không có nghĩa ngữ nghĩa nghiệp vụ đúng.

Các bước khôi phục:

1. Tạm dừng ghi cùng tệp, lưu hai bản vá và đầu ra thất bại.
2. Đối chiếu brief để xác nhận phải giữ phần tử trùng, chỉ định A độc quyền tệp này.
3. Từ bản sao khởi đầu mới, nhận A cùng kết quả đếm và định dạng vốn do B/C phụ trách; từ chối bản vá loại trùng.
4. Chạy kiểm thử tích hợp, xác nhận số đếm của `b` vẫn là 2; ghi lại lựa chọn rồi mới tiếp tục tổng hợp.

Prompt sai “cùng tối ưu thư mục này, ai xong trước thì ghi đè” có thể đổi thành: “Mỗi người chỉ có một tệp được ghi; chuyển xung đột giao diện chung cho người tổng hợp, không tự ghi đè.”

## Kiểm chứng và khôi phục khi thất bại

Chạy tại thư mục gốc bài tập:

```sh
python3 validation/check.py
```

Kết quả chạy thực tế: ban đầu 4 thất bại → sau sửa 4 đạt → hoàn tác ở bản sao khác 4 thất bại; kiểm tra xung đột thoát 1 → khôi phục theo ngữ nghĩa đã chọn 4 đạt. Bản thân tập lệnh thoát 0, dòng cuối là `result: PASS; starter hashes unchanged; rollback restored baseline`.

Biên bản ở `VERIFICATION.txt` và `validation/run-output.json`, băm bản gốc ở `validation/input-manifest.json`. Đây là tự kiểm tra mẫu cố định, không chứng minh ba mô hình thực sự làm song song và không kiểm tra `work/` của bạn; sản phẩm của bạn vẫn cần chạy các kiểm thử mô-đun và tích hợp ở trên.

Nếu kiểm thử đơn vị xanh mà tích hợp đỏ, hãy đối chiếu giao diện và ngữ nghĩa phần tử trùng; nếu kiểm tra bản vá thất bại, đối chiếu mốc cơ sở chung, không ép áp dụng; nếu không tìm thấy kiểm thử, xác nhận thư mục hiện tại và đường dẫn sao chép. Khi khôi phục, giữ công việc đã có, làm lại trên bản sao mới, không sửa kiểm thử để xóa thất bại.

Đọc [hướng dẫn Subagent](/vi/guide/agent-work/subagents/) về điểm vào phân công và khái niệm; đọc [quy trình phối hợp nhiều Agent](/vi/cases/workflows/multi-agent-coordination/) để biến cách chia việc này thành quy trình lâu dài. Trang này chỉ phụ trách bàn giao và nghiệm thu cho bài tập lần này.
