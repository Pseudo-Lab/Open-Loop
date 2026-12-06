# Run Log — OpenLoop (reviewer test run)

```
Project: OpenLoop (github.com/Pseudo-Lab/Open-Loop)
Date: 2026-12-06
Run by: Claude (agent) for reviewer Maria Kim
Human touchpoints: gates 1, 2, 4 done by Maria Kim; gate 5 partial (hook picked; @mentions and poster open)
Time spent: ~10 minutes of agent time (reading docs ~3 min, brief ~3 min, copy + quick build ~2 min, post + check + log ~2 min); build.py ~7 s wall clock, check.py <1 s
```

Gate status
- Gate 1 (brief: hook, team, conflicts, audience): DONE, decisions supplied by Maria Kim and saved in `project-brief.md` → `decisions`.
- Gate 2 (explicit OK on card copy): DONE. Copy approved as-is by Maria Kim (2026-12-06).
- Gate 4 (contact sheet + one card on a phone): DONE. Contact sheet approved as-is by Maria Kim (2026-12-06); card 2 gap and card 1 panel position kept intentionally. Phone check not separately reported.
- Gate 5 (caption hook + "Before posting" checklist): PARTLY DONE. Hook option 1 picked by Maria Kim (2026-12-06); @mentions, poster and the rest of the checklist still open.
- Step 8 (zip): SKIPPED on request. All files are in this folder instead.

## Step 1. Brief
- **Output:** `project-brief.md` with 3 hook options (option 1 picked by Maria Kim), 3 key numbers, 6 resolved conflicts/gaps, cut list.
- **Difficulty:**
  - No project page PDF; the page text was captured in a browser and passed in as facts. The template only has a `project_page_pdf` field, so "captured in-browser" had to go in a comment.
  - The page's team (장은영 Builder; 손지혜, Woohyun Yun, 김성현 Runners) does not match the confirmed team (Alice Chang; Maria Kim, Sophie Son) at all, not just one departed member. Only a person could resolve this.
  - The template asks for `memorable_line_options` and `hook_options`, but the existing example brief uses `audience_hook` / `memorable_line` (single values), so the example and template disagree.
- **To improve:** [Auto] Add a `project_page_text` source option. [Human] Ask whether page names are Korean names of the same people or a different team.

## Step 2. Card copy
- **Output:** `content.json`: cover_loop → terminal → flow → closing. Fresh copy; cover headline uses the chosen hook.
- **Difficulty:**
  - Quick build passed on the first try, so no lines had to be shortened.
  - Template field limits (max 3 terminal issues, chip widths estimated from character count, max headline lines) are not documented; they had to be read from `build.py`.
  - `flow.highlight` meaning (current stage? goal stage?) is undocumented. Picked Scale (index 3) as the goal stage; the run date sits at the W09/W10 boundary.
  - `compare` and `stat` templates are hard-wired to Sim2Real visuals (ducks, SIM/REAL columns), so only ~6 of 10 templates are really reusable.
- **To improve:** [Auto] Document per-template field limits in `visual-content.md`. [Human] Gate 2 copy approval still pending.

## Step 3. Build + auto QA
- **Output:** `figma/card01–04.svg`, `png/card01–04.png`, `carousel.pdf`, `contact_sheet.png`, `qa_report.txt` (all PASS: 6 contrast, 1 font size, overflow, overlap).
- **Difficulty:** None. `build.py` accepts any folder path, so the project was built directly in this Result folder (no copy from `examples/` needed). No pipeline code changed, so `regress.py` was not run.
- **To improve:** [Auto] README says "Work in examples/<project-name>/" but any path works; say so.

## Step 4. Visual check (agent only)
- **Output:** Agent review of `contact_sheet.png`: one focal point per card (loop diagram, terminal, big "15", chip grid); text readable at thumbnail size; no clipping.
- **Notes for the reviewer:** card 2 has a fairly large gap between headline and panel; card 1 headline is 4 lines, so the loop panel sits low. Phone check not done.
- **To improve:** [Human] Phone check (gate 4).

## Step 5. LinkedIn post
- **Output:** `linkedin-post.md`, 2 hook options (option 1 provisional, used in the body), 107-word body, team from the brief, official page tags as hashtags.
- **Difficulty:** The template says to offer 2 hook options but gives no place for them in the file; added a "Hook options" section above the post.
- **To improve:** [Auto] Add a hook-options slot to `templates/linkedin-post.md`. [Human] Pick hook, @mention teammates, decide who posts.

## Step 6. Cross-check
- **Output:** `check_report.txt`: 9 PASS, 0 FAIL.
- **Difficulty:** None, but the checks are weak in places: the number check passes a value like "4" if `"4"` appears anywhere in the brief; the headline-repeat check only catches an exact full-headline match; the team PASS line still prints the "set … to true" instruction text.
- **To improve:** [Auto] Match numbers only inside `key_numbers`; print a neutral note on PASS.

## Step 7. Run log
- **Output:** this file.
