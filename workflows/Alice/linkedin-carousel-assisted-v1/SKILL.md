---
name: linkedin-carousel-assisted-v1
description: Archived OpenLoop assisted v1 baseline for source-grounded project briefs, carousel copy and LinkedIn captions with manual Figma design. Use only when the historical v1 workflow is explicitly requested for comparison.
---

# LinkedIn Carousel Assisted v1 — Archive

**Archive status:** Historical baseline only. For new project production, use `../linkedin-carousel-automated-v2/` when available. The original v1 execution instructions below are preserved for comparison.

Use this skill to prepare **content drafts**, not to publish automatically. Read `references/workflow.md` for execution rules and the matching template in `assets/` before generating each deliverable. For detailed historical rules consult `references/original-master-prompt.md`; where that file conflicts with this skill or `references/workflow.md`, **the latter take precedence**.

## First interaction

Ask for only missing essentials: **GitHub repository URL** and **Pseudo Lab project page URL** (or copied/exported page content). Project name is optional if the sources identify it. Accept an uploaded README, PDF, text, Markdown, or JSON in place of an inaccessible page. Explain that source retrieval may need manual assistance.

## Execution sequence

1. **Retrieve and verify sources.** Read the GitHub README and the Pseudo Lab project page. Do not assume a webpage is readable merely because its URL exists. If page content is inaccessible, use the fallback in `references/source-retrieval.md`. Never infer contributor names, roles, or achievements from the URL alone.
2. **Generate `project-brief.md`.** Follow `assets/project-brief.md` and preserve its ten-section order. Flag missing/conflicting facts. **Stop for human approval.** Do not generate final downstream copy from an unapproved brief.
3. **Draft `visual-content.md`.** Follow `assets/visual-content.md`: four pages WHAT → WHY → HOW → LEARN MORE. Present **3–4 WHAT sentence options** (ideally 6–7 words) and **3–4 WHY headline options** (3–6 words, sentence case). WHY and HOW both have a sentence-case headline and three concise supporting points. **Stop for selection/approval** before finalizing the production copy.
4. **Draft `linkedin-post.md`.** Follow `assets/linkedin-post.md` and approved visual copy. Default **90–120 words**, excluding hashtags, URLs, and contributor mentions. Provide the final publishable caption, with exactly eight hashtags and the fixed CTA. Do not invent @handles.
5. **Cross-document QA.** Verify project facts, contributor spellings, links, three activities, tone, word counts, and agreement between caption and final carousel. Figma design, PDF export, and publication are human-led unless separately requested and supported by available tools.

## Operating principles

- **Approved `project-brief.md` is the source of truth** for visual and social copy; the source documents remain the evidence of record.
- Translate Korean naturally into English without introducing unsupported claims.
- Planned work is not completed work. Avoid unsupported results or exaggerated impact.
- If fewer than three activities are evidenced, **do not invent** the missing activities; flag the mismatch with the three-point template.
- Present drafts in the chat when files cannot be written. If file-writing is available, create three separate Markdown files, plus a concise QA report; do not invent download links.
- External users can run this skill manually by supplying source URLs/content. A one-click button, automatic GitHub writeback, and scheduled publishing require **separate orchestration**, credentials, and permissions; this skill alone does not provide them.

## Companion files

- `references/workflow.md` — step-by-step procedures and updated acceptance checks
- `references/source-retrieval.md` — robust handling of inaccessible Pseudo Lab project pages
- `references/original-master-prompt.md` — preserved v2 master prompt for traceability
- `assets/project-brief.md` — source-grounded brief template
- `assets/visual-content.md` — four-slide copy template
- `assets/linkedin-post.md` — caption template
- `references/example-input.md` — copyable invocation and external-user quick start
