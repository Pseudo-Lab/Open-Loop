# Run Log — OpenLoop (first full run, 2026-11-14)

Sources: GitHub README + Pseudo Lab project page → 4-card LinkedIn carousel + caption.

```
01 Brief → 02 Human decisions → 03 Card copy → 04 Build + auto QA → 05 Visual check → 06 LinkedIn post → 07 Cross-doc QA → (08 Publish & measure: not yet)
```

Tags: [Human] = needs a person's judgment. [Auto] = can be automated.
Human touchpoints this run: 4 (3 decisions in one message, final review, project page PDF upload, team names + loop order).

## Step 1. Project Brief
- **Output:** `project-brief.md`: hook, problem, approach, 4 key numbers, closing line, gaps, cut list. Updated after a PDF of the project page was added.
- **Difficulty:**
  - The project page doesn't load without a browser. A person had to save it as PDF.
  - The two sources disagree on workflow order: the README has Post → Visual, the page has Visual → Post.
- **What the page PDF changed:**
  - It showed a 4th team member, but that person had already left. The page was outdated, and only a person could tell.
  - It filled the Discord channel (Room-AK).
  - It gave the official hashtags.
- **To improve:**
  - [Human] Optional input: upload the project page as PDF (about 1 min) until the README holds the team, channel and tags.
  - [Human] When the sources disagree, flag it and let a person choose. Don't pick one silently.
  - [Auto] Add the README section next to each brief field, so facts can be traced.
  - [Human] Confirm the target reader before writing anything. This run assumed "general audience" without asking.

## Step 2. Human decisions
- **Output:** 3 decisions
  - Card format: 4:5
  - Team names: from the builder's draft
  - Caption length: 90–120 words
- **Difficulty:** The decisions only exist in chat, so the next run would ask again.
- **To improve:**
  - [Auto] Save decisions in the brief (a `decisions:` field) and reuse them next time.
  - [Human] Make copy approval an explicit gate. This run built the cards after showing the copy, without a clear "OK".

## Step 3. Card copy
- **Output:** `content.json`, 4 cards: cover (loop) → problem (+ list) → approach (4 stages) → closing (4 ways to join)
- **Difficulty:**
  - Only one version of each headline, so there was nothing to choose from.
  - Some lines paraphrase the README (e.g. "written for readers outside Korea"), and no one checked them against the source.
- **To improve:**
  - [Human] Offer 2–3 options for the cover hook and the closing line, and let a person pick.
  - [Human] Check paraphrased lines against the source.
  - Add style rules: sentence case, US spelling, curly apostrophes.
  - Write copy in a simple markdown sheet that converts to JSON, so non-coders can edit it.

## Step 4. Build + auto QA
- **Output:**
  - 4 Figma SVGs, 4 PNGs and a QA report (all PASS)
  - 2 new templates (`cover_loop`, `plus_list`)
  - `closing` now fits 3-line headlines
- **Difficulty:**
  - New visuals still need code.
  - Changing the shared `closing` template quietly changed card 4 of an older example (HF × DGX Spark).
- **To improve:**
  - [Auto] Rebuild all examples after any template change and compare them with the previous version (regression check).
  - [Auto] Have every template place content based on the measured headline height.

## Step 5. Visual check
- **Output:** All 4 cards checked by eye. No overlaps, nothing cut off.
- **Difficulty:**
  - Auto QA can't judge balance or empty space.
  - The check was done at full size only, while most LinkedIn viewers are on phones.
- **To improve:**
  - [Human] Review the contact sheet before the post is written, not at the very end.
  - [Human] Check on a phone: are the smallest labels (24px) readable?
  - Add a short reviewer checklist: one focal point per card, reading order, balance.

## Step 6. LinkedIn post
- **Output:**
  - `linkedin-post.md`: 101-word caption, links, team, hashtags
  - `OpenLoop_carousel.pdf`
- **Difficulty:**
  - One draft only.
  - One line ("made with our workflow drafts") needed a person to decide whether it can be said publicly.
- **To improve:**
  - [Human] Offer 2 hook options for the caption's first line, since only the first 2–3 lines show before "…see more".
  - [Human] Tag teammates' real LinkedIn profiles (@mentions can't be automated) and decide who posts: the Pseudo Lab page or a personal account.
  - Take hashtags from the project page's official tags (done this run).
  - Add a carousel document title to the template. LinkedIn asks for one when you upload a PDF.
  - [Auto] Count caption words in the template, not with a one-off script.

## Step 7. Cross-document QA
- **Output:** 7/7 checks pass across the brief, the cards and the post (links, numbers, closing line, names, meeting time, no repeated headlines).
- **Difficulty:**
  - The checks compare the documents with each other, not with the sources. They would not catch a wrong fact that appears in every document.
  - The checks ran as a one-off script in chat, not as part of the workflow.
  - Links were matched as text, never actually opened.
- **To improve:**
  - [Auto] Move the checks into `build.py` and add a link-opens test.
  - [Auto] Also check facts against the sources (README + page PDF), not only between outputs.
  - [Human] Confirm team names. Neither the README (placeholders) nor the page (outdated) was right this run.

## Step 8. Publish & measure (missing)
- **Gap:** The workflow stops at a draft. OpenLoop's loop is Publication → Global Discovery → GitHub Contribution, so this step is part of the goal.
- **To improve:**
  - [Human] After posting, record impressions, clicks and GitHub visits after one week.
  - [Auto] Log time per step and the number of human touchpoints in every run. Week 9 evaluates efficiency and human intervention.

## Next run: top 5 small changes
1. Offer 2–3 hook options for the cover and the caption, and let a person pick. [Human]
2. Make copy approval and the contact-sheet review explicit gates. [Human]
3. Save decisions in the brief so they aren't asked twice. [Auto]
4. Run the cross-doc QA and a regression check inside `build.py`. [Auto]
5. Add Step 8 (publish & measure) with a simple metrics log. [Human + Auto]
