# Learning — Map of Content

ระบบเรียนรู้ส่วนตัวแบบ agentic: บอกหัวข้อที่สนใจ → เลือกหัวข้อย่อย → ระบบค้นแหล่งที่น่าเชื่อถือ → สอนแบบถาม-ตอบ → สรุปเก็บไว้ → ติดตามความคืบหน้า

กฎรวมของโปรเจกต์อยู่ที่ [`AGENTS.md`](./AGENTS.md)

## Flow

```
user บอกหัวข้อหลัก
      │
      ▼
topic-planner ──(แตกหัวข้อย่อย + ให้เลือก)──┐
      │                                      │
      ▼                                      │
  researcher ──(ค้น NotebookLM + ให้ user ยืนยันแหล่ง)
      │
      ▼
    tutor ──(สอน + ถาม-ตอบวนจนกว่า user จะจบ)
      │
      ▼
learning-summarizer ──(บันทึกสรุปเป็น .md)
      │
      ▼
progress-tracker ──(อัปเดต checklist + ถามหัวข้อถัดไป)
      │
      └──► กลับไป topic-planner (เรียนต่อ / เปลี่ยนหัวข้อหลัก) หรือจบ
```

## Agents

| Agent | Role | ไฟล์ |
|---|---|---|
| `topic-planner` | orchestrator | [`.gemini/agents/topic-planner.md`](./.gemini/agents/topic-planner.md) |
| `researcher` | worker | [`.gemini/agents/researcher.md`](./.gemini/agents/researcher.md) |
| `tutor` | worker | [`.gemini/agents/tutor.md`](./.gemini/agents/tutor.md) |
| `learning-summarizer` | worker | [`.gemini/agents/learning-summarizer.md`](./.gemini/agents/learning-summarizer.md) |
| `progress-tracker` | worker | [`.gemini/agents/progress-tracker.md`](./.gemini/agents/progress-tracker.md) |

## แผนการเรียน (Learning Roadmap)
- [x] SEO (Core)
- [x] Copywriting (Core)
- [ ] SEO Advanced (กำลังเรียน)
- [ ] Copywriting Advanced (คิวต่อไป)
- [ ] Content Marketing (พักไว้ก่อน)
- [ ] Media Buying / Paid Ads (คิวต่อไป)

## โครงสร้างไฟล์

```
Learning/
  AGENTS.md
  README.md
  .gemini/
    agents/            ← agent ทั้ง 5 ตัวด้านบน
    notebook-map.md     ← ตาราง หัวข้อหลัก → NotebookLM notebook ID
  output/
    <หัวข้อหลัก>/
      checklist.md
      sessions/
        <หัวข้อย่อย>-YYYY-MM-DD.md
```

แต่ละหัวข้อหลักที่เคยเรียนจะมีโฟลเดอร์ของตัวเองใน `output/` แยกจากกันชัดเจน — ไม่ปนข้อมูลข้ามหัวข้อ
