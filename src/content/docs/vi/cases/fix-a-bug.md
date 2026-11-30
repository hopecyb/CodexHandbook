---
title: "Sửa Bug: bắt đầu từ đâu"
description: "Chọn điểm vào để chẩn đoán, tái hiện hoặc rà soát trước khi hợp nhất; tình huống sửa lỗi đầy đủ được duy trì tập trung tại trang sửa Bug có kiểm chứng."
contentType: case
editorialStatus: review
verification:
  kind: editorial
  checkedAt: "2026-11-30"
  summary: "Đã thu gọn thành trang điều hướng và đối chiếu đường dẫn tới tình huống chuẩn; trang này không duy trì thêm tài liệu chạy được hoặc tuyên bố đã kiểm chứng lại tình huống chuẩn."
locale: vi
source_locale: zh-CN
source_revision: '677624e'
translation_status: draft
translated_at: 2026-11-30
---

Đây là trang dẫn nhập ngắn. **Tình huống đầy đủ chính thức nằm ở [Sửa Bug có kiểm chứng](/vi/cases/use-cases/software-development/fix-a-bug-with-verification/)**: đề bài, mã khởi đầu, prompt theo từng giai đoạn, kiểm thử đỏ/xanh và khôi phục khi thất bại đều được duy trì tập trung tại đó. Trang này không lặp lại các bước và số liệu kiểm thử.

## Chọn điểm vào theo trạng thái hiện tại

| Tình trạng hiện tại của bạn | Bước tiếp theo |
|---|---|
| Chỉ biết “kết quả sai”, chưa tái hiện ổn định | [Chẩn đoán trước khi sửa](/vi/cases/workflows/diagnose-before-fixing/) |
| Đã tái hiện được, chuẩn bị định vị và sửa lỗi | [Sửa Bug có kiểm chứng: tình huống đầy đủ chính thức](/vi/cases/use-cases/software-development/fix-a-bug-with-verification/) |
| Chưa quen mô-đun liên quan | [Hiểu cơ sở mã](/vi/cases/understand-a-codebase/) |
| Kiểm thử thỉnh thoảng thất bại, kết quả không ổn định | [Chạy kiểm thử](/vi/guide/quality/run-tests/) |
| Đã sửa xong, chuẩn bị hợp nhất | [Rà soát PR](/vi/cases/review-a-pr/) |

Khi vào tình huống đầy đủ, hãy giữ nguyên bản gốc, tái hiện thất bại, thực hiện sửa đổi tối thiểu rồi kiểm chứng việc khôi phục trong cùng một bản sao làm việc. Nếu chưa tái hiện được trạng thái đỏ, hãy đối chiếu đầu vào và kiểm thử trước; đừng coi một lần xanh là bằng chứng đã sửa lỗi.
