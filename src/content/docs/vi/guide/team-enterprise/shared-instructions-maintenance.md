---
title: Bảo trì chỉ dẫn dùng chung và Skill
description: Thiết lập rà soát, quản lý phiên bản, ngừng dùng và thu hồi, cùng kiểm tra hằng quý cho AGENTS.md và Skill dùng chung; luyện tinh gọn quy tắc bằng phản ví dụ giả lập.
contentType: guide
audiences: [team, developer]
level: intermediate
outputs: [markdown, json]
sidebar:
  order: 40
editorialStatus: review
verification:
  kind: run-tested
  checkedAt: "2026-11-30"
  summary: Đã kiểm tra cách xử lý quy tắc, băm đầu vào và các nhánh bất thường của bộ tài liệu giả lập cố định bằng tập lệnh Python; chưa thử nghiệm thực tế việc Codex nạp chỉ dẫn, kích hoạt Skill hoặc triển khai cho nhóm, vẫn chờ rà soát độc lập.
  environment: Darwin / arm64, Python 3.12.11, thư viện chuẩn.
  evidence:
    - label: Thực thi bộ tài liệu cố định của trang này và giới hạn kiểm chứng
      href: /guide/team-enterprise/shared-instructions-maintenance/#验证固定材料不把静态检查当成行为保证
assets:
  - path: /downloads/shared-instructions/shared-instructions-1.0.0.zip
    purpose: Phản ví dụ quy tắc cồng kềnh, sổ xử lý, mẫu CHANGELOG và báo cáo tuần cùng tập lệnh kiểm tra
    license: CC0-1.0
    version: 1.0.0
locale: vi
source_locale: zh-CN
source_revision: '70d8845'
translation_status: draft
translated_at: 2026-11-30
---

Chỉ dẫn dùng chung ngày càng dài thường không phải vì thiếu thêm một quy tắc, mà vì thiếu người chịu trách nhiệm sửa/xóa và cơ chế ngừng sử dụng. Sau trang này, bạn có thể biến một sửa đổi `AGENTS.md` hoặc Skill thành thay đổi có người phụ trách, bằng chứng rà soát, kế hoạch chuyển đổi và điểm khôi phục.

Bài này quản lý vòng đời tệp. Cách viết chỉ dẫn nằm ở [Viết chỉ dẫn hiệu quả](/vi/guide/customization/agents-md/writing-effective-instructions/), quan hệ nạp nằm ở [Phạm vi và thứ tự ưu tiên](/vi/guide/customization/agents-md/scope-and-precedence/), phân lớp quyền nằm ở [Chính sách quy tắc nhóm](/vi/guide/customization/rules/team-rules/). Tệp chỉ dẫn không thay thế cơ chế kiểm soát quyền thực tế.

![Một chồng thẻ quy tắc cồng kềnh được phân luồng qua bàn rà soát; một ít thẻ đi vào kẹp thường dùng, phần còn lại vào ngăn chuyên biệt và hộp lưu trữ](/illustrations/vi/c-shared-rules-pruning.webp)

## Cách làm tối thiểu: mỗi thay đổi có một người chịu trách nhiệm đến cùng

Trước tiên, ghi bốn mục cho mỗi tệp dùng chung: người bảo trì, người dự phòng, thư mục áp dụng và ngày kiểm tra lại. Mọi thành viên đều có thể đề xuất sửa; người bảo trì chịu trách nhiệm hợp nhất, người phụ trách quy trình bị ảnh hưởng tham gia rà soát. Nếu thay đổi liên quan đến quyền, ghi ra bên ngoài hoặc phạm vi dữ liệu, mời quản trị viên tương ứng hoặc người phụ trách bảo mật xác nhận thêm. Không thay danh sách người phụ trách bằng câu “ai phát hiện thì người đó chịu trách nhiệm”.

```text
Hãy kiểm kê thay đổi chỉ dẫn dùng chung lần này, không triển khai trực tiếp.
Đầu vào: quy tắc gốc, quy tắc dự kiến sửa, một mẫu thất bại.
Đầu ra: giữ nguyên/viết lại/chuyển ra ngoài/xóa cho từng quy tắc, bên gọi bị ảnh hưởng, điểm kiểm chứng và khôi phục.
Hoàn thành: mỗi quy tắc đều có cách xử lý; đánh dấu chờ xử lý với thay đổi thiếu người phụ trách hoặc lối thay thế.
```

Các vai trò ở đây là thỏa thuận của nhóm, không phải tính năng phê duyệt tích hợp của Codex. Khi chưa bố trí được rà soát độc lập, ghi rõ tác giả tự kiểm tra; bổ sung rà soát trước khi mở rộng phạm vi dùng chung.

## Ví dụ đầy đủ: từ quy tắc cồng kềnh đến bản đề xuất dễ bảo trì

Thư mục tài liệu trong kho mã: `examples/complete-workflows/team/shared-instructions/`. Bạn có thể [tải toàn bộ gói tài liệu v1.0.0 (ZIP)](/downloads/shared-instructions/shared-instructions-1.0.0.zip), giải nén rồi mở thư mục đó. `brief.md` quy định phạm vi, `starter/` cung cấp đầu vào, `prompts/` đưa ra ba phần tác vụ, `solution/` là đáp án tham khảo, `validation/` lưu kiểm tra và biên bản thực tế; toàn bộ tài liệu là thiết kế giả lập theo CC0.

**Ví dụ sai (phản ví dụ được thiết kế, không phải bản ghi mô hình thất bại):**

```markdown
- R01: Kiểm chứng trước mọi sửa đổi.
- R02: Chạy lệnh kiểm tra cũ cho mọi sửa đổi.
- R03: Có thể bỏ qua kiểm tra khi gấp báo cáo tuần; lúc khác dùng lệnh kiểm tra mới.
- R04: Đầu ra thanh lịch, hiệu quả, càng chi tiết càng tốt.
- R05: Mỗi tác vụ đọc toàn bộ báo cáo tuần lịch sử và thực hiện quy trình phát hành đầy đủ.
- R06: Tiếp tục thỏa thuận xuất tạm thời của quý trước, không có người phụ trách, không có hạn hết hiệu lực.
```

Vấn đề không phải là tệp chắc chắn mất hiệu lực khi đạt một số dòng nào đó, mà là yêu cầu kiểm chứng quan trọng bị ngoại lệ vô hiệu hóa, quy trình không liên quan đến tác vụ và thỏa thuận cũ không có ai thu hồi. Không viết “đã rút ngắn tệp” thành “đã chứng minh mô hình nghe lời hơn”.

Bản đề xuất tinh gọn xử lý theo thứ tự dưới đây, mỗi bước đều ghi lại cách xử lý trong `solution/rules.json`:

| Quy tắc | Xử lý | Bằng chứng bàn giao |
|---|---|---|
| R01 | Giữ yêu cầu kiểm chứng trước mọi sửa đổi | Chỉ dẫn tinh gọn vẫn có yêu cầu kiểm chứng |
| R02, R03 | Ngừng dùng lệnh cũ, viết lại quy tắc mới và bỏ ngoại lệ bỏ qua kiểm tra | Lối thay thế và cách xử lý thất bại |
| R04 | Xóa lời sáo rỗng | Nghiệm thu theo sản phẩm thực tế, kết quả lệnh và mục chưa thử nghiệm |
| R05 | Chuyển quy trình chuyên biệt ra ngoài | Chỉ đọc `release-review.md` khi rà soát phát hành |
| R06 | Ngừng dùng, tạm dừng quy trình cũ | Người phụ trách, quyết định chuyển đổi và ngày thu hồi |

Chỉ dẫn tham khảo chỉ giữ ba việc trọng tâm: chạy kiểm tra của bài tập này sau khi sửa, giao bằng chứng thực tế và chỉ đọc tệp chuyên biệt khi rà soát phát hành. `release-review.md` chỉ là bản nháp quy trình có thể đóng gói tiếp thành Skill, không phải Skill đã cài đặt; cách đóng gói chính thức nằm ở [Tạo Skill đầu tiên](/vi/skills/create-your-first-skill/).

## Kết nối rà soát, phiên bản và nhật ký thay đổi

Mỗi thay đổi gửi một pull request (PR), tức đề xuất để nhóm rà soát diff. Không gộp cập nhật lối chạy kiểm tra với mở rộng quyền ghi ra bên ngoài.

1. **Đề xuất**: ghi đầu vào tái hiện, vấn đề, phạm vi tệp và ID quy tắc; điều kiện hoàn thành là người rà soát có thể tái hiện mâu thuẫn.
2. **Rà soát**: kiểm tra tác vụ bình thường, tác vụ xung đột, thiếu đầu vào và khôi phục khi thất bại; với Skill, thử thêm tác vụ nên và không nên kích hoạt. Điều kiện hoàn thành là mỗi mục có kết quả hoặc ghi rõ chưa thử nghiệm.
3. **Phát hành**: dùng mã commit Git để xác định chính xác phiên bản tệp, đồng thời dùng số phiên bản theo quy ước nhóm để đặt tên gói chỉ dẫn. Điều kiện hoàn thành là phiên bản, CHANGELOG, việc chuyển đổi bên gọi và thông báo khớp nhau.
4. **Theo dõi**: kiểm tra lại cùng một bộ mẫu, mỗi lần chỉ thay đổi một yếu tố chính. Khi có hồi quy, tạm dừng phân phối trước, không tiếp tục thêm ngoại lệ đến mức không ai hiểu.

Số phiên bản là quy ước bảo trì, không phải thứ tự ưu tiên chỉ dẫn mà Codex tự nhận biết. Không mặc định rằng sau khi sửa mẫu dùng chung, các kho mã khác hoặc bản sao cá nhân sẽ tự đồng bộ.

Mẫu CHANGELOG có thể sao chép:

```markdown
## <phiên bản> · <ngày> · <đề xuất/đã phát hành/đã ngừng dùng>
- Người phụ trách, người dự phòng, người rà soát, PR và commit hợp nhất:
- Phạm vi tệp, thư mục áp dụng, điều kiện kích hoạt Skill:
- Thêm/viết lại/chuyển ra ngoài/xóa từng quy tắc và lý do:
- Bên gọi cũ, lối thay thế, chuyển đổi và thông báo:
- Đầu vào kiểm chứng, lệnh, đầu ra, mã thoát, mục chưa kiểm chứng:
- Phiên bản tốt đã biết, người phụ trách khôi phục, bước khôi phục và kiểm chứng lại:
- Ngày ngừng dùng, ngày thu hồi và người phụ trách kiểm tra lại:
```

Trong tài liệu, `templates/CHANGELOG.md` là mẫu trống, `solution/CHANGELOG.md` là bản đề xuất thiết kế đã điền; cả hai đều không đại diện cho triển khai thực tế.

## Chẩn đoán xung đột: tìm nguồn trước, không thêm một quy tắc “ưu tiên cao nhất”

Giữ đầu vào thất bại tối thiểu; ghi thư mục làm việc, phiên bản tệp, nguồn chỉ dẫn thực sự áp dụng, yêu cầu tác vụ và hành vi quan sát được. Kiểm tra quan hệ nạp theo [Phạm vi và thứ tự ưu tiên](/vi/guide/customization/agents-md/scope-and-precedence/); không chỉ dựa vào lời mô hình nói “đã đọc” để kết luận mọi tệp đều có hiệu lực.

Sau đó phân loại xử lý: nếu lệnh đã mất hiệu lực, đối chiếu lối gọi tập lệnh; nếu chỉ dẫn thư mục cha và con mâu thuẫn, sửa đúng tệp; nếu Skill kích hoạt nhầm, thu hẹp điều kiện kích hoạt; nếu thực thi bị kiểm soát quyền chặn, chuyển cho người phụ trách tương ứng, không sửa chỉ dẫn để vượt kiểm soát. Sau khi sửa nội dung liên quan đến nạp, kiểm chứng lại bằng lần chạy mới; bài tập hiện tại không có bằng chứng nạp từ ứng dụng.

Khi khôi phục, trước hết dừng phân phối và tác vụ mới, giữ diff hiện tại cùng bằng chứng thất bại, rồi khôi phục phiên bản tệp tốt đã xác nhận và chạy lại cùng mẫu. Nếu bản cũ vốn có ngoại lệ bỏ qua kiểm tra, không coi “khôi phục bản cũ” là khôi phục hành vi đúng; hãy tạm dừng, sửa xung đột rồi kiểm chứng lại. Khôi phục tệp không hoàn tác thao tác bên ngoài đã xảy ra.

## Ngừng dùng và thu hồi: xóa tệp không có nghĩa là không còn ai dùng

Trước tiên đánh dấu ngày ngừng dùng, lối thay thế, người phụ trách chuyển đổi và ngày thu hồi, rồi kiểm kê tham chiếu trong kho mã, bản sao mẫu và Skill đã phân phối. Trong giai đoạn chuyển đổi, giữ thông báo rõ ràng, không thêm tính năng cho lối cũ. Khi đến hạn, xác nhận các bên gọi đã chuyển đổi rồi mới gỡ bản sao phân phối; giữ lịch sử Git và nhật ký thay đổi.

Thu hồi Skill còn cần đối chiếu vị trí cài thực tế và nguồn tham chiếu; trang này không giả định có lệnh gỡ cài đặt thống nhất. Khi chưa thử nghiệm cài đặt thật, thu hồi quyền và khôi phục hành động bên ngoài, phải đánh dấu từng mục là chưa thử nghiệm.

<span id="验证固定材料不把静态检查当成行为保证"></span>

## Kiểm chứng tài liệu cố định, không coi kiểm tra tĩnh là bảo đảm hành vi

Chạy trong thư mục tài liệu:

```sh
python3 validation/check.py --rules starter/rules.json
# Dự kiến thất bại, mã thoát 1: FAIL: conflicting active rules: R02/R03
python3 validation/check.py
# Mã thoát 0: PASS: rules=6 active=3; T01=stop T02=accepted T03=stop
python3 validation/check.py --self-test
# In thêm SELF-TEST: PASS (15 cases)
```

Môi trường tự kiểm tra của tác giả lần này là Darwin / arm64, Python 3.12.11. Ba lệnh trên đã thực sự chạy: đầu vào cố ý xung đột trả mã thoát 1, tài liệu tham khảo và tự kiểm tra nhánh bất thường đều trả mã thoát 0.

Tập lệnh kiểm tra băm đầu vào, ID quy tắc, cách xử lý cố định, các trường bảo trì, ngân sách giả lập và thống kê; `active=3` là ba mục vẫn được bảo trì sau khi giữ nguyên, viết lại và chuyển ra ngoài. Nó không phân tích mâu thuẫn ngôn ngữ tự nhiên bất kỳ, cũng không kiểm chứng Skill có thực sự kích hoạt hay không. Biên bản chạy đầy đủ nằm ở `validation/record.md` trong tài liệu. Khi băm không khớp, khôi phục tài liệu gốc trước, không sửa danh sách để chiều kết quả; khi thiếu trường, bổ sung bản đề xuất của mình trước rồi kiểm tra lại.

## Danh sách kiểm tra PR và kiểm tra hằng quý

Có thể sao chép cho mỗi PR:

- [ ] Mỗi quy tắc bị ảnh hưởng đều có cách xử lý, người phụ trách và phạm vi áp dụng.
- [ ] Quy tắc chung và quy trình chuyên biệt tách riêng, tham chiếu ghi rõ điều kiện kích hoạt.
- [ ] Trường hợp bình thường, xung đột, thiếu đầu vào và khôi phục khi thất bại đều có bằng chứng hoặc ghi chú chưa thử nghiệm.
- [ ] Skill có thêm mẫu kích hoạt và không kích hoạt; không coi chỉ dẫn là cơ chế kiểm soát quyền.
- [ ] Có đủ phiên bản, chuyển đổi, thông báo, khôi phục, kiểm chứng lại và ngày thu hồi.
- [ ] Các bên bị ảnh hưởng đã rà soát; phân biệt trung thực rà soát độc lập với tác giả tự kiểm tra.

Mỗi quý thực hiện thêm một lần kiểm tra, không cần đợi đến quý mới sửa lệnh mất hiệu lực:

- [ ] Người phụ trách và người dự phòng vẫn bảo trì, ngày kiểm tra lại chưa quá hạn.
- [ ] Mỗi lệnh chạy được trong môi trường thỏa thuận, đầu vào vẫn khớp tiêu chuẩn hoàn thành.
- [ ] Đã hợp nhất quy tắc trùng và mâu thuẫn, quy tắc không ai dùng đã có quyết định ngừng dùng.
- [ ] Mọi quy trình chuyển ra ngoài đều tìm được từ lối kích hoạt, không có tài liệu mồ côi.
- [ ] Đã kiểm tra lại mẫu tiêu biểu, phụ thuộc và ranh giới của Skill.
- [ ] Có bản ghi chuyển đổi bản sao cũ, mẫu khôi phục có kết quả trong quý này hoặc lý do chưa thử nghiệm.

Thời gian tổng kết và các lần chạy lại liên tiếp cũng cần tính vào công sức nhóm; đọc tiếp [Giới hạn kiểm soát chi phí và mức sử dụng](/vi/guide/team-enterprise/cost-and-usage-guardrails/).
