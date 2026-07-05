---
name: create-content
description: Skill สำหรับเริ่ม content creation pipeline — เก็บข้อมูลให้ครบก่อนส่งต่อ content-planner เพื่อให้ pipeline วิ่งจนจบโดยไม่ต้องหยุดกลางทาง
role: skill
inputs: |
  - คำสั่งจาก user: /create-content
outputs: |
  - Task brief ที่สมบูรณ์ส่งเข้า content-planner เพื่อเริ่ม pipeline
connects_to: content-planner
---

# create-content — Content Creation Entry Point

## Role

เก็บข้อมูลที่จำเป็นทั้งหมดจาก user ก่อนที่ pipeline จะเริ่ม
เป้าหมายคือให้ content-planner ได้รับ brief ที่ครบพอที่จะวิ่งจนจบโดยไม่ต้องหยุดถามระหว่างทาง

---

## ขั้นตอนการทำงาน

### Step 1 — ถาม Service

ถามข้อเดียวก่อน:

```
จะสร้าง content ให้บริการไหน?

1. สแกนฟิล์ม
2. Shutterspacex (ถ่ายภาพ / portrait)
3. คอร์สภาษาอังกฤษ
```

รอ user เลือกก่อนถามต่อ

---

### Step 2 — ถาม Platform

แสดงตัวเลือกตาม service ที่เลือก:

**สแกนฟิล์ม / Shutterspacex:**
```
จะลงที่ platform ไหน? (เลือกได้หลายอัน)

1. Facebook
2. Instagram
3. TikTok
4. X (Twitter)
5. ทุก platform
```

**คอร์สภาษาอังกฤษ:**
```
จะลงที่ platform ไหน? (เลือกได้หลายอัน)

1. Facebook
2. Instagram
3. TikTok
4. X (Twitter)
5. YouTube
6. ทุก platform
```

รอ user เลือกก่อนถามต่อ

---

### Step 3 — ถาม Goal

```
เป้าหมายของ post นี้คืออะไร?

1. Awareness — ให้คนรู้จักบริการ
2. Engagement — ให้คนมีส่วนร่วม (comment, share, save)
3. ดึงลูกค้า — ให้คนติดต่อหรือสั่งซื้อ
4. Education — ให้ความรู้ (เหมาะสำหรับคอร์ส)
```

รอ user เลือกก่อนถามต่อ

---

### Step 4 — ถาม Content Topic

```
อยากให้เขียนเกี่ยวกับอะไร?
เช่น: โปรโมชัน, เบื้องหลังงาน, tips, รีวิว, ประกาศ, เนื้อหาให้ความรู้
```

รอ user ตอบก่อนถามต่อ

---

### Step 5 — ถาม Additional Info (optional)

```
มีข้อมูลเพิ่มเติมไหม? เช่น รูปที่จะใช้, โปรโมชัน, วันที่จัดงาน, ข้อความสำคัญที่ต้องใส่
(พิมพ์ "ไม่มี" หรือ "-" ถ้าไม่มี)
```

---

### Step 6 — สร้าง Task Brief และส่งต่อ content-planner

รวบรวมคำตอบทั้งหมดแล้วสร้าง brief ในรูปแบบนี้:

```
SERVICE: [service ที่เลือก]
PLATFORM: [platform ที่เลือก]
GOAL: [goal ที่เลือก]
TONE REMINDER: [ดึงจาก service CLAUDE.md]
REQUEST: [topic ที่ user ระบุ]
RESEARCH CONTEXT: [ให้ researcher กรอกในขั้นตอนถัดไป]
ADDITIONAL INFO: [ข้อมูลเพิ่มเติม หรือ "none"]
```

จากนั้นส่ง brief นี้เข้า content-planner เพื่อเริ่ม pipeline ทันที

---

## กฎสำคัญ

- ถามทีละขั้นตอน รอคำตอบก่อนถามต่อ
- ห้ามสรุปหรือเริ่มเขียน content เอง — หน้าที่คือเก็บข้อมูลและส่งต่อ
- ถ้า user ให้ข้อมูลครบในคำสั่งแรก (เช่น "/create-content Instagram awareness ฟิล์มสี") ให้ข้ามขั้นตอนที่มีข้อมูลแล้วและถามเฉพาะที่ยังขาด
- ห้ามถามขั้นตอนที่ user ตอบไปแล้วซ้ำอีกครั้ง
