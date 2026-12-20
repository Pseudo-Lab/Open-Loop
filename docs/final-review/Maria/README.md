# Week 12 — Final review — Maria

## (1) Motivation for Joining OpenLoop

When I joined OpenLoop, I was working on a project at my company to automate content production. I wanted to share what I had tried and learn how marketers plan ads and decide how to promote a project. I was also curious about which parts of my workflow felt straightforward to me as a developer but were difficult for someone without a technical background. Working on the same tools together gave me a chance to see that firsthand.

## (2) Process and Challenges of Building the Workflow

The hardest question for me was what would make someone stop scrolling long enough to look at a project. A teammate recommended a site for quickly creating motion graphics. Watching it in action gave me an idea. Just as I could draw an SVG with code, I could define how elements move and reuse that motion with another project’s content. That became the basis for my workflow. I could make a short animated introduction at low cost without sourcing new footage for every project. [Project motion generator workflow](https://github.com/Pseudo-Lab/Open-Loop/tree/main/workflows/Maria/project-motion-generator)

I built and tested the workflow on my Mac, where I was used to running it with Codex and Claude. I overlooked what it would take to run it on Windows. I had spent a lot of time thinking about the first frame of the video. When a teammate tried the workflow on Windows, the first thing they saw was a terminal, and they got stuck during setup before they could see a single frame.

## (3) Feedback and Improvements to the Workflow

After my teammates tested the workflow, I wrote separate setup instructions for macOS and Windows, added a check that flags missing software before rendering, and fixed errors that surfaced on a Windows machine. I wanted someone who hit a setup problem to know what was missing and what to do next without having to interpret an unfamiliar error message. [Week 11 feedback and improvements](https://github.com/Pseudo-Lab/Open-Loop/blob/main/docs/future-imp/Maria/README.md)

The next thing I’d like to improve is the experience for people who rarely use a terminal. I’d like a marketer to be able to enter project details, preview the video, and export it from a desktop interface. The most valuable part of OpenLoop for me was watching someone else try my tool. It showed me what they needed to finish their first video without me sitting beside them.
