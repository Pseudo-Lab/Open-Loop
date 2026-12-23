# Project Brief — Science Agent Leaderboard

```yaml
sources:
  readme: https://github.com/Pseudo-Lab/Science-Agent-Leaderboard
  project_page: Science Agent Leaderboard project page (saved as PDF, 2026-11-22)
  project_page_format: pdf

project:
  name: Science Agent Leaderboard
  repo: github.com/Pseudo-Lab/Science-Agent-Leaderboard
  one_liner: "An open benchmark and leaderboard that scores AI agents on science problems by accuracy, cost, stability and their observable process."  # page
  org_tag: "Pseudo Lab · Season 13"   # page

audience: general readers curious about AI agents   # confirmed by Sophie

hook_options:
  - "When an AI agent solves a science problem, is the right answer enough?"
  - "Not which model is smartest, but which agent design works best."     # README: evaluates agent design, not model performance
  - "Same model, different harness. Does the result change?"               # page research question 1
hook: "Not which model is smartest, but which agent design works best."   # picked by Sophie

problem:   # README + page
  - Benchmarks mostly compare final answers / model performance          # README
  - They miss cost, latency, failures and recovery, and repeatability   # page

approach:  # page
  - Score agents on observable behavior (tool calls, errors, retries, cost), not hidden reasoning
  - Design a "harness" (context, verification, retries, budget) from real run data
  - Test harness changes on the same model; publish on Hugging Face; submit 1 paper

key_numbers:
  - {value: "16", meaning: "weeks, Season 13 research project"}                  # page
  - {value: "7", meaning: "evaluation areas, reported separately (no blended score)"}  # page
  - {value: "5", meaning: "research questions, fixed before the final experiments"}    # page
  - {value: "1", meaning: "paper submission goal"}                                # page

differentiator: "Results that don't improve are still reported, with their cost."   # page
memorable_line_options:
  - "Same model. Better harness. Measured honestly."
  - "Not just the right answer: the whole run, and what it cost."
memorable_line: "Results that don’t improve still get reported."   # as used on card 4
cta: "GitHub: issues, discussions and PRs welcome"   # README

team:   # left out of the post by Sophie (README outdated; page list cut off; English spellings unknown)
  builder: none in post
  runners: none in post
team_confirmed_by_human: true

official_tags: [Python]   # page

visual_identity: not recorded in this run (decisions.color: Pseudo Lab green)

decisions:
  card_format: 4:5 (1080×1350)
  caption_words: 90–120
  color: Pseudo Lab green
  source_priority: project page (current season); README for background
  team_in_post: no

conflicts_or_gaps:
  - README lists 4 evaluation factors; the page lists 7 evaluation areas → use the page (7)
  - README team (4 people) differs from the page team (10 members, partly cut off) → team left out of the post
  - README "next steps" are older; the page's 16-week plan is current → use the page
  - Meeting place "decided by each participant's location" (no Discord channel given) → CTA points to GitHub
  - Hugging Face is a third-party brand → name as text only, no logo

cut_list:
  - Security / public-data policy details (too detailed for 4 cards)
  - Week-by-week plan (W1–W16)
  - Team-board tooling in the repo
```
