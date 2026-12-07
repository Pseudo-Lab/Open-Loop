# Week 10 · Maria's feedback on Alice's workflow

Outputs: [Result/](Result/) — [carousel PDF](Result/output/carousel-final.pdf), [preview](Result/preview/contact_sheet.png), [LinkedIn post](Result/linkedin-post.md), [QA summary](Result/qa-summary.md)

## 1. Workflow execution experience

- Tested the `linkedin-carousel-automated-v2` workflow using OpenLoop as the common test project in Claude Code on macOS.
- Used the GitHub README, the project page text, and the existing fixture cover image as inputs. The page text was captured with a browser and checked by a person instead of being copied by hand.
- Completed human review checkpoints in order: brief approval → selecting one of three WHAT/WHY options → rendering → final approval.
- Installed Inkscape separately through Homebrew to generate the PDF. Rendering printed many URI warnings that look like failures.
- A single `render-carousel.py` run produced four SVGs and a PDF, and `validate-carousel.py` passed. The caption met the criteria on the first draft (111 words, 8 hashtags).
- Visual review found that the GitHub link is not shown on card 4 and the team names are small.

## 2. Recommendations for improvement

- **Lower the setup barrier:** Improve the Inkscape installation guide and state in the README that the URI warnings during rendering are safe to ignore.
- **Align spec and renderer:** Make the GitHub link visible on the LEARN MORE card by aligning the template and the renderer.
- **Check mobile readability:** Add a minimum font size to the automated checks.
- **Provide previews by default:** Generate PNG previews and a contact sheet after rendering to speed up visual QA.
- **Guide the cover image:** Explain where to get the cover image and how to prepare it.

## 3. Overall assessment

The workflow felt fast because the output was good on the first try. After choosing the copy, the carousel and caption were complete with no fixes, so there was almost no back-and-forth. The approval-step design and deterministic rendering (the same input always gives the same output) are solid enough to reuse on other projects as they are. Lowering the setup barrier and automating visual QA would make it accessible to many more people.
