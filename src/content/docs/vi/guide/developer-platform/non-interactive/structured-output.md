---
title: "Đầu ra có cấu trúc"
description: "Để `exec` tạo kết quả máy parse được — cho bước sau, dashboard và cổng kiểm soát."
locale: "vi"
source_locale: "zh-CN"
source_revision: '68a69d7'
translation_status: draft
translated_at: '2026-12-22'
sidebar:
  order: 30
legacyVerification:
  status: "verified"
  products: "CLI / API"
  basis: "Đã đối chiếu Non-interactive mode và CLI reference hiện tại, xác minh công dụng của `--output-schema`, `-o/--output-last-message` và luồng sự kiện JSONL `--json`."
  checkedAt: "2026-11-19"
---

Nhiều người lần đầu làm tự động hóa mặc định để Codex xuất một đoạn “nghe có vẻ hợp lý”. Người đọc thì ổn, nhưng với script thì không thân thiện.

Vấn đề mà đầu ra có cấu trúc giải quyết rất trực diện: để Codex trả kết quả đúng định dạng bạn quy định.

Tác vụ không tương tác nếu chỉ xuất văn bản tự do thì phía sau rất khó tự phán đoán “đạt hay không đạt”, “phát hiện bao nhiêu vấn đề”, “mức nghiêm trọng ra sao”. Đầu ra có cấu trúc khiến kết quả phù hợp hơn để máy tiếp tục xử lý.

## Nội dung trang này

- Khi nào nên yêu cầu JSON / bảng Markdown / trường cố định
- Cách dùng `--output-schema` để gắn JSON Schema
- Chiến lược hạ cấp khi parse thất bại

## Hiểu nhầm thường gặp

### Đầu ra có cấu trúc là để bước tiếp theo đón được

Nhiều người hiểu những từ như JSON, schema là sự cầu toàn về kỹ thuật.

Lý do thực tế hơn là: nếu bước sau phải dựa vào script để phán thành bại, dựa vào bot để đăng bình luận, dựa vào dashboard để hiển thị kết quả, thì bạn cần định dạng ổn định, chứ không phải để chương trình mỗi lần đoán xem bạn đang nói gì.

### Định dạng ổn định không có nghĩa kết luận đáng tin

Đầu ra có cấu trúc chỉ đảm bảo “trông giống như bạn yêu cầu”, không tự đảm bảo tác vụ được hiểu đúng.

Vì vậy nó phù hợp để giải quyết vấn đề giao diện đầu ra, không thay thế việc định nghĩa tác vụ và kiểm chứng kết quả.

## Một cách phân biệt trực tiếp

- Văn bản tự do: phù hợp cho người đọc
- Đầu ra có cấu trúc: phù hợp cho chương trình đọc

Nếu bước sau là `jq`, script, dashboard, quy tắc cổng kiểm soát hay bot bình luận tự động nhận kết quả, bạn không nên chỉ dựa vào một đoạn ngôn ngữ tự nhiên tùy hứng.

## Cách làm tối thiểu dùng được

Trước hết lưu giao diện đầu ra thành một JSON Schema có quản lý phiên bản, ví dụ `schemas/review-output.json`:

```json
{
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "type": "object",
  "additionalProperties": false,
  "required": ["pass", "findings"],
  "properties": {
    "pass": { "type": "boolean" },
    "findings": {
      "type": "array",
      "items": {
        "type": "object",
        "additionalProperties": false,
        "required": ["severity", "file", "message"],
        "properties": {
          "severity": { "enum": ["P0", "P1", "P2"] },
          "file": { "type": "string" },
          "message": { "type": "string" }
        }
      }
    }
  }
}
```

Để CLI kiểm tra thông điệp cuối và ghi nó vào tệp, rồi phía sau xác minh điều kiện nghiệp vụ:

```bash
mkdir -p artifacts
tmp=$(mktemp artifacts/.review.XXXXXX)
if codex exec --cd . \
    --output-schema schemas/review-output.json \
    --output-last-message "$tmp" \
    "$(cat prompts/structured-review.md)" \
  && jq -e '.pass == true' "$tmp" >/dev/null; then
  mv "$tmp" artifacts/review.json || {
    status=$?
    rm -f "$tmp"
    exit "$status"
  }
else
  status=$?
  rm -f "$tmp"
  exit "$status"
fi
```

Tệp tạm và artifact chính thức nằm cùng thư mục, chỉ khi lệnh, schema và điều kiện nghiệp vụ đều đạt mới thay thế nguyên tử. Khi thất bại, mã thoát khác 0 được giữ lại và artifact cũ cũng không bị coi là kết quả của lần này. Prompt vẫn nên mô tả ngữ nghĩa của các trường, nhưng ràng buộc định dạng lấy schema làm chuẩn.

## Phân biệt ba loại đầu ra

| Lối vào | Nhận được gì | Phù hợp |
|---|---|---|
| stdout mặc định | Thông điệp cuối cùng cho người đọc | Xem trên terminal, pipe đơn giản |
| `-o` / `--output-last-message` | Chỉ ghi thông điệp cuối vào tệp chỉ định | artifact, kết hợp với `--output-schema` |
| `--json` | Luồng sự kiện JSONL của quá trình thực thi | Xử lý tiến độ, lời gọi công cụ và telemetry; không phải một đối tượng JSON nghiệp vụ đơn lẻ |

## Bẫy thường gặp

### 1. Chỉ dựa vào prompt nói “xuất JSON”

Kết quả có thể lẫn lời giải thích hoặc trôi trường. CLI hiện tại nên ưu tiên `--output-schema`; cách chỉ dùng prompt chỉ là phương án tương thích với bản cũ.

### 2. Hôm nay một tên trường, mai một tên trường

Khi script đã phụ thuộc vào trường nào đó, hãy bảo trì schema như một giao diện, đừng sửa tùy tiện.

### 3. Muốn đầu ra có cấu trúc giải quyết mọi sự mơ hồ

Cái nó giải quyết được là “định dạng ổn định”. Nếu bản thân tác vụ định nghĩa không rõ, JSON cũng chỉ xuất ổn định ra kết quả mơ hồ.

## Quy trình khuyến nghị

```text
Định nghĩa schema (số phiên bản v1)
    → Prompt tham chiếu tệp schema @schemas/review-output.json
    → Chạy exec
    → Kiểm tra bằng jq / validator tùy chỉnh
    → Không đạt thì exit 1
```

Đầu ra lớn có thể yêu cầu ghi vào trường đường dẫn tệp; Agent ghi vào `artifacts/`, CI tải artifact lên.

## Cách phán đoán

Nếu kết quả cần được “chương trình bước sau” tiêu thụ tiếp, hãy cấu trúc hóa nó hết mức có thể.
Nếu kết quả chủ yếu để người đọc và thảo luận, văn bản tự do thường tự nhiên hơn.

Chỉ cần kết quả còn phải giao cho chương trình xử lý, hãy để Codex trả về ổn định theo các trường đã hẹn.

## So với SDK

| | CLI + output schema | SDK |
|---|---|---|
| Chi phí tích hợp | Thấp | Trung bình |
| An toàn kiểu | Dựa vào quy ước + kiểm tra | Dùng được kiểu của SDK |
| Phù hợp | Script CI | Dịch vụ đa tenant |

Xem [Tổng quan SDK](/vi/guide/developer-platform/sdk-overview/).

## Lỗi thường gặp

- Chỉ dùng prompt để ràng buộc JSON, mô hình chen lời giải thích khiến parse thất bại
- Đổi schema mà không tăng phiên bản, CI cũ parse sai
- Đưa khóa bí mật vào trường JSON rồi trả về log
- Không thiết kế hành vi thoát rõ ràng cho trường hợp parse thất bại

## Danh sách nghiệm thu

- [ ] Có tệp schema hoặc các trường đã được ghi thành tài liệu
- [ ] CI thất bại rõ ràng khi parse lỗi
- [ ] Đầu ra mẫu được lưu trong `fixtures/` để hồi quy
- [ ] Thống nhất với chiến lược [mã thoát](/vi/guide/developer-platform/non-interactive/exit-codes-and-retries/)

## Nguồn tham khảo
- [OpenAI: Non-interactive mode](https://learn.chatgpt.com/docs/non-interactive-mode)
- [OpenAI: CLI reference](https://learn.chatgpt.com/docs/cli/reference)
