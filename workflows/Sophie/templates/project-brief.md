# Project Brief Template

Fill this in before writing any copy. Save it as `project-brief.md` in the project folder.
Every fact needs a source. Write the source after the value: `# README`, `# page`, or `# confirmed by <name>`.

```yaml
sources:
  readme: https://github.com/<org>/<repo>           # required
  project_page_pdf: <file name or "none">           # optional: the project page saved as PDF ("Print → Save as PDF")

project:
  name:
  repo:                # github.com/<org>/<repo>, exactly as on GitHub
  one_liner:           # plain English
  org_tag:             # e.g. "Pseudo Lab · Season 13"

audience: general readers curious about the topic   # confirm with a person before writing

hook_options:          # 2–3 options; a person picks one
  - 
  - 

problem:
  - 

approach:
  - 

key_numbers:           # max 4. Every big number on a card must be listed here.
  - {value: "", meaning: ""}

differentiator:
memorable_line_options:   # 2–3 options; a person picks one
  - 
cta:

team:                  # never guess. The README and the page can both be wrong or outdated.
  builder:
  runners: []
team_confirmed_by_human: false   # set to true only after a person checks the names

official_tags: []      # from the project page if available; used for hashtags

decisions:             # human decisions, saved so the next run doesn't ask again
  card_format: 4:5 (1080×1350)
  caption_words: 90–120
  color: Pseudo Lab green

conflicts_or_gaps:     # every line needs "→ resolution"; check.py fails on unresolved lines
  - 

cut_list:              # left out of the cards on purpose, and why
  - 
```

Example: `examples/openloop/project-brief.md` (a complete run, including source conflicts and their resolutions).
