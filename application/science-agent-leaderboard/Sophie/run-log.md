# Run Log — Science Agent Leaderboard (2026-11-22)

```
Project: Science Agent Leaderboard
Human touchpoints: 5
  1. project page PDF upload
  2. Step 1 decisions (hook, source priority, team), in one message
  3. Step 2 copy OK (also re-attached the workflow zip)
  4. Step 4–5 decisions (card review, caption hook, hashtags), in one message
  5. workflow zip re-attach (session reset; folder not yet on GitHub)
Time spent: not tracked (see Step 0)
```

## Step 0. Setup
- **Output:** The workflow ran from the downloaded zip. build.py, check.py and regress.py worked unchanged.
- **Difficulty:** The folder isn't on GitHub yet. A session reset meant the zip had to be re-attached.
- **To improve:**
  - [Human] Push `workflows/Sophie/` to the Open-Loop repo, so a link is enough.
  - [Auto] Record start and end time per step.

## Step 1. Brief
- **Output:** `project-brief.md` from the README and the page PDF, with 3 hook options and 5 conflicts, all resolved.
- **Difficulty:**
  - The README is from an earlier stage (4 evaluation factors, 4 members). The page is current (7 areas, 10 members).
  - The saved PDF cut off parts of the page: the team list, M1, M5 and some weeks.
- **To improve:** [Human] Scroll the whole page before "Save as PDF", or check the PDF's page count against the page.

## Step 2. Card copy
- **Output:** 4 cards approved: cover (harness) → problem (+ list) → approach (16 weeks) → closing (4 principles).
- **Difficulty:** One approved line ("Sealed answers") was too wide and had to change after approval.
- **To improve:** [Auto] Run a quick build before asking for approval, so the copy shown already fits. **Done:** added to master-prompt.md, Step 2.

## Step 3. Build + auto QA
- **Output:**
  - 4 SVGs, PNGs and carousel.pdf, QA PASS
  - 1 new template (`cover_harness`)
  - 3 templates reused (`plus_list`, `flow`, `closing`)
- **Difficulty:** A leaderboard project had no fitting cover visual. Ranking bars would have looked like real results, so I chose a concept visual.
- **To improve:** [Human] When a visual could be mistaken for data, choose a concept visual on purpose.

## Step 4. Visual check
- **Output:** Found and fixed "16" overlapping "weeks" in the `flow` template (now works for multi-digit numbers). Regression: older examples unchanged.
- **Difficulty:** Auto QA checks text overflow, not text overlapping other text.
- **To improve:** [Auto] Add an overlap check between text boxes in build.py. **Done:** it now catches this exact case ("16" overlaps "weeks").

## Step 5. LinkedIn post
- **Output:** 97-word caption, hook picked by a person, official hashtags only, no team names (by decision).
- **Difficulty:** The template says to end with "the closing line from the cards", but check.py fails captions that repeat a headline.
- **To improve:** Template fixed: the sign-off is now "the cards' quote or a variant, not a headline".

## Step 6. Cross-check
- **Output:** 9/9 PASS.
- **Difficulty:** The checks can't confirm that facts are current. The source-priority decision (page over README) was a person's call.
- **To improve:** [Human] Re-check the brief against the page if the post goes out weeks later.
