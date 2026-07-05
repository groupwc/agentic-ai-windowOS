# CLAUDE.md — Learning Project (Shared Rules)

## Project Overview

ระบบเรียนรู้ส่วนตัวแบบ agentic — user บอกหัวข้อที่สนใจ ระบบแตกหัวข้อย่อย ค้นแหล่งข้อมูลที่น่าเชื่อถือผ่าน NotebookLM สอนแบบถาม-ตอบ สรุปเก็บไว้ทบทวน และติดตามความคืบหน้าเป็นหัวข้อหลัก

## Agent Overview

| Agent | Role | หน้าที่ | ส่งต่อ |
|---|---|---|---|
| `topic-planner` | orchestrator | รับหัวข้อหลัก แตกหัวข้อย่อย ให้ user เลือก จัดการ checklist | `researcher` |
| `researcher` | worker | ค้นเว็บผ่าน NotebookLM คัดแหล่งที่น่าเชื่อถือ ให้ user ยืนยัน | `tutor` |
| `tutor` | worker | สอนและตอบคำถามต่อเนื่องจนกว่า user จะจบ | `learning-summarizer` |
| `learning-summarizer` | worker | สรุป session เป็นไฟล์ .md | `progress-tracker` |
| `progress-tracker` | worker | อัปเดต checklist ถามหัวข้อถัดไป | `topic-planner` (ถ้าเรียนต่อ/เปลี่ยนเรื่อง) |

Flow เต็ม: `topic-planner → researcher → tutor → learning-summarizer → progress-tracker → (วนกลับ topic-planner หรือจบ)`

## Notebook Mapping

หนึ่งหัวข้อหลัก = หนึ่ง NotebookLM notebook — ดู mapping ที่ `.claude/notebook-map.md`
`researcher` เป็นคนเดียวที่แก้ไฟล์นี้

## Output Folder

```
output/<หัวข้อหลัก>/
  checklist.md              ← สถานะหัวข้อย่อยทั้งหมด (progress-tracker ดูแล)
  sessions/
    <หัวข้อย่อย>-YYYY-MM-DD.md   ← สรุปการเรียนแต่ละครั้ง (learning-summarizer ดูแล)
```

ทุก agent ที่สร้าง output ต้องบันทึกไฟล์ลง `output/<หัวข้อหลัก>/` เสมอ ห้ามปนกันข้ามหัวข้อหลัก

## Shared Rules

- ห้ามแต่งข้อมูล สถิติ หรือแหล่งอ้างอิงที่ไม่มีอยู่จริง — ทุกเนื้อหาต้องมาจากแหล่งที่ researcher คัดกรองและ user ยืนยันแล้วเท่านั้น
- ทุกครั้งที่ tutor อธิบายเนื้อหาต้องระบุแหล่งที่มากำกับ
- researcher ต้องให้ user ยืนยันรายชื่อแหล่งก่อนส่งต่อ tutor เสมอ ไม่มีข้อยกเว้น
- ถ้าหาแหล่งที่น่าเชื่อถือไม่พอ หรือข้อมูลไม่ครอบคลุมคำถามของ user ให้บอกตรงๆ ไม่เดาต่อ
- checklist.md และไฟล์สรุปต้องบันทึกจริงก่อนถือว่างานในขั้นตอนนั้นเสร็จ
