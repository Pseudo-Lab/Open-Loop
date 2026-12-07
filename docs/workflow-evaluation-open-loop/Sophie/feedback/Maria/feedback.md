# Week 10 · Maria's feedback on Sophie's workflow

Outputs: [Result/openloop/](Result/openloop/) — [carousel PDF](Result/openloop/carousel.pdf), [contact sheet](Result/openloop/contact_sheet.png), [LinkedIn post](Result/openloop/linkedin-post.md), [QA report](Result/openloop/qa_report.txt), [check report](Result/openloop/check_report.txt), [run log](Result/openloop/run-log.md)

## 1. Workflow execution experience

- Tested the workflow by following the steps in `master-prompt.md`, using OpenLoop as the common test project in Claude Code on macOS.
- Used the GitHub README and the project page text as inputs. The page text was captured with a browser instead of being saved as PDF.
- Decided the team, cover hook, workflow order and Discord channel at gate 1. The decisions were saved in the brief so they are not asked again.
- Setup needed only Pillow and Playwright Chromium. The run took about 10 minutes of agent work (`build.py` about 7 seconds).
- A quick build checked overflow and overlap before copy approval, and all 9 automated QA checks and 9 cross-document checks passed.
- At the mid-run review step, the AI flagged things that might look off, such as the large gap between the headline and the content box on card 2, and asked me to check them.

## 2. Recommendations for improvement

- **Align docs with actual behavior:** State that any working folder works (not only `examples/`), unify the field structure of the brief template and the example, and add a field to record how the project page was provided (PDF, text or browser capture).
- **Document template limits:** List per-template limits (e.g. at most 3 issues on the terminal card) in `AGENTS.md` and `visual-content.md`, and have `build.py` validate the input before building.
- **Generalize templates:** Let `compare` and `stat`, currently tied to Sim2Real, take their drawings and labels as input, or mark them "project-specific" until then.
- **Strengthen `check.py`:** Compare card numbers exactly against `key_numbers` in the brief, warn on similar headlines, and print instructions only on failure.

## 3. Overall assessment

The light setup and strong automated QA let a person focus on aesthetic judgment. The mid-run review steps and the AI flagging suspicious spots first noticeably reduced the review load. Aligning the docs and templates and generalizing the templates would make it a workflow that can be applied to many projects right away.
