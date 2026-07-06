# README — Map of Content
# ระบบสรุปรายงานการประชุม

## Flow ภาพรวม

```
User
 │
 ▼
/meeting-pipeline (skill)
 │
 ▼
ผู้ควบคุม-ประชุม (orchestrator)
 │
 ├─ Step 1 ──▶ คัดกรอง-ประชุม
 │              จัดข้อมูลตามวาระ
 │              │
 ├─ Step 2 ──▶ วิเคราะห์-ประชุม
 │              รับ output คัดกรอง → สรุปมติ/insights
 │              │
 └─ Step 3 ──▶ วางแผน-ประชุม
                รับ output ทั้งหมด → สร้าง action plan
                │
                ▼
         ผู้ควบคุม-ประชุม รวมผล
                │
                ▼
           Antigravity
           บันทึก local + Google Drive
```

## รายละเอียด Agent

| Agent | Role | Inputs | Outputs | Connects To |
|---|---|---|---|---|
| ผู้ควบคุม-ประชุม | orchestrator | path ไฟล์รายงานประชุม | รายงานรวมจากทุก worker | Antigravity |
| คัดกรอง-ประชุม | worker | path ไฟล์รายงานประชุม | AGENDA sections ตามวาระ | วิเคราะห์-ประชุม |
| วิเคราะห์-ประชุม | worker | output คัดกรอง + path ไฟล์ | RESOLUTIONS, KEY_INSIGHTS, UNRESOLVED | วางแผน-ประชุม |
| วางแผน-ประชุม | worker | output คัดกรอง + วิเคราะห์ | ACTION_PLAN, PENDING_DECISIONS, RISK_FLAGS | ผู้ควบคุม-ประชุม |

## Skills

| Skill | Entry Point | ทำอะไร |
|---|---|---|
| meeting-pipeline | `/meeting-pipeline <path>` | เรียก pipeline ทั้งหมด บันทึก local + Google Drive |

## ไฟล์ที่เกี่ยวข้อง

| ไฟล์/Folder | ความหมาย |
|---|---|
| `.gemini/agents/` | agent ทั้งหมด |
| `.gemini/skills/meeting-pipeline/` | entry point สำหรับ user |
| `reports/` | output HTML บันทึกที่นี่ |
| `sources/` | วางไฟล์รายงานประชุมต้นฉบับที่นี่ |
| `AGENTS.md` | กฎและโครงสร้างของโปรเจกต์นี้ |
