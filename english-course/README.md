# English Course Project — Map of Content

## Folder Structure

```
english-course/
├── CLAUDE.md                        ← Shared rules (exams, format, global rules)
├── README.md                        ← This file
├── ielts/
│   └── CLAUDE.md                    ← IELTS skills, format, scoring, student weaknesses
├── toeic/
│   └── CLAUDE.md                    ← TOEIC L&R skills, format, scoring
├── toefl/
│   └── CLAUDE.md                    ← TOEFL iBT skills, format, scoring
├── cutep/
│   └── CLAUDE.md                    ← CUTEP skills, format, scoring
└── .claude/
    ├── agents/
    │   ├── course-planner.md        ← Orchestrator
    │   ├── researcher.md            ← NotebookLM / Google Drive research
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
    │ always
    ▼
[researcher] ──→ NotebookLM / Google Drive
    │
    ├── พบข้อมูล → ส่ง context ต่อ
    └── ไม่พบ → ถาม user (3 ตัวเลือก)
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
     Loop back   [exam-formatter] ← skill
     (max 2x)        │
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

| Agent | Format | บันทึกที่ |
|---|---|---|
| curriculum-designer | Markdown (.md) | `output/` |
| material-creator | Markdown (.md) | `output/` |
| script-writer | Markdown (.md) | `output/` |
| social-content | Text (ใน chat) | — |
| student-summary | HTML → PDF | `output/summary/` |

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
