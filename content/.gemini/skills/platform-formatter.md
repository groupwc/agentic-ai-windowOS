---
name: platform-formatter
description: Skill สำหรับแปลง approved content draft ให้ตรงกับ format ของแต่ละ platform — ปรับความยาว line break emoji และ structure ตาม platform เป้าหมาย
role: skill
inputs: |
  - Approved draft จาก content-reviewer
  - Platform เป้าหมาย (Facebook / Instagram / TikTok / X / YouTube)
outputs: |
  - Content ที่พร้อม post บน platform นั้นทันที
  - ถ้าหลาย platform ให้ output แยกเป็นชุด
connects_to: hashtag-generator
---

# platform-formatter — Platform Formatter Skill

## Platform Specifications

### Facebook
- **ความยาว:** ไม่จำกัด แต่ optimal คือ 80–250 คำ
- **Format:** ย่อหน้าสั้น, เว้นบรรทัดระหว่าง section
- **Emoji:** ใช้ได้ปานกลาง — เสริม ไม่ใช่แทนข้อความ
- **CTA:** ท้าย post เสมอ
- **Hashtag:** 3–5 อัน วางท้ายสุด

### Instagram
- **ความยาว:** 125–300 คำ (150 ตัวอักษรแรกสำคัญที่สุด — ก่อน "more")
- **Format:** เว้นบรรทัดทุก 1–2 ประโยค เพื่อให้อ่านง่ายบนมือถือ
- **Emoji:** ใช้ได้ — ช่วยแบ่ง section และเพิ่ม visual rhythm
- **CTA:** "ลิงก์ใน bio" หรือ "DM มาได้เลย"
- **Hashtag:** 5–15 อัน วางท้ายสุดหรือในคอมเมนต์แรก

### TikTok
- **ความยาว:** สั้นมาก 50–100 คำ — caption เสริม video ไม่ใช่แทน
- **Format:** ประโยคสั้น กระชับ อ่านไว
- **Emoji:** ใช้ได้มาก — เหมาะกับ platform
- **CTA:** สั้นและตรง เช่น "ลิงก์ใน bio 👆"
- **Hashtag:** 3–5 อัน เน้น trending + niche

### X (Twitter)
- **ความยาว:** ไม่เกิน 280 ตัวอักษร
- **Format:** ถ้าเนื้อหายาวให้แบ่งเป็น thread (ระบุ 1/, 2/, 3/)
- **Emoji:** ใช้น้อย — เฉพาะที่จำเป็น
- **CTA:** สั้นมาก
- **Hashtag:** 1–2 อัน เท่านั้น

### YouTube
- **Title:** 60–70 ตัวอักษร, keyword ที่ค้นหาได้, บอก value ทันที
- **Description:** 150–300 คำ — ย่อหน้าแรกสำคัญที่สุด
  - บรรทัดที่ 1–2: สรุป video คืออะไร
  - Timestamp (ถ้ามี)
  - CTA (สมัครเรียน, subscribe, link)
- **Tags:** ไม่ต้องสร้างใน description — แจ้ง user แยกต่างหาก

---

## Multi-Platform Output Format

ถ้าต้องการหลาย platform ให้แยก output ชัดเจน:

```
--- FACEBOOK ---
[content]

--- INSTAGRAM ---
[content]

--- TIKTOK ---
[content]

--- X ---
[content]
```

## ขั้นตอนสุดท้าย — ส่งต่อ hashtag-generator

หลัง format ครบทุก platform แล้ว ส่งต่อ `hashtag-generator` เพื่อเติม hashtag ที่ตรงกับเนื้อหาและจำนวนตาม spec ของแต่ละ platform — เป็นขั้นตอนปิดท้ายก่อนได้ output สุดท้าย

## กฎสำคัญ

- ห้ามเปลี่ยน message หรือ key content — ปรับได้เฉพาะ format และความยาว
- ถ้าต้องตัดเนื้อหาออกให้ตัดส่วนที่ไม่ใช่ hook, key message, หรือ CTA
- YouTube title และ description ให้สร้างแยกจาก social media caption เสมอ
- ห้ามจบ flow เอง — ต้องส่งต่อ hashtag-generator ก่อนเสมอ
