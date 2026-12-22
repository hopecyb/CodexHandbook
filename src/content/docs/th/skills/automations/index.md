---
legacyVerification:
  status: "verified"
  products: "ChatGPT Web / Mobile App / Desktop App; CLI และ IDE ใช้สำหรับเตรียมและทดสอบเท่านั้น ไม่มีอินเทอร์เฟซจัดการ"
  checkedAt: "2026-11-19"
title: Automations และ Scheduled tasks
description: รันงานที่ตรวจสอบแล้วใน ChatGPT ตามเวลา หรือตามเหตุการณ์จาก App ที่รองรับ
locale: th
source_locale: zh-CN
source_revision: 'f31f352'
translation_status: draft
translated_at: '2026-12-22'
---

Automations รันตามเวลาได้ และในบัญชีที่มีสิทธิ์ยังทริกเกอร์ด้วยเหตุการณ์จาก App ที่รองรับได้ เหมาะกับรายงานเป็นคาบ การติดตามต่อเนื่อง และสตรีมเหตุการณ์ที่จำกัดขอบเขต แต่ยังไม่เท่ากับ webhook แบบใดก็ได้หรือ CI automation ทั่วไป

![ภาพประกอบ: สายพานวนอยู่เหนือนาฬิกาเรือนใหญ่และปฏิทิน การ์ดงานที่ตรวจสอบแล้วรันตามเวลาและสร้างรายงาน ผู้ตรวจที่เป็นมนุษย์อ่านรายงานแล้วกดถูกใจ และกดพักได้ทุกเมื่อ](/illustrations/th/automations-schedule.webp)

## ตัดสินก่อนว่าเหมาะหรือไม่

| เหมาะ | ไม่เหมาะ |
|---|---|
| แหล่งอินพุตเสถียรและผลลัพธ์ตรวจทานได้ | ต้องนิยามปัญหาใหม่ทุกครั้ง |
| ขับเคลื่อนด้วยเวลา/ช่วงห่าง หรือเหตุการณ์จาก App ที่รองรับ | webhook แบบกำหนดเองใด ๆ หรือเหตุการณ์รีโพซิทอรีที่ไม่รองรับ |
| การตรวจ read-only, สรุป หรือ draft | merge main branch หรือ bulk delete แบบไม่มีผู้ดูแล |
| มีเงื่อนไข “ไม่มีการเปลี่ยนแปลง” และหยุดที่ชัด | ลองใหม่ไม่สิ้นสุดหลังล้มเหลว |

## จุดจัดการปัจจุบัน

- สร้างและจัดการจากจุดเข้าที่ใช้ได้ในปัจจุบันบน ChatGPT Web, มือถือ หรือ Desktop App จุดเข้าที่เห็นขึ้นอยู่กับบัญชี แพ็กเกจ และลำดับการเปิดให้ใช้
- Codex CLI และ IDE extension ไม่มีอินเทอร์เฟซจัดการ Scheduled task แต่เหมาะสำหรับทดสอบพรอมป์ Skill หรือสคริปต์ก่อน
- Desktop App ให้ task ใช้โปรเจกต์ในเครื่องหรือ worktree ที่แยกได้ แต่ต้องเปิดเครื่อง App ทำงาน และโปรเจกต์ยังอยู่บนดิสก์
- Scheduled task บน Web ใช้บริบทที่อัปโหลด เครื่องมือเชื่อมต่อ Skills และ Plugins ได้ แต่เข้าถึงโฟลเดอร์ในเครื่องโดยตรงไม่ได้

## ขอบเขตการทริกเกอร์สามแบบ

| ประเภท | ตัวอย่าง | จุดเข้าที่เหมาะ |
|---|---|---|
| ทริกเกอร์ด้วยเวลา | สร้างรายงานทุกวันจันทร์ | Scheduled task |
| เหตุการณ์จาก App ที่รองรับ | GitHub PR review, comment, commit update, merge; เหตุการณ์ที่รองรับแล้วของ Gmail/Slack ฯลฯ | Automation / Team Task โดยยึดเมนู connector ปัจจุบัน |
| เหตุการณ์รีโพซิทอรี/ระบบใด ๆ | webhook กำหนดเอง, pipeline ของ push ใด ๆ | CI, GitHub Actions, webhook หรือ SDK |

## จุดเริ่มในชุดนี้

- [คู่มือ Scheduled task ฉบับเต็ม](/th/skills/automations/scheduled-tasks/): เลือกวิธีรัน เขียนพรอมป์ที่ทนทาน ตั้งสิทธิ์ และเกณฑ์การยอมรับ

## แหล่งข้อมูลทางการ

- [OpenAI: Scheduled tasks](https://learn.chatgpt.com/docs/automations)
- [OpenAI: What’s new](https://learn.chatgpt.com/docs/whats-new)
