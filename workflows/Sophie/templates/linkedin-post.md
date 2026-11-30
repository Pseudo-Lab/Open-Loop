# LinkedIn Post Template

Save as `linkedin-post.md` in the project folder. Upload `carousel.pdf` (made by build.py) as a LinkedIn document post, with this caption.

Rules
- The caption body (between the markers) is 90–120 words. `check.py` counts it.
- The caption adds context; it does not repeat the slide headlines.
- The first 2–3 lines show before "…see more", so the hook goes first. Offer 2 options; a person picks one.
- Team names come from the brief (only after `team_confirmed_by_human: true`).
- Hashtags: the project page's official tags + #PseudoLab #Season<N> #<Project>.

---

Document title: <Project> | <one short line>

[<Project> | Pseudo Lab Season <N>]

<!-- body -->
<Hook: 1–2 short sentences. The question or tension behind the project.>

<What: 1 sentence. What the project is.>

<How: 1–2 sentences. How it works, in plain words. Not a copy of the slides.>

<Goal: 1 sentence. What success looks like.>
<!-- /body -->

🔗 GitHub: https://github.com/<org>/<repo>
🔗 Project Page: <URL>

👥 Talk to the team
Builder: <name>
Runners: <names>

<Sign-off: the cards' quote or a variant. Not a slide headline (check.py fails repeats).>

#PseudoLab #Season<N> #<Project> <official tags>

---

## Before posting (a person does this)
- [ ] Hook picked from the options
- [ ] Team names confirmed
- [ ] Teammates @mentioned with their real LinkedIn profiles (can't be automated)
- [ ] Who posts: Pseudo Lab page or a personal account
- [ ] Carousel PDF attached, pages in order

Example: `examples/openloop/linkedin-post.md`
