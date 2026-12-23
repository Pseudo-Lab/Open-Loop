# Master Prompt

Works with any AI assistant that can run Python: Claude, Claude Code, Codex or ChatGPT.
1. Give the assistant this workflow folder:
   - **Chat (Claude, ChatGPT):** attach this folder as a zip.
   - **Coding agent (Claude Code, Codex):** open this folder (or the repo). The agent reads `AGENTS.md` by itself.
2. Optionally give it the project page: a PDF ("Print → Save as PDF"), the page text pasted in, or a browser capture.
3. Fill in the lines marked < > and paste the block below.

> **ChatGPT on the web:** its Python sandbox usually can't install Playwright/Chromium. You will get the Figma SVGs
> and the input check, but no PNG, no PDF and no overflow/overlap check. Open `preview.html`
> from this folder and load the `content.json` to review the cards with those checks, and run `build.py` on your own computer (see README → Setup) before posting.

````
# Task
Turn a Pseudo Lab project's GitHub README into a 4-card English LinkedIn carousel
(1080×1350) plus a LinkedIn caption, using the attached workflow folder.

- GitHub repo: <REPO URL>
- Project page: <attached PDF / pasted text / browser capture / none>
- Working folder: <examples/<project-name>/ or any other folder>

# Setup
- Unzip the folder if needed. Read AGENTS.md and README.md, then templates/ and pipeline/build.py.
- Install: pip install -r pipeline/requirements.txt && python -m playwright install chromium
  (macOS/Linux: python3; Windows: python or py.)
  If the Chromium download is blocked but Chrome is installed, set CHROME_PATH to it (see README → Setup).
  If the browser can't be installed, build.py still makes the Figma SVGs. Tell me what was skipped.
  If Python can't run at all, tell me and use the preview: wherever a step says to build, write content.json and ask me
  to open preview.html, load content.json and tell you what it reports. Don't rebuild the renderer in another language.
  Remind me that the final PNG and PDF still need build.py on a computer with Python.
- Work in the working folder above (create it). Any folder works; examples/<project-name>/ is the default.

# Steps. Stop at every [HUMAN] gate and wait for my answer.
1. Brief: read the full README (git clone if fetching is blocked) and the project page if given.
   Fill templates/project-brief.md, keeping every field. Record how the page was given in project_page_format.
   List every conflict between the sources.
   [HUMAN] Ask me in ONE message:
   - pick 1 of 2–3 cover hooks
   - confirm the team names (never guess them; the sources can be outdated)
   - resolve each source conflict
   - confirm the audience
   Save my answers in the brief (hook, audience, decisions, team_confirmed_by_human).
2. Card copy: write the 4 cards (cover → problem → approach → closing), with the template for each.
   Follow templates/visual-content.md, including each template's limits and "one key number per card".
   Before showing me, write content.json and run a quick build. If build.py stops with INPUT CHECK FAILED,
   fix content.json. Fix any QA FAIL (text overflow or overlap) by editing the copy, so the copy I approve already fits.
   Then show me the copy in the chat, say which lines you shortened, and list any build.py WARNING.
   [HUMAN] Wait for my explicit OK on the copy.
3. Build: apply any changes I asked for and run python3 pipeline/build.py <working folder>.
   Fix every QA FAIL and rebuild. Do not change approved wording without asking me. If you changed build.py, run python3 pipeline/make_preview.py and python3 pipeline/regress.py.
4. Visual check: look at contact_sheet.png yourself (balance, empty space, one focal point per card).
   Point out anything that might look off before I look.
   [HUMAN] Show me the contact sheet. Also ask me to check one card on a phone.
5. LinkedIn post: fill templates/linkedin-post.md, with 2 hook options for the first line.
   [HUMAN] Ask me to pick the hook and finish the "Before posting" checklist.
6. Cross-check: run python3 pipeline/check.py <working folder>. Fix every FAIL. Show me every WARN.
7. Log: fill templates/run-log.md (output / difficulty / to improve per step, human touchpoints).
8. Deliver one zip: figma/, png/, carousel.pdf, contact_sheet.png, content.json,
   project-brief.md, linkedin-post.md, qa_report.txt, check_report.txt, run-log.md.
   Add 3 lines on importing figma/*.svg into Figma (drag in; text stays editable).

# Rules
- Use only facts from the sources. Never invent names, numbers or links.
- When the sources disagree, ask me. Don't pick one silently.
- Keep my decisions in the brief so you don't ask twice.
````
