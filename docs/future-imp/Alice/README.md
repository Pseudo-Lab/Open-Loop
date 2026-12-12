# Week 11 — Future improvements — Alice

I adopted six improvements to [LinkedIn Carousel Automated v2](../../../workflows/Alice/linkedin-carousel-automated-v2/) from [Maria’s Week 10 feedback](../../workflow-evaluation-open-loop/Alice/feedback/Maria/feedback.md) and [Sophie’s Week 10 feedback](../../workflow-evaluation-open-loop/Alice/feedback/Sophie/feedback.md). The changes and updated skill ZIP are in [draft PR #13](https://github.com/Pseudo-Lab/Open-Loop/pull/13).

## Improvements adopted

| Change | What I implemented |
|---|---|
| Python and Inkscape setup | Check Python 3.10+ and Inkscape at intake, before brief and copy approval. The README includes installation guidance for Windows, macOS, and Debian/Ubuntu. The reported URL warnings are non-blocking once PDF validation passes and the GitHub link works. |
| Visual QA and minimum text size | Export four PNG previews and a 2×2 contact sheet alongside the SVGs and PDF. The validator identifies the slide and exact text below the provisional 30 px minimum on the 1080 px canvas. |
| Cover image guidance | Save the banner from the Pseudo Lab project page as an image file, upload it as the cover, and check the crop on slide 1. |
| Contributor names and roles | Use the project page contributor list to verify roles. Ask for preferred English spellings before rendering when names are listed only in Korean. Have the builder verify the spellings across the exported carousel and LinkedIn caption. |
| Slide layout | Loosen letter spacing in the WHAT supporting sentence and WHY/HOW headlines, align the WHY/HOW arrows, and use `RUNNER` for one person or `RUNNERS` for two or more. |
| GitHub link on slide 4 | Put the verified repository link behind the PDF’s **CLICK LINK** label. Keep the full repository URL in the LinkedIn caption and document this behavior in the LEARN MORE template. |

## OpenLoop render and verification

The [GitHub Actions render check](https://github.com/Pseudo-Lab/Open-Loop/actions/runs/48932647522) installed Python and Inkscape on Ubuntu, rendered the bundled OpenLoop example, and passed automated validation, including text size and the slide 4 PDF link annotation. I exported the four editable SVGs and four-page PDF for review. The [run artifact](https://github.com/Pseudo-Lab/Open-Loop/actions/runs/48932647522/artifacts/16597994744) also contains all four PNGs and the contact sheet.

GitHub Actions runs the example when relevant files change in a pull request. For a new project, the usual approved-input workflow can still render locally with Python and Inkscape.

## Review before publication

- [ ] Review all four slides at phone size, including the cover crop, spacing, arrow alignment, and contributor names. Confirm whether the provisional 30 px minimum provides adequate readability.
- [ ] Click **CLICK LINK** in the PDF and compare the destination with the full repository URL in the caption.
- [ ] Have the builder confirm English name spellings and roles across the carousel and caption before publication approval.
