# Content Project — Map of Content

## Folder Structure

```
content/
├── AGENTS.md                        ← Shared rules (platforms, brand voice, global rules)
├── README.md                        ← This file
├── film-scanning/
│   └── AGENTS.md                    ← Film scanning tone, audience, goals
├── shutterspacex/
│   └── AGENTS.md                    ← Shutterspacex photography tone, audience, goals
├── course-promo/
│   └── AGENTS.md                    ← English course tone, audience, goals
└── .gemini/
    ├── agents/
    │   ├── content-planner.md       ← Orchestrator
    │   ├── researcher.md            ← Research agent
    │   ├── film-scanning.md         ← Film scanning specialist
    │   ├── shutterspacex.md         ← Photography specialist
    │   ├── course-promo.md          ← English course specialist
    │   └── content-reviewer.md      ← Review & critique loop
    └── skills/
        ├── platform-formatter.md    ← Format output per platform
        └── hashtag-generator.md     ← Generate hashtags
```

---

## Agent Flow

```
User Input
    │
    ▼
[content-planner]  ← Orchestrator
    │
    ├── (if research needed)
    │       ▼
    │   [researcher] ──→ NotebookLM (notebook + attachments + web)
    │       │
    │       ▼ research context
    │
    ├──→ [film-scanning]
    ├──→ [shutterspacex]
    └──→ [course-promo]
                │
                ▼
        [content-reviewer]
                │
          ┌─────┴─────┐
          │           │
       Issues?      Approved
          │           │
          ▼           ▼
     Loop back   [platform-formatter] ← skill
     to specialist      │
                        ▼
                 [hashtag-generator] ← skill (ปิดท้าย: เติม hashtag ตรงเนื้อหา)
                        │
                        ▼
                    Final Output
                 (FB / IG / TikTok / X / YouTube)
```

---

## Agent Responsibilities

| Agent | Role | Input | Output |
|---|---|---|---|
| `content-planner` | Orchestrator — reads request, decides which specialist + whether research is needed | User request | Routed task to specialist |
| `researcher` | Pulls context 3-tier: notebook → attached files → web supplement | Topic or keyword | Research summary |
| `film-scanning` | Writes content for film scanning service | Brief + optional research | Draft content |
| `shutterspacex` | Writes content for Shutterspacex photography | Brief + optional research | Draft content |
| `course-promo` | Writes content promoting English courses | Brief + optional research | Draft content |
| `content-reviewer` | Reviews draft for tone, accuracy, CTA, and platform fit — loops back if issues found | Draft content | Approved draft or feedback |

## Skill Responsibilities

| Skill | Input | Output |
|---|---|---|
| `platform-formatter` | Approved draft + target platform | Platform-ready post → hands off to `hashtag-generator` |
| `hashtag-generator` | Formatted post + platform (final step) | Post with content-matched hashtags → saves .md to `<service>/output/` → Final Output |

---

## Service → Agent Map

| Service | Specialist Agent | Subfolder AGENTS.md |
|---|---|---|
| Film Scanning | `film-scanning` | `film-scanning/AGENTS.md` |
| Shutterspacex Photography | `shutterspacex` | `shutterspacex/AGENTS.md` |
| English Course Promotion | `course-promo` | `course-promo/AGENTS.md` |

---

## Platform Coverage

| Platform | Film Scanning | Shutterspacex | Course Promo |
|---|---|---|---|
| Facebook | ✅ | ✅ | ✅ |
| Instagram | ✅ | ✅ | ✅ |
| TikTok | ✅ | ✅ | ✅ |
| X (Twitter) | ✅ | ✅ | ✅ |
| YouTube | — | — | ✅ |
