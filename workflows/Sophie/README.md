# GitHub README → LinkedIn Carousel (Pseudo Lab)

Turn any Pseudo Lab project's GitHub README into:
- a **4-card English LinkedIn carousel** (1080×1350), as editable Figma SVGs, PNGs and an upload-ready PDF
- a **LinkedIn caption** (90–120 words)

Brand assets, fonts and colors from the official Pseudo Lab Figma file are included.

**Principle:** a person makes the judgment calls; code handles layout, brand and checks.

## Quick start (with Claude)

1. Download this folder (`workflows/Sophie/`) and zip it.
2. In Claude, attach the zip. Optionally attach the project page saved as PDF.
3. Paste the prompt from `prompts/master-prompt.md` with the repo URL filled in.
4. Answer Claude at each human checkpoint (4 in total).

To run it yourself:
```bash
pip install -r pipeline/requirements.txt && python -m playwright install chromium
python3 pipeline/build.py examples/openloop     # cards + QA
python3 pipeline/check.py examples/openloop     # cross-document QA
```

## Workflow

| # | Step | Output | Human checkpoint |
|---|---|---|---|
| 1 | Brief | `project-brief.md` | Pick the hook, confirm team names and audience, resolve source conflicts |
| 2 | Card copy | 4-card copy, quick-built first so it already fits | Explicit OK on the copy |
| 3 | Build + auto QA | `figma/`, `png/`, `carousel.pdf`, `qa_report.txt` | — |
| 4 | Visual check | `contact_sheet.png` | Review the sheet; check one card on a phone |
| 5 | LinkedIn post | `linkedin-post.md` | Pick the caption hook, tag teammates, decide who posts |
| 6 | Cross-check | `check_report.txt` | — |
| 7 | Run log | `run-log.md` | — |

**Sources:**
- **GitHub README:** required.
- **Project page:** optional. It doesn't load without a browser, so save it as PDF. Both sources can be wrong or outdated (e.g. team lists), so team names are always confirmed by a person.

## Folder

| Path | What it is |
|---|---|
| `prompts/master-prompt.md` | The prompt to paste into Claude |
| `templates/project-brief.md` | What to extract from the sources, with decisions and conflicts |
| `templates/visual-content.md` | Card structure, design and copy rules, template catalog |
| `templates/linkedin-post.md` | Caption structure and pre-posting checklist |
| `templates/run-log.md` | Per-step output / difficulty / to improve |
| `pipeline/build.py` | Cards: templates → SVG → PNG → PDF, plus automatic QA (contrast, font size, text overflow, text overlap) |
| `pipeline/check.py` | Cross-document QA: links, numbers, caption length, team confirmed |
| `pipeline/regress.py` | After changing templates: rebuild all examples and flag visual changes |
| `pipeline/tokens.json` | Brand colors, fonts, QA thresholds |
| `pipeline/assets/`, `pipeline/fonts/` | Official Pseudo Lab assets; Hepta Slab, IBM Plex Sans KR, Roboto Mono (SIL OFL) |
| `examples/openloop/`, `examples/science-agent-leaderboard/` | **Complete runs:** brief → cards → post → checks → log |
| `examples/Sim2Real-Walking-Robot/`, `examples/hf-with-dgx-spark/` | Card examples (content.json + output) |

## Figma

Drag `figma/cardNN.svg` into a Figma frame. Text stays editable. The logo, star and patterns come in with the card. All fonts are free Google Fonts available in Figma.

## Requirements and limits

- **Software:** Python 3.10+ and Pillow. PNG, PDF and the overflow/overlap checks need Playwright + Chromium. Without them, `build.py` still makes the Figma SVGs and says what it skipped.
- **New visuals:** if no template fits a project's story, a new template must be coded in `build.py`. Claude can do this; then run `regress.py`.
- **Checks have limits:** they compare documents with each other and with the brief. They can't tell whether a fact is true. That's why the human checkpoints exist.
- **Brand colors:** sampled from the official Figma exports, not read from Figma's color styles.
