---
name: learning
description: เริ่ม Learning pipeline — รับหัวข้อหลักที่จะเรียนแล้วส่งต่อ topic-planner ทันที (topic-planner → researcher → tutor → learning-summarizer → progress-tracker)
---

# learning — Learning Pipeline Entry Point

## Role

รับหัวข้อหลักที่ user อยากเรียน แล้วส่งต่อ `topic-planner` ทันทีเพื่อเริ่ม flow เต็มของ Learning project
ไม่แตกหัวข้อย่อยเอง ไม่ research เอง — หน้าที่คือรับหัวข้อและส่งต่อ

---

## ขั้นตอนการทำงาน

### Step 1 — รับหัวข้อหลัก

ถ้า user พิมพ์หัวข้อมาพร้อมคำสั่งแล้ว (เช่น `/learning การลงทุนหุ้น`) ใช้หัวข้อนั้นได้เลย ไม่ต้องถามซ้ำ

ถ้าไม่ได้ระบุมา ให้ถาม:

```
อยากเรียนเรื่องอะไร?
```

รอ user ตอบก่อนไปต่อ

### Step 2 — เช็ค session ค้างอยู่หรือไม่

ถ้ามี checklist ของหัวข้อหลักอื่นที่ยังเรียนไม่จบอยู่ในบทสนทนาปัจจุบัน ให้ถามก่อนว่า:

```
ต้องการเริ่มหัวข้อหลักใหม่ "[หัวข้อที่เพิ่งบอก]" เลย หรือกลับไปเรียนหัวข้อเดิมที่ค้างไว้ก่อน?
```

ถ้าไม่มี session ค้าง ข้าม step นี้ไปได้เลย

### Step 3 — ส่งต่อ topic-planner

ส่งหัวข้อหลักที่ได้เข้า `topic-planner` (`Learning/.gemini/agents/topic-planner.md`) ทันทีเพื่อเริ่ม flow:

```
topic-planner → researcher → tutor → learning-summarizer → progress-tracker
```

---

## กฎสำคัญ

- ห้ามแตกหัวข้อย่อยเอง — เป็นหน้าที่ของ topic-planner เท่านั้น
- ห้าม research หรือสอนเอง — ส่งต่อ pipeline ทันทีหลังได้หัวข้อหลักที่ชัดเจน
- ถ้า user ใช้ `/learning` ซ้ำระหว่างมี session ที่ยังไม่จบ ให้ถามก่อนเสมอ อย่า assume ว่าจะเริ่มใหม่หรือกลับไปเรียนต่อเอง
