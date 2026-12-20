# Week 12 — Final review — Sophie

## (1) Motivation for Joining OpenLoop

- OpenLoop was my first choice among the Pseudo Lab projects. Building an automated marketing workflow that could reach a global audience sounded fun, and meaningful for both Pseudo Lab and me.
- The automations I build for myself make my life a little easier, and that's where they end. Even with the repo on GitHub, few people will ever find it. I thought it would be more fun to make something more people would actually use.
- I also wanted to take a side project from start to finish with a team, not alone.

## (2) Process and Challenges of Building the Workflow

- My workflow turns a project's GitHub README into a four-card LinkedIn carousel and caption, with a person deciding at each key step. [README → LinkedIn Carousel](https://github.com/Pseudo-Lab/Open-Loop/tree/main/workflows/Sophie)
- **Starting by hand:** After peer feedback on my first cards, I cut six to four and fixed the weak contrast. Those lessons became the workflow's design rules.
- **Making it reusable:** I wanted anyone to be able to run it, not just me, so I tried it on four projects and kept fixing what didn't hold up.
- **Keeping the human part:** When a README and its project page disagreed, someone had to choose which to trust. Automated QA also missed overlapping text that I caught by eye, so I added a check for it.
- **So many firsts:** On my own projects, a commit was the finish line. Here I made branches, opened pull requests, and resolved my first merge conflict. I also used Figma myself for the first time and learned that SVG files can be edited there. Doing all this with AI still amazes me.
- Some parts were hard, but my teammates kept me from giving up. I'm proud that so many firsts led to a finished result.

## (3) Feedback and Improvements to the Workflow

- **What I heard:** Maria ran it end to end in about 10 minutes. Alice, on Windows without Python, couldn't run the card rendering at all. The same workflow gave two very different experiences.
- **What I improved:** [Week 11 evaluation](https://github.com/Pseudo-Lab/Open-Loop/blob/main/docs/workflow-evaluation-open-loop/Sophie/workflow-evaluation.md)
  - Added macOS/Windows setup and troubleshooting guides, plus instructions for Codex users.
  - Added input checks that name the card and field to fix before building.
  - Matched the brief template to the examples and set a "one key number per card" rule.
- **What's next:** a simpler browser preview, more flexible templates, and a re-test on Windows. [Future improvements](https://github.com/Pseudo-Lab/Open-Loop/blob/main/docs/future-imp/Sophie/README.md)
- **What I'm taking with me:** I joined thinking about what to automate. If automation were all that mattered, plenty of people could do it better than me. Where I can make a difference is the human part: the decisions someone still has to make.
