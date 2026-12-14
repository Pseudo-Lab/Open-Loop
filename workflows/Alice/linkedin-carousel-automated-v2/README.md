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

## Check render dependencies before starting

For repository-based runs, check the renderer in the same terminal you will use for the workflow. Do this before collecting inputs or starting brief and copy approvals.

```sh
python --version
inkscape --version
```

Use Python 3.10 or later and make sure the Inkscape command prints its version. If you use `python3` to check Python, use that same command for the remaining steps. If either command fails or Python is older than 3.10, set up [Python](https://www.python.org/downloads/) or [Inkscape](https://inkscape.org/release/), then rerun the checks. The renderer needs the Inkscape CLI on PATH.

| OS | Install Python and Inkscape |
|---|---|
| Windows | Install Python using the [official Windows installer](https://www.python.org/downloads/windows/) and add Python to PATH. Install Inkscape using the [Windows installer](https://inkscape.org/release/) and add its `bin` directory to PATH if needed. Open a new terminal. |
| macOS (Homebrew) | Run `brew install python` and `brew install --cask inkscape`. Use `python3` if needed. |
| Debian / Ubuntu | Run `sudo apt-get update` and `sudo apt-get install python3 python3-venv inkscape`. Use `python3` and verify the installed version is at least 3.10. |

Create a virtual environment with `python -m venv .venv`, activate it, and install the workflow requirements there.

If your environment cannot run the renderer, decide where rendering will happen before starting the brief. You can transfer the approved Markdown and JSON, along with the cover image, to a compatible local environment.

## Required inputs

1. GitHub repository URL.
2. Pseudo Lab project page URL.
3. Manually copied full project page details (do not rely on automated page retrieval).
4. Project cover image (required). Save the banner from the Pseudo Lab project page as an image file and upload it. Check its fit and clarity in the slide 1 preview.

## Workflow

Verify sources → approve project brief → select and approve WHAT/WHY copy → generate structured data → render SVG/PDF/PNG → draft caption → QA and human approval.

See [workflow](references/workflow.md) and [quick start](references/example-input.md).

## Setup and execution

Python 3.10+; install requirements using `python -m pip install -r requirements.txt`. Inkscape CLI must be installed and on PATH for PDF conversion. The renderer uses bundled fonts to measure and outline text for PDF; install these fonts locally for editable SVG appearance. Run:

```sh
python scripts/render-carousel.py projects/openloop/carousel-data.json --output output/openloop
```

The example requires its cover file; supply it if not included. The Week 10 peer runs reported Inkscape URI warnings about the GitHub link while producing a usable PDF. After a successful render, validate the generated files:

```sh
python scripts/validate-carousel.py output/openloop
```

Open `output/openloop/preview/contact-sheet.png` for an overview and review the individual PNGs at phone size. Resolve any minimum-size findings before approval. The reported URI warnings are non-blocking once validation passes and the PDF’s **CLICK LINK** opens the correct repository. Check all four pages visually and verify the GitHub link in the PDF. If the renderer exits with an error, the PDF is missing, or validation fails, resolve the issue before treating the export as complete. Agent environments that cannot install dependencies or run Inkscape can generate approved Markdown/JSON and transfer those to a capable local environment.

## Expected deliverables

project-brief.md, visual-content.md, carousel-data.json, linkedin-post.md, qa-summary.md, inputs/project-cover.*, four editable SVGs, one four-page PDF, four PNG previews, and one contact sheet. Figma is optional.

## Testing and troubleshooting

See [testing guide](references/testing-guide.md) and [asset generation](references/asset-generation.md). Example content: [OpenLoop](projects/openloop/) and [Science Agent Leaderboard](projects/science-agent-leaderboard/). Generated binary outputs are not committed; regenerate locally to keep the repository light.

## Source of Truth & Version Management

The GitHub workflow directory is the single source of truth. Update the repository first, document subsequent changes in CHANGELOG.md, rebuild the downloadable ZIP from this directory using scripts/package-skill.py, and verify that the package matches the repository before release. Exclude generated project outputs and archived workflows from the ZIP. Both execution routes must use the same core logic.
