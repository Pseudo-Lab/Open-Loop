# Project Brief Template

Fill this in before writing any copy. Save it as `project-brief.md` in the project folder (any folder works).
Every fact needs a source. Write the source after the value: `# README`, `# page`, or `# confirmed by <name>`.
Keep every field below, in this order, even if the value is "none". `check.py` reads `project.repo`,
`key_numbers`, `team_confirmed_by_human` and `conflicts_or_gaps`.

```yaml
sources:
  readme: https://github.com/<org>/<repo>           # required
  project_page: <URL, file name or "none">          # optional
  project_page_format: none                         # pdf | text | browser capture | none: how the page was provided

project:
  name:
  repo:                # github.com/<org>/<repo>, exactly as on GitHub
  one_liner:           # plain English
  org_tag:             # e.g. "Pseudo Lab · Season 13"

audience:              # who the post is for; a person confirms this before any copy is written

hook_options:          # 2–3 options for the cover
  - 
  - 
hook:                  # the option a person picked

problem:
  - 

approach:
  - 

key_numbers:           # max 4. Every big number and fact number on a card must match one value here exactly.
  - {value: "", meaning: ""}

differentiator:
memorable_line_options:   # 2–3 options for the closing card
  - 
memorable_line:        # the option a person picked
cta:

team:                  # never guess. The README and the page can both be wrong or outdated.
  builder:
  runners: []
team_confirmed_by_human: false   # set to true only after a person checks the names

official_tags: []      # from the project page if available; used for hashtags

visual_identity:       # the project's own colors/logo, or "none → Pseudo Lab green"

decisions:             # human decisions, saved so the next run doesn't ask again
  card_format: 4:5 (1080×1350)
  caption_words: 90–120
  color: Pseudo Lab green

conflicts_or_gaps:     # every line needs "→ resolution"; check.py fails on unresolved lines
  - 

cut_list:              # left out of the cards on purpose, and why
  - 
```

Examples: `examples/openloop/project-brief.md` and `examples/science-agent-leaderboard/project-brief.md`
(complete runs, including source conflicts and their resolutions).
