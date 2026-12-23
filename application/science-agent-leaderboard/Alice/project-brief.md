# OpenLoop — Project Brief

## Project Information

- Project Name: Science Agent Leaderboard
- Organization: Pseudo Lab
- Season: 13 (user-confirmed)
- GitHub Repository: https://github.com/Pseudo-Lab/Science-Agent-Leaderboard
- Project Page: https://pseudo-lab.com/projects/18aed256-63fa-4ba0-8de0-bb9ce34fde93
- Original Language: Korean, with English technical terminology

## Project Overview

Science Agent Leaderboard is an open benchmark and leaderboard project for evaluating scientific problem-solving AI agents across correctness, cost, execution reliability, and observable behavior. Building on an existing benchmark, evaluation framework, execution pipeline, and leaderboard, the 16-week research project aims to publish results on Hugging Face and study how changes to an agent's execution-control layer (Agent Harness) affect performance and cost. The team also plans to submit a research paper.

## Problem & Purpose

### Problem

Final-answer accuracy alone does not reveal how scientific agents use tools, encounter and recover from errors, consume resources, or perform across repeated runs. Comparisons can also be misleading when execution conditions, costs, and reproducibility are not documented consistently.

### Purpose

Develop transparent, reproducible evaluations of scientific agents using recorded external execution behavior, compare baseline and Harness-controlled runs under controlled conditions, and make interpretable results and research artifacts publicly accessible where permitted.

## Key Activities

### 1. Define scientific benchmarks and evaluation criteria

Specify scientific tasks, permitted tools, data splits, and evaluation rules. Measure correctness, cost and efficiency, latency, observable behavior, failure and recovery, repeated-run reliability, and artifact reproducibility.

### 2. Collect execution traces and test Agent Harness interventions

Build a standardized Runner and observable execution-trace pipeline to record tool calls, outputs, code/file changes, errors, retries, resource usage, and results. Use baseline observations to guide minimal Harness interventions, then compare baseline, Harness, and ablation conditions with controlled budgets and repeated runs.

### 3. Publish a leaderboard and research findings

Prepare a Hugging Face Dataset and Leaderboard Space for public exploration of appropriately validated results. Document methodology, limitations, and reproducible artifacts, and prepare a research-paper submission.

## Project Goals

- Establish a scientific benchmark, evaluation framework, and standardized execution Runner with trace validation.
- Assess whether Harness changes improve the accuracy–cost tradeoff and execution reliability, without presuming positive results.
- Publish a Hugging Face leaderboard and share permissible reproducibility materials.
- Submit one research paper based on controlled experiments and documented findings.

## Technologies & Methods

- Python; Git and GitHub Issues for collaboration and project management.
- LLM APIs, tool-using agents, and Agent Harness design; final experiment models are to be selected based on access, price, tool support, and stability.
- Scientific benchmarks; separated development and final-evaluation datasets; standardized evaluation metrics.
- Execution Runner, observable traces, error/retry logging, artifact validation, controlled budgets, repeated-run experiments, and ablation studies.
- Hugging Face Dataset and Space for public leaderboard delivery; Gradio/Streamlit appear as desirable experience, **not confirmed implementation choices**.
- Research analysis, reproducibility checks, documentation, and paper submission.

## Current Contributors

The Pseudo Lab project page lists ten members. The English names below are **provisional transliterations**, not confirmed official English spellings. Builder/Runner roles come from the project page and the user's clarification. Specific technical responsibilities are shown only where stated in the GitHub README; otherwise they are not specified.

| Name | Role | GitHub Profile |
|------|------|----------------|
| Jun-ho Gong (공준호) | Builder; Project Lead / Architect (GitHub README) | Not specified |
| Jin-woo Park (박진우) | Runner; Benchmark Research (GitHub README) | Not specified |
| Bo-geum Kim (김보금) | Runner; Benchmark Designer (GitHub README) | Not specified |
| Byeong-ju Chae (채병주) | Runner | Not specified |
| In-young Jang (장인영) | Runner | Not specified |
| Su-hyeon Kwon (권수현) | Runner | Not specified |
| Jong-min Kim (김종민) | Runner | Not specified |
| Ha-gyeong Ham (함하경) | Runner | Not specified |
| Seon-bin Park (박선빈) | Runner | Not specified |
| Ga-young Kim (김가영) | Runner; Evaluation Lead (GitHub README) | Not specified |

## Key Messages

### Core Message

Science Agent Leaderboard makes scientific AI agent evaluation more transparent by examining not only correct answers, but also observable execution behavior, reliability, and cost.

### Supporting Messages

1. Scientific benchmarks assess correctness alongside cost, latency, failure recovery, and reproducibility.
2. Recorded execution traces inform controlled experiments on how Agent Harness design affects outcomes.
3. A planned Hugging Face leaderboard and research publication aim to make verified findings accessible and reproducible.

## Source References

- GitHub README: https://github.com/Pseudo-Lab/Science-Agent-Leaderboard/blob/main/README.md (previously reviewed November 20, 2026)
- Project Page: https://pseudo-lab.com/projects/18aed256-63fa-4ba0-8de0-bb9ce34fde93 (user-provided extracted page text, November 20, 2026)
- User clarification: Season 13; first contributor is Builder, remaining contributors are Runners.

## Review Status

- Source Verification: GitHub README and user-supplied Pseudo Lab project page text reviewed. Page content is user-provided rather than independently retrieved. GitHub README emphasizes GPT-based agents and an earlier leaderboard scope; the project page describes a broader model-selection and Harness research plan. This brief uses the project page for the current season's research direction.
- English Translation: Draft complete; all ten Romanized contributor names require confirmation of preferred official spelling before publication.
- Content Approval: Pending human review. Planned leaderboard publication and paper submission must not be described as completed achievements.
