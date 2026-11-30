# Visual Content Spec — 4-card news

## Card structure

| # | Role | Content |
|---|---|---|
| 1 | Cover | hook question or README tagline + project tag |
| 2 | Problem | the pain point, shown visually |
| 3 | Approach | one big key number + how it works (steps, comparison or timeline) |
| 4 | Differentiator + closing | what makes it unique + memorable line + repo link / how to follow |

Format: 1080×1350 (4:5), English.

## Design rules

- **3-level hierarchy:** dark green gradient background / light paper panel / one accent color per card.
- **Contrast:**
  - panel vs. background ≥ 3:1 (current 11.6:1)
  - body text ≥ 4.5:1
  - accent large text (≥24px bold) ≥ 3:1
- **One message per card:** one dominant number or visual, shown in the accent color.
- **No repeated illustrations** across cards.
- **Every visual carries information.** No empty decorative boxes.
- **Minimum font size:** 24px.
- **No third-party trademarks, logos or mascots** (e.g. Hugging Face, NVIDIA). Write names as text. Only the official Pseudo Lab logo is used.

## Copy rules

- Headline: 2–4 lines, sentence case. Body: 2 lines max. Readable in a few seconds.
- US spelling, curly apostrophes (’), en dash for ranges (Oct–Jan).
- Mark accent words with `*word*`. They render bold in the accent color (brand style: weight contrast, not italic).
- If there are no outcome numbers yet, use design/process numbers.
- Facts from project-brief.md only. Every big number must be a `key_numbers` entry in the brief (check.py verifies this).
- If a card paraphrases the source, a person checks the paraphrase.

## Brand tokens (`pipeline/tokens.json`)

| Token | Value | Use |
|---|---|---|
| bg_light / bg_mid / bg_dark | #11553C / #0B372A / #0A2D27 | background gradient (from official cover) |
| panel | #F1F0EC | image panel (paper tone from brand samples) |
| ink | #13222B | text on panel (navy logo color) |
| accent | #008C5D | emphasis on panel (wave green, 3.8:1) |
| accent_dark_bg | #F5FBCC | emphasis on dark background (Figma style "Greeny-Yellowy-Text") |
| text_on_dark | #F6FAF2 | text on dark background (logo color) |
| fonts | Hepta Slab (-5% letter spacing) + IBM Plex Sans KR (-2%) + Roboto Mono | headline + body + code (all official except Roboto Mono) |

## Brand assets (`pipeline/assets/brand/`)

| File | Used for |
|---|---|
| wordmark.svg | header on every dark card (inlined as vector paths, sharp at any size) |
| logo-lockup-light.png / logo-lockup-navy.png | reserved: star + wordmark lockup for light-background templates |
| star-3d.png | cover accent |
| pattern-diamond-grid.png | cover background |
| pattern-dot-grid.png | background of other dark cards |
| wave-green.png | reserved for light-background templates |

## Templates (`"type"` in content.json)

| type | Use | Main fields |
|---|---|---|
| `cover_loop` | cover with a loop of steps (any process/cycle) | tag, headline, center, steps |
| `cover_footprints` | cover with a "before → after" trail (dashed → solid) | tag, headline, panel_left/right, panel_caption |
| `cover_device` | cover with a device/tool → users | tag, headline, device, model_chip, caption |
| `cover_harness` | cover with a core box wrapped in a ring of parts (e.g. model + harness) | tag, headline, core, ring, parts (5) |
| `plus_list` | problem as "X + what's missing = result" | headline, base, base_note, items, result |
| `compare` | side-by-side "works here / fails there" | headline, left/right label + caption |
| `terminal` | pain points in a terminal window + chips | headline, cmd, issues, chips_title, chips |
| `stat` | big number + A–D × 2-column grid + hypothesis | big, headline, body, rows, cols, result, hypothesis |
| `flow` | big number + step timeline + 3 facts | big, big_label, headline, steps, highlight, facts |
| `closing` | 4 or 6 chips (adaptive) + quote + CTA | headline, body, chips, quote, cta |

## content.json skeleton

```json
{
  "project": "Project Name",
  "header_sub": "Short Name",
  "repo": "github.com/Pseudo-Lab/<repo>",
  "cards": [
    {"type": "cover_device", "tag": "...", "headline": ["...", "*accent* ..."], "...": "..."},
    {"type": "terminal", "...": "..."},
    {"type": "flow", "...": "..."},
    {"type": "closing", "...": "..."}
  ]
}
```

Field-by-field examples: the `content.json` of each project in `examples/`.

## Adding a template

When no template fits the story, add a function to `build.py` and register it in `TEMPLATES`.
Then run `pipeline/regress.py` to make sure older examples didn't change.

## QA

- **Automatic, every build (`qa_report.txt`):**
  - contrast ratios vs. WCAG thresholds
  - minimum font size
  - text overflow, measured in the browser
  - text overlap: any two pieces of text colliding on a card
- **Person, every build:**
  - empty space and balance
  - one focal point per card
  - reading order
  - one card checked on a phone
