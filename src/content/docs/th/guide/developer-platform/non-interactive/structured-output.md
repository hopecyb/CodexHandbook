---
legacyVerification:
  status: "verified"
  products: "CLI / API"
  basis: "ตรวจเทียบกับเอกสาร Non-interactive mode และ CLI reference ปัจจุบันแล้ว ยืนยันหน้าที่ของ `--output-schema`, `-o/--output-last-message` และ event stream แบบ JSONL จาก `--json`"
  checkedAt: "2026-11-19"
title: "Structured output"
description: "ให้ exec สร้างผลลัพธ์ที่เครื่อง parse ได้ สำหรับขั้นตอน downstream, dashboard และ gate"
locale: th
source_locale: zh-CN
source_revision: '68a69d7'
translation_status: draft
translated_at: '2026-12-22'
sidebar:
  order: 30
---

เมื่อเริ่มทำ automation หลายคนให้ Codex ตอบเป็นข้อความที่ “ดูสมเหตุสมผล” โดยค่าเริ่มต้น ซึ่งพอสำหรับคนอ่าน แต่ไม่เป็นมิตรกับสคริปต์

Structured output แก้ปัญหาโดยตรง: ให้ Codex คืนผลตามรูปแบบที่คุณกำหนด

หากงานแบบไม่โต้ตอบมีแต่ข้อความอิสระ ขั้นตอนถัดไปจะตัดสินอัตโนมัติได้ยากว่า “ผ่านหรือล้มเหลว” “พบกี่ปัญหา” หรือ “รุนแรงเพียงใด” Structured output ทำให้ผลลัพธ์พร้อมสำหรับการประมวลผลต่อด้วยเครื่อง

## เนื้อหาในหน้านี้

- เมื่อใดควรกำหนด JSON / ตาราง Markdown / field คงที่
- ผูก JSON Schema ด้วย `--output-schema` อย่างไร
- กลยุทธ์ fallback เมื่อ parse ไม่สำเร็จ

## ความเข้าใจผิดที่พบบ่อย

### Structured output มีไว้ให้ขั้นตอนถัดไปรับต่อได้

หลายคนมองคำว่า JSON และ schema ว่าเป็นความพิถีพิถันเกินจำเป็น

เหตุผลจริงคือ หากขั้นต่อไปต้องให้สคริปต์ตัดสินสำเร็จหรือล้มเหลว ให้ bot ส่งความคิดเห็น หรือให้ dashboard แสดงผล คุณต้องมีรูปแบบที่เสถียร ไม่ใช่ให้โปรแกรมเดาความหมายทุกครั้ง

### รูปแบบเสถียรไม่ได้แปลว่าข้อสรุปเชื่อถือได้

Structured output รับประกันได้เพียงว่า “มีรูปแบบตามที่ขอ” ไม่ได้รับประกันว่าเข้าใจงานถูกต้อง

จึงแก้ปัญหา output interface แต่ไม่แทนการกำหนดงานและตรวจสอบผล

## ความต่างโดยตรง

- ข้อความอิสระ: เหมาะให้คนอ่าน
- Structured output: เหมาะให้โปรแกรมอ่าน

หากขั้นตอนถัดไปคือ `jq`, สคริปต์, dashboard, กฎ gate หรือ bot แสดงความคิดเห็น คุณไม่ควรพึ่งเพียงภาษาธรรมชาติแบบอิสระ

## วิธีขั้นต่ำที่ใช้ได้

เริ่มจากบันทึก output interface เป็น JSON Schema ที่มี version control เช่น `schemas/review-output.json`:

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

ให้ CLI ตรวจข้อความสุดท้ายและเขียนลงไฟล์ แล้วให้ขั้นตอน downstream ตรวจเงื่อนไขทางธุรกิจ:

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

ไฟล์ชั่วคราวอยู่ในไดเรกทอรีเดียวกับ artifact จริง จะแทนที่แบบ atomic ก็ต่อเมื่อคำสั่ง schema และเงื่อนไขทางธุรกิจผ่านทั้งหมด เมื่อล้มเหลวจะคง exit code ที่ไม่ใช่ศูนย์ไว้ และจะไม่เอา artifact เก่ามาเป็นผลของรอบนี้ prompt ยังควรอธิบายความหมายของ field แต่ข้อจำกัดด้านรูปแบบให้ยึด schema เป็นหลัก

## แยกเอาต์พุตสามแบบ

| จุดเข้า | สิ่งที่ได้ | เหมาะกับ |
|---|---|---|
| stdout ค่าเริ่มต้น | ข้อความสุดท้ายที่คนอ่านได้ | ดูในเทอร์มินัล, pipeline อย่างง่าย |
| `-o` / `--output-last-message` | เขียนเฉพาะข้อความสุดท้ายลงไฟล์ที่ระบุ | artifact และใช้ร่วมกับ `--output-schema` |
| `--json` | event stream แบบ JSONL ของกระบวนการทำงาน | ใช้ติดตามความคืบหน้า การเรียกเครื่องมือ และ telemetry ไม่ใช่ JSON object ทางธุรกิจเดี่ยว |

## จุดที่พลาดบ่อย

### 1. พึ่งแค่ prompt ว่า “ให้ส่งออก JSON”

ผลลัพธ์อาจมีคำอธิบายปนมาหรือ field เพี้ยนไป CLI ปัจจุบันควรใช้ `--output-schema` ก่อน ส่วนแบบใช้ prompt อย่างเดียวเป็นเพียงทางเลือกเพื่อรองรับเวอร์ชันเก่า

### 2. วันนี้ใช้ชื่อ field หนึ่ง พรุ่งนี้ใช้อีกชื่อ

เมื่อสคริปต์พึ่งพา field แล้ว ต้องดูแล schema เหมือน interface ไม่ใช่เปลี่ยนตามใจ

### 3. คาดว่า Structured output จะแก้ความกำกวมทั้งหมด

มันแก้ได้เฉพาะ “ความเสถียรของรูปแบบ” หากนิยามงานไม่ชัด JSON ก็เพียงสร้างผลลัพธ์ที่สับสนอย่างสม่ำเสมอ

## Workflow ที่แนะนำ

```text
กำหนด schema (เวอร์ชัน v1)
    → prompt อ้างไฟล์ schema @schemas/review-output.json
    → รัน exec
    → ตรวจด้วย jq / validator ที่สร้างเอง
    → หากไม่ผ่าน ให้ exit 1
```

สำหรับ output ขนาดใหญ่ ให้กำหนด field เป็นพาธไฟล์ แล้วให้ Agent เขียนลง `artifacts/` และให้ CI อัปโหลด artifact

## วิธีตัดสิน

หากผลลัพธ์ต้องส่งต่อให้ “โปรแกรมขั้นถัดไป” ให้จัดโครงสร้างเท่าที่ทำได้  
หากผลลัพธ์มีไว้ให้คนอ่านและหารือ ข้อความอิสระมักเป็นธรรมชาติกว่า

เมื่อโปรแกรมต้องประมวลผลต่อ ควรให้ Codex คืนค่าตาม field ที่ตกลงไว้อย่างสม่ำเสมอ

## เปรียบเทียบกับ SDK

| | CLI + output schema | SDK |
|---|---|---|
| ต้นทุน integration | ต่ำ | ปานกลาง |
| Type safety | อาศัยข้อตกลง + validation | ใช้ type ของ SDK ได้ |
| เหมาะกับ | สคริปต์ CI | บริการหลาย tenant |

ดู [ภาพรวม SDK](/th/guide/developer-platform/sdk-overview/)

## ข้อผิดพลาดที่พบบ่อย

- ใช้แค่ prompt จำกัดให้เป็น JSON โมเดลแทรกคำอธิบายจน parse ล้มเหลว
- เปลี่ยน Schema โดยไม่เพิ่มเวอร์ชัน ทำให้ CI เก่า parse ผิด
- ส่ง secret กลับมาใน field JSON และบันทึกลง log
- ไม่กำหนดพฤติกรรม exit ที่ชัดเจนเมื่อ parse ล้มเหลว

## Checklist การตรวจรับ

- [ ] มีไฟล์ schema หรือเอกสาร field
- [ ] CI ล้มเหลวอย่างชัดเจนเมื่อ parse ไม่ได้
- [ ] เก็บ output ตัวอย่างใน `fixtures/` สำหรับ regression
- [ ] สอดคล้องกับกลยุทธ์ [exit code](/th/guide/developer-platform/non-interactive/exit-codes-and-retries/)

## แหล่งอ้างอิง
- [OpenAI: Non-interactive mode](https://learn.chatgpt.com/docs/non-interactive-mode)
- [OpenAI: CLI reference](https://learn.chatgpt.com/docs/cli/reference)
