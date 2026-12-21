# AGENTS.md — instructions for AI coding agents

For Codex, ChatGPT, Claude Code and any other agent working in this folder (`workflows/Sophie/`).
Humans: start with `README.md`.

## What this folder does

Turns a Pseudo Lab project's GitHub README into a 4-card LinkedIn carousel (1080×1350: Figma SVGs, PNGs, PDF)
and a LinkedIn caption. A person makes the judgment calls; code does layout, brand and checks.

**The steps are in `prompts/master-prompt.md`. Follow them in order.** This file adds what an agent needs
around them. It does not replace them. If the user pasted the master prompt, that prompt is the task.

## Setup

Run from this folder. Use `python3` on macOS/Linux and `python` or `py` on Windows.

```bash
python3 -m pip install -r pipeline/requirements.txt
python3 -m playwright install chromium
```

- Chromium download blocked, but Chrome installed: set `CHROME_PATH` to the Chrome executable
  (paths in README → Setup → Troubleshooting). `build.py` uses it instead.
- No browser at all (e.g. ChatGPT's web sandbox): `build.py` still runs the input check and writes `figma/*.svg`.
  `qa_report.txt` marks the overflow/overlap checks SKIP, and PNG/PDF are not made. Tell the user exactly this.
- No Python at all: tell the user, then use the preview. Do the brief (step 1) and the copy (step 2), write `content.json`,
  and ask the user to double-click `preview.html` and open that `content.json` in it. The page runs the real `build.py`
  in the browser and shows the same input check and text checks. Ask the user what it reports and fix the copy.
  It doesn't make PNG, PDF or Figma files: someone with Python must run `build.py` before posting. Say so.
  Do not rebuild the renderer in another language.

## Commands

| Command | What it does | Exit code |
|---|---|---|
| `python3 pipeline/build.py <folder>` | Input check → cards → QA. `<folder>` is any folder with `content.json`. | 0 pass · 1 QA FAIL · 2 input check failed (nothing drawn) |
| `python3 pipeline/check.py <folder>` | Brief vs cards vs caption. Needs `project-brief.md` and `content.json`. | 0 pass (WARN allowed) · 1 FAIL |
| `python3 pipeline/regress.py` | Rebuild all `examples/`, compare PNGs, and check that `preview.html` is up to date. Run after any change to `build.py` or `tokens.json`. | 0 no change · 1 changed or preview out of date |
| `python3 pipeline/make_preview.py` | Regenerate `preview.html`. Run after any change to `build.py`, `tokens.json`, fonts, assets or `pipeline/preview/`, then `regress.py`. Never edit `preview.html` by hand or read it whole (8.9 MB). | 0 done |

## Rules

1. **Stop at every [HUMAN] gate** in the master prompt and wait for the user's answer. Never answer a gate yourself.
2. **Never invent** names, numbers or links. Facts come from the README, the project page, or the user.
3. **Team names are always confirmed by the user.** Both sources can be outdated. Set
   `team_confirmed_by_human: true` only after the user confirms.
4. **When sources disagree, ask.** Write each conflict in `conflicts_or_gaps` with `→ decision`.
5. **Keep the brief's field structure** from `templates/project-brief.md`. Record the user's decisions there
   so the next run doesn't ask again.
6. **Every number on a card** (`big` and each fact) must match a `key_numbers` value in the brief exactly.
7. **One key number per card.** On `flow`, don't use numbered step labels and numbered facts together
   (`build.py` warns).
8. **Don't change wording the user approved.** If a FAIL forces a change, show the new wording and ask.
9. **Point out what might look off** (empty space, imbalance, crowded cards) before the user reviews the contact sheet.
10. **No third-party logos or mascots.** Write other brands' names as text. Only the Pseudo Lab assets in `pipeline/assets/` are used.

## Template limits (checked by `build.py` before drawing)

Full table: `templates/visual-content.md`. The short version:

- Covers (`cover_loop`, `cover_footprints`, `cover_device`, `cover_harness`): headline 1–4 lines, tag ≤ 40 chars.
  `cover_loop` steps 3–7. `cover_harness` parts exactly 5.
- `plus_list`: headline 1–3 lines, items 1–4.
- `terminal`: headline 1–3 lines, issues 1–3, chips must fit one row.
- `flow`: headline 1–2 lines, steps 2–5, facts 0–3, big ≤ 4 chars.
- `closing`: chips exactly 4 or 6, quote 1–2 lines, headline 1–3 lines (max 2 with 6 chips).
- `compare`, `stat`: **project-specific** (Sim2Real drawings). Don't use them for other projects unless the user
  agrees the drawing fits.

When `build.py` prints `INPUT CHECK FAILED`, fix `content.json` (shorten or cut items). Don't edit the limits to make
the input pass. A new limit or template needs a change in `build.py` (`LIMITS`, `TEMPLATES`), the table in
`visual-content.md`, then `make_preview.py` and `regress.py`.

## Done means

- `qa_report.txt` and `check_report.txt` say `RESULT: PASS` (or SKIP is explained to the user).
- Every WARN was shown to the user.
- The user approved the copy, the contact sheet and the caption hook.
- `run-log.md` is filled in.
- The deliverables listed in step 8 of the master prompt are in the working folder.

## Where things are

| Path | Purpose |
|---|---|
| `prompts/master-prompt.md` | The task, step by step, with the human gates |
| `templates/` | Brief, card design rules and limits, caption, run log |
| `preview.html` | Browser preview for users without Python (generated) |
| `pipeline/` | `build.py`, `check.py`, `regress.py`, `make_preview.py`, brand tokens, fonts, assets |
| `examples/openloop/`, `examples/science-agent-leaderboard/` | Complete runs to copy the format from |
