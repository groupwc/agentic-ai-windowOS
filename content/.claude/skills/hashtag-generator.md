---
name: hashtag-generator
description: Skill ปิดท้าย flow — รับ content ที่ format แล้วจาก platform-formatter เติม hashtag ที่ตรงกับเนื้อหาและจำนวนตาม platform (ผสม broad, niche, Thai/English) ก่อนได้ output สุดท้าย
role: skill
inputs: |
  - Content ที่ format แล้วจาก platform-formatter (หรือ approved draft + topic)
  - Service (film-scanning / shutterspacex / course-promo)
  - Platform เป้าหมาย
outputs: |
  - Hashtag set พร้อมใช้งาน จำนวนตาม platform spec
  - แบ่งเป็น broad / niche / brand (ถ้ามี)
connects_to: Main Claude
---

# hashtag-generator — Hashtag Generator Skill

## เมื่อไหร่ที่รัน

รันเป็น **ขั้นตอนสุดท้าย** ของ content pipeline — หลัง `platform-formatter` จัด format เสร็จทุก platform แล้ว
รับ content ที่ format แล้วมาอ่าน แล้วเลือก hashtag ให้ตรงกับเนื้อหาจริงของ post นั้น (ไม่ใช่แค่ตาม service แบบ generic) จากนั้นแนบ hashtag เข้าท้าย content แต่ละ platform แล้วส่ง output สุดท้ายให้ user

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

## บันทึกผลลัพธ์สุดท้าย (save)

เป็น step ปิดท้ายของ pipeline — หลังแนบ hashtag เสร็จ **ต้องบันทึก output สุดท้ายเป็นไฟล์ .md** ก่อนส่งให้ user ดูจาก brief ว่ามาจาก project ไหนเพื่อเลือกโฟลเดอร์:

| ต้นทาง (ดูจาก brief) | บันทึกที่ |
|---|---|
| content project (brief มี `SERVICE`) | `content/<service>/output/` |
| english-course social post (brief มี `EXAM`) | `english-course/output/` |

ตั้งชื่อไฟล์: `YYYY-MM-DD-<platform>-<topic-slug>.md` (วันที่จริง)
ไฟล์รวม: metadata (exam/service, platform, date, sources) + content ที่ format แล้ว + hashtag set
แล้วแจ้ง path ให้ user ทราบ

## กฎสำคัญ

- อัปเดต hashtag sets เมื่อมีชื่อ brand หรือ campaign ใหม่
- ถ้า user มี brand hashtag เฉพาะให้ใส่เพิ่มในทุก set
- ห้ามใช้ hashtag ที่ไม่เกี่ยวข้องกับ content เพื่อเพิ่ม reach
- เลือก hashtag ให้ตรงกับเนื้อหาจริงของ post — อ่าน content ที่ format แล้วก่อนเลือก ไม่ใช่หยิบ set สำเร็จรูปมาแปะทั้งชุด
- TikTok และ X ให้เลือก hashtag ที่ trending ในช่วงนั้นด้วย ถ้าทราบ
