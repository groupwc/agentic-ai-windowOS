# Learning — Map of Content

ระบบเรียนรู้ส่วนตัวแบบ agentic: บอกหัวข้อที่สนใจ → เลือกหัวข้อย่อย → ระบบค้นแหล่งที่น่าเชื่อถือ → สอนแบบถาม-ตอบ → สรุปเก็บไว้ → ติดตามความคืบหน้า

กฎรวมของโปรเจกต์อยู่ที่ [`CLAUDE.md`](./CLAUDE.md)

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
| `topic-planner` | orchestrator | [`.claude/agents/topic-planner.md`](./.claude/agents/topic-planner.md) |
| `researcher` | worker | [`.claude/agents/researcher.md`](./.claude/agents/researcher.md) |
| `tutor` | worker | [`.claude/agents/tutor.md`](./.claude/agents/tutor.md) |
| `learning-summarizer` | worker | [`.claude/agents/learning-summarizer.md`](./.claude/agents/learning-summarizer.md) |
| `progress-tracker` | worker | [`.claude/agents/progress-tracker.md`](./.claude/agents/progress-tracker.md) |

## โครงสร้างไฟล์

```
Learning/
  CLAUDE.md
  README.md
  .claude/
    agents/            ← agent ทั้ง 5 ตัวด้านบน
    notebook-map.md     ← ตาราง หัวข้อหลัก → NotebookLM notebook ID
  output/
    <หัวข้อหลัก>/
      checklist.md
      sessions/
        <หัวข้อย่อย>-YYYY-MM-DD.md
```

แต่ละหัวข้อหลักที่เคยเรียนจะมีโฟลเดอร์ของตัวเองใน `output/` แยกจากกันชัดเจน — ไม่ปนข้อมูลข้ามหัวข้อ
