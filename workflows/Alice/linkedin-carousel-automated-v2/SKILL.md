---
name: linkedin-carousel-automated-v2
description: Create a verified English Pseudo Lab project brief, select carousel headlines with human approval, and generate branded four-page SVG/PDF carousels and LinkedIn captions. Use for OpenLoop carousel production.
---

# LinkedIn Carousel Automated v2

Read references/workflow.md, references/source-retrieval.md and the appropriate assets Markdown template before each phase. No automatic publication.

1. At intake, check Python 3.10+ and run `inkscape --version` in the rendering environment. Resolve missing dependencies or identify a capable rendering environment before approvals. Require GitHub repository URL, Pseudo Lab project page URL, manually copied full project page details, and the project cover image file. Ask for missing inputs before proceeding. Have the builder save and upload the project page banner as the cover. Verify contributor names and roles against the project page list. Ask for preferred English spellings when the source gives Korean names only, and confirm them before rendering. Retrieve the GitHub README; never invent facts.
2. Generate project-brief.md using assets/project-brief.md. Stop for explicit approval.
3. Generate 3–4 WHAT supporting sentences (ideally 6–7 words), 3–4 WHY headlines (3–6 words) and the remaining four-slide copy using assets/visual-content.md. Present selectable options where supported or numbered choices. Stop for human selection and approval.
4. Freeze selected wording in visual-content.md and carousel-data.json, following schemas/carousel-data.schema.json. Store the cover in the project inputs folder. Read references/design-guidelines.md and references/asset-generation.md.
5. Run scripts/render-carousel.py with the approved data and output directory. Four editable 1080×1080 SVGs, a four-page PDF, four PNG previews and a 2×2 contact sheet are required; never claim outputs that were not produced. If prerequisites are missing, report the blocker and deliver only completed drafts.
6. Generate linkedin-post.md from the approved brief and selected content: 90–120 words excluding URLs, mentions and hashtags; exact standard CTA, full GitHub repository URL and eight hashtags. Follow assets/linkedin-post.md.
7. Review every rendered page and perform cross-document QA using references/visual-qa.md. Have the builder verify contributor romanization across the exported carousel and caption. If corrected, update the approved copy, re-export and recheck both. Request final publication approval. Deliver actual files, and provide SVGs for optional Figma import.

Source of truth: the approved brief for facts and approved visual copy for selected wording. Preserve contributor spellings, distinguish goals from completed outcomes, never generate unsupported third activities. Use English Markdown. Do not bypass approvals.
