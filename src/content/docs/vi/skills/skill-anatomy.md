---
legacyVerification:
  status: "verified"
  products: "App / CLI / IDE / Cloud"
  basis: "Hướng dẫn kỹ năng runtime Codex hiện tại vẫn lấy `SKILL.md` làm file lõi và cho phép mở rộng script cùng tài liệu tham chiếu khi cần; trang này tập trung phân vai thư mục, không gắn lối vào sản phẩm hay đổi."
  checkedAt: "2026-11-19"
title: Cấu trúc Skill
description: Vai trò và ví dụ của SKILL.md, references/, assets/, scripts/ và agents/openai.yaml.
locale: vi
source_locale: zh-CN
source_revision: 'ffaf96d'
translation_status: draft
translated_at: '2026-12-22'
---

Lần đầu nhìn thư mục Skill, cảm giác thường là “thư mục thì quen, nhưng không biết vì sao xếp vậy”.

Trang này giải thích cách tách “quy trình chính, mô tả dài, mẫu, script” ra các chỗ khác nhau, tránh nhét hết vào một file.

Như vậy dễ đọc, sửa và tái dùng hơn, cũng ít bị viết càng lúc càng loạn.


![Minh họa: một thư mục mở ra như tủ nhiều lớp, thẻ hướng dẫn chính ở trên và các ngăn tài liệu tham khảo, mẫu và script bên dưới; trợ lý chỉ tải lớp cần dùng](/illustrations/vi/skills-anatomy.webp)

## Cấu trúc thư mục

```text
my-skill/
├── SKILL.md          # bắt buộc
├── scripts/          # tùy chọn: bước xác định
├── references/       # tùy chọn: tài liệu tham chiếu dài
├── assets/           # tùy chọn: mẫu, hình ảnh và tài nguyên đầu ra
└── agents/
    └── openai.yaml   # tùy chọn: UI metadata, phụ thuộc MCP và chính sách gọi
```

## Mỗi tầng làm gì

- `SKILL.md`: hướng dẫn chính — nói với Codex “đây là gì, khi nào dùng, làm theo bước nào”
- `references/`: tủ tài liệu dài — không nhét hết kiến thức nền vào file chính
- `assets/`: mẫu, hình ảnh và tài nguyên đầu ra; chỉ đọc hoặc sao chép khi tác vụ cần
- `scripts/`: bước chạy được xác định giao cho script — đừng chỉ dựa mô tả ngôn ngữ tự nhiên
- `agents/openai.yaml`: metadata sản phẩm tùy chọn, có thể khai báo cách hiển thị UI, phụ thuộc MCP và chính sách gọi ngầm

Ban đầu thậm chí chỉ cần một `SKILL.md`.
Sau này thật sự phức tạp hơn mới tách `references/`, `assets/`, `scripts/`; khi cần metadata sản phẩm thì thêm `agents/openai.yaml`.

## Chỉ tải khi cần, không đưa tất cả vào một lần

Một Skill dễ bảo trì thường có ba lớp:

| Lớp | Nội dung | Khi sử dụng |
|---|---|---|
| Siêu dữ liệu | Tên, mô tả, tình huống kích hoạt | Giúp Codex quyết định có dùng Skill hay không |
| Hướng dẫn chính | Bước bắt buộc, điều cấm, tiêu chí hoàn thành | Đọc đầu tiên khi Skill được kích hoạt |
| Tệp hỗ trợ | assets, tài liệu tham khảo, tập lệnh, ví dụ | Chỉ mở hoặc chạy khi tác vụ thật sự cần |

Nhờ đó phần mô tả kích hoạt hằng ngày vẫn ngắn, còn chi tiết chỉ được tải lúc thực hiện. Càng có nhiều Skill, việc phân lớp càng quan trọng.

## Ví dụ tối thiểu SKILL.md

```md
---
name: pr-review
description: Review diff của nhánh hiện tại so với main, đánh dấu rủi ro và khoảng trống kiểm thử. Dùng khi người dùng yêu cầu review, review PR hoặc kiểm tra trước khi merge.
---

## Các bước
1. Lấy diff so với main
2. Phân loại theo file: lỗi logic, bảo mật, hiệu năng, kiểm thử
3. Xuất danh sách phân cấp: chặn / đề xuất / nit
4. Không tự động push hoặc merge
```

## Hiểu lầm thường gặp

### 1. Ngay từ đầu phải dựng đủ mọi thư mục

Nhiều Skill tốt ban đầu chỉ có một `SKILL.md`; sau khi tái dùng nhiều lần mới dần tách thư mục khác.

### 2. `references/` chỉ để nhét thêm nội dung

Trọng tâm không phải “nhét nhiều”, mà là đưa mô tả dài không nên luôn chiếm chú ý quy trình chính sang chỗ chỉ đọc khi cần.

### 3. `scripts/` càng tránh càng tốt

Nếu một bước vốn phải ổn định, xác định, lặp lại được, viết script thường đáng tin hơn cứ mô tả bằng ngôn ngữ tự nhiên.

## Vai trò từng thư mục

| Thư mục | Mục đích |
|---|---|
| `SKILL.md` | Quy trình chính, điều kiện kích hoạt, mục cấm |
| `references/` | Tài liệu dài, chuẩn mực, mô tả API |
| `assets/` | Mẫu đầu ra, hình ảnh và tài nguyên cần sao chép |
| `scripts/` | Lệnh và kiểm tra xác định |
| `agents/openai.yaml` | UI metadata, phụ thuộc và chính sách gọi; dùng schema chính thức |

## Khi nào tách thư mục

Có thể quyết theo thứ tự:

1. Quy trình chính đã quá dài, lần đầu đọc không nổi chưa
2. Có đoạn tài liệu lớn không phải lần nào cũng cần xem không
3. Có định dạng đầu ra cố định bị lặp không
4. Có bước đã ổn định đến mức phù hợp script hóa không

Nếu trong bốn câu có một hai câu “có”, có thể bắt đầu tách.

## Từ mẫu thành Skill

Nhiều nhóm không bắt đầu bằng việc “thiết kế Skill”, mà bắt đầu từ một Prompt cứ phải sao chép nhiều lần. Có thể phát triển theo các bước:

| Giai đoạn | Hình thái | Khi nào nâng cấp |
|---|---|---|
| Prompt một lần | Trong cuộc trò chuyện hiện tại | Chỉ dùng một lần, không cần tái sử dụng |
| Mẫu | Thư viện Prompt hoặc tài liệu nhóm | tác vụ cùng loại lặp lại nhưng bước làm còn thay đổi |
| Skill một tệp | Một `SKILL.md` | Quy trình ổn định, điều kiện kích hoạt rõ |
| Thư mục Skill hoàn chỉnh | `SKILL.md` + `assets/` + `references/` + `scripts/`, thêm `agents/openai.yaml` khi cần | Định dạng đầu ra, tài liệu tham khảo dài, kiểm tra xác định đều ổn định |

Đừng vội biến mọi mẫu thành Skill. Thứ đáng giữ lại là việc lặp lại nhiều, tiêu chuẩn thành công rõ, và nhóm sẵn sàng làm theo cùng một quy trình.

## Thành phần Skill thường tái dùng

| Thành phần | Phù hợp đặt gì |
|---|---|
| Mô tả chính | Điều kiện kích hoạt, bước làm, mục cấm, định nghĩa hoàn thành |
| Mẫu | Đầu ra review PR, cấu trúc tài liệu, báo cáo rủi ro |
| Tham khảo | Quy chuẩn mã, bảng thuật ngữ, quy tắc domain, ghi chú API |
| Script | Phân tích độ phức tạp, kiểm link, thống kê coverage, kiểm format |

Một Skill tốt không chỉ là Prompt dài hơn, mà là tách quy trình tái dùng thành các phần dễ đọc, kiểm thử được và dễ bảo trì.

Có thể dùng `SKILL.md` chạy thành công trước, rồi khi thật sự phức tạp mới dần tách tài liệu, mẫu và script ra.

Thực hành đầy đủ: [Tạo Skill đầu tiên](/vi/skills/create-your-first-skill/).

:::note[Thư mục tùy chỉnh của nhóm]
Nếu kho hiện tại đang dùng `templates/`, có thể tiếp tục giữ làm quy ước của nhóm, nhưng đừng viết nó thành tầng tiêu chuẩn chính thức của Codex; khi phân phối ra ngoài, ưu tiên đưa vào `assets/` và ghi rõ đường dẫn trong `SKILL.md`.
:::

## Nguồn chính thức

- [OpenAI: Build skills](https://learn.chatgpt.com/docs/build-skills)
