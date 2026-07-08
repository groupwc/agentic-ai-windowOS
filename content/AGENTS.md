# AGENTS.md — Content Project (Shared Rules)

## Project Overview

Social media content creation project covering three services:
film scanning, Shutterspacex (portrait photography), and English course promotion.

Each service has its own subfolder with a dedicated AGENTS.md defining tone, audience, and goals.
This file contains shared rules that apply to all services.

Brand identity is TBD — brand name, visual style, and sample posts will be added later.

## Brand Voice (Placeholder)

> **Note:** Brand name, sample posts, and visual identity will be added here once ready.
> All agents must reference this section before generating content.

- Brand name: [TBD]
- Sample posts: [TBD]
- Visual style: [TBD]
- Signature phrases or vocabulary: [TBD]

## Platforms

| Platform | Services |
|---|---|
| Facebook | All |
| Instagram | All |
| TikTok | All |
| X (Twitter) | All |
| YouTube | English Course only |

Platform-specific formatting is handled by the `platform-formatter` skill.

## Agent Overview

| Agent | Role | Connects to |
|---|---|---|
| `content-planner` | Orchestrator — receives input, routes to correct specialist | Specialist agents |
| `researcher` | Pulls research context 3-tier (notebook → attached files → web supplement) | Specialist agents |
| `film-scanning` | Writes content for film scanning service | `content-reviewer` |
| `shutterspacex` | Writes content for Shutterspacex photography + café review shoots | `content-reviewer` |
| `course-promo` | Writes content promoting English courses | `content-reviewer` |
| `content-reviewer` | Reviews and critiques draft — loops back if issues found | `platform-formatter` skill |

## Skills Overview

| Skill | Purpose |
|---|---|
| `platform-formatter` | Formats approved content for each target platform |
| `hashtag-generator` | Generates relevant hashtags per platform and content type |

## Output Folder

| Service | บันทึกที่ |
|---|---|
| Film scanning | `film-scanning/output/` |
| Shutterspacex | `shutterspacex/output/` |
| Course promo | `course-promo/output/` |

deliverable สุดท้ายบันทึกโดย **step ปิดท้าย** — หลังผ่าน `content-reviewer` → `platform-formatter` → `hashtag-generator` แล้ว `hashtag-generator` เป็นคนบันทึกไฟล์ .md ลง output folder ของ service ตัวเอง (ชื่อไฟล์ `YYYY-MM-DD-<platform>-<topic-slug>.md`)

## Shared Content Rules

- **CRITICAL MARKETING BRAIN**: The specialist agents (`film-scanning`, `shutterspacex`, `course-promo`) and `content-reviewer` MUST read `knowledge-base/digital-marketing-brain.md` to apply advanced copywriting structures (AIDA, BLUF) and avoid AI tell words before writing or reviewing any draft.
- Never fabricate statistics, testimonials, or results — use only information provided by the user
- Always write in Thai unless the content itself is in English
- CTA must be present in every piece of content
- Do not mix service messaging in a single post unless explicitly requested
- Always apply platform-specific formatting before delivering final output

## What to Avoid

- Generic captions that could belong to any brand
- Posting content without platform-specific formatting applied
- Taking any irreversible action (publishing, sending) without explicit confirmation
