# LinkedIn Carousel Automated v2

Alice's active OpenLoop workflow: verified project details → human-selected English copy → branded SVG and PDF carousel plus LinkedIn caption, without mandatory Figma production.

## Getting Started — Choose Your Execution Environment

| Environment | Route | Start |
|---|---|---|
| ChatGPT | Skill-based | Download the [skill ZIP](../linkedin-carousel-automated-v2.zip); install in Skills if available |
| Claude | Skill-based | Download the same ZIP; install via Customize → Skills, enable code execution |
| Codex | Repository-based | Connect or clone this repository, enter this directory and read SKILL.md |
| Claude Code | Repository-based | Clone this repository, enter this directory, start Claude Code and read SKILL.md |

For a skill-capable chat, upload the ZIP, enable it, and ask to run LinkedIn Carousel Automated v2. For a coding agent, open this workflow directory and prompt: "Read SKILL.md and execute the workflow, including all approvals." Both routes use the same instructions, assets and scripts. Script execution and dependencies vary by platform; if unavailable, switch to repository execution. ChatGPT/Claude cross-platform rendering still needs member testing.

## Required inputs

1. GitHub repository URL.
2. Pseudo Lab project page URL.
3. Manually copied full project page details (do not rely on automated page retrieval).
4. Project cover image (required).

## Workflow

Verify sources → approve project brief → select and approve WHAT/WHY copy → generate structured data → render SVG/PDF → draft caption → QA and human approval.

See [workflow](references/workflow.md) and [quick start](references/example-input.md).

## Setup and execution

Python 3.10+; install requirements using `python -m pip install -r requirements.txt`. Inkscape CLI must be installed and on PATH for PDF conversion. The renderer uses bundled fonts to measure and outline text for PDF; install these fonts locally for editable SVG appearance. Run:

```sh
python scripts/render-carousel.py projects/openloop/carousel-data.json --output output/openloop
```

The example requires its cover file; supply it if not included. Run the validator and inspect previews before publication. Agent environments that cannot install dependencies or run Inkscape can generate approved Markdown/JSON and transfer those to a capable local environment.

## Expected deliverables

project-brief.md, visual-content.md, carousel-data.json, linkedin-post.md, qa-summary.md, inputs/project-cover.*, four editable SVGs and one four-page PDF. Figma is optional.

## Testing and troubleshooting

See [testing guide](references/testing-guide.md) and [asset generation](references/asset-generation.md). Example content: [OpenLoop](projects/openloop/) and [Science Agent Leaderboard](projects/science-agent-leaderboard/). Generated binary outputs are not committed; regenerate locally to keep the repository light.

## Source of Truth & Version Management

The GitHub workflow directory is the single source of truth. Update the repository first, document subsequent changes in CHANGELOG.md, rebuild the downloadable ZIP from this directory using scripts/package-skill.py, and verify that the package matches the repository before release. Exclude generated project outputs and archived workflows from the ZIP. Both execution routes must use the same core logic.
