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
  basis: "ยืนยันแล้วว่าตัวอย่างเริ่มต้นมีการทดสอบ 1 รายการที่คาดว่าจะล้มเหลวจากทั้งหมด 3 รายการ และคำตอบอ้างอิงผ่านครบทั้ง 3 รายการ หน้านี้จัดห่วงโซ่หลักฐานตามลำดับไฟแดง สาเหตุต้นตอ การแก้ขั้นต่ำ ไฟเขียว regression และการตรวจด้วยคน"
  checkedAt: "2026-08-25"
title: กรณีศึกษา แก้ Bug พร้อมการยืนยันผล
description: ใช้ Bug การคำนวณส่วนลดที่รันได้ เพื่อทำซ้ำไฟแดง หาสาเหตุต้นตอ แก้ให้น้อยที่สุด ตรวจไฟเขียวและ regression แล้วตรวจ diff
locale: th
source_locale: zh-CN
source_revision: '7b2fd73'
translation_status: draft
translated_at: '2026-12-22'
---

ฝึกกับสำเนาโค้ดตะกร้าสินค้าจาก repository เริ่มจากทำให้เห็นเทสต์ที่ล้มเหลว แล้วใช้เทสต์ชุดเดิมตรวจว่าการแก้โค้ดของคุณทำให้ปัญหาหายไปจริง

## ข้อมูลเมตา

| ฟิลด์ | เนื้อหา |
|---|---|
| ผู้อ่านที่เหมาะสม | นักพัฒนา |
| ไคลเอนต์ | CLI หรือ IDE (repository ในเครื่อง) |
| เวลาโดยประมาณ | 25–45 นาที |
| ความรู้เบื้องต้น | รันคำสั่ง Node.js หนึ่งคำสั่งใน terminal ได้ และอ่าน JavaScript พื้นฐานได้ |
| สิ่งที่ต้องมี | Node.js 22.16+ และ Git (บน Windows ใช้ Git for Windows ได้) ไม่ต้องติดตั้งแพ็กเกจ npm |
| บันทึกการตรวจครั้งก่อน | [ผลทดสอบโค้ดตั้งต้นและคำตอบอ้างอิง](/downloads/developer-path/run-record.json) ส่วนสำเนาที่คุณแก้ต้องทดสอบเอง |

## 1. เป้าหมายและบริบท

**บริบทธุรกิจ:** `calculateTotal` ของรถเข็นรับเปอร์เซ็นต์ส่วนลด เมื่อไม่มีส่วนลดผลลัพธ์ถูกต้อง แต่เมื่อส่ง `10` เพื่อหมายถึงลด 10% ฟังก์ชันกลับนำ `10` ไปคูณเป็นอัตราส่วนโดยตรง จึงได้ค่าติดลบ

**เป้าหมาย:** หาเหตุคำนวณส่วนลดผิด แก้ให้น้อยที่สุด และใช้การทดสอบชุดเดิมพิสูจน์ว่าปัญหาเปลี่ยนจากไฟแดงเป็นไฟเขียว

**เกณฑ์ความสำเร็จ:**

- การทดสอบเริ่มต้นล้มเหลวอย่างเสถียร 1 รายการ โดย assertion แสดง “คาดหวัง 36 แต่ได้ -360”
- หลังแก้ การทดสอบทั้ง 3 รายการผ่าน
- การแก้เปลี่ยนเฉพาะการแปลงเปอร์เซ็นต์ส่วนลด และไม่เขียน API รถเข็นใหม่
- อธิบายได้ว่าเหตุใดต้องเก็บ “ไฟเขียวหลังแก้” คู่กับ “ไฟแดงก่อนแก้”

**นอกขอบเขต:** library ความแม่นยำด้านการเงิน ภาษี การแปลงสกุลเงิน การอัปเกรด dependency และ UI

![เวิร์กโฟลว์แก้ Bug พร้อมการยืนยันผล](/illustrations/th/flow-bug-fix.webp)

สิ่งสำคัญที่สุดในภาพคือเส้นทางย้อนกลับสองเส้น: เมื่อการทดสอบที่เกี่ยวข้องล้มเหลว ให้กลับไปแก้ขั้นต่ำ เมื่อ regression ทั้งชุดหรือการตรวจ diff ล้มเหลว ให้กลับไปวิเคราะห์สาเหตุต้นตอ อย่าลบ assertion หรือขยายการแก้เพียงเพื่อให้เขียวเร็วขึ้น

<a id="powershell-cart"></a>

## 2. สื่อเตรียมพร้อม

นำโค้ดมาจาก[ไดเรกทอรีแบบฝึกหัดใน repository](https://github.com/hopecyb/CodexHandbook/tree/main/examples/complete-workflows/developer/verified-bug-fix) หากเริ่มที่รากของ repository ให้เข้าไปในไดเรกทอรีแบบฝึกหัดก่อน:

```sh
cd examples/complete-workflows/developer/verified-bug-fix
```

เปิดไดเรกทอรีนี้ใน Codex โดยต้องเห็น `brief.md` และ `starter/` แล้วรันคำสั่งที่เหลือทั้งหมดที่นี่ ถ้าฝึกครั้งแรกให้สร้างสำเนาสำหรับทำงาน หากสร้าง `work/` ไว้แล้วใน[เส้นทางสำหรับนักพัฒนา](/th/guide/learning-paths/developer/) ให้ใช้ต่อโดยไม่ต้องคัดลอกซ้ำ

**Bash (macOS / Linux):**

```bash
# ฝึกครั้งแรก ถ้าไดเรกทอรีมีอยู่แล้วให้หยุดและตรวจบันทึกครั้งก่อน
if [ ! -e work ] && [ ! -e evidence ]; then
  cp -R starter work && mkdir evidence &&
    git hash-object --no-filters starter/cart.js starter/cart.test.js > evidence/starter-before.txt
else
  echo 'work or evidence already exists; keep the previous run'
fi
```

**Windows PowerShell (ทำในเทอร์มินัลเดียวกัน):**

```powershell
if ((Test-Path work) -or (Test-Path evidence)) { throw "Keep the previous run; choose a fresh exercise folder." }
Copy-Item -LiteralPath starter -Destination work -Recurse -ErrorAction Stop
New-Item -ItemType Directory -Path evidence -ErrorAction Stop | Out-Null
$original = Get-FileHash starter/cart.js, starter/cart.test.js -Algorithm SHA256
$original.Hash | Set-Content evidence/starter-before.txt
```

| ไดเรกทอรี | ใช้ทำอะไร |
|---|---|
| `starter/` | ต้นฉบับที่ยังมีบั๊ก เก็บไว้เปรียบเทียบโดยไม่แก้ไข |
| `work/` | สำเนาของคุณ ใช้ทำให้เห็นอาการเดิม แก้โค้ด และทดสอบ |
| `solution/` | คำตอบอ้างอิงของผู้เขียน เปิดเปรียบเทียบตอนท้ายเท่านั้น ผลเทสต์ในนี้ไม่ใช่ผลของสำเนาที่คุณแก้ |

อ่าน `brief.md` ก่อน หาก `work/` มีงานที่แก้ไว้แล้วและต้องการเริ่มใหม่ ให้ใช้ไดเรกทอรีแบบฝึกหัดชุดใหม่ทั้งชุดเพื่อเก็บงานเดิมไว้

<figure class="workshop-illustration">
  <img src="/illustrations/en/powershell-cart.webp" srcset="/illustrations/en/powershell-cart-560.webp 560w, /illustrations/en/powershell-cart.webp 960w" sizes="(max-width: 42rem) calc(100vw - 3rem), 38rem" width="960" height="540" alt="ตราตะกร้าสินค้าปรากฏบนการ์ดทดสอบชุดเดียวกัน ต้นฉบับถูกผนึกไว้ ช่องทดสอบสองช่องแสดงกากบาทและเครื่องหมายถูก" loading="lazy" decoding="async">
  <figcaption>ทั้งไฟแดงและไฟเขียวต้องทดสอบสำเนาทำงานชุดเดียวกัน อย่าเอาเฉลยมาส่งแทนการแก้ของตัวเอง</figcaption>
</figure>

## 3. ขั้นแรก: ทำซ้ำไฟแดง

รันเทสต์จากรากของแบบฝึกหัดกับสำเนาที่ยังไม่ได้แก้ เก็บสรุปความล้มเหลวที่แสดงในเทอร์มินัลไว้:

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

ผลที่คาด: คำสั่งออกด้วยสถานะไม่เป็นศูนย์ และการทดสอบ 1 จาก 3 รายการล้มเหลว หลักฐานสำคัญมีลักษณะดังนี้:

```text
Expected values to be strictly equal:

-360 !== 36
```

ถ้าเทสต์ไม่ล้มเหลว ให้หยุดก่อน ตรวจว่ารัน `solution/` ผิดชุดหรือไม่ และเปรียบเทียบทั้งโค้ดและเทสต์ใน `work/` กับ `starter/` ต้องทำให้อาการเดิมเกิดซ้ำได้ก่อนลงมือแก้

## 4. ขั้นที่สอง: สำรวจแบบอ่านอย่างเดียว

### สำรวจ

```text
ยังไม่ต้องแก้ไฟล์ อ่าน:
- brief.md
- work/cart.js
- work/cart.test.js

อธิบายไม่เกิน 6 ข้อ:
1. อินพุตใดทำให้ล้มเหลว
2. ค่าที่คาดหวังและค่าจริง
3. ความต่างระหว่างเปอร์เซ็นต์กับอัตราส่วนในสูตร
4. การแก้ขั้นต่ำควรอยู่ที่บรรทัดใด
5. พฤติกรรมสาธารณะใดห้ามเปลี่ยน
6. หลังแก้ต้องรันการยืนยันใดบ้าง
```

คำอธิบายสาเหตุต้นตอที่ผ่านเกณฑ์ควรระบุว่า ฝั่งเรียกส่ง `10` เพื่อหมายถึง 10% แต่ implementation คำนวณ `subtotal * 10` โดยตรง จึงขาดการหาร `100`

## 5. ขั้นที่สาม: วางแผนและลงมือแก้ขั้นต่ำ

```text
แก้เฉพาะการแปลงเปอร์เซ็นต์ส่วนลดใน work/cart.js
อย่าแก้ starter/ หรือ solution/
ห้ามเปลี่ยนชื่อฟังก์ชัน พารามิเตอร์ assertion ของการทดสอบ หรือโครงสร้างไฟล์ และห้ามเพิ่ม dependency

หลังแก้ ให้ทำตามลำดับ:
1. รัน node --test work/cart.test.js
2. แสดงสรุปการทดสอบจริง
3. สรุปบรรทัดที่แก้และเหตุผล
4. ห้าม commit หรือ push Git
```

หัวใจของการแก้ขั้นต่ำคือ:

```js
const discount = subtotal * (discountPercent / 100);
```

อย่าเปลี่ยน `36` ในการทดสอบเป็น `-360` เพื่อให้ไฟเขียว เพราะนั่นเป็นเพียงการเขียนค่าที่คาดหวังใหม่ ไม่ได้แก้กฎธุรกิจ

## 6. ขั้นที่สี่: ยืนยันไฟเขียว

ที่รากของแบบฝึกหัดเดิม ให้รันคำสั่งที่ล้มเหลวเมื่อครู่อีกครั้ง แล้วเปรียบเทียบไฟล์กับต้นฉบับ:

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

ทั้งสองเส้นทางอ่านโค้ดชุดเดียวกัน ไฟเขียวควรเป็น **ผ่าน 3 รายการ exit 0** diff ของโค้ดควรเปลี่ยนเฉพาะการแปลงเปอร์เซ็นต์ (exit 1 แปลว่ามีความต่าง) ส่วน diff ของเทสต์ไม่ควรมีผลลัพธ์และ exit 0 เปิด `evidence/original.txt`: รันต้นฉบับซ้ำยังต้อง **ผ่าน 2 ไม่ผ่าน 1 exit 1** และลายนิ้วมือของต้นฉบับทั้งสองต้องเหมือนตอนเริ่ม ดูแค่ว่าไฟล์มีอยู่หรือดู exit code โดยไม่อ่าน assertion และความต่าง ไม่ถือว่าผ่าน

**ขอบเขตการยืนยัน:** ผู้เขียนรันลำดับนี้บน macOS/Bash ไม่ได้รันบน Windows ผู้ใช้ Windows รัน `.\verify-windows.ps1` ที่รากแบบฝึกหัดได้ (ต้องมี PowerShell, Node และ Git) สคริปต์ใช้การแก้อ้างอิงในไดเรกทอรีชั่วคราวใหม่ แล้วตรวจไฟแดง ไฟเขียว diff และลายนิ้วมือต้นฉบับทีละข้อ สคริปต์ผ่านไม่ได้แปลว่าการแก้ของคุณผ่าน จึงยังต้องเก็บบันทึกด้วยมือข้างต้น

บันทึกการยืนยันควรมีอย่างน้อย:

| หลักฐาน | คำถามที่ต้องตอบ |
|---|---|
| คำสั่งที่ล้มเหลวก่อนแก้ | ทำซ้ำปัญหาเดิมได้อย่างเสถียรหรือไม่ |
| assertion ที่ล้มเหลว | การทดสอบครอบคลุม Bug นี้จริงหรือไม่ |
| code diff | การเปลี่ยนแปลงแตะเฉพาะสาเหตุต้นตอหรือไม่ |
| การทดสอบที่เกี่ยวข้องหลังแก้ | พฤติกรรมเดียวกันถูกต้องแล้วหรือไม่ |
| การทดสอบขอบเขตกว้างขึ้น | ฟังก์ชันข้างเคียงเสียหรือไม่ |

ไดเรกทอรีแบบฝึกนี้มีการทดสอบเพียงชุดเดียว ในโปรเจกต์จริงยังต้องรัน lint, type check และการทดสอบทั้งชุดตาม `AGENTS.md`

## 7. ขั้นที่ห้า: Review

```text
ตรวจการแก้ครั้งนี้โดยไม่แก้ไฟล์ ให้แสดง findings ก่อน แล้วค่อยสรุป:
- แก้การแปลงเปอร์เซ็นต์จริงหรือเพียงผ่อนการทดสอบ
- เปลี่ยน function signature หรือตรรกะที่ไม่เกี่ยวข้องหรือไม่
- ครอบคลุมรถเข็นว่าง ไม่มีส่วนลด และส่วนลด 10% หรือไม่
- ยังมีความเสี่ยงด้านความแม่นยำของยอดเงินใดที่อยู่นอกขอบเขตกรณีนี้
```

คนยังต้องยืนยันว่าไม่มี dependency เพิ่มเติม log สำหรับ debug การ format ทั้งไฟล์ หรือการดำเนินการ Git

## 8. ความล้มเหลวและการกู้คืน

| ปัญหา | วิธีจัดการ |
|---|---|
| การทดสอบเริ่มต้นไม่ล้มเหลว | ตรวจว่ารัน `work/cart.test.js` เก็บงานที่แก้ไว้ แล้วเริ่มในไดเรกทอรีแบบฝึกหัดอีกชุดที่คัดลอกจากต้นฉบับที่ยังไม่ถูกแก้ |
| แก้การทดสอบแล้วจึงเขียว | เทียบเทสต์กับต้นฉบับ คืนเงื่อนไขตรวจสอบในสำเนาให้เหมือนเดิม แล้วแก้เฉพาะ `work/cart.js` |
| การทดสอบที่เกี่ยวข้องยังล้มเหลว | เปรียบเทียบค่าที่ล้มเหลว และตรวจว่าวาง `/ 100` ผิดตำแหน่งหรือไม่ |
| การทดสอบทั้งชุดมีความล้มเหลวใหม่ | กลับไปวิเคราะห์สาเหตุต้นตอ แล้วตรวจพฤติกรรมสาธารณะและขอบเขตการเปลี่ยนแปลง |
| การทดสอบล้มเหลวเป็นครั้งคราว | ทำให้สภาพแวดล้อมทดสอบเสถียรก่อน ห้ามใช้ไฟเขียวครั้งเดียวเป็นหลักฐาน |

## 9. ย้ายจากแบบฝึกไปยัง repository จริง

เปลี่ยนพาธตัวอย่างเป็นไฟล์ของคุณ แต่คงโครงสร้างหลักฐานไว้:

```text
เป้าหมาย: แก้【พฤติกรรมผิดที่สังเกตได้】
คำสั่งทำซ้ำ: 【คำสั่งที่แน่นอน】 ปัจจุบันล้มเหลวอย่างเสถียรที่【assertion สำคัญ】
ขอบเขต: แก้เฉพาะ【ไฟล์ implementation】และการทดสอบที่จำเป็น ห้าม refactor หรืออัปเกรด dependency
การยอมรับ: การทดสอบเดิมที่ล้มเหลวผ่าน การทดสอบขอบเขตใหม่ผ่าน 【คำสั่งทั้งชุด】ผ่าน และ diff ไม่มีการเปลี่ยนแปลงที่ไม่เกี่ยวข้อง
สิทธิ์: ห้าม push เผยแพร่ หรือแก้ข้อมูล production หากต้องใช้สิทธิ์เพิ่มเติม ให้หยุดและอธิบายก่อน
เริ่มจากระบุต้นเหตุและความเสี่ยงแบบอ่านอย่างเดียว รอฉันยืนยันแผนแล้วค่อยแก้
```

## 10. เก็บเป็นความรู้ใช้ซ้ำ

- หาก bug ประเภทนี้เกิดซ้ำ ให้เพิ่มข้อตกลงหนึ่งข้อใน `AGENTS.md`
- สกัดเป็น Skill `regression-guard` ได้ โดยบังคับให้บันทึกหลักฐานไฟแดง ไฟเขียว และ regression
- เพิ่มการทดสอบขอบเขตที่เกิดบ่อยเข้า CI แทนการเก็บไว้เฉพาะในบทสนทนา

## 11. บทที่เกี่ยวข้อง

- [วินิจฉัยก่อนแก้](/th/cases/workflows/diagnose-before-fixing/)
- [เส้นทางเรียนรู้สำหรับนักพัฒนา](/th/guide/learning-paths/developer/)
- [รันการทดสอบ](/th/guide/quality/run-tests/)
- [ตรวจ diff](/th/guide/quality/review-diffs/)
- [กำหนดนิยามเสร็จสมบูรณ์](/th/prompts/define-done/)
