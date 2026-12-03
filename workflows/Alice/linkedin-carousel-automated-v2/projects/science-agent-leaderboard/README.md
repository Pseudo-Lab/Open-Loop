# Science Agent Leaderboard

Regression fixture based on Alice's final selected SVG wording. These approval flags are for reproducing the previous visual-copy test only; they are not new publication approvals. Generated outputs are stored separately to limit repository size. Supply the original project cover as inputs/project-cover.png before rendering; the cover was provided for the prior run but is not included in this checkout.

Run from workflow root: `python scripts/render-carousel.py projects/science-agent-leaderboard/carousel-data.json --output output/science-agent-leaderboard` then `python scripts/validate-carousel.py output/science-agent-leaderboard`.
