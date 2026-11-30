"""Cross-document QA: project-brief.md vs content.json vs linkedin-post.md.
Usage:  python3 pipeline/check.py examples/<project>
Writes check_report.txt in the project folder. Exit code 1 if anything fails.
These checks compare documents with each other and with the brief. They cannot tell whether a fact
is true in the real world: team names and conflicting sources still need a person.
"""
import json, pathlib, re, sys

root = pathlib.Path(sys.argv[1])
if not (root / "project-brief.md").exists():
    sys.exit(f"No project-brief.md in {root}. Fill templates/project-brief.md first.")
brief = (root / "project-brief.md").read_text()
content = json.loads((root / "content.json").read_text())
post_file = root / "linkedin-post.md"
post = post_file.read_text() if post_file.exists() else ""
results = []


def check(name, ok, note=""):
    results.append(("PASS" if ok else "FAIL", name, note))


# 1. repo link is identical everywhere
repo = content["repo"]
check("repo link in brief", repo in brief, repo)
if post:
    check("repo link in post", repo in post, repo)

# 2. every big number on the cards is a key number in the brief
nums = []
for card in content["cards"]:
    if "big" in card:
        nums.append(re.sub(r"[^\d.–-]", "", card["big"]) or card["big"])
    for fact in card.get("facts", []):
        nums.append(fact[0])
missing = [n for n in nums if f'"{n}"' not in brief and f"'{n}'" not in brief and f"value: {n}" not in brief]
check("card numbers are in the brief", not missing, "missing: " + ", ".join(missing) if missing else ", ".join(nums))

# 3. conflicts/gaps in the brief are resolved (each line has a "→ decision")
gaps = re.search(r"conflicts_or_gaps:\n((?:\s+-.*\n?)+)", brief)
open_items = [l.strip() for l in (gaps.group(1).splitlines() if gaps else []) if l.strip() and "→" not in l]
check("brief conflicts all resolved (→)", not open_items, "; ".join(open_items))

# 4. a person confirmed the team
check("team confirmed by a person", re.search(r"team_confirmed_by_human:\s*true", brief) is not None,
      "set team_confirmed_by_human: true in the brief after checking names")

if post:
    body = re.search(r"<!-- body -->(.*?)<!-- /body -->", post, re.S)
    words = len(re.findall(r"[A-Za-z0-9’'–-]+", body.group(1))) if body else 0
    lo, hi = 90, 120
    # 5. caption length
    check(f"caption body {lo}–{hi} words", body is not None and lo <= words <= hi, f"{words} words")
    # 6. caption adds to the slides instead of repeating them
    heads = [re.sub(r"\*", "", " ".join(c.get("headline", []))) for c in content["cards"]]
    repeated = [h for h in heads if h and h.lower() in post.lower()]
    check("caption does not repeat slide headlines", not repeated, "; ".join(repeated))
    # 7. links are full https URLs
    links = re.findall(r"https?://\S+", post)
    check("all links are https", links and all(l.startswith("https://") for l in links), f"{len(links)} links")
    # 8. carousel document title is set
    check("carousel document title set", re.search(r"Document title:\s*\S", post) is not None)

lines = ["CROSS-DOCUMENT QA", ""] + [f"  {s}  {n}" + (f"  ({note})" if note else "") for s, n, note in results]
fails = sum(s == "FAIL" for s, _, _ in results)
lines += ["", f"RESULT: {'PASS' if not fails else str(fails) + ' FAIL'}"]
(root / "check_report.txt").write_text("\n".join(lines))
print("\n".join(lines))
sys.exit(1 if fails else 0)
