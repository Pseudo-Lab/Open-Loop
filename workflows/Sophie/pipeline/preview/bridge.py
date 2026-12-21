"""Runs inside preview.html (Python in the browser). Calls the real build.py, so there is only one renderer.
Not run on its own. make_preview.py packs it into preview.html.
"""
import importlib.util, json, pathlib, sys, types

BUILD = "/kit/pipeline/build.py"
WORK = pathlib.Path("/work")
WORK.mkdir(exist_ok=True)
pil = types.ModuleType("PIL")      # build.py imports Pillow only for the PNG/PDF export, which the preview doesn't do
pil.Image = None
sys.modules["PIL"] = pil
build = None                       # build.py loaded for the current content


def load(content):
    """load build.py fresh, as a new `python3 build.py` run would"""
    global build
    (WORK / "content.json").write_text(json.dumps(content), encoding="utf-8")
    sys.argv = ["build.py", str(WORK)]
    spec = importlib.util.spec_from_file_location("build", BUILD)
    build = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(build)


def setup():
    load({"project": "", "repo": "", "cards": []})
    return json.dumps({"fonts": build.font_css(), "widths_js": build.WIDTHS_JS, "boxes_js": build.BOXES_JS})


def draw(text):
    """content.json text -> {"errors", "warnings", "cards": [svg, ...]}"""
    result = {"errors": [], "warnings": [], "cards": []}
    try:
        content = json.loads(text)
    except json.JSONDecodeError as e:
        result["errors"] = [f"Not valid JSON at line {e.lineno}, column {e.colno}: {e.msg}. "
                            "Check for a missing comma, quote or bracket just before it."]
        return json.dumps(result)
    if not isinstance(content, dict) or not isinstance(content.get("cards", []), list):
        result["errors"] = ['content.json must be an object with a "cards" list. See templates/visual-content.md.']
        return json.dumps(result)
    try:
        result["errors"], result["warnings"] = build.validate(content)
        if not result["errors"] and not content["cards"]:
            result["errors"] = ['"cards" is empty.']
        if not result["errors"]:
            load(content)
            for i, card in enumerate(content["cards"], 1):
                head, inner = build.draw_card(card, i)
                result["cards"].append(head + inner + "</svg>")
    except Exception as e:         # e.g. a number where the template needs text
        result["cards"] = []
        result["errors"] = [f"Couldn't draw this content ({type(e).__name__}: {e}). "
                            "Check that every value is text in quotes, as in the examples."]
    return json.dumps(result)


def judge(measured):
    """browser measurements of each card -> the same QA report as qa_report.txt"""
    overflow = []
    build.OVERLAPS.clear()
    for i, m in enumerate(json.loads(measured), 1):
        overflow += build.find_overflow(f"card{i:02d}", m["widths"])
        build.OVERLAPS.extend(build.find_overlaps(f"card{i:02d}", m["boxes"]))
    lines, fails = build.qa_report(overflow)
    return json.dumps({"lines": lines, "fails": fails})
