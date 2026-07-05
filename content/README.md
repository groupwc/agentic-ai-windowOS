# Content Project — Map of Content

## Folder Structure

```
content/
├── CLAUDE.md                        ← Shared rules (platforms, brand voice, global rules)
├── README.md                        ← This file
├── film-scanning/
│   └── CLAUDE.md                    ← Film scanning tone, audience, goals
├── shutterspacex/
│   └── CLAUDE.md                    ← Shutterspacex photography tone, audience, goals
├── course-promo/
│   └── CLAUDE.md                    ← English course tone, audience, goals
└── .claude/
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
    │   [researcher] ──→ Google Drive / NotebookLM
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
                    Final Output
                 (FB / IG / TikTok / X / YouTube)
```

---

## Agent Responsibilities

| Agent | Role | Input | Output |
|---|---|---|---|
| `content-planner` | Orchestrator — reads request, decides which specialist + whether research is needed | User request | Routed task to specialist |
| `researcher` | Pulls context from Google Drive / NotebookLM | Topic or keyword | Research summary |
| `film-scanning` | Writes content for film scanning service | Brief + optional research | Draft content |
| `shutterspacex` | Writes content for Shutterspacex photography | Brief + optional research | Draft content |
| `course-promo` | Writes content promoting English courses | Brief + optional research | Draft content |
| `content-reviewer` | Reviews draft for tone, accuracy, CTA, and platform fit — loops back if issues found | Draft content | Approved draft or feedback |

## Skill Responsibilities

| Skill | Input | Output |
|---|---|---|
| `platform-formatter` | Approved draft + target platform | Platform-ready post (length, format, line breaks) |
| `hashtag-generator` | Content topic + platform | Hashtag set optimized per platform |

---

## Service → Agent Map

| Service | Specialist Agent | Subfolder CLAUDE.md |
|---|---|---|
| Film Scanning | `film-scanning` | `film-scanning/CLAUDE.md` |
| Shutterspacex Photography | `shutterspacex` | `shutterspacex/CLAUDE.md` |
| English Course Promotion | `course-promo` | `course-promo/CLAUDE.md` |

---

## Platform Coverage

| Platform | Film Scanning | Shutterspacex | Course Promo |
|---|---|---|---|
| Facebook | ✅ | ✅ | ✅ |
| Instagram | ✅ | ✅ | ✅ |
| TikTok | ✅ | ✅ | ✅ |
| X (Twitter) | ✅ | ✅ | ✅ |
| YouTube | — | — | ✅ |
