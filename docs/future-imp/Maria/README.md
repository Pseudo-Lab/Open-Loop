# Week 11 — Future improvements — Maria

I applied improvements to [project-motion-generator](../../../workflows/Maria/project-motion-generator/) from [Alice's Week 10 feedback](../../workflow-evaluation-open-loop/Maria/feedback/Alice/feedback.md) and [Sophie's Week 10 feedback](../../workflow-evaluation-open-loop/Maria/feedback/Sophie/feedback.md). Both reviewers got stuck at the same place, setup, before they ever saw a video, so most of the changes target that.

## Improvements applied

| # | Feedback | From | What I changed |
|---|---|---|---|
| 1 | `npm run doctor` can't run when Node itself is missing | Sophie | Added `scripts/check-setup.sh` (macOS/Linux) and `scripts/check-setup.ps1` (Windows). They need no Node, list what is missing with the install command for that OS, and then run `npm run doctor`. |
| 2 | Rendering stopped because the wrong Python was picked (Anaconda vs. Homebrew) | Sophie | `npm run doctor` and the pre-check now show the full path and version of the Python in use, and warn when several `python3` exist. A new `PYTHON` setting picks the Python; every script (`make`, music, review sheet) uses it. |
| 3 | Setup script, OS-specific guides | Alice, Sophie | The README now opens with a prerequisites table (Node 20+, ffmpeg, Python packages, season track) with macOS and Windows commands, Windows pitfalls (reopen the terminal, Microsoft Store Python), and the correct clone path in Open-Loop. Removed the outdated "private repo" instructions. |
| 4 | Season track discovered only at render time | Sophie | Added "season track downloaded?" and "team members" to the PLAYBOOK §0 input checklist and to the README request template, so the post no longer ends up with blank names. |
| 5 | Results had to be copied by hand out of git-ignored `out/` | Sophie | New `npm run make -- <slug> --copy-to <folder>` copies the delivery folder anywhere. The delivery folder now also includes `GUIDE.md` and `REPORT.md`. |
| 6 | Guidance for GPT/Codex, not only Claude Code | Alice | Added `AGENTS.md` (read automatically by Codex) with the same rules as `CLAUDE.md`, and a README note: in a web chat, stop after concept and stills and render locally. |
| 7 | Folder naming and what to cut when the video runs long | Sophie | PLAYBOOK §0 now has a slug rule (`-ko`, `-v2`, `-<name>`) and a cut order for videos over ~30 s. |
| 8 | Browser preview before rendering | Alice | Already existed but was hard to find: `npm run build` writes `out/<slug>/index.html`, a player you can scrub. The README now says so and notes it needs only Node. |
| 9 | Rendering on Windows | Alice | Scripts started each other through `npx`, which recent Node versions on Windows refuse to launch without a shell; browser pages were opened as `file://C:\...`, which is not a valid URL; and Windows Python prints in the Korean code page and can stop on characters like ✔. Scripts now run tsx directly with the current Node, pages open through `pathToFileURL`, and Python runs with UTF-8 output. |

**Bug found while testing:** `doctor` reported installed packages and fonts as missing whenever the folder path contained a space (e.g. `Application Support`), because the root path was read from a URL with `%20` in it. The same code produced `/C:/...` paths on Windows, which may have added to Alice's setup failures. It now uses `fileURLToPath`, and projects are loaded through a file URL.

**Bugs found on a real Windows machine** (fixed in `18804c2`):
- `npm run make` always failed at the end of the music stage. The audio check built a Python script with the video path written inside a string, and Python read the `\U` in `C:\Users\...` as an escape character (`SyntaxError`). `final.mp4` was already mixed, but the report, `GUIDE.md` and the delivery folder were never made. The path is now passed as an argument. This never showed on macOS because its paths have no `\`.
- `check-setup.ps1` missed the Microsoft Store `python` shortcut and suggested `pip install`, which can't work there. The shortcut prints nothing, so the check now looks at where the command lives instead of what it prints.
- README setup stopped twice in a fresh PowerShell: Windows' default execution policy blocks `npm` (`npm.ps1 cannot be loaded`), and Windows PowerShell 5.1 can't parse `&&`. The README now gives the one-time fix (`Set-ExecutionPolicy -Scope CurrentUser RemoteSigned`, or `npm.cmd`), a PowerShell line using `;` and `if ($?)`, and a tip to clone into a short path such as `C:\dev` (a deep folder hit the 260-character path limit).

## How it was tested (macOS)

- `sh scripts/check-setup.sh` with no Node on `PATH` → reports "Node.js 없음" with the install command.
- `PYTHON=/usr/bin/python3` (no packages) → `doctor` and the pre-check show that Python's path and the exact `pip` command.
- `npm run doctor` → all checks pass in a path with spaces (previously 2 false failures).
- `npm run typecheck` passes.
- `PYTHON=<anaconda python> npm run make -- openloop --copy-to <folder>` → full render (2,965 frames, loop seam OK, safe zone OK) and 6 files copied, including `GUIDE.md` and `REPORT.md`. A relative `--copy-to` path resolves from where the command is run.

- After the Windows changes: full render again (loop seam OK, 6 files copied), the ending sting render, and the music-stage Python scripts (`sting-landing.py`, `align-music.py`) run through `PYTHON`.

## How it was tested (Windows)

On Windows 11 Home with Windows PowerShell 5.1, the Korean code page (CP949) and a Korean user folder name in the path, starting with no Node, Python or ffmpeg:

- `check-setup.ps1` with nothing installed → Korean output displays correctly; Node, npm packages and ffmpeg reported missing with the `winget` commands; exit 1.
- Installed everything with the `winget` commands from the README table, then `check-setup.ps1` → all OK, followed by a passing `npm run doctor`.
- `PYTHON` set to the Microsoft Store shortcut → the pre-check reports it and says to install real Python.
- `npm run typecheck` passes. The new README PowerShell line runs in PowerShell 5.1.
- `npm run make -- openloop --copy-to "..\copy test\Result"` → full render (2,965 frames, loop seam OK), 6 files copied to a relative path with a space.
- Music, with the season track and brand sting added locally: `analyze-music.py` gives the same `season.json` as the committed one, and `sting-landing.py` measures the brand sting at 0.908 s. `npm run make` then finishes for `openloop` (composed sting: landing error 13 ms, -15.9 LUFS, true peak -1.5 dB) and `science-agent` (brand sting file: 5 ms, -16.7 LUFS, -1.5 dB). Both final videos were opened and confirmed.

This covers future improvements A (verify the Windows path end to end) and D (test the final music mix) from the earlier list.

## Future improvements (not done this week)

| # | Improvement | From | Why deferred | Next step |
|---|---|---|---|---|
| B | Plan and review storyboards with nothing installed | Alice | The preview player needs Node and esbuild to build | Publish a built `index.html` per project so reviewers can open it directly |
| C | One-command installer | Alice | Installing Node, ffmpeg and Python needs admin rights and differs by OS | Keep the pre-check; consider `brew bundle` / `winget import` files |
