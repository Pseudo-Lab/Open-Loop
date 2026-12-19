# Week 12 — Final review — Alice

## (1) Motivation for Joining OpenLoop

- I wanted to build an end-to-end, AI-assisted marketing workflow, and I was looking for the structure and accountability of a team project to help me follow through.
- This was my first time building a workflow of this kind. Working alongside a team gave me a chance to learn from how others approached the same challenge and get feedback on my own work.
- I also wanted to learn GitHub and build something collaboratively. OpenLoop gave me hands-on experience creating branches, committing changes, and incorporating peer feedback into a shared repository.

## (2) Process and Challenges of Building the Workflow

- Our team followed four stages: **BUILD → CURATE → DEVELOP → SCALE**. We reviewed references, chose a marketing asset to build a workflow around, tested our own and each other’s workflows, and refined the instructions so others could follow them independently. My workflow focused on turning project information into a LinkedIn carousel. [LinkedIn Carousel Automated v2](https://github.com/Pseudo-Lab/Open-Loop/tree/alice/week11-carousel-setup-check/workflows/Alice/linkedin-carousel-automated-v2)
- **BUILD** — The first challenge was deciding what the workflow should produce and which tools to use. Choosing a LinkedIn carousel gave me a concrete output and helped me define what the workflow needed to handle.
- **CURATE** — I had to give AI clear instructions and revise them when it misinterpreted a requirement or produced an unexpected result. Reviewing intermediate outputs helped me see where I needed to provide more context or make a decision myself.
- **DEVELOP** — Testing the workflow with OpenLoop and other projects made me revisit who would use the carousel, when they would use it, and what they would need from it. Trying my teammates’ workflows also showed me where clearer instructions and more consistent outputs could make a difference.
- **SCALE** — We brought our workflows together in GitHub, where I learned how to work with branches and commits. Peer testing helped me revisit my instructions from a first-time user’s perspective and clarify steps I had assumed were obvious.

## (3) Feedback and Improvements to the Workflow

- **Installation and setup**
  - Added checks for Python and Inkscape at the start of the workflow, before brief and copy approval.
  - Added installation guidance by operating system and clarified how to verify a PDF export when Inkscape reports URL warnings.
- **Visual review**
  - Added four PNG previews and a contact sheet alongside the editable SVGs and four-page PDF, so reviewers can scan the carousel and inspect individual slides.
  - Added a check that flags text below a provisional 30 px minimum and identifies the slide and wording.
  - Clarified how to prepare the project cover image and confirm contributor roles and preferred English name spellings.
- **Mobile readability and usability**
  - Adjusted letter spacing, aligned the WHY and HOW arrows, and updated the **RUNNER** or **RUNNERS** label based on the contributor count.
  - Added a clickable **CLICK LINK** label on the final PDF slide and kept the full GitHub repository URL in the LinkedIn caption.
- **Verification and remaining review**
  - The first GitHub Actions run rendered the OpenLoop example and passed automated validation. [Successful render run](https://github.com/Pseudo-Lab/Open-Loop/actions/runs/48932647522)
  - The remaining checks are to review the slides at phone size, confirm whether the provisional text-size minimum is readable in context, and manually verify the PDF link destination. [Week 11 improvement notes](https://github.com/Pseudo-Lab/Open-Loop/blob/alice/week11-carousel-setup-check/docs/future-imp/Alice/README.md)

## (4) What I’ll Take Into My Next Workflow

- I joined OpenLoop to automate the production of a marketing asset. Along the way, I learned how much of the work goes into helping someone else set up the workflow, run it, and judge whether the output is ready to share.
- The most useful feedback came from teammates who tried to follow my instructions themselves. Next time, I’ll ask a first-time user to test the workflow earlier, while the instructions and review steps are still easy to change.
