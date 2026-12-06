# OpenLoop — QA Summary (Sophie's Week 10 evaluation run)

## Run

- Date: 2026-12-06
- Environment: Claude Code (repository-based route), macOS. Python 3.10 virtual environment (Homebrew Python 3.10; the default Anaconda Python is 3.8, below the required 3.10) with `requirements.txt` installed; Inkscape 1.4.4 installed via Homebrew for this run.
- Inputs: GitHub README (local clone), project page content pasted manually by Sophie, cover reused from `projects/openloop/inputs/project-cover.png` (Sophie had no cover image).
- Approval checkpoints: brief approved by Sophie; WHAT option A and WHY option B selected by Sophie; remaining copy approved as is; Woohyun Yun left off at Sophie's request.
- Render time: about 18 seconds (`render-carousel.py`), validator passed: "Four square SVGs and PDF pages verified".

## Visual QA (page previews rendered from the PDF and inspected)

| Check | Result |
|---|---|
| Four 1080×1080 SVGs in WHAT/WHY/HOW/LEARN MORE order | Pass |
| Four square PDF pages, correct order | Pass (810×810 pt each = 1080 px at 96 dpi) |
| No stale project name | Pass |
| Full selected text on every slide | Pass; no clipping or overlap |
| Cover included on WHAT slide | Pass; not distorted |
| Contributor names | Pass (Alice Chang; Sophie Son, Maria Kim) |
| GitHub link | Clickable link on page 4 of the PDF, but the URL is not printed as visible text on the slide |
| Brand geometry intact | Pass |
| Readability at mobile scale | Mostly pass; WHY/HOW headlines and the WHAT sentence use very tight letter spacing, so words look slightly cramped |

## Minor observations

- The "next" arrow sits at a slightly different position on the WHY page and the HOW page.
- The LEARN MORE label says "RUNNER" (singular) even with two runners.
- Inkscape prints many warnings during PDF export (about the GitHub link URI); the export still succeeds.

## Caption QA

- 112 words excluding URLs, contributor names and hashtags (target 90–120): Pass
- Exactly eight hashtags, three fixed first: Pass
- Standard CTA: Pass
- Facts match the approved brief; goals described as goals: Pass

## Status

Evaluation run only. Not submitted for publication approval and not published.
