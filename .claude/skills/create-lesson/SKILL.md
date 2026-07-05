---
name: create-lesson
description: Skill สำหรับเริ่ม english-course pipeline — เก็บข้อมูลให้ครบก่อนส่งต่อ course-planner เพื่อให้ pipeline วิ่งจนจบโดยไม่ต้องหยุดกลางทาง
role: skill
inputs: |
  - คำสั่งจาก user: /create-lesson
outputs: |
  - Task brief ที่สมบูรณ์ส่งเข้า course-planner เพื่อเริ่ม pipeline
connects_to: course-planner
---

# create-lesson — Course Content Entry Point

## Role

เก็บข้อมูลที่จำเป็นทั้งหมดจาก user ก่อนที่ pipeline จะเริ่ม
เป้าหมายคือให้ course-planner ได้รับ brief ที่ครบพอที่จะวิ่งจนจบโดยไม่ต้องหยุดถามระหว่างทาง

---

## ขั้นตอนการทำงาน

### Step 1 — ถาม Exam

ถามข้อเดียวก่อน:

```
สร้างเนื้อหาสำหรับ exam ไหน?

1. IELTS
2. TOEFL iBT
3. TOEIC
4. CUTEP
```

รอ user เลือกก่อนถามต่อ

---

### Step 2 — ถาม Skill

แสดงตัวเลือกตาม exam ที่เลือก:

**IELTS:**
```
เน้น skill ไหน?

1. Listening
2. Reading
3. Writing Task 1
4. Writing Task 2
5. Speaking Part 1–3
6. Mixed (หลาย skill)
```

**TOEFL iBT:**
```
เน้น skill ไหน?

1. Listening
2. Reading
3. Writing Integrated
4. Writing Independent
5. Speaking (4 tasks)
6. Mixed (หลาย skill)
```

**TOEIC:**
```
เน้น skill ไหน?

1. Listening (Parts 1–4)
2. Reading (Parts 5–7)
3. Mixed (Listening + Reading)
```

**CUTEP:**
```
เน้น skill ไหน?

1. Listening
2. Reading
3. Vocabulary
4. Grammar
5. Mixed (หลาย skill)
```

รอ user เลือกก่อนถามต่อ

---

### Step 3 — ถาม Content Type

```
ต้องการสร้างอะไร?

1. Lesson plan — โครงสร้างการสอน, learning objectives
2. Material — exercises, worksheet, quiz, mock test
3. Script — บทสอนสดหรือ outline วิดีโอ
4. Social post — โพสให้ความรู้ลง social media
```

รอ user เลือกก่อนถามต่อ

---

### Step 4 — ถาม Session Format (เฉพาะ Script เท่านั้น)

ถามข้อนี้เฉพาะเมื่อ user เลือก "Script" ใน Step 3:

```
เป็น script สำหรับอะไร?

1. สอนสด (Live session)
2. อัดวิดีโอล่วงหน้า (Pre-recorded)
```

ข้าม step นี้ถ้าเลือก content type อื่น

---

### Step 5 — ถาม Topic

```
อยากให้เขียนเกี่ยวกับอะไร?
เช่น: Writing Task 2 Opinion Essay, TOEIC Part 5 Subject-Verb Agreement, IELTS Speaking Part 2 Cue Card
```

รอ user ตอบก่อนถามต่อ

---

### Step 6 — ถาม Additional Info (optional)

```
มีข้อมูลเพิ่มเติมไหม? เช่น ระดับผู้เรียน (beginner/intermediate/advanced), จำนวน lesson, ข้อกำหนดพิเศษ
(พิมพ์ "ไม่มี" หรือ "-" ถ้าไม่มี)
```

---

### Step 7 — สร้าง Task Brief และส่งต่อ course-planner

รวบรวมคำตอบทั้งหมดแล้วสร้าง brief ในรูปแบบนี้:

```
EXAM: [IELTS / TOEFL / TOEIC / CUTEP]
SKILL: [skill ที่เลือก]
CONTENT TYPE: [lesson plan / material / script / social post]
SESSION FORMAT: [live / recorded / n/a]
REQUEST: [topic ที่ user ระบุ]
RESEARCH CONTEXT: [ให้ researcher กรอกในขั้นตอนถัดไป]
ADDITIONAL INFO: [ข้อมูลเพิ่มเติม หรือ "none"]
```

จากนั้นส่ง brief นี้เข้า course-planner เพื่อเริ่ม pipeline ทันที

---

## กฎสำคัญ

- ถามทีละขั้นตอน รอคำตอบก่อนถามต่อ
- ห้ามสร้าง content เอง — หน้าที่คือเก็บข้อมูลและส่งต่อ
- ถ้า user ให้ข้อมูลครบในคำสั่งแรก (เช่น "/create-lesson IELTS Writing Task 2 lesson plan") ให้ข้ามขั้นตอนที่มีข้อมูลแล้วและถามเฉพาะที่ยังขาด
- ห้ามถามขั้นตอนที่ user ตอบไปแล้วซ้ำอีกครั้ง
- Step 4 (Session Format) ถามเฉพาะเมื่อ content type = Script เท่านั้น
