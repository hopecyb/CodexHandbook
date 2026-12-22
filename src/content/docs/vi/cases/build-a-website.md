---
caseCategory: creation
directoryOrder: 40
title: 'Xây dựng website: từ tài liệu sự kiện đến trang có thể xem thử'
description: Tải yêu cầu, trang khởi đầu và kết quả tham khảo để luyện bố cục đáp ứng, thao tác bàn phím và sửa lỗi nút có thể tái hiện.
contentType: case
audiences: [creator, developer]
level: beginner
outputs: [html, markdown]
editorialStatus: review
verification:
  kind: run-tested
  checkedAt: "2026-11-30"
  environment: "Trang tham chiếu gốc: Python 3.12.11 / Darwin arm64, trình duyệt tích hợp của Codex, màn hình máy tính và màn hẹp; bài tập bàn phím: Playwright 1.62.1 / Chromium 153.0.8010.12, 1280 × 720."
  summary: "Trang tham chiếu gốc và lỗi liên kết được kiểm tra vào tháng 9; bài tập bàn phím bổ sung tháng 11 được đo trước và sau khi sửa bằng cùng chuỗi phím. Điều này không thể hiện khả năng tương thích đa trình duyệt, tuân thủ trợ năng hay việc người đọc đã hoàn thành."
  evidence:
    - label: "Rà soát trên trình duyệt và các chỉnh sửa hiển thị thực tế"
      href: /downloads/reading-event/validation/browser-review.md
    - label: "Nhật ký lỗi liên kết và khắc phục"
      href: /downloads/reading-event/validation/recovery.json
    - label: "Ghi chép từng phím về lỗi bàn phím và sau khi sửa"
      href: /downloads/keyboard-event/validation/record.md
assets:
  - path: /downloads/reading-event/reading-event-1.0.0.zip
    purpose: "Yêu cầu cố định, dữ kiện giả định, HTML khởi đầu, trang tham chiếu, mẫu lỗi, mẫu nghiệm thu và script kiểm chứng"
    license: CC0-1.0
    version: 1.0.0
  - path: /downloads/keyboard-event/keyboard-event-1.0.0.zip
    purpose: "Trang lỗi bàn phím, trang đã sửa, phiếu nghiệm thu và vết tiêu điểm trình duyệt của cùng sự kiện giả định"
    license: CC0-1.0
    version: 1.0.0
locale: vi
source_locale: zh-CN
translation_status: draft
translated_at: '2026-12-22'
source_revision: '9931f4a'
---

Biến tài liệu sự kiện thành website một trang có thể mở trong trình duyệt. Sản phẩm gồm trang tĩnh trên máy và biên bản nghiệm thu. Sự kiện và địa điểm đều hư cấu; cách đăng ký chưa được quyết định.

[Tải toàn bộ gói bài tập](/downloads/reading-event/reading-event-1.0.0.zip) · [Mở sản phẩm tham khảo](/downloads/reading-event/solution/index.html) · [Đọc giới thiệu tài liệu](/downloads/reading-event/README.md)

## Mục tiêu và chuẩn bị

Trang cần có giới thiệu sự kiện, thời gian, địa điểm, số chỗ, chi phí, vật dụng cần mang và thông tin chờ xác nhận. Nút chính chỉ dẫn đến phần hướng dẫn tham gia trên cùng trang, không được ngụ ý đã có thể đăng ký.

Sau khi giải nén, sao chép `starter` thành thư mục `work` mới và chỉ cho mô hình sửa `work/index.html`. Dùng `facts.md`, `brief.md` và `prompt.md` ở thư mục gốc của gói làm đầu vào chỉ đọc. Chỉ xem `solution` sau khi hoàn thành. Có thể mở HTML trực tiếp trong trình duyệt mà không cần cài phụ thuộc frontend.

Nếu dùng máy chủ cục bộ, làm theo lệnh Python tùy chọn trong README. Nếu cổng đã bị chiếm, chọn cổng còn trống; không dừng dịch vụ không rõ nguồn gốc.

## Giao nhiệm vụ

```text
Dựa vào facts.md và brief.md, hoàn thiện index.html hiện tại thành trang web một
trang cho buổi gặp mặt đọc sách. Chỉ sửa index.html, dùng HTML và CSS nội tuyến;
không thêm phụ thuộc, truy cập mạng, triển khai hay gửi dữ liệu. Giữ cách đăng ký
ở trạng thái chờ xác nhận; nút chính chỉ nhảy đến phần hướng dẫn tham gia trên
trang này. Khi xong, kiểm tra màn hình máy tính, màn hình hẹp 375px, tiêu điểm
bàn phím và liên kết nội trang. Liệt kê các kiểm tra đã thực hiện và phần chưa
hoàn tất; không ghi đạt cho những kiểm tra chưa chạy.
```

[Bản tham khảo bố cục](/downloads/reading-event/wireframe.md) mô tả thứ tự đọc với hai cột trên máy tính và một cột trên điện thoại. Màu sắc và trang trí có thể khác, nhưng dữ kiện sự kiện, mục chưa rõ và tiêu chí nghiệm thu phải giữ nguyên.

## Kiểm tra sản phẩm

| Hạng mục | Tiêu chí nghiệm thu |
|---|---|
| Dữ kiện | Ngày 17/10/2026, 14:00–15:30, phòng đọc hư cấu, 18 người, miễn phí và tự nguyện mang sách đều khớp tài liệu |
| Chưa rõ | Cách đăng ký vẫn chờ xác nhận; không bịa mã QR, số điện thoại hay liên kết |
| Điện thoại | Đọc được ở độ rộng 375px, không tràn ngang |
| Tương tác | Tab đến được nút chính, tiêu điểm nhìn thấy được; Enter hoặc nhấp chuột đến hướng dẫn tham gia |
| Phạm vi | Chỉ thay đổi `work/index.html`; không thêm phụ thuộc, biểu mẫu thu thập dữ liệu hay xuất bản ra ngoài |

Sao chép [mẫu nghiệm thu](/downloads/reading-event/review-template.md) ra ngoài thư mục làm việc rồi điền kết quả của chính bạn. Trang tham khảo do tác giả viết; biên bản của tác giả không thay thế việc nghiệm thu sản phẩm mô hình tạo trong lần này.

## Làm theo một lần sửa nút bị lỗi

Trong gói, nút ở `fixtures/broken.html` trỏ sai đến `#signup`, trong khi mục thật là `#participation`. Trang trông hoàn chỉnh nhưng nút không đến đúng nơi.

Có thể chạy:

```sh
python3 validation/reproduce.py
```

Chương trình tái hiện kiểm tra trang lỗi trong thư mục tạm, thoát mã 1 và báo `missing-fragment`. Sau đó chương trình chỉ thay `href`, kiểm tra lại và thoát mã 0. Tệp fixture gốc không đổi. [Nhật ký đã lưu](/downloads/reading-event/validation/recovery.json) chứa kết quả cả hai lần.

Đừng “sửa” bằng cách xóa nút hoặc bỏ qua kiểm tra. Chỉ sửa liên kết đích rồi nhấp thật để đối chiếu. Tập lệnh kiểm tra liên kết không hiểu thiết kế, dữ kiện hay trải nghiệm bàn phím; vẫn phải kiểm tra riêng.

<span id="keyboard-event"></span>

## Nghiệm thu trang sự kiện mà không dùng chuột

Lần này địa chỉ liên kết đúng, nhưng người chỉ dùng bàn phím có đến được không? [Tải gói bài tập nghiệm thu bàn phím](/downloads/keyboard-event/keyboard-event-1.0.0.zip). Gói dùng lại buổi chia sẻ giả định đó với một lỗi khác; không cần sửa trang ở mục trước, và cũng không có cổng đăng ký thật. Tài liệu viết bằng tiếng Trung giản thể.

<figure class="workshop-illustration">
  <img src="/illustrations/en/keyboard-event.webp" srcset="/illustrations/en/keyboard-event-560.webp 560w, /illustrations/en/keyboard-event.webp 960w" sizes="(max-width: 42rem) calc(100vw - 3rem), 38rem" width="960" height="540" alt="Phím Tab trên bàn phím nối với trang sự kiện, khung tiêu điểm bao quanh một liên kết trên trang." loading="lazy" decoding="async">
  <figcaption>Nhìn khung tiêu điểm rồi mới bấm phím tiếp theo. Hình minh họa không phải ảnh chụp thực tế; vị trí cụ thể theo trang luyện tập.</figcaption>
</figure>

**Trước hết hãy làm khách truy cập.** Sao chép `starter/` thành `work/` và lưu riêng một bản [phiếu nghiệm thu](/downloads/keyboard-event/review.md). Mở `work/index.html` trong một tab mới của trình duyệt máy tính, bắt đầu từ địa chỉ không có đoạn `#`. Không dùng chuột từ đầu đến cuối; hãy nhìn khung tiêu điểm, đường viền cho biết phím tiếp theo sẽ tác động vào đâu.

| Bấm liên tiếp | Nếu bình thường thì bạn phải thấy gì? |
|---|---|
| `Tab` → `Tab` | “跳到主要内容” (chuyển đến nội dung chính) hiện ra trước; lần thứ hai khung tiêu điểm phải ở “查看参与说明” (xem hướng dẫn tham gia). |
| `Shift+Tab` → `Tab` | Lùi được về liên kết bỏ qua rồi tiến lại liên kết chính, không bị nhảy cóc, không bị kẹt. |
| `Enter` | Tiêu điểm chuyển đến khối “参与说明”, địa chỉ kết thúc bằng `#participation`; ở đây vẫn ghi cách đăng ký chưa xác định. |
| `Tab` → `Enter` | Khung chuyển đến “回到活动标题” (về tiêu đề sự kiện); kích hoạt xong, tiêu điểm về tiêu đề và địa chỉ kết thúc bằng `#event-title`. |

Ở trang lỗi, **lần Tab thứ hai nhảy qua liên kết chính** và rơi xuống “回到活动标题” phía dưới. Ghi lại phím đầu tiên bị lệch và vị trí thực tế, rồi giao cho Codex; chỉ nói “nút bị hỏng” có thể khiến nó đi sửa một địa chỉ vốn đã đúng.

```text
Chỉ sửa work/index.html: bấm Tab hai lần từ đầu trang, tiêu điểm nhảy qua “查看参与说明” và rơi vào “回到活动标题”.
Giữ nguyên các href, thông tin sự kiện và khung tiêu điểm; không thêm biểu mẫu đăng ký, không nối mạng, không gửi gì.
Tìm thuộc tính khiến liên kết chính bị loại khỏi thứ tự Tab. Sửa xong hãy liệt kê các phím cần thử lại; kết quả chưa thực sự kiểm tra thì để trống.
```

**Sửa xong, đi lại từ đầu.** [Bản sửa tham khảo](/downloads/keyboard-event/solution/index.html) chỉ bỏ `tabindex="-1"` trên liên kết chính, để liên kết có `href` trở lại thứ tự Tab bình thường. Đừng tìm và thay thế trên cả trang: khối đích giữ thuộc tính này để nhận tiêu điểm khi nhảy trong trang mà không chiếm thêm một điểm dừng Tab. Mở thêm một tab mới, bấm lại bảy phím trong bảng và ghi hai kết quả thực tế cạnh nhau.

[Bản ghi đo thực tế](/downloads/keyboard-event/validation/record.md) cho biết tiêu điểm và địa chỉ ở từng bước, trước và sau khi sửa, trên cùng một Chromium. Nếu lần Tab đầu tiên đã vào thanh công cụ, hãy kiểm tra trang có đang giữ tiêu điểm và trình duyệt có cho Tab qua liên kết không; ghi lại khác biệt môi trường. Vượt qua một đường đi này không có nghĩa đã nghiệm thu trợ năng với trình đọc màn hình, mọi trình duyệt hay toàn bộ trang web.

## Chỉnh sửa hiển thị thực tế và giới hạn xác minh

Ở lần kiểm tra điện thoại đầu tiên của tác giả, chữ trang trí trên hình quyển sách tràn ra khỏi thẻ. Tác giả điều chỉnh cỡ chữ và khoảng đệm cho màn hình hẹp rồi kiểm tra lại. Các quan sát trên máy tính và điện thoại, tiêu điểm bàn phím, nút chính và dữ kiện F1–F7 nằm trong [biên bản kiểm tra trình duyệt](/downloads/reading-event/validation/browser-review.md).

Bài này chưa kiểm tra mọi trình duyệt, điện thoại thật, thao tác đầy đủ bằng trình đọc màn hình hay việc người đọc độc lập hoàn thành. Website chưa được xuất bản và chưa đo tỷ lệ thành công của mô hình. Trước khi xuất bản, hãy xác nhận riêng nơi lưu trữ, nội dung công khai và quyền triển khai.

Tiếp theo: [xem lại thay đổi](/vi/guide/quality/review-diffs/) · [bài thực hành phục hồi sau lỗi](/vi/guide/reference/troubleshooting/failure-recovery-lab/)
