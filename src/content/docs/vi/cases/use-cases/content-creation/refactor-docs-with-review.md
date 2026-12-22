---
caseCategory: development
directoryOrder: 75
contentType: case
verification:
  kind: run-tested
  checkedAt: "2026-11-30"
  environment: "Darwin arm64, thư viện chuẩn Python 3.12.11."
  summary: "Chỉ chạy bài tập lệch bản dịch. Ví dụ lỗi thoát mã 1, sau khi rà từng trang thoát mã 0; ba kiểm thử hồi quy đạt. Các bước build trang tài liệu chỉ là ví dụ; chưa thẩm định bản dịch độc lập hay đo thực tế trên client."
  evidence:
    - label: "Lệnh kiểm tra ngoại tuyến, lỗi dự kiến và kết quả thực tế"
      href: /downloads/translation-drift/validation/run.md
assets:
  - path: /downloads/translation-drift/translation-drift-1.0.0.zip
    purpose: "Một trang tiếng Trung, hai bản dịch cố ý sai, script kiểm tra ngoại tuyến và tham chiếu rà soát từng trang"
    license: CC0-1.0
    version: 1.0.0
title: Refactor site tài liệu kèm review
description: "Tái cấu trúc trang tài liệu Astro/Starlight theo từng bước nhỏ; dùng một trang tiếng Trung và hai bản dịch để tập đánh dấu lỗi thời, sửa nội dung và kiểm tra tệp tải dùng chung."
locale: vi
source_locale: zh-CN
source_revision: '6873734'
translation_status: draft
translated_at: '2026-12-22'
---

Case này minh họa tác vụ **kỹ thuật nội dung**: Markdown nhiều tệp, cấu hình sidebar, kiểm chứng build. Tech stack giống sổ tay này, nhưng kịch bản chuyển được sang mọi static site.

Chỉ muốn tập cập nhật bản dịch? Đến thẳng [bài thực hành ngoại tuyến một trang hai bản dịch](#translation-drift), không cần dựng trang tài liệu trước.

## Siêu dữ liệu

| Mục | Giá trị |
|---|---|
| Lĩnh vực | Sáng tạo nội dung / kỹ thuật tài liệu |
| Lối vào | CLI hoặc IDE |
| Rủi ro | Trung bình (nhiều liên kết và điều hướng) |
| Thời lượng | 1–3 giờ (tùy quy mô) |

Giải thích mẫu: [mẫu case](/vi/cases/use-cases/case-study-template/)

## Ngữ cảnh

Sau khi site tài liệu thêm một chương, cần:

1. Cập nhật slug sidebar trong `astro.config`
2. Sửa liên kết tương đối trong bài
3. `npm run build` không lỗi

Người dễ sót slug; phù hợp để Agent **làm theo checklist + nghiệm thu bằng build**.

## Chuẩn bị

- [ ] Nhánh git sạch
- [ ] Cục bộ chạy được `npm run build`
- [ ] Liệt kê đường dẫn trang mới và vị trí sidebar mục tiêu

## Prompt tác vụ (ví dụ)

```text
Mục tiêu: Thêm environment-variables.md cho 12-reference và nối vào sidebar cùng liên kết index.
Ràng buộc: Chỉ sửa src/content/docs và astro.config.mjs; không nâng dependency.
Nghiệm thu: npm run build thành công; không liên kết chết.
Bước: Sửa config trước, rồi viết md, cuối cùng cập nhật 12-reference/index.md.
```

## Điểm thực thi

- **Config trước, nội dung sau:** tránh build báo missing slug
- Mỗi lô 3–5 tệp thì commit, dễ review
- Dùng [Khám phá—Lập kế hoạch—Thực thi—Kiểm chứng](/vi/cases/workflows/explore-plan-execute-verify/)

## Kiểm tra

- [ ] Mỗi mục sidebar có tệp tương ứng với slug
- [ ] Liên kết trong site theo quy ước đường dẫn tương đối
- [ ] Log build không có cảnh báo Starlight (nếu nhóm yêu cầu zero warning)

<a id="translation-drift"></a>

## Sửa bản gốc tiếng Trung rồi, làm sao để ngôn ngữ khác không còn dạy bước cũ?

Giáo trình giỏ hàng tiếng Trung vừa đổi “sửa tệp gốc” thành “sao chép trước, chỉ sửa bản sao”, danh sách tải về cũng lên v2. Người đọc tiếng Anh vẫn sẽ làm hỏng tệp gốc, người đọc tiếng Nhật thì ở bước cuối bấm vào một danh sách không tồn tại. Cả hai trang đều build được; bản dịch ghi `reviewed` chỉ nghĩa là lần trước đã có người xem.

<figure class="workshop-illustration">
  <img src="/illustrations/en/translation-drift.webp" srcset="/illustrations/en/translation-drift-560.webp 560w, /illustrations/en/translation-drift.webp 960w" sizes="(max-width: 42rem) calc(100vw - 3rem), 38rem" width="960" height="540" alt="Ba tấm thẻ mang dấu khác nhau, nối dây tới thư mục nguồn và khay tải xuống; kính lúp đang soi dọc các đường nối." loading="lazy" decoding="async">
  <figcaption>Dấu phiên bản nhắc bạn đi kiểm; người đọc sửa tệp nào, tải ở đâu thì phải dò trong nội dung.</figcaption>
</figure>

[Tải bài tập ngoại tuyến một trang hai bản dịch (ZIP, v1.0.0)](/downloads/translation-drift/translation-drift-1.0.0.zip). Giải nén rồi mở terminal tại thư mục có `drift.py`; chỉ cần Python 3.10+, khoảng 20–30 phút. Chạy từng lệnh một; trên Windows có thể thay `python3` bằng `py -3`. Các trang trong bài tập viết bằng tiếng Trung, tiếng Anh và tiếng Nhật.

```sh
python3 drift.py init
python3 drift.py check
python3 drift.py mark-stale
```

Lệnh đầu chỉ tạo `work/` mới, giữ nguyên đầu vào. Lệnh thứ hai phải thoát mã **1**: bản tiếng Anh báo `EDIT_TARGET`, bản tiếng Nhật báo `DOWNLOAD`, cả hai báo `REVIEW`. So `input/zh-before.md.txt` với `work/zh.md`, phân biệt “đổi đối tượng cần sửa” với “đổi danh sách”. Lệnh thứ ba đánh dấu hai bản dịch quá hạn là `stale` và **giữ `source_revision` cũ**; đổi nhãn không phải là sửa bản dịch.

| Sửa trang nào | Trong bản sao chỉ sửa chỗ này | Cách rà soát |
|---|---|---|
| `work/en.md` | Ở bước 2, `starter/cart.js` → `work/cart.js` | Đọc lại bản dịch: có phải sao chép trước rồi chỉ sửa bản sao không? Đừng bỏ chữ “chỉ”, càng không được ghi tệp gốc là đối tượng sửa. |
| `work/ja.md` | Đích tải `/ja/downloads/cart-check-v2.txt` → `/downloads/cart-check-v2.txt` | Tệp dùng chung không thêm tiền tố ngôn ngữ. Mở `work/public/downloads/cart-check-v2.txt` để xác nhận đúng là danh sách mới. |

Sửa tiếng Anh trước, chạy `python3 drift.py check`: lỗi đích biến mất nhưng `stale` phải còn. Sau khi đối chiếu từng câu, mỗi lần chỉ xác nhận một ngôn ngữ; ngày ghi theo ngày rà soát thực tế:

```sh
python3 drift.py review en --date 2026-11-30
python3 drift.py check
# Đến lúc này mới sửa tiếng Nhật, và mở danh sách để rà soát.
python3 drift.py review ja --date 2026-11-30
python3 drift.py check
```

Giữa chừng phải thấy `en: OK`, tiếng Nhật vẫn đỏ, mã thoát **1**; cuối cùng mới là `en: OK`, `ja: OK`, mã **0**. Mỗi lần duyệt cập nhật `source_revision`, `translation_status` và `reviewed_at`. Lưu đầu ra đỏ, xanh và hai chỗ khác biệt trong nội dung. Chưa sửa mà chạy `review` sẽ thất bại, cũng không nên “xóa đỏ” bằng cách làm mới hàng loạt số phiên bản.

**Đừng để đèn xanh đọc bản dịch thay bạn.** Nếu “only” bị đổi thành “never”, đường dẫn không đổi nên trình kiểm tra vẫn có thể cho qua. Nó chỉ đối chiếu đường dẫn, liên kết và ghi chép rà soát của bài tập này. `reference/` trong gói có hai kết quả tham chiếu; `python3 test_drift.py` diễn lại độc lập trong thư mục tạm, không đụng vào bản sao của bạn. Khi áp dụng về trang của mình, hãy mang theo quy trình “liệt kê trang bị ảnh hưởng → đánh dấu lỗi thời → sửa nội dung và người rà soát → xác nhận từng ngôn ngữ”, chứ đừng lấy script bài tập đóng dấu cho mọi bản dịch.

## Phục hồi thất bại

| Vấn đề | Xử lý |
|---|---|
| Lỗi Sidebar slug | Đối chiếu tài liệu Astro để sửa slug hoặc bổ sung md |
| Liên kết chết | `grep` đường dẫn mục tiêu; sửa liên kết hoặc bổ sung trang |
| Build OOM | Sửa theo lô; tăng bộ nhớ Node cục bộ |

## Rút kinh nghiệm

- Lần thứ ba cùng kiểu «chương mới + sidebar» nên đóng gói thành Skill
- Đánh dấu mục hoàn thành trên ROADMAP, tránh tài liệu lệch kế hoạch

## Nguồn tham chiếu
- Quy trình iteration tài liệu M2 thực tế của kho này
