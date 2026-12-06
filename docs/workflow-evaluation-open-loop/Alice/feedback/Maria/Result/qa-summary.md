# QA summary — OpenLoop (Maria's run of Alice v2, 2026-12-06)

Environment: Claude Code (repository-based), macOS, Python 3.13 venv, Inkscape 1.x via Homebrew.

| Check | Result |
|---|---|
| `render-carousel.py` | Passed — 4 SVGs + `carousel-final.pdf` generated |
| `validate-carousel.py` | Passed — four square SVGs and four PDF pages |
| Page order WHAT → WHY → HOW → LEARN MORE | Passed |
| Selected copy rendered verbatim | Passed |
| Cover image included | Passed (reused `projects/openloop/inputs/project-cover.png`) |
| Contributor names match brief | Passed (Alice Chang / Maria Kim, Sophie Son) |
| Clipping / overlap | None seen in previews (`preview/contact_sheet.png`) |
| GitHub URL visible on LEARN MORE | **Not shown** — spec lists "Project Link", renderer only embeds it as a link target |
| Mobile readability | **Concern** — contributor names on card 4 render very small |
| Caption length | 111 words (excluding URLs, names, hashtags) — Passed |
| Hashtags | 8, three fixed first — Passed |
| Fixed CTA | Passed |
| Inkscape warnings | Non-fatal "URI is not an absolute file URI" warnings for the GitHub link |

Publication approval: **Not given** (review run only).
