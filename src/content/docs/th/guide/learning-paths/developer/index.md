---
title: "เส้นทางนักพัฒนา: อ่านโค้ด แก้ไข ตรวจทาน และส่งต่อ"
description: ใช้ Bug ตะกร้าสินค้าที่มีอยู่ฝึกเชื่อมการอ่านโค้ด การทดสอบ red-green การตรวจ diff และการส่งต่องาน พร้อมเทมเพลตให้กรอกสามชุด
contentType: path
audiences: [developer]
level: beginner
outputs: [javascript, markdown, test-log]
editorialStatus: review
locale: th
source_locale: zh-CN
source_revision: '3de655f'
translation_status: draft
translated_at: '2026-12-22'
verification:
  kind: run-tested
  checkedAt: "2026-09-18"
  summary: เรียกแบบฝึกอ้างอิงใหม่แล้ว จุดเริ่มมีการทดสอบหนึ่งรายการล้มเหลวจากสามรายการ หลังแก้อ้างอิงผ่านทั้งสาม และไฟล์ทดสอบทั้งสองชุดเหมือนกัน เทมเพลตเส้นทางผ่านการตรวจของผู้เขียน แต่ผู้อ่านอิสระยังไม่ได้ทำจนจบ
  environment: Node.js v22.16.0 / Darwin arm64; ใช้ node:test ในตัว ไม่มี dependency บุคคลที่สาม
  evidence:
    - label: สรุปการเรียกจริง
      href: /downloads/developer-path/run-record.json
    - label: เอกสารอ้างอิงการตรวจของผู้เขียนและข้อจำกัดขอบเขต
      href: /downloads/developer-path/review-reference.md
sidebar:
  order: 20
prev:
  link: /th/guide/learning-paths/
  label: เลือกเส้นทางเรียนรู้
next:
  link: /th/cases/use-cases/software-development/fix-a-bug-with-verification/
  label: เริ่มแก้ Bug พร้อมการตรวจสอบ
---

ใช้แบบฝึกตะกร้าสินค้าขนาดเล็กชุดเดียวทำงานสี่อย่าง: อธิบายโค้ด แก้ข้อผิดพลาด ตรวจ diff และส่งต่อหลักฐาน คุณไม่จำเป็นต้องเรียนทุกไคลเอนต์ การกำหนดค่า หรือความสามารถหลาย Agent ก่อน

ข้อกำหนดเบื้องต้น: อ่าน JavaScript พื้นฐานได้ และเรียกการทดสอบ Node.js ในเทอร์มินัลภายในเครื่อง สภาพแวดล้อมอ้างอิงคือ Node.js 22.16.0 โดยไม่ต้องติดตั้ง dependency บุคคลที่สาม เลือกใช้ CLI, IDE หรือช่องทางที่เข้าถึงไฟล์และเทอร์มินัลในเครื่องได้ พฤติกรรมการทดสอบกำหนดโดย Node.js

## เตรียมโค้ดและไดเรกทอรีบันทึก

ใช้ `examples/complete-workflows/developer/verified-bug-fix/` จาก [รีโพซิทอรีต้นฉบับของคู่มือ](https://github.com/hopecyb/CodexHandbook) อ่าน `brief.md` กับ `README.md` ก่อน โดยยังไม่ดู `solution/` ขั้นตอนสอนฉบับเต็มอยู่ที่ [แก้ Bug พร้อมการตรวจสอบ](/th/cases/use-cases/software-development/fix-a-bug-with-verification/)

ทำงานในไดเรกทอรีแบบฝึกนั้น:

เลือกอย่างใดอย่างหนึ่งจากสองแบบต่อไปนี้ หากเตรียมสองไดเรกทอรีและ fingerprint จุดเริ่มต้นตามหน้ากรณีศึกษาแล้วให้ข้ามไป ส่วนการฝึกใหม่ให้ใช้ไดเรกทอรีที่สะอาด

**Bash (macOS / Linux):**

```bash
# การฝึกครั้งแรก หากมีไดเรกทอรีอยู่แล้ว ให้หยุดและตรวจบันทึกครั้งก่อน
if [ ! -e work ] && [ ! -e evidence ]; then
  cp -R starter work && mkdir evidence &&
    git hash-object --no-filters starter/cart.js starter/cart.test.js > evidence/starter-before.txt
else
  echo 'work or evidence already exists; keep the previous run'
fi
```

**Windows PowerShell (ทำให้เสร็จในเทอร์มินัลเดียวกัน):**

```powershell
if ((Test-Path work) -or (Test-Path evidence)) { throw "Keep the previous run; choose a fresh exercise folder." }
Copy-Item -LiteralPath starter -Destination work -Recurse -ErrorAction Stop
New-Item -ItemType Directory -Path evidence -ErrorAction Stop | Out-Null
$original = Get-FileHash starter/cart.js, starter/cart.test.js -Algorithm SHA256
$original.Hash | Set-Content evidence/starter-before.txt
```

แก้ใน `work/` และเก็บ `starter/` ซึ่งเป็นสถานะล้มเหลวต้นฉบับ กับ `solution/` ซึ่งเป็นคำตอบอ้างอิง บันทึกเทมเพลตด้านล่างแยกไว้ใน `evidence/` เทมเพลตคู่มือที่ดาวน์โหลดไม่มีโค้ดฉบับเต็ม จึงต้องใช้ร่วมกับแบบฝึกจากรีโพซิทอรีข้างต้น

| Milestone | ก่อนเริ่ม | ผลลัพธ์ | เงื่อนไขว่าเสร็จ |
|---|---|---|---|
| 1. อ่านโค้ด | brief และ work | code-map.md | อินพุต เส้นทางข้อมูล ความล้มเหลว และต้นเหตุมีหลักฐานจากไฟล์ |
| 2. แก้และตรวจสอบ | ต้นเหตุและการทดสอบที่ยังไม่แก้ | work/cart.js, red.txt, green.txt | ทำให้ล้มเหลวซ้ำก่อน แล้วผ่านด้วยชุดทดสอบเดียวกัน |
| 3. ตรวจ diff | การเปลี่ยนแปลงและเอาต์พุตทดสอบสองครั้ง | review.md และ diff ของ implementation | ไม่แก้ค่าที่คาดหวัง ไม่เปลี่ยน API และไม่มีการเปลี่ยนแปลงที่ไม่เกี่ยวข้อง |
| 4. ส่งต่อ | หลักฐานสามขั้นแรกที่เสร็จแล้ว | handoff.md | ผู้รับช่วงหาไฟล์ปัจจุบันและเรียกขั้นถัดไปซ้ำได้ |

## 1. อ่านโค้ดก่อน แล้วสร้างแผนผังที่ตรวจสอบได้

[ดาวน์โหลดเทมเพลตอ่านโค้ด](/downloads/developer-path/code-map-template.md) ให้ Codex อ่าน `brief.md`, `work/cart.js` และ `work/cart.test.js` แล้วอธิบายแบบอ่านอย่างเดียวก่อน ได้แก่ จุดเข้า เส้นทางข้อมูล อินพุตที่กระตุ้น ค่าจริงกับค่าที่คาดหวัง บรรทัดต้นเหตุ และข้อจำกัดขอบเขต

เขียนผลลง `evidence/code-map.md` แบบฝึกนี้มีไฟล์แกนหลักเพียงสองไฟล์ จึงไม่ต้องสร้างแผนภาพสถาปัตยกรรมซับซ้อน เงื่อนไขว่าเสร็จ: อธิบายได้ว่า `10` หมายถึงสิบเปอร์เซ็นต์ ทำไม implementation ที่ผิดจึงคำนวณยอดย่อย 40 เป็นยอดรวม -360 และค่าที่ถูกต้องควรเป็น 36

ใช้ [เอกสารอ้างอิงการอ่านของผู้เขียน](/downloads/developer-path/code-map-reference.md) ตรวจได้ แต่ข้อสรุปของคุณยังต้องย้อนกลับไปดูโค้ดจริง เมื่อผ่านแล้วจึงแก้ implementation

## 2. เก็บผลแดง แล้วแก้ให้น้อยที่สุด

เรียกคำสั่งทั้งหมดต่อไปนี้ในไดเรกทอรี `verified-bug-fix/`:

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

คำสั่งนี้ควรคืน exit code 1 และมีหนึ่งรายการล้มเหลวจากสามรายการ เปิด `evidence/red.txt` แล้วยืนยันว่าการทดสอบส่วนลดแสดงค่าจริง -360 และค่าที่คาดหวัง 36 หากผ่านทั้งหมด ให้ตรวจก่อนว่าเผลอใช้คำตอบอ้างอิงหรือแก้ไฟล์ล่วงหน้าหรือไม่ อย่าทำต่อโดยสมมติว่าทำผลแดงซ้ำแล้ว

คำอธิบายงานกำหนดขอบเขตการทำงานทั้งหมดได้โดยตรง:

```text
อ้างอิง brief.md และ evidence/code-map.md แล้วแก้เฉพาะการแปลงเปอร์เซ็นต์ใน work/cart.js
คง function signature และ assertion ใน work/cart.test.js ไว้ ห้ามเพิ่ม dependency และห้าม refactor
เมื่อเสร็จ ให้เรียก node --test work/cart.test.js แล้วบันทึกเอาต์พุตจริงลง evidence/green.txt
หากผลไม่ตรงตามคาด ให้เก็บหลักฐานความล้มเหลวและหาสาเหตุ ห้ามแก้ assertion เพื่อให้ตรงกับ implementation
ส่งมอบคำอธิบายการแก้ไขและผลทดสอบ ห้าม commit หรือ push
```

เงื่อนไขว่าเสร็จ: การทดสอบเดิมทั้งสามผ่าน exit code เป็น 0 และแก้เฉพาะต้นเหตุ หากคำสั่งทดสอบล้มเหลวก็ยังอาจสร้าง log ได้ จึงห้ามถือว่า “มี green.txt แล้ว” แปลว่าการทดสอบผ่าน

## 3. ตรวจ diff และสิ่งที่ตกหล่น

[ดาวน์โหลดเทมเพลตตรวจทาน](/downloads/developer-path/review-template.md) แล้วกรอกขอบเขตเปรียบเทียบจริง สำหรับแบบฝึกนี้คือ `starter/` ที่เก็บไว้เทียบกับ `work/` ของคุณ ไม่ใช่เปรียบเทียบกับ main โดยอัตโนมัติ และไม่ขึ้นอยู่กับว่ารีโพซิทอรีมีการเปลี่ยนแปลงที่ยังไม่ได้ commit หรือไม่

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

ทั้งสองแบบอ่านโค้ดชุดเดียวกัน ผลเขียวควรเป็น **ผ่าน 3 รายการ exit 0** diff ของ implementation ควรแก้เฉพาะการแปลงเปอร์เซ็นต์ (exit 1 หมายถึงมีความต่าง) diff ของการทดสอบควรไม่มีเอาต์พุตและ exit 0 เปิด `evidence/original.txt`: การรันต้นฉบับซ้ำควรยังได้ **ผ่าน 2 ล้มเหลว 1 exit 1** และ fingerprint ของต้นฉบับทั้งสองไฟล์ควรเหมือนตอนเริ่ม การดูเพียงว่ามีไฟล์หรือ exit code โดยไม่อ่าน assertion และ diff ไม่นับว่าผ่าน

ให้ Codex ตรวจแบบอ่านอย่างเดียวจาก diff จริงกับ log แดง-เขียว แล้วเขียนข้อค้นพบ หลักฐาน สิ่งที่ยังไม่ครอบคลุม และการตัดสินใจลง `evidence/review.md`

ขอบเขตการตรวจสอบ: เส้นทาง Bash ข้างต้นเรียกจริงบน macOS แล้ว ส่วนเส้นทาง Windows รอการรันบน Windows การเรียก `.\verify-windows.ps1` ที่รากแบบฝึกจะตรวจกระบวนการอ้างอิงในไดเรกทอรีชั่วคราวได้ แต่การส่งต่อของคุณยังต้องแนบ log จากสำเนาของคุณเอง

เงื่อนไขว่าเสร็จ: ไม่ผ่อนการทดสอบ API ไม่เปลี่ยน และไม่มี dependency เพิ่มหรือการแก้ที่ไม่เกี่ยวข้อง ระบุให้ชัดว่าแบบฝึกยังไม่ครอบคลุมความแม่นยำของสกุลเงิน ภาษี และอินพุตผิดกฎหมาย อย่าเขียนว่าปลอดภัยในโปรดักชันเพียงเพราะการทดสอบสามรายการผ่าน เทียบกับ [เอกสารอ้างอิงการตรวจของผู้เขียน](/downloads/developer-path/review-reference.md) ได้

## 4. เขียนเอกสารส่งต่อ แล้วกู้บริบทจากไฟล์

[ดาวน์โหลดเทมเพลตส่งต่อ](/downloads/developer-path/handoff-template.md) แล้วเขียนไดเรกทอรีปัจจุบัน ไฟล์ที่แก้ ข้อจำกัดที่ยังมีผล พาธหลักฐาน คำสั่งขั้นถัดไป และผลที่คาดไว้ลง `evidence/handoff.md` ในโปรเจกต์ Git จริงยังต้องบันทึก branch, commit และสถานะ working tree ปัจจุบัน

งานแบบอ่านอย่างเดียวหลังส่งต่อเขียนได้ดังนี้:

```text
อ่าน evidence/handoff.md แล้วตรวจว่าไฟล์ปัจจุบันใน work/ ตรงกับคำอธิบายส่งต่อหรือไม่
เรียก node --test work/cart.test.js จากรากแบบฝึก แล้วบันทึก exit code และสรุปจริง
เปรียบเทียบ implementation และการทดสอบระหว่าง work กับ starter หากสถานะต่างกัน ให้ระบุความต่างและอย่าใช้ผลผ่านเดิม
ห้ามแก้โค้ดอีก ห้าม commit และห้าม push
```

ทำในงานใหม่หรือให้ผู้ร่วมงานอีกคนตรวจซ้ำได้ การเปิดงานใหม่ด้วยตัวเองนับเป็นเพียงการฝึกกู้บริบท อย่าระบุว่าเป็นการตรวจจากคนอิสระ ดูรูปแบบอ้างอิงที่ [บันทึกส่งต่อของผู้เขียน](/downloads/developer-path/handoff-reference.md)

เงื่อนไขว่าเสร็จ: ใช้เพียงไฟล์ส่งต่อก็หาโค้ด การทดสอบ และขอบเขตได้ พร้อมเรียกผลปัจจุบันจริง หากยังไม่ได้ทำรอบนี้ ให้เก็บสถานะ “รอผู้รับช่วงตรวจสอบ” ในบันทึก

## เมื่อมีปัญหาให้ย้อนกลับไปขั้นใด

- หาไฟล์ไม่พบ: ยืนยันไดเรกทอรีปัจจุบันของเทอร์มินัลและว่า `work/` มีอยู่ แล้วกลับไปขั้นเตรียม
- ไม่มีผลแดง: ตรวจจุดเริ่มต้นและการทดสอบต้นฉบับ อย่าใช้ผลเขียวของคำตอบอ้างอิงแทนการทำซ้ำ
- ผ่านหลังแก้การทดสอบ: คืน assertion เดิม แล้วกลับไปวิเคราะห์ต้นเหตุ
- พบการเปลี่ยนแปลงที่ไม่เกี่ยวข้อง: เก็บ diff ก่อน ลดขอบเขตการแก้ แล้วเรียกการทดสอบใหม่
- เอกสารส่งต่อไม่ตรงกับไฟล์: ยึดไฟล์ปัจจุบันเป็นหลัก อัปเดตบันทึกแล้วจึงทำต่อ

เมื่อนำไปใช้กับโปรเจกต์จริง ให้เพิ่ม lint, type check และการทดสอบเต็มชุดตามข้อกำหนดรีโพซิทอรีจากโครงสร้างหลักฐานนี้ ความจำเป็นและคำสั่งต้องพิจารณาจากเอกสารโปรเจกต์จริง แบบฝึกนี้ไม่มีการตรวจเพิ่มเติมเหล่านั้นและไม่สร้างบันทึกผ่านปลอม
