# LinkedIn Carousel Assisted v1 — Historical execution and QA reference

## Inputs

Required: GitHub repository or README content; Pseudo Lab project page URL or extracted content. Optional: official English contributor names/roles, season, design reference, links to Figma, previously approved brief, publishing constraints.

## Phase A — Source verification

Read both sources and record what each supports. Identify project name, season, overview, problem/purpose, up to three key activities, goals, technologies/methods, contributors/roles, GitHub URL, and project page URL. Distinguish source-supported details from human-provided corrections. If one source is unavailable, request its contents before treating its claims as verified. When sources conflict, mark the discrepancy for review.

## Phase B — Brief, then explicit approval

Populate `assets/project-brief.md` in its original ten-section order. Do not add Project Progress, Target Audience, Verification Notes, or How to Contribute sections. Use `Not specified` where appropriate. Include one core message and three supporting messages grounded in evidence. Ask the user to approve or revise. If they have already provided an approved brief, use it without requiring redundant approval.

## Phase C — Visual copy, then selection

Read `assets/visual-content.md`. Four square 1080×1080 frames, manual Figma design, export as one four-page PDF.

- WHAT: official project name and 3–4 options for a 6–7-word supporting sentence; recommend one, let reviewer select.
- WHY: 3–4 options for a sentence-case 3–6-word headline; recommend one, let reviewer select. Three distinct supporting points of 3–6 words.
- HOW: sentence-case 3–5-word headline and three 3–6-word supporting points. **No title/description pairs.**
- LEARN MORE: project name, verified Builder(s) and Runner(s), 3–6-word CTA, verified GitHub link.

Final visual file contains only selected production copy; alternatives can be retained in separate review notes. Get approval before the Figma production step. The user may work on Figma while the LinkedIn draft is prepared after the brief and visual copy are approved.

## Phase D — LinkedIn caption

Read `assets/linkedin-post.md`. Default 90–120 words **excluding hashtags, contributor mentions, and URLs**; longer 120–180 only on request or when context demands it. The caption should complement, not recite, the carousel. Include:

1. Unicode-bold `[𝗢𝗽𝗲𝗻𝗟𝗼𝗼𝗽 𝗦𝗲𝗮𝘀𝗼𝗻 𝟭𝟯 | 𝗣𝗥𝗢𝗝𝗘𝗖𝗧 𝗡𝗔𝗠𝗘]` plus question on same line (adjust season only if verified otherwise).
2. `Meet` and Unicode-bold project name with one concise introduction.
3. Brief why-it-matters paragraph.
4. `🔍 How does it work?` and three hyphenated bullets describing supported activities.
5. One intended-impact sentence.
6. `🔗 GitHub:` and `🔗 Project Page:` with source URLs.
7. `👥 Talk to the Team:` with Builder(s) first, then Runner(s), only verified names/handles.
8. Exact closing CTA: `𝘌𝘹𝘱𝘭𝘰𝘳𝘦. 𝘊𝘰𝘯𝘵𝘳𝘪𝘣𝘶𝘵𝘦. 𝘉𝘶𝘪𝘭𝘥 𝘛𝘰𝘨𝘦𝘵𝘩𝘦𝘳.`
9. Exactly eight hashtags: `#PseudoLab #Season13 #OpenSourceCommunity` + five relevant project-specific tags. If the project season is not Season 13, flag that the original campaign's fixed tag needs human confirmation.

The **90–120-word target supersedes any remaining 120–180-word default in the archived master prompt**. Do not pad copy to reach the target. When fewer than three activities are evidenced, explicitly request guidance rather than fabricating bullets.

## Phase E — Final QA and delivery

- Source and claims verified; planned vs. completed correctly distinguished
- All ten brief sections preserved
- Visual sequence and concise limits observed; WHAT and WHY options approved
- WHY/HOW sentence case and matching structure
- Contributors/roles and URLs consistent across files
- Caption length, Unicode styling, CTA, and eight hashtags verified
- Caption aligns with final designed PDF, if provided
- Human sign-off before publication

Deliver `project-brief.md`, `visual-content.md`, `linkedin-post.md`, and optional `qa-summary.md`. If only a partial phase was approved, deliver only the relevant draft and state what remains pending.
