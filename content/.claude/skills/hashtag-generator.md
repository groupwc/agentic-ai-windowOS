---
name: hashtag-generator
description: Skill สำหรับสร้าง hashtag set ที่เหมาะสมตาม platform และ content type — ผสมระหว่าง broad, niche, และ Thai/English hashtag
role: skill
inputs: |
  - Content topic หรือ approved draft
  - Service (film-scanning / shutterspacex / course-promo)
  - Platform เป้าหมาย
outputs: |
  - Hashtag set พร้อมใช้งาน จำนวนตาม platform spec
  - แบ่งเป็น broad / niche / brand (ถ้ามี)
connects_to: Main Claude
---

# hashtag-generator — Hashtag Generator Skill

## จำนวน Hashtag ตาม Platform

| Platform | จำนวนที่แนะนำ |
|---|---|
| Facebook | 3–5 อัน |
| Instagram | 5–15 อัน |
| TikTok | 3–5 อัน |
| X (Twitter) | 1–2 อัน |
| YouTube | ไม่ใส่ใน description — แจ้งแยก |

## Hashtag Tiers

ทุก set ควรมีครบ 3 ระดับ:

**Broad** — ค้นหาเยอะ แต่ competition สูง
ใช้ 1–2 อัน เพื่อเพิ่ม reach

**Niche** — เฉพาะกลุ่ม engagement ดีกว่า
ใช้เป็นหลัก

**Local / Thai** — เข้าถึงผู้ใช้ไทย
ใช้เมื่อ content เป็นภาษาไทยหรือกลุ่มเป้าหมายอยู่ในไทย

---

## Hashtag Sets ตาม Service

### Film Scanning
```
Broad:    #filmphotography #analog #filmisnotdead
Niche:    #filmscanning #analogphotography #shootfilm #35mm #filmphoto
Thai:     #ฟิล์ม #ถ่ายฟิล์ม #สแกนฟิล์ม #ฟิล์มกล้อง
```

### Shutterspacex — Portrait / Event
```
Broad:    #photographer #portrait #photography
Niche:    #portraitphotography #eventphotography #graduationphoto #weddingphoto
Thai:     #ช่างภาพ #ถ่ายรูป #รับถ่ายรูป #ถ่ายภาพบุคคล #Shutterspacex
```

### Shutterspacex — Café / Venue Review
```
Broad:    #cafehop #foodphotography #cafe
Niche:    #cafereview #coffeeshop #cafevibes #cafeaesthetic
Thai:     #คาเฟ่ #รีวิวคาเฟ่ #คาเฟ่ไทย #ร้านกาแฟ #checkin
```

### Course Promo — Exam Focus
```
Broad:    #English #learnenglish #IELTS
Niche:    #IELTSprep #TOEICprep #englishcourse #studyenglish
Thai:     #เรียนภาษาอังกฤษ #ติวIELTS #ติวTOEIC #คอร์สภาษาอังกฤษ
```

### Course Promo — General English
```
Broad:    #learnenglish #English #speakenglish
Niche:    #englishlearning #englishpractice #everydayenglish
Thai:     #เรียนภาษาอังกฤษ #ฝึกภาษาอังกฤษ #ภาษาอังกฤษ
```

---

## กฎสำคัญ

- อัปเดต hashtag sets เมื่อมีชื่อ brand หรือ campaign ใหม่
- ถ้า user มี brand hashtag เฉพาะให้ใส่เพิ่มในทุก set
- ห้ามใช้ hashtag ที่ไม่เกี่ยวข้องกับ content เพื่อเพิ่ม reach
- TikTok และ X ให้เลือก hashtag ที่ trending ในช่วงนั้นด้วย ถ้าทราบ
