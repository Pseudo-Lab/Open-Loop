# GitHub README → LinkedIn Carousel (Pseudo Lab)

Turn any Pseudo Lab project's GitHub README into:
- a **4-card English LinkedIn carousel** (1080×1350), as editable Figma SVGs, PNGs and an upload-ready PDF
- a **LinkedIn caption** (90–120 words)

Brand assets, fonts and colors from the official Pseudo Lab Figma file are included.

**Principle:** a person makes the judgment calls; code handles layout, brand and checks.

## Quick start (with an AI assistant)

Works with any assistant that can run Python: Claude, Claude Code, Codex or ChatGPT.

1. Give the assistant this folder (`workflows/Sophie/`):
   - **Chat (Claude, ChatGPT):** zip the folder and attach it.
   - **Coding agent (Claude Code, Codex):** open the folder. The agent reads [`AGENTS.md`](AGENTS.md) by itself.
2. Optionally add the project page: a PDF, the page text or a browser capture.
3. Paste the prompt from `prompts/master-prompt.md` with the repo URL filled in.
4. Answer the assistant at each human checkpoint (4 in total).

**ChatGPT on the web:** its sandbox usually can't install the browser that makes PNGs and the PDF.
You'll get the Figma SVGs only. See the note in `prompts/master-prompt.md`.

To run it yourself (any folder with a `content.json` works, not only `examples/`):
```bash
python3 pipeline/build.py examples/openloop     # input check + cards + QA
python3 pipeline/check.py examples/openloop     # cross-document QA
```
On Windows, use `python` (or `py`) instead of `python3`, and `\` in paths.

## Preview without Python

Only needed if you can't run Python, or want a quick look while editing the copy. The normal workflow doesn't use it.

1. Double-click [`preview.html`](preview.html) in this folder. It opens in your browser. Nothing is installed, downloaded or uploaded.
   (Only have the GitHub link? Open `preview.html` on GitHub and use the "Download raw file" button.)
2. Click **Open content.json**, or paste the JSON into the box. Your four cards appear with the same input check and
   text checks as `build.py`. Click a card to enlarge it.
3. If you edit the text in the page, click **Save content.json** to keep it.

**It's a preview, not the final cards.** Someone with Python still runs `build.py` for the PNGs, PDF and Figma SVGs.

- The page runs `build.py` itself inside the browser, so the cards are drawn by the same code.
- Tested in Safari and Firefox on a Mac, and in Chromium on Linux. **Not yet tested on Windows.**
- `→` and `↻` aren't in the bundled fonts, so each computer draws them in its own font and they can look slightly different.
- It always uses the standard brand tokens. A project's own `tokens.json` is ignored.

## Setup

You need **Python 3.10+**. The browser part (Playwright + Chromium) is only for PNG, PDF and the overflow/overlap checks.

**macOS**
```bash
python3 --version                      # if missing: install from python.org, or: brew install python
python3 -m pip install -r pipeline/requirements.txt
python3 -m playwright install chromium
```

**Windows (PowerShell)**
```powershell
py --version                           # if missing: install from python.org and tick "Add python.exe to PATH"
py -m pip install -r pipeline\requirements.txt
py -m playwright install chromium
```

**Troubleshooting**

| Problem | Fix |
|---|---|
| `python3`/`python` not found (Windows) | Use `py`. If that fails too, reinstall Python from python.org with "Add python.exe to PATH" ticked, then open a new terminal. Typing `python` may open the Microsoft Store: install from python.org instead. |
| `pip` not found | Use `python3 -m pip` (macOS) or `py -m pip` (Windows). |
| `error: externally-managed-environment` (macOS/Linux) | Use a virtual environment: `python3 -m venv .venv && source .venv/bin/activate`, then install again. |
| `playwright install chromium` fails (download blocked, e.g. company network) | If Chrome is installed, point build.py to it: macOS `export CHROME_PATH="/Applications/Google Chrome.app/Contents/MacOS/Google Chrome"`, Windows `$env:CHROME_PATH="C:\Program Files\Google\Chrome\Application\chrome.exe"`. |
| Chromium is missing system libraries (Linux) | `python3 -m playwright install --with-deps chromium` |
| `qa_report.txt` says SKIP for text overflow | The browser didn't start. The Figma SVGs are still built. Fix the browser with the rows above to get PNG, PDF and the full QA. |
| `INPUT CHECK FAILED` | A card breaks a template limit. The message names the card and field. Limits: `templates/visual-content.md`. |
| No Python at all (e.g. a locked-down laptop) | Open `preview.html` to see and check the cards (see [Preview without Python](#preview-without-python)). Writing the brief and copy works with any assistant. Build the final files later on a computer with Python. |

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
- **Project page:** optional. It doesn't load without a browser, so give it as a PDF, pasted text or a browser capture, and record which in the brief (`project_page_format`). Both sources can be wrong or outdated (e.g. team lists), so team names are always confirmed by a person.

## Folder

| Path | What it is |
|---|---|
| `AGENTS.md` | Instructions for coding agents (Codex, Claude Code, others): setup, rules, limits, fallbacks |
| `CLAUDE.md` | Points Claude Code to `AGENTS.md` |
| `preview.html` | Card preview for a browser, nothing to install. Generated: don't edit it |
| `prompts/master-prompt.md` | The prompt to paste into your assistant |
| `templates/project-brief.md` | What to extract from the sources, with decisions and conflicts |
| `templates/visual-content.md` | Card structure, design and copy rules, template catalog with limits |
| `templates/linkedin-post.md` | Caption structure and pre-posting checklist |
| `templates/run-log.md` | Per-step output / difficulty / to improve |
| `pipeline/build.py` | Cards: input check → templates → SVG → PNG → PDF, plus automatic QA (contrast, font size, text overflow, text overlap) |
| `pipeline/check.py` | Cross-document QA: links, numbers (exact match with the brief), caption length, team confirmed, similar headlines |
| `pipeline/regress.py` | After changing templates: rebuild all examples and flag visual changes, and check that `preview.html` is up to date |
| `pipeline/make_preview.py`, `pipeline/preview/` | Makes `preview.html` from `build.py`. Run it after changing templates, tokens, fonts or assets |
| `pipeline/tokens.json` | Brand colors, fonts, QA thresholds |
| `pipeline/assets/`, `pipeline/fonts/` | Official Pseudo Lab assets; Hepta Slab, IBM Plex Sans KR, Roboto Mono (SIL OFL) |
| `examples/openloop/`, `examples/science-agent-leaderboard/` | **Complete runs:** brief → cards → post → checks → log |
| `examples/Sim2Real-Walking-Robot/`, `examples/hf-with-dgx-spark/` | Card examples (content.json + output) |

## Figma

Drag `figma/cardNN.svg` into a Figma frame. Text stays editable. The logo, star and patterns come in with the card. All fonts are free Google Fonts available in Figma.

## Requirements and limits

- **Software:** Python 3.10+ and Pillow. PNG, PDF and the overflow/overlap checks need Playwright + Chromium (or an installed Chrome via `CHROME_PATH`). Without them, `build.py` still makes the Figma SVGs and says what it skipped.
- **Template limits:** each template takes a fixed range of lines and items (see `templates/visual-content.md`). `build.py` checks them before drawing and says what to fix.
- **Project-specific templates:** `compare` and `stat` still draw Sim2Real's robot and grid. Use them only for a matching story.
- **New visuals:** if no template fits a project's story, a new template must be coded in `build.py`. An AI assistant can do this; then run `make_preview.py` and `regress.py`.
- **Checks have limits:** they compare documents with each other and with the brief. They can't tell whether a fact is true. That's why the human checkpoints exist.
- **Brand colors:** sampled from the official Figma exports, not read from Figma's color styles.
- **Planned improvements:** `docs/future-imp/Sophie/` in the repo.
