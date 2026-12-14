# Agent instructions (project-motion-generator)

For Codex and other agents that read `AGENTS.md`. Claude Code reads `CLAUDE.md` and `.claude/skills/project-motion/SKILL.md` instead; the rules are the same.

When making a new project video in this folder, follow **PLAYBOOK.md in order**:
1. Read the project plan and check the PLAYBOOK §0 inputs (including team members and whether `music/season-track.mp3` exists).
2. Propose the concept, wordplay and beat map.
3. Render 4 stills and get the user's approval before the full render.
4. `npm run make -- <slug>` (add `--copy-to <folder>` to copy the delivery files somewhere outside `out/`).
5. Apply feedback using the table in PLAYBOOK §3.

Setup
- If Node may be missing, run `sh scripts/check-setup.sh` (Windows: `powershell -ExecutionPolicy Bypass -File scripts\check-setup.ps1`). It needs no Node, lists what is missing, and then runs `npm run doctor`.
- `npm run doctor` shows which Python is used. If several Pythons exist, set `PYTHON=<path>` to the one with librosa, numpy and pillow.
- Rendering needs Node, ffmpeg, Python and Chromium on the local machine. In a web chat without them, stop after the concept and stills, and ask the user to run the render locally.

Code
- Scenes: `projects/<slug>/film.ts`, pacing: `timeline.ts`, metadata: `project.ts`. TypeScript.
- When changing shared engine code, check that `projects/legal-kg` frames stay pixel-identical.
- Everything is computed from `t` (no state, timers or `Math.random`).

When reporting results, explain the choices made, their pros and cons, what could go wrong, and the per-scene notes from `GUIDE.md`. Details: `.claude/skills/project-motion/SKILL.md`.
