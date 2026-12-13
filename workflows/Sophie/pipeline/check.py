"""Cross-document QA: project-brief.md vs content.json vs linkedin-post.md.
Usage:  python3 pipeline/check.py <project-folder>      (Windows: python pipeline\\check.py <project-folder>)
Writes check_report.txt in the project folder. Exit code 1 if anything FAILs (WARN does not fail).
These checks compare documents with each other and with the brief. They cannot tell whether a fact
is true in the real world: team names and conflicting sources still need a person.
"""
import difflib, json, pathlib, re, sys

root = pathlib.Path(sys.argv[1]) if len(sys.argv) > 1 else None
if root is None or not (root / "project-brief.md").exists():
    sys.exit(f"No project-brief.md in {root}. Fill templates/project-brief.md first.")
if not (root / "content.json").exists():
    sys.exit(f"No content.json in {root}. Write the card copy first.")
brief = (root / "project-brief.md").read_text(encoding="utf-8")
content = json.loads((root / "content.json").read_text(encoding="utf-8"))
post_file = root / "linkedin-post.md"
post = post_file.read_text(encoding="utf-8") if post_file.exists() else ""
results = []          # (status, name, detail, how to fix)
SIMILAR = 0.75        # headline similarity (0–1) that triggers a warning


def check(name, ok, detail="", fix=""):
    results.append(("PASS" if ok else "FAIL", name, detail, fix))


def warn(name, ok, detail="", fix=""):
    results.append(("PASS" if ok else "WARN", name, detail, fix))


def plain(s):
    return re.sub(r"\s+", " ", s.replace("*", "")).strip().lower()


# 1. repo link is identical everywhere
repo = content["repo"]
check("repo link in brief", repo in brief, repo, f"use exactly '{repo}' as project.repo in the brief")
if post:
    check("repo link in post", repo in post, repo, f"use the same repo link in linkedin-post.md: https://{repo}")

# 2. every number on the cards is exactly a key_numbers value in the brief
key_numbers = re.findall(r"value:\s*[\"']([^\"']*)[\"']", brief)
nums = []
for i, card in enumerate(content["cards"], 1):
    if "big" in card:
        nums.append((i, card["big"].strip()))
    for fact in card.get("facts", []):
        nums.append((i, str(fact[0]).strip()))
missing = [f"card {i}: \"{n}\"" for i, n in nums if n not in key_numbers]
check("card numbers match key_numbers exactly", bool(key_numbers) and not missing,
      ("missing: " + ", ".join(missing)) if missing else ", ".join(n for _, n in nums) or "no key_numbers in brief",
      "add each number to key_numbers in the brief, written exactly as on the card (e.g. \"~$400\", not \"400\")")

# 3. conflicts/gaps in the brief are resolved (each line has a "→ decision")
gaps = re.search(r"conflicts_or_gaps:[^\n]*\n((?:[ \t]+-.*\n?)+)", brief)
open_items = [l.strip() for l in (gaps.group(1).splitlines() if gaps else []) if l.strip() and "→" not in l]
check("brief conflicts all resolved (→)", not open_items, "; ".join(open_items),
      "ask a person and add '→ decision' to each line in conflicts_or_gaps")

# 4. a person confirmed the team
check("team confirmed by a person", re.search(r"team_confirmed_by_human:\s*true", brief) is not None, "",
      "ask a person to check the team names, then set team_confirmed_by_human: true in the brief")

# 5. headlines are not near-duplicates of each other
heads = [(i, plain(" ".join(c.get("headline", [])))) for i, c in enumerate(content["cards"], 1)]
pairs = [f"card {a} ~ card {b} ({r:.0%})" for (a, ha), (b, hb) in
         ((x, y) for k, x in enumerate(heads) for y in heads[k + 1:])
         if ha and hb and (r := difflib.SequenceMatcher(None, ha, hb).ratio()) >= SIMILAR]
warn("card headlines are distinct", not pairs, "; ".join(pairs), "rewrite one headline so each card says something new")

if post:
    body = re.search(r"<!-- body -->(.*?)<!-- /body -->", post, re.S)
    words = len(re.findall(r"[A-Za-z0-9’'–-]+", body.group(1))) if body else 0
    lo, hi = 90, 120
    # 6. caption length
    check(f"caption body {lo}–{hi} words", body is not None and lo <= words <= hi, f"{words} words",
          "keep the text between <!-- body --> and <!-- /body --> within the word range")
    # 7. caption adds to the slides instead of repeating them (exact repeat = FAIL, near repeat = WARN)
    lines = [plain(l) for l in re.split(r"[\n.!?]+", post) if len(l.split()) >= 3]
    exact = [f"card {i}" for i, h in heads if h and h in plain(post)]
    check("caption does not repeat slide headlines", not exact, ", ".join(exact),
          "rewrite the caption line so it adds context instead of repeating the slide")
    near = sorted({f"card {i}" for i, h in heads for l in lines
                   if h and f"card {i}" not in exact and difflib.SequenceMatcher(None, h, l).ratio() >= SIMILAR})
    warn("caption lines are not near-copies of headlines", not near, ", ".join(near),
         "a caption line is very close to a slide headline: reword it")
    # 8. links are full https URLs
    links = re.findall(r"https?://\S+", post)
    check("all links are https", bool(links) and all(l.startswith("https://") for l in links), f"{len(links)} links",
          "write every link as a full https:// URL")
    # 9. carousel document title is set
    check("carousel document title set", re.search(r"Document title:\s*\S", post) is not None, "",
          "fill the 'Document title:' line (LinkedIn shows it on the carousel)")

out = ["CROSS-DOCUMENT QA", ""]
for s, n, detail, _ in results:
    out.append(f"  {s}  {n}" + (f"  ({detail})" if detail else ""))
fails = sum(s == "FAIL" for s, *_ in results)
warns = sum(s == "WARN" for s, *_ in results)
todo = [f"  - {n}: {fix}" for s, n, _, fix in results if s != "PASS" and fix]
if todo:
    out += ["", "HOW TO FIX"] + todo
out += ["", "RESULT: " + ("PASS" if not fails else f"{fails} FAIL") + (f", {warns} WARN" if warns else "")]
(root / "check_report.txt").write_text("\n".join(out), encoding="utf-8")
print("\n".join(out))
sys.exit(1 if fails else 0)
