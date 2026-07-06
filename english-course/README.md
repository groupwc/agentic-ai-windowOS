# English Course Project — Map of Content

## Folder Structure

```
english-course/
├── AGENTS.md                        ← Shared rules (exams, format, global rules)
├── README.md                        ← This file
├── ielts/
│   └── AGENTS.md                    ← IELTS skills, format, scoring, student weaknesses
├── toeic/
│   └── AGENTS.md                    ← TOEIC L&R skills, format, scoring
├── toefl/
│   └── AGENTS.md                    ← TOEFL iBT skills, format, scoring
├── cutep/
│   └── AGENTS.md                    ← CUTEP skills, format, scoring
└── .gemini/
    ├── agents/
    │   ├── course-planner.md        ← Orchestrator
    │   ├── researcher.md            ← NotebookLM research (notebook + attachments + web)
    │   ├── curriculum-designer.md   ← Lesson plans, course structure
    │   ├── material-creator.md      ← Exercises, worksheets, quizzes
    │   ├── script-writer.md         ← Live session scripts, video outlines
    │   ├── social-content.md        ← Educational social media posts
    │   ├── content-reviewer.md      ← Review & critique loop
    │   └── student-summary.md       ← [USER-TRIGGERED] แปลง Markdown → PDF สำหรับนักเรียน
    └── skills/
        └── exam-formatter.md        ← Exam-specific format and question style
```

---

## Agent Flow

```
User Input
    │
    ▼
[course-planner]  ← Orchestrator
    │ (1) always call researcher first
    ▼
[researcher] ──→ NotebookLM (notebook + attachments + web)
    │
    ├── พบข้อมูล → ส่ง research context กลับ course-planner
    └── ไม่พบ → ถาม user
    │
    ▼
[course-planner]  ← (2) แนบ context เข้า brief แล้ว dispatch specialist ที่ตรงงาน
    │
    ├──→ [curriculum-designer]   ← lesson plans, objectives
    ├──→ [material-creator]      ← exercises, worksheets, quizzes
    ├──→ [script-writer]         ← live scripts, video outlines
    └──→ [social-content]        ← educational posts
              │
              ▼
      [content-reviewer]
              │
        ┌─────┴─────┐
        │           │
     Issues      Approved (≥8/9)
        │           │
     Loop back      ├── social post → [platform-formatter] (content project)
     (max 2x)       └── อื่นๆ ──────→ [exam-formatter]
                          │
                          ▼
                    Final Output
```

---

## Agent Responsibilities

| Agent | Input | Output |
|---|---|---|
| `course-planner` | User request | Task brief + research trigger |
| `researcher` | Topic + exam context | Research summary or user question |
| `curriculum-designer` | Brief + research | Lesson plan / course structure |
| `material-creator` | Brief + research | Exercises / worksheet / quiz |
| `script-writer` | Brief + research | Script (live) or outline (video) |
| `social-content` | Brief + research | Educational social media draft |
| `content-reviewer` | Draft + brief | Approved draft or structured feedback |

## Skill Responsibilities

| Skill | Input | Output |
|---|---|---|
| `exam-formatter` | Approved draft + exam type | Correctly formatted output per exam spec |

---

## Output Format & Save Location

deliverable สุดท้ายถูกบันทึกโดย **step ปิดท้าย (formatter)** ไม่ใช่ specialist — specialist สร้าง draft ระหว่างทาง แล้ว formatter เป็นคน save ตอนจบ

| Content type | Format | บันทึกที่ | ใครบันทึก (step จบ) |
|---|---|---|---|
| lesson plan / material / script | Markdown (.md) | `output/` | `exam-formatter` |
| social post | Markdown (.md) | `output/` | `hashtag-generator` (ผ่าน platform-formatter) |
| student summary (user-triggered) | HTML → PDF | `output/summary/` | `student-summary` |

## User-Triggered Flow (แยกจาก main flow)

```
User: "สรุปไฟล์ [filename].md เป็น PDF"
    │
    ▼
[student-summary]  ← รันตรง ไม่ผ่าน course-planner
    │
    ├── อ่านไฟล์ Markdown ที่ระบุ
    ├── ตัด teacher-only content ออก
    ├── จัดรูปแบบสำหรับนักเรียน
    └── สร้าง HTML → print to PDF
```

---

## Exam × Agent Matrix

| | curriculum-designer | material-creator | script-writer | social-content |
|---|---|---|---|---|
| IELTS | ✅ | ✅ | ✅ | ✅ |
| TOEFL | ✅ | ✅ | ✅ | ✅ |
| TOEIC | ✅ | ✅ | ✅ | ✅ |
| CUTEP | ✅ | ✅ | ✅ | ✅ |
