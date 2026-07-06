---
name: exam-formatter
description: Skill สำหรับ format output ให้ตรงกับ spec ของแต่ละ exam — ปรับ question format, word count, instruction style, และ scoring notes ตาม exam จริง
role: skill
inputs: |
  - Approved draft จาก content-reviewer
  - Exam type (IELTS / TOEFL / TOEIC / CUTEP)
  - Content type (lesson plan / material / script / social post)
outputs: |
  - Output ที่ format ถูกต้องตาม exam spec พร้อมใช้งาน
connects_to: Antigravity
---

# exam-formatter — Exam Formatter Skill

## Role

ปรับ format ของ output ให้ตรงกับ exam spec จริง
ไม่เปลี่ยน content — ปรับเฉพาะ format, structure, instruction style, และ labels

---

## IELTS Format Specs

**Listening / Reading Questions:**
- คำสั่ง: ใช้ภาษาเดียวกับ exam จริง เช่น "Choose the correct letter, A, B or C"
- Completion: ระบุ word limit "Write NO MORE THAN TWO WORDS"
- True/False/NG: ใช้ label "TRUE / FALSE / NOT GIVEN" เสมอ

**Writing Task 1:**
- คำสั่ง: "The chart below shows... Summarise the information..."
- ระบุ: minimum 150 words
- Label: Academic Report

**Writing Task 2:**
- คำสั่ง: ระบุ type (Opinion / Discussion / Problem-Solution / Two-part question)
- ระบุ: minimum 250 words, "Give reasons for your answer and include any relevant examples"

**Speaking:**
- Part 2: ใช้ cue card format — หัวข้อหลัก + 3–4 bullet points + "You should say:"
- ระบุเวลา: "You will have 1 minute to prepare. Then speak for 1–2 minutes."

---

## TOEFL iBT Format Specs

**Reading:** ระบุ passage source type (academic article / textbook)
**Listening:** ระบุ context "A professor is giving a lecture about..."
**Speaking Task 1:** "Express and support your personal opinion. Preparation: 15 sec / Response: 45 sec"
**Speaking Tasks 2–4:** ระบุ integrated source (reading + lecture)
**Writing Task 1 (Integrated):** "Summarize the points made in the lecture... how they cast doubt on the reading"
**Writing Task 2 (Academic Discussion):** ระบุ professor's question + 2 student responses

---

## TOEIC Format Specs

**Part 1:** "Look at the picture. Choose the statement that best describes the picture."
**Part 2:** "Listen to the question. Choose the best response." — 3 choices (A/B/C)
**Part 3 & 4:** ระบุ "Questions X–Y refer to the following conversation/talk"
**Part 5:** ระบุ "Choose the word or phrase that best completes the sentence"
**Part 6:** ระบุ "Questions X–Y refer to the following letter/email/memo"
**Part 7:** ระบุ document type และ "Questions X–Y refer to the following..."

---

## CUTEP Format Specs

**Listening:** ระบุ situation type (conversation / announcement / short talk)
**Vocabulary:** "Choose the word or phrase that is closest in meaning to the underlined word"
**Grammar:** "Choose the best answer to complete the sentence"
**Reading Comprehension:** ระบุ passage + "Questions X–Y refer to the passage above"

---

## Social Content — No Format Change

Social media posts ไม่ต้องผ่าน exam-formatter สำหรับ format
ถ้าต้องการ format ตาม platform ให้ใช้ skill จาก content project แทน:
`C:/Users/PC/OneDrive/groupwc/Desktop/agentic-ai/content/.gemini/skills/platform-formatter.md`

---

## บันทึกผลลัพธ์สุดท้าย (save)

เป็น step ปิดท้ายของ pipeline สำหรับงาน lesson plan / material / script — หลัง format ตาม exam spec เสร็จ **ต้องบันทึกเป็นไฟล์ .md ลง `english-course/output/`** ก่อนส่งให้ user

ตั้งชื่อไฟล์: `YYYY-MM-DD-<exam>-<skill>-<content-type>.md` (วันที่จริง)
ไฟล์รวม metadata (exam, skill, content type, date, source) + เนื้อหาที่ format แล้ว
แล้วแจ้ง path ให้ user ทราบ

(social post ไม่ผ่าน exam-formatter — จะถูก platform-formatter → hashtag-generator บันทึกลง `english-course/output/` แทน)

## กฎสำคัญ

- ห้ามเปลี่ยน content — ปรับเฉพาะ format และ labels
- ถ้า format ของ draft ขัดกับ exam spec ให้แจ้ง user ก่อนแก้
- ระบุ exam และ content type ไว้ต้น output ทุกครั้ง
