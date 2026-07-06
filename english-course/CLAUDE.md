# CLAUDE.md — English Course Project (Shared Rules)

## Project Overview

English language course project covering curriculum design, teaching materials,
video/live session scripts, and educational social media content.

Courses are organized by exam target. Each exam has its own subfolder with a
dedicated CLAUDE.md. This file contains shared rules that apply to all exams.

## Course Format

- **Live sessions:** Hourly lessons taught in real time (Zoom / Google Meet)
- **Pre-recorded:** Online course videos produced in advance
- Both formats share the same curriculum and materials — adapt delivery as needed

## Exam Coverage

| Exam | Skills Taught |
|---|---|
| IELTS | Listening, Reading, Writing (Task 1 + Task 2), Speaking (Part 1–3) |
| TOEFL iBT | Listening, Reading, Writing (Integrated + Independent), Speaking (4 tasks) |
| TOEIC | Listening (Parts 1–4), Reading (Parts 5–7) |
| CUTEP | Listening, Reading + Vocabulary + Grammar |

## Reference Materials

- IELTS Academic Student's Book with Answers with Audio with Resource Bank
- The Official Cambridge Guide to IELTS Student's Book with Answers
- Additional materials uploaded to NotebookLM as PDF

All agents must use NotebookLM as primary source via `researcher` agent.
Never fabricate exam questions, sample answers, or scoring criteria.

## Agent Overview

| Agent | Role | Connects to |
|---|---|---|
| `course-planner` | Orchestrator — routes request to specialist + always calls researcher first | Researcher, Specialists |
| `researcher` | Pulls content 3-tier (notebook → attached files → web supplement) — asks user if not found | Specialist agents |
| `curriculum-designer` | Creates lesson plans, course structure, learning objectives | `content-reviewer` |
| `material-creator` | Creates exercises, worksheets, quizzes, reading passages | `content-reviewer` |
| `script-writer` | Writes scripts for live sessions and outlines for recorded videos | `content-reviewer` |
| `social-content` | Creates educational social media posts from course material | `content-reviewer` |
| `content-reviewer` | Reviews all output — loops back max 2 rounds, ≥8/9 threshold | `exam-formatter` / `platform-formatter` (social post) |
| `student-summary` | [USER-TRIGGERED] Converts teacher Markdown → student handout (HTML/PDF), saved to `output/summary/` — bypasses course-planner and content-reviewer | Main Claude |

## Skills Overview

| Skill | Purpose |
|---|---|
| `exam-formatter` | Applies exam-specific format, question style, word count, and scoring notes |

## Output Folder

| Output type | บันทึกที่ | ใครบันทึก (step ปิดท้าย) |
|---|---|---|
| Lesson plans, materials, scripts (Markdown) | `output/` | `exam-formatter` |
| Social posts (Markdown) | `output/` | `hashtag-generator` (ผ่าน platform-formatter ของ content project) |
| Student summaries (HTML / PDF) | `output/summary/` | `student-summary` |

deliverable สุดท้ายบันทึกโดย **step ปิดท้าย (formatter)** ไม่ใช่ specialist — specialist สร้าง draft แล้ว formatter save ตอนจบ
`student-summary` (user-triggered) บันทึกลง `output/summary/` เท่านั้น

## Shared Rules

- Never fabricate exam questions, model answers, scores, or statistics
- Always cite which material or source a question/content is based on
- Difficulty level must match the target exam — do not mix IELTS B2 material into TOEIC prep
- All content must be practically usable — avoid purely theoretical explanations
- Scripts must specify whether for live session or recorded video before writing
- All output files must be saved to the correct output folder before the task is considered complete
