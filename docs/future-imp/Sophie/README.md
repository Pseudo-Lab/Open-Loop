# Week 11 — Future improvements — Sophie

Improvements from the Week 10 peer reviews that were **not** done in Week 11, because they are large,
change how every card looks, or can't be verified yet. A has been built since then.

- Feedback: [Alice](../../workflow-evaluation-open-loop/Sophie/feedback/Alice/feedback.md) ·
  [Maria](../../workflow-evaluation-open-loop/Sophie/feedback/Maria/feedback.md)
- What was done in Week 11: [workflow evaluation](../../workflow-evaluation-open-loop/Sophie/workflow-evaluation.md)
- Workflow: [`workflows/Sophie/`](../../../workflows/Sophie/)

| # | Improvement | From | Size | Why deferred |
|---|---|---|---|---|
| A | Browser preview without installing anything (**built**, needs a Windows test) | Alice | Large | A second renderer to build and keep in sync |
| B | Make `compare` and `stat` reusable | Maria | Medium | Needs design decisions for each drawing |
| C | Auto text wrapping and optional template elements | Alice | Large | Changes the look of every card in every example |
| D | Verified support for ChatGPT/Codex on Windows | Alice | Small to medium | Needs a real test run on Windows |

---

## A. Browser preview without installing anything

**Status: built (December 2026). Still to do: a test on Windows.**

**Feedback (Alice):** "Enable browser-based previews: allow users to review content and provide visual feedback
without additional software installation." Alice had no Python, so she rebuilt the layouts in JavaScript by hand
to get an HTML preview.

**Why it was deferred:** a preview seemed to need a second renderer in JavaScript that would drift from `build.py`.

**What was built:** [`preview.html`](../../../workflows/Sophie/preview.html), one file you double-click. It runs `build.py`
itself in the browser with Pyodide (Python for the browser), so there is still only one renderer. `regress.py` fails if
the file is older than the code it was made from.

**Checked:** all 16 example cards match the committed PNGs with 0% pixel difference (Chromium). Valid and broken inputs
give the same result as `build.py`. Those checks ran on Linux. Sophie also tested it by hand in Safari and Firefox on a Mac:
the cards, opening a file and the error messages all work.

**Next step:**
1. Ask Alice to open `preview.html` on Windows and load a `content.json`.
2. If reviewers without Python also need the final files, consider PNG export from the page.

## B. Make `compare` and `stat` reusable

**Feedback (Maria):** "Let `compare` and `stat`, currently tied to Sim2Real, take their drawings and labels as input,
or mark them 'project-specific' until then."

**Done in Week 11:** both are marked project-specific in `templates/visual-content.md`, `AGENTS.md` and `build.py`.
`build.py` prints a warning when they are used.

**Why deferred:** `compare` draws Sim2Real's walking robot on flat and rough ground. `stat` has a fixed
A–D × SIM/REAL grid with row C always highlighted. Making them reusable is a design question: what replaces the robot?
Who decides which row is highlighted? It isn't just a code change.

**Next step:**
1. `stat`: take the number of rows, the column labels and the highlighted row from `content.json`. This is mostly code.
2. `compare`: replace the robot with a choice of generic icons (or an `icon` field), keeping the "works here /
   fails there" layout.
3. Run `regress.py`. The Sim2Real example must stay pixel-identical.

## C. Auto text wrapping and optional template elements

**Feedback (Alice):** "Support automatic text wrapping and optional template elements based on project-specific
content." In her test, the page 1 headline overflowed and had to be re-broken by hand.

**Done in Week 11:** `build.py` now checks each template's limits (lines, items, chip width) before drawing and
says which card and field to fix. Wrapping is still done by hand when writing the copy.

**Why deferred:**
- Wrapping in SVG needs text measurement with the real fonts in Python (e.g. Pillow `ImageFont`), and the result must
  match what the browser draws.
- Optional elements (e.g. a `flow` card without facts, a cover without the panel) change the spacing of the cards around them.
- Both change the look of existing cards, so all 16 example cards (4 examples × 4 cards) would need a person's visual
  review again.

**Next step:**
1. Add wrapping for headlines only, opt-in (`"headline": "one string"` gets wrapped, a list of lines stays as is),
   so existing examples don't change.
2. Then make one element optional per template, starting with `flow` facts. Check with `regress.py` each time.

## D. Verified support for ChatGPT/Codex on Windows

**Feedback (Alice):** "Provide alternatives for GPT/Codex users alongside Claude users" and "OS-specific installation
and troubleshooting guides".

**Done in Week 11:**
- `AGENTS.md`, which Codex reads automatically, plus a `CLAUDE.md` pointer for Claude Code
- assistant-neutral wording in the README and master prompt
- a ChatGPT-web note in the master prompt
- macOS/Windows setup and troubleshooting in the README
- a `CHROME_PATH` option for networks that block the Chromium download
- UTF-8 file handling in `build.py` and `check.py`, because Windows with a Korean locale would otherwise misread
  `’` and `×`

**Why deferred:** none of this has been run on Windows or in Codex yet. It was written from Alice's report and
tested on macOS/Linux only. "Works on Windows/Codex" can't be claimed until someone runs it there.

**Next step:**
1. Ask Alice to re-run OpenLoop in Codex on Windows with the Week 11 version.
2. Note each place she gets stuck, and fix the README troubleshooting table or `AGENTS.md`.
3. If Python stays blocked on her machine, ask her to use `preview.html` (A).
