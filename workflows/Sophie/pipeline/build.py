"""Pseudo Lab card news engine.
Usage:  python3 pipeline/build.py <project-folder>   (any folder with content.json; optional tokens.json overrides brand)
        Windows: python pipeline\\build.py <project-folder>
Templates (set "type" per card in content.json; limits in LIMITS below and in templates/visual-content.md):
  cover_loop, cover_footprints, cover_device, cover_harness   - covers
  plus_list                        - problem as "base + what's missing = result"
  terminal                         - "pain points" in a terminal window + chips
  flow                             - big number + step timeline + up to 3 key facts
  closing                          - 4 or 6 chips + quote + CTA (adaptive layout)
  compare, stat                    - PROJECT-SPECIFIC (Sim2Real drawings and grid), not reusable yet
content.json (copy)  +  tokens.json (brand)  ->  input check  ->  templates  ->  SVG (figma/, render/)  ->  PNG  ->  QA report
Markup: *text* in any string = bold accent color.
Browser: Playwright's Chromium by default. If it can't be downloaded, set CHROME_PATH to an installed Chrome/Chromium.
"""
import base64, html, json, os, pathlib, re, asyncio, sys
from PIL import Image
try:
    from playwright.async_api import async_playwright
except ImportError:          # SVGs still build; PNG/PDF and the overflow check need a browser
    async_playwright = None

KIT = pathlib.Path(__file__).resolve().parent
ROOT = pathlib.Path(sys.argv[1]).resolve() if len(sys.argv) > 1 else KIT   # project folder with content.json
FONTS = MONO_FONTS = SANS_FONTS = KIT / "fonts"   # bundled woff2 files (SIL Open Font License)
T = json.loads(((ROOT / "tokens.json") if (ROOT / "tokens.json").exists() else (KIT / "tokens.json")).read_text(encoding="utf-8"))
C = json.loads((ROOT / "content.json").read_text(encoding="utf-8"))
W, H, M = T["size"]["w"], T["size"]["h"], T["size"]["margin"]
K = T["color"]
SERIF, SANS = T["font"]["serif"], T["font"]["sans"]
HL_LS = T["font"].get("headline_letter_spacing_em", -0.05)
BODY_LS = T["font"].get("body_letter_spacing_em", -0.02)


def asset_uri(key):
    """embed a brand asset as a data URI so the SVG stays self-contained (Figma imports embedded images)"""
    f = KIT / T["assets"][key]
    return "data:image/png;base64," + base64.b64encode(f.read_bytes()).decode()


def img(key, x, y, w, h, op=1, name=None):
    o = f' opacity="{op}"' if op != 1 else ""
    i = f' id="{name}"' if name else ""
    return (f'<image{i} x="{x}" y="{y}" width="{w}" height="{h}" preserveAspectRatio="xMidYMid meet"{o}'
            f' href="{asset_uri(key)}"/>')
N = len(C["cards"])
FONT_SIZES = []  # collected for QA


# ---------------------------------------------------------------- primitives
def esc(s):
    return html.escape(s, quote=False)


def t(x, y, s, size, fill, fam=SANS, wt=400, anchor="start", op=1, ls=0, maxw=None):
    FONT_SIZES.append(size)
    if ls == 0 and fam == SANS:
        ls = round(size * BODY_LS, 1)
    mw = f' data-maxw="{maxw}"' if maxw else ""
    o = f' opacity="{op}"' if op != 1 else ""
    return (f'<text x="{x}" y="{y}" font-family="{fam}" font-size="{size}" font-weight="{wt}" fill="{fill}"'
            f' text-anchor="{anchor}" letter-spacing="{ls}"{o}{mw}>{esc(s)}</text>')


def rich(x, y, lines, size, lh, fill, accent, fam=SERIF, wt=400, maxw=None, anchor="start", gid="headline"):
    FONT_SIZES.append(size)
    out = []
    for i, line in enumerate(lines):
        parts = re.split(r"(\*[^*]+\*)", line)
        spans = "".join(
            f'<tspan font-weight="700" fill="{accent}">{esc(p[1:-1])}</tspan>' if p.startswith("*") else esc(p)
            for p in parts if p)
        mw = f' data-maxw="{maxw}"' if maxw else ""
        out.append(f'<text x="{x}" y="{y + i * lh}" font-family="{fam}" font-size="{size}" font-weight="{wt}"'
                   f' fill="{fill}" letter-spacing="{round(size * HL_LS, 1)}" text-anchor="{anchor}"{mw}>{spans}</text>')
    return f'<g id="{gid}">' + "\n".join(out) + "</g>"


def background(pattern="dots"):
    return f'''<defs>
<linearGradient id="bg" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="{K['bg_light']}"/><stop offset="0.55" stop-color="{K['bg_mid']}"/><stop offset="1" stop-color="{K['bg_dark']}"/></linearGradient>
<radialGradient id="glow" cx="0.12" cy="0.05" r="0.6"><stop offset="0" stop-color="{K['glow']}" stop-opacity="0.5"/><stop offset="1" stop-color="{K['glow']}" stop-opacity="0"/></radialGradient>
</defs>
<rect width="{W}" height="{H}" fill="url(#bg)"/><rect width="{W}" height="{H}" fill="url(#glow)"/>''' + (
        img("pattern_grid", W - 733 + 120, 0, 733, 1350, op=0.55, name="pattern-grid") if pattern == "grid" else
        img("pattern_dots", W - M - 243 + 40, 150, 243, 360, op=0.8, name="pattern-dots") if pattern == "dots" else "")


def header():
    sc = 34 / 41  # official vector wordmark (207x41) scaled to 34px high
    return (wordmark(M, 90, sc, K["text_on_dark"])
            + f'<rect x="{M + 192}" y="92" width="2" height="32" fill="{K["text_on_dark"]}" opacity="0.5"/>'
            + t(M + 212, 119, C.get("header_sub", C["project"]), 28, K["text_on_dark"], SANS, 500, op=0.9))


def wordmark(x, y, scale, color):
    """inline the official 'pseudo lab' vector wordmark -> stays sharp and imports into Figma as vector paths"""
    import re as _re
    src = (KIT / T["assets"]["wordmark_svg"]).read_text(encoding="utf-8")
    paths = "".join(f'<path d="{d}"/>' for d in _re.findall(r'<path d="([^"]+)"', src))
    return f'<g id="logo" transform="translate({x} {y}) scale({scale:.4f})" fill="{color}">{paths}</g>'


def footer(n, left=None):
    return (t(M, 1290, left or C["project"], 24, K["text_on_dark"], SANS, 400, op=0.7, maxw=720)
            + t(W - M, 1290, f"{n:02d} / {N:02d}", 24, K["text_on_dark"], SANS, 500, anchor="end", op=0.7))


def panel(y, h):
    return f'<rect x="{M}" y="{y}" width="{W - 2 * M}" height="{h}" rx="36" fill="{K["panel"]}"/>'


def label(x, y, s, color, anchor="start"):
    return t(x, y, s, 24, color, SANS, 700, anchor=anchor, ls=2)


def duck(x, y, s, color, tilt=0, dashed=False, step=0, sw=5):
    d = ' stroke-dasharray="12 9"' if dashed else ""
    a = 18 * step
    return f'''<g transform="translate({x} {y}) rotate({tilt}) scale({s})" stroke="{color}" stroke-width="{sw}" fill="none" stroke-linejoin="round" stroke-linecap="round"{d}>
<ellipse cx="0" cy="0" rx="74" ry="56"/><line x1="34" y1="-42" x2="46" y2="-82"/><circle cx="50" cy="-104" r="30"/>
<path d="M78 -110 L110 -100 L78 -92 Z"/>
<path d="M-22 50 L{-34 - a} 100 L{-14 - a} 148 L{14 - a} 148"/><path d="M22 50 L{34 + a} 100 L{52 + a} 148 L{80 + a} 148"/>
<circle cx="{-34 - a}" cy="100" r="7" fill="{color}" stroke="none"/><circle cx="{34 + a}" cy="100" r="7" fill="{color}" stroke="none"/>
</g>'''


def foot(x, y, color, solid, flip=False, rot=0):
    """one footprint (sole + 3 toes)"""
    sy = -1 if flip else 1
    style = f'fill="{color}"' if solid else f'fill="none" stroke="{color}" stroke-width="3" stroke-dasharray="5 4"'
    return (f'<g transform="translate({x} {y}) rotate({rot}) scale(1 {sy})" {style}>'
            f'<ellipse cx="0" cy="0" rx="22" ry="14"/>'
            f'<ellipse cx="30" cy="-12" rx="9" ry="6"/><ellipse cx="34" cy="0" rx="9" ry="6"/><ellipse cx="30" cy="12" rx="9" ry="6"/></g>')


# ---------------------------------------------------------------- templates
def tpl_cover(c, n):
    b = [background("grid"), header(), img("star", W - M - 150, 160, 160, 148, name="star")]
    w = int(len(c["tag"]) * 15 + 44)
    b.append(f'<rect x="{M}" y="212" width="{w}" height="52" rx="26" fill="{K["accent_dark_bg"]}"/>')
    b.append(t(M + w / 2, 247, c["tag"], 26, K["bg_dark"], SANS, 600, anchor="middle"))
    b.append(rich(M, 380, c["headline"], 84, 96, K["text_on_dark"], K["accent_dark_bg"], maxw=W - 2 * M))
    py, ph = 780, 440
    b.append(panel(py, ph))
    b.append(label(M + 48, py + 70, c["panel_left"], K["ink"]))
    b.append(label(W - M - 48, py + 70, c["panel_right"], K["accent"], anchor="end"))
    # footprints: dashed ink (sim) -> solid accent (real)
    for i in range(8):
        x = M + 90 + i * 100
        y = py + 230 + (34 if i % 2 else -34)
        real = i >= 4
        b.append(foot(x, y, K["accent"] if real else K["ink"], real, flip=bool(i % 2)))
    b.append(f'<line x1="540" y1="{py + 110}" x2="540" y2="{py + 340}" stroke="{K["ink"]}" stroke-opacity="0.25" stroke-width="2" stroke-dasharray="6 8"/>')
    b.append(t(M + 48, py + ph - 50, c["panel_caption"], 26, K["ink"], SANS, 500, maxw=W - 2 * M - 96))
    b.append(footer(n))
    return b


def tpl_compare(c, n):
    b = [background(), header()]
    b.append(rich(M, 300, c["headline"], 68, 88, K["text_on_dark"], K["accent_dark_bg"], maxw=W - 2 * M))
    py, ph = 620, 600
    b.append(panel(py, ph))
    mid = W / 2
    b.append(f'<line x1="{mid}" y1="{py + 50}" x2="{mid}" y2="{py + ph - 50}" stroke="{K["ink"]}" stroke-opacity="0.25" stroke-width="2" stroke-dasharray="6 8"/>')
    b.append(label(M + 48, py + 80, c["left_label"], K["ink"]))
    b.append(label(W - M - 48, py + 80, c["right_label"], K["accent"], anchor="end"))
    gy = py + 450
    b.append(f'<line x1="{M + 40}" y1="{gy}" x2="{mid - 30}" y2="{gy}" stroke="{K["ink"]}" stroke-width="4"/>')
    b.append(duck(310, gy - 150, 0.95, K["ink"], dashed=True, step=0.5))
    b.append(t(310, py + ph - 60, c["left_caption"], 28, K["ink"], SANS, 500, anchor="middle"))
    b.append(f'<path d="M{mid + 30} {gy} L620 {gy} L620 {gy - 18} L680 {gy - 18} L680 {gy} L740 {gy} L740 {gy - 30} L800 {gy - 30} L800 {gy} L{W - M - 40} {gy}" fill="none" stroke="{K["ink"]}" stroke-width="4"/>')
    b.append(duck(790, gy - 170, 0.95, K["accent"], tilt=30, step=-0.3, sw=6))
    for i, (dx, dy) in enumerate([(-130, -230), (-150, -170), (-140, -110)]):  # wobble marks
        b.append(f'<path d="M{790 + dx} {gy + dy} q -14 14 0 28" fill="none" stroke="{K["accent"]}" stroke-width="4" stroke-linecap="round"/>')
    b.append(t(780, py + ph - 60, c["right_caption"], 28, K["accent"], SANS, 600, anchor="middle"))
    b.append(footer(n))
    return b


def tpl_stat(c, n):
    b = [background(), header()]
    b.append(t(M, 330, c["big"], 170, K["accent_dark_bg"], SERIF, 500, ls=-4))
    b.append(rich(M, 430, c["headline"], 48, 60, K["text_on_dark"], K["accent_dark_bg"], maxw=W - 2 * M))
    for i, line in enumerate(c["body"]):
        b.append(t(M, 580 + i * 40, line, 28, K["text_on_dark"], SANS, 400, op=0.85, maxw=W - 2 * M))
    py, ph = 680, 540
    b.append(panel(py, ph))
    cs, cr = 600, 720  # column x for SIM / REAL
    b.append(label(cs, py + 70, c["cols"][0], K["ink"], anchor="middle"))
    b.append(label(cr, py + 70, c["cols"][1], K["accent"], anchor="middle"))
    for i, (k, name) in enumerate(c["rows"]):
        y = py + 140 + i * 74
        hl = k == "C"
        b.append(f'<circle cx="{M + 72}" cy="{y - 9}" r="24" fill="{K["accent"] if hl else K["ink"]}"/>')
        b.append(t(M + 72, y, k, 24, K["panel"], SANS, 700, anchor="middle"))
        b.append(t(M + 112, y, name, 28, K["ink"], SANS, 600 if hl else 500, maxw=cs - M - 150))
        b.append(f'<rect x="{cs - 24}" y="{y - 33}" width="48" height="48" rx="10" fill="{K["ink"]}"/>')
        b.append(f'<rect x="{cr - 24}" y="{y - 33}" width="48" height="48" rx="10" fill="{K["accent"]}"/>')
    b.append(t(W - M - 48, py + 140 + 1.5 * 74, c["result"], 30, K["ink"], SERIF, 600, anchor="end"))
    hy = py + ph - 70
    b.append(f'<rect x="{M + 40}" y="{hy - 42}" width="{W - 2 * M - 80}" height="64" rx="16" fill="{K["accent"]}" fill-opacity="0.12"/>')
    b.append(t(M + 64, hy, c["hypothesis"], 26, K["ink"], SANS, 600, maxw=W - 2 * M - 128))
    b.append(footer(n))
    return b


def tpl_closing(c, n):
    b = [background(), header()]
    b.append(rich(M, 270, c["headline"], 70, 86, K["text_on_dark"], K["accent_dark_bg"], maxw=W - 2 * M))
    by = 270 + (len(c["headline"]) - 1) * 86 + 64   # body follows the headline (2 lines -> 420)
    b.append(t(M, by, c["body"], 28, K["text_on_dark"], SANS, 400, op=0.85, maxw=W - 2 * M))
    rows = -(-len(c["chips"]) // 2)          # adaptive: 4 chips -> 2 rows, 6 chips -> 3 rows
    cw, gx = 392, 24
    ch = 112 if rows >= 3 else 150
    py, ph = by + 50, (720 if rows >= 3 else 630)
    b.append(panel(py, ph))
    for i, (name, desc) in enumerate(c["chips"]):
        x = M + 40 + (i % 2) * (cw + gx)
        y = py + 40 + (i // 2) * (ch + 18)
        b.append(f'<rect x="{x}" y="{y}" width="{cw}" height="{ch}" rx="20" fill="#FFFFFF" stroke="{K["ink"]}" stroke-opacity="0.15" stroke-width="1.5"/>')
        ty = y + (50 if rows >= 3 else 66)
        b.append(t(x + 28, ty, f"0{i + 1}", 24, K["accent"], SANS, 700))
        b.append(t(x + 80, ty, name, 30 if rows >= 3 else 36, K["ink"], SERIF, 600, maxw=cw - 100))
        b.append(t(x + 80, ty + (38 if rows >= 3 else 46), desc, 24, K["ink"], SANS, 400, op=0.8, maxw=cw - 100))
    qy = py + 40 + rows * (ch + 18) + 40
    b.append(f'<line x1="{M + 40}" y1="{qy}" x2="{W - M - 40}" y2="{qy}" stroke="{K["ink"]}" stroke-opacity="0.2" stroke-width="1.5"/>')
    b.append(t(M + 40, qy + 110, "“", 120, K["accent"], SERIF, 600))
    b.append(rich(M + 110, qy + 80, c["quote"], 50, 60, K["ink"], K["accent"], wt=500, maxw=W - 2 * M - 150, gid="quote"))
    b.append(t(M, 1240, c["cta"], 26, K["accent_dark_bg"], SANS, 600, maxw=W - 2 * M))
    b.append(footer(n, left=C["repo"]))
    return b


# ---------------------------------------------------------------- project-specific templates (HF × DGX Spark)
def device_box(x, y, w, h, name):
    """generic compact computer (no trademarks): rounded box + vent grid + name label"""
    g = [f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="22" fill="{K["ink"]}"/>']
    for r in range(3):
        for col in range(14):
            g.append(f'<circle cx="{x + 40 + col * ((w - 80) / 13):.0f}" cy="{y + 34 + r * 18}" r="4" fill="{K["panel"]}" opacity="0.35"/>')
    g.append(t(x + w / 2, y + h - 30, name, 28, K["panel"], SANS, 700, anchor="middle", ls=1))
    return "\n".join(g)


def tpl_cover_device(c, n):
    b = [background("grid"), header(), img("star", W - M - 150, 160, 160, 148, name="star")]
    w = int(len(c["tag"]) * 15 + 44)
    b.append(f'<rect x="{M}" y="212" width="{w}" height="52" rx="26" fill="{K["accent_dark_bg"]}"/>')
    b.append(t(M + w / 2, 247, c["tag"], 26, K["bg_dark"], SANS, 600, anchor="middle"))
    b.append(rich(M, 380, c["headline"], 84, 96, K["text_on_dark"], K["accent_dark_bg"], maxw=W - 2 * M))
    py, ph = 780, 440
    b.append(panel(py, ph))
    # desk line + device + model chip with arrow, then "next user" figures
    desk = py + 300
    b.append(f'<line x1="{M + 40}" y1="{desk}" x2="{W - M - 40}" y2="{desk}" stroke="{K["ink"]}" stroke-width="4" stroke-linecap="round"/>')
    b.append(device_box(M + 60, desk - 150, 360, 150, c["device"]))
    cx, cy = M + 240, py + 70
    b.append(f'<rect x="{cx - 150}" y="{cy - 34}" width="300" height="56" rx="28" fill="{K["accent"]}"/>')
    b.append(t(cx, cy + 3, c["model_chip"], 26, "#FFFFFF", SANS, 600, anchor="middle", maxw=280))
    b.append(f'<path d="M{cx} {cy + 26} L{cx} {desk - 160}" stroke="{K["accent"]}" stroke-width="4" stroke-dasharray="8 8"/>')
    # handoff arrow to next users
    b.append(f'<path d="M{M + 450} {desk - 75} L{M + 560} {desk - 75}" stroke="{K["ink"]}" stroke-width="4" stroke-linecap="round"/>')
    b.append(f'<path d="M{M + 548} {desk - 89} L{M + 566} {desk - 75} L{M + 548} {desk - 61}" fill="none" stroke="{K["ink"]}" stroke-width="4" stroke-linecap="round" stroke-linejoin="round"/>')
    for i in range(3):
        px = M + 630 + i * 85
        col = K["accent"] if i == 0 else K["ink"]
        op = 1 if i == 0 else 0.45
        b.append(f'<g opacity="{op}"><circle cx="{px}" cy="{desk - 120}" r="22" fill="{col}"/>'
                 f'<path d="M{px - 34} {desk} q 0 -70 34 -70 q 34 0 34 70 Z" fill="{col}"/></g>')
    b.append(t(M + 715, desk + 46, "next users", 24, K["ink"], SANS, 600, anchor="middle"))
    b.append(t(M + 48, py + ph - 40, c["caption"], 26, K["ink"], SANS, 500, maxw=W - 2 * M - 96))
    b.append(footer(n))
    return b


def tpl_terminal(c, n):
    b = [background(), header()]
    b.append(rich(M, 280, c["headline"], 68, 86, K["text_on_dark"], K["accent_dark_bg"], maxw=W - 2 * M))
    py, ph = 560, 660
    b.append(panel(py, ph))
    # terminal window
    tx, ty, tw, th = M + 40, py + 40, W - 2 * M - 80, 380
    b.append(f'<rect x="{tx}" y="{ty}" width="{tw}" height="{th}" rx="20" fill="{K["ink"]}"/>')
    for i in range(3):
        b.append(f'<circle cx="{tx + 36 + i * 30}" cy="{ty + 34}" r="9" fill="{K["panel"]}" opacity="0.35"/>')
    b.append(t(tx + 36, ty + 110, c["cmd"], 28, K["panel"], "Roboto Mono", 500, op=0.75))
    for i, (icon, msg) in enumerate(c["issues"]):
        y = ty + 190 + i * 66
        b.append(f'<circle cx="{tx + 56}" cy="{y - 10}" r="22" fill="{K["accent_dark_bg"]}"/>')
        b.append(t(tx + 56, y, icon, 26, K["ink"], SANS, 700, anchor="middle"))
        b.append(t(tx + 96, y, msg, 28, "#FFFFFF", SANS, 500, maxw=tw - 130))
    # chips row
    b.append(t(M + 40, py + 490, c["chips_title"], 26, K["ink"], SANS, 600))
    x = M + 40
    for ch in c["chips"]:
        w = int(len(ch) * 14 + 44)
        b.append(f'<rect x="{x}" y="{py + 520}" width="{w}" height="56" rx="28" fill="none" stroke="{K["accent"]}" stroke-width="3"/>')
        b.append(t(x + w / 2, py + 556, ch, 24, K["accent"], SANS, 700, anchor="middle", maxw=w - 20))
        x += w + 16
    b.append(footer(n))
    return b


def tpl_flow(c, n):
    b = [background(), header()]
    b.append(t(M, 330, c["big"], 200, K["accent_dark_bg"], SERIF, 500, ls=-4))
    b.append(t(M + 140 + (len(c["big"]) - 1) * 118, 320, c["big_label"], 56, K["accent_dark_bg"], SERIF, 400))
    b.append(rich(M, 430, c["headline"], 52, 64, K["text_on_dark"], K["accent_dark_bg"], maxw=W - 2 * M))
    py, ph = 580, 640
    b.append(panel(py, ph))
    steps = c["steps"]; k = len(steps)
    x0, x1, ly = M + 90, W - M - 90, py + 130
    b.append(f'<line x1="{x0}" y1="{ly}" x2="{x1}" y2="{ly}" stroke="{K["ink"]}" stroke-opacity="0.3" stroke-width="4"/>')
    for i, (wk, name) in enumerate(steps):
        x = x0 + (x1 - x0) * i / (k - 1)
        hl = i == c["highlight"]
        col = K["accent"] if hl else K["ink"]
        b.append(f'<circle cx="{x:.0f}" cy="{ly}" r="{30 if hl else 20}" fill="{col}"/>')
        b.append(t(round(x), ly - 50, wk, 24, K["ink"], SANS, 500, anchor="middle", op=0.75))
        b.append(t(round(x), ly + 70, name, 28 if not hl else 30, col, SANS, 700, anchor="middle"))
    b.append(f'<line x1="{M + 40}" y1="{py + 260}" x2="{W - M - 40}" y2="{py + 260}" stroke="{K["ink"]}" stroke-opacity="0.15" stroke-width="1.5"/>')
    for i, (num, txt) in enumerate(c["facts"]):
        y = py + 350 + i * 100
        hl = num == c["big"]
        b.append(t(M + 48, y, num, 56, K["accent"] if hl else K["ink"], SERIF, 600))
        b.append(t(M + 210, y - 6, txt, 28, K["ink"], SANS, 600 if hl else 500, maxw=W - 2 * M - 250))
    b.append(footer(n))
    return b




# ---------------------------------------------------------------- OpenLoop templates
def tpl_cover_loop(c, n):
    """cover with the project's own loop diagram (steps on an ellipse, last step highlighted)"""
    import math
    b = [background("grid"), header(), img("star", W - M - 150, 160, 160, 148, name="star")]
    w = int(len(c["tag"]) * 15 + 44)
    b.append(f'<rect x="{M}" y="212" width="{w}" height="52" rx="26" fill="{K["accent_dark_bg"]}"/>')
    b.append(t(M + w / 2, 247, c["tag"], 26, K["bg_dark"], SANS, 600, anchor="middle"))
    b.append(rich(M, 380, c["headline"], 84, 96, K["text_on_dark"], K["accent_dark_bg"], maxw=W - 2 * M))
    py, ph = 780, 440
    b.append(panel(py, ph))
    cx, cy, rx, ry = W / 2, py + 222, 300, 128
    b.append(f'<ellipse cx="{cx}" cy="{cy}" rx="{rx}" ry="{ry}" fill="none" stroke="{K["ink"]}" stroke-opacity="0.35" stroke-width="3" stroke-dasharray="2 10" stroke-linecap="round"/>')
    b.append(t(cx, cy - 4, c["center"], 40, K["ink"], SERIF, 600, anchor="middle"))
    b.append(t(cx, cy + 40, "↻", 40, K["accent"], SANS, 600, anchor="middle"))
    steps = c["steps"]; k = len(steps)
    for i, name in enumerate(steps):
        a = -math.pi / 2 + 2 * math.pi * i / k
        x, y = cx + rx * math.cos(a), cy + ry * math.sin(a)
        last = i == k - 1
        col = K["accent"] if last else K["ink"]
        b.append(f'<circle cx="{x:.0f}" cy="{y:.0f}" r="{16 if last else 11}" fill="{col}"/>')
        lx = x + 28 * math.cos(a) * (1 if abs(math.cos(a)) > 0.2 else 0)
        ly = y + (-26 if math.sin(a) < -0.5 else 44 if math.sin(a) > 0.5 else 9)
        anchor = "middle" if abs(math.cos(a)) <= 0.2 else ("start" if math.cos(a) > 0 else "end")
        b.append(t(round(lx), round(ly), name, 26 if not last else 28, col, SANS, 700 if last else 600, anchor=anchor))
    b.append(footer(n))
    return b


def tpl_plus_list(c, n):
    """problem card: base item + what else is needed = result"""
    b = [background(), header()]
    b.append(rich(M, 280, c["headline"], 68, 86, K["text_on_dark"], K["accent_dark_bg"], maxw=W - 2 * M))
    py, ph = 520, 700
    b.append(panel(py, ph))
    # base item
    bw = int(len(c["base"]) * 17 + 120)
    b.append(f'<rect x="{M + 40}" y="{py + 40}" width="{bw}" height="72" rx="36" fill="{K["ink"]}"/>')
    b.append(t(M + 80, py + 87, c["base"], 30, K["panel"], SANS, 600))
    b.append(t(M + 40 + bw + 24, py + 87, c["base_note"], 26, K["ink"], SANS, 500, op=0.7, maxw=W - 2 * M - bw - 104))
    for i, (name, desc) in enumerate(c["items"]):
        y = py + 190 + i * 96
        b.append(f'<circle cx="{M + 76}" cy="{y - 10}" r="24" fill="{K["accent"]}"/>')
        b.append(t(M + 76, y + 1, "+", 32, "#FFFFFF", SANS, 700, anchor="middle"))
        b.append(t(M + 124, y - 2, name, 32, K["ink"], SERIF, 600, maxw=W - 2 * M - 170))
        b.append(t(M + 124, y + 32, desc, 24, K["ink"], SANS, 400, op=0.75, maxw=W - 2 * M - 170))
    ly = py + 190 + len(c["items"]) * 96 - 20
    b.append(f'<line x1="{M + 40}" y1="{ly}" x2="{W - M - 40}" y2="{ly}" stroke="{K["ink"]}" stroke-opacity="0.25" stroke-width="2"/>')
    b.append(rich(M + 40, ly + 64, [c["result"]], 40, 50, K["ink"], K["accent"], wt=500, maxw=W - 2 * M - 80, gid="result"))
    b.append(footer(n))
    return b


def tpl_cover_harness(c, n):
    """cover: a core box (e.g. the model) wrapped in a ring of components (e.g. the harness)"""
    b = [background("grid"), header(), img("star", W - M - 150, 160, 160, 148, name="star")]
    w = int(len(c["tag"]) * 15 + 44)
    b.append(f'<rect x="{M}" y="212" width="{w}" height="52" rx="26" fill="{K["accent_dark_bg"]}"/>')
    b.append(t(M + w / 2, 247, c["tag"], 26, K["bg_dark"], SANS, 600, anchor="middle"))
    b.append(rich(M, 380, c["headline"], 84, 96, K["text_on_dark"], K["accent_dark_bg"], maxw=W - 2 * M))
    py, ph = 780, 440
    b.append(panel(py, ph))
    cx, cy = W / 2, py + 222
    x0, x1, y0, y1 = cx - 320, cx + 320, py + 80, py + 364
    b.append(f'<rect x="{x0}" y="{y0}" width="{x1 - x0}" height="{y1 - y0}" rx="70" fill="none" stroke="{K["accent"]}" stroke-width="5"/>')
    b.append(f'<rect x="{cx - 120}" y="{cy - 52}" width="240" height="104" rx="22" fill="{K["ink"]}"/>')
    b.append(t(cx, cy + 14, c["core"], 40, K["panel"], SERIF, 600, anchor="middle"))
    # ring label
    lw = int(len(c["ring"]) * 16 + 48)
    b.append(f'<rect x="{cx - lw / 2}" y="{y0 - 24}" width="{lw}" height="48" rx="24" fill="{K["accent"]}"/>')
    b.append(t(cx, y0 + 9, c["ring"], 24, "#FFFFFF", SANS, 700, anchor="middle", ls=2))
    spots = [(cx - 200, y0), (cx + 200, y0), (x0, cy), (x1, cy), (cx, y1)]
    for (sx, sy), name in zip(spots, c["parts"]):
        cw = int(len(name) * 14 + 44)
        b.append(f'<rect x="{sx - cw / 2}" y="{sy - 24}" width="{cw}" height="48" rx="24" fill="{K["panel"]}" stroke="{K["ink"]}" stroke-width="2"/>')
        b.append(t(round(sx), sy + 9, name, 24, K["ink"], SANS, 600, anchor="middle", maxw=cw - 16))
    b.append(footer(n))
    return b

# ---------------------------------------------------------------- input check (runs before anything is drawn)
# Per-template limits. A list outside its range breaks the layout (text runs off the panel or items are dropped),
# so build.py stops with a clear message instead of drawing a broken card. Keep in sync with templates/visual-content.md.
COVER = {"lists": {"headline": (1, 4)}, "chars": {"tag": 40}}
LIMITS = {
    "cover_loop":       {"required": ["tag", "headline", "center", "steps"], **COVER,
                         "lists": {"headline": (1, 4), "steps": (3, 7)}},
    "cover_footprints": {"required": ["tag", "headline", "panel_left", "panel_right", "panel_caption"], **COVER},
    "cover_device":     {"required": ["tag", "headline", "device", "model_chip", "caption"], **COVER},
    "cover_harness":    {"required": ["tag", "headline", "core", "ring", "parts"], **COVER,
                         "lists": {"headline": (1, 4), "parts": (5, 5)}},
    "plus_list":        {"required": ["headline", "base", "base_note", "items", "result"],
                         "lists": {"headline": (1, 3), "items": (1, 4)}, "pairs": ["items"]},
    "terminal":         {"required": ["headline", "cmd", "issues", "chips_title", "chips"],
                         "lists": {"headline": (1, 3), "issues": (1, 3), "chips": (1, 6)}, "pairs": ["issues"]},
    "flow":             {"required": ["big", "big_label", "headline", "steps", "highlight", "facts"],
                         "lists": {"headline": (1, 2), "steps": (2, 5), "facts": (0, 3)}, "pairs": ["steps", "facts"],
                         "chars": {"big": 4}},
    "closing":          {"required": ["headline", "body", "chips", "quote", "cta"],
                         "lists": {"headline": (1, 3), "quote": (1, 2)}, "pairs": ["chips"]},
    "compare":          {"required": ["headline", "left_label", "left_caption", "right_label", "right_caption"],
                         "lists": {"headline": (1, 3)}, "project_specific": "Sim2Real robot drawings"},
    "stat":             {"required": ["big", "headline", "body", "rows", "cols", "result", "hypothesis"],
                         "lists": {"headline": (1, 2), "body": (1, 2), "rows": (4, 4), "cols": (2, 2)}, "pairs": ["rows"],
                         "project_specific": "Sim2Real A–D × SIM/REAL grid"},
}


def validate(content):
    """Return (errors, warnings). Errors stop the build; warnings are printed and the build goes on."""
    errors, warnings = [], []
    for key in ("project", "repo", "cards"):
        if key not in content:
            errors.append(f"content.json: missing \"{key}\"")
    for i, c in enumerate(content.get("cards", []), 1):
        where = f"card {i} ({c.get('type', '?')})"
        lim = LIMITS.get(c.get("type"))
        if lim is None:
            errors.append(f"{where}: unknown type. Use one of: {', '.join(LIMITS)}")
            continue
        missing = [f for f in lim["required"] if f not in c]
        if missing:
            errors.append(f"{where}: missing field(s) {', '.join(missing)}")
            continue
        for f, (lo, hi) in lim.get("lists", {}).items():
            n = len(c[f]) if isinstance(c[f], list) else -1
            if n < 0:
                errors.append(f"{where}: \"{f}\" must be a list")
            elif not lo <= n <= hi:
                need = str(lo) if lo == hi else f"{lo}–{hi}"
                errors.append(f"{where}: \"{f}\" has {n} item(s); this template takes {need}")
        for f in lim.get("pairs", []):
            if isinstance(c[f], list) and any(not isinstance(x, list) or len(x) != 2 for x in c[f]):
                errors.append(f"{where}: every item in \"{f}\" must be a pair [\"…\", \"…\"]")
        for f, mx in lim.get("chars", {}).items():
            if len(str(c[f])) > mx:
                errors.append(f"{where}: \"{f}\" is {len(str(c[f]))} characters; max {mx}")
        if lim.get("project_specific"):
            warnings.append(f"{where}: project-specific template ({lim['project_specific']}). "
                            "Check the drawing fits this project, or pick another template.")
        t_ = c["type"]
        if t_ == "closing" and (not isinstance(c["chips"], list) or len(c["chips"]) not in (4, 6)):
            errors.append(f"{where}: \"chips\" must have 4 or 6 items (2-column grid)")
            continue
        if t_ == "closing" and len(c["chips"]) == 6 and len(c["headline"]) > 2:
            errors.append(f"{where}: with 6 chips the headline can have at most 2 lines (the panel would cover the CTA)")
        if t_ == "flow":
            if not (isinstance(c["highlight"], int) and 0 <= c["highlight"] < len(c["steps"])):
                errors.append(f"{where}: \"highlight\" must be a step index 0–{len(c['steps']) - 1}")
            if c["facts"] and any(re.search(r"\d", s[0]) for s in c["steps"] if isinstance(s, list) and s):
                warnings.append(f"{where}: numbers in the step labels and in the facts compete with the big number "
                                f"\"{c['big']}\". Keep one key number per card: drop the numbers from one of them.")
        if t_ == "terminal":
            width = sum(len(ch) * 14 + 44 for ch in c["chips"]) + 16 * (len(c["chips"]) - 1)
            if width > W - 2 * M - 40:   # chips start 40px inside the panel and must end before its right edge
                errors.append(f"{where}: chips are too wide for one row (~{width}px > {W - 2 * M - 40}px). "
                              "Shorten them or use fewer.")
    return errors, warnings


TEMPLATES = {"cover_footprints": tpl_cover, "cover_device": tpl_cover_device, "compare": tpl_compare, "stat": tpl_stat,
             "terminal": tpl_terminal, "flow": tpl_flow, "closing": tpl_closing,
             "cover_loop": tpl_cover_loop, "plus_list": tpl_plus_list,
             "cover_harness": tpl_cover_harness}



# ---------------------------------------------------------------- QA helpers
def lum(hx):
    r, g, b = (int(hx[i:i + 2], 16) / 255 for i in (1, 3, 5))
    f = lambda c: c / 12.92 if c <= 0.03928 else ((c + 0.055) / 1.055) ** 2.4
    return 0.2126 * f(r) + 0.7152 * f(g) + 0.0722 * f(b)


def ratio(a, b):
    la, lb = sorted([lum(a), lum(b)], reverse=True)
    return (la + 0.05) / (lb + 0.05)


def font_css():
    css = []
    for w in (400, 500, 600, 700):
        b64 = base64.b64encode((FONTS / f"hepta-slab-latin-{w}-normal.woff2").read_bytes()).decode()
        css.append(f"@font-face{{font-family:'{SERIF}';font-weight:{w};font-style:normal;src:url(data:font/woff2;base64,{b64}) format('woff2');}}")
    for w in (400, 500, 600, 700):
        b64 = base64.b64encode((SANS_FONTS / f"ibm-plex-sans-kr-latin-{w}-normal.woff2").read_bytes()).decode()
        css.append(f"@font-face{{font-family:'{SANS}';font-weight:{w};font-style:normal;src:url(data:font/woff2;base64,{b64}) format('woff2');}}")
    b64 = base64.b64encode((MONO_FONTS / "roboto-mono-latin-500-normal.woff2").read_bytes()).decode()
    css.append(f"@font-face{{font-family:'Roboto Mono';font-weight:500;font-style:normal;src:url(data:font/woff2;base64,{b64}) format('woff2');}}")
    return "<style>" + "".join(css) + "</style>"


OVERLAPS = []   # filled by render_and_measure: text boxes that collide on a card

# Text checks. Shared with preview.html, so both give the same result: JS measures in the browser, Python judges.
# (the overlap box is trimmed top/bottom so stacked lines with normal line height don't count)
WIDTHS_JS = """(root) => [...(root || document).querySelectorAll('text[data-maxw]')].map(e => {
                const b = e.getBBox(); return {t: e.textContent, w: Math.round(b.width), max: +e.dataset.maxw,
                right: Math.round(b.x + b.width)}; })"""
BOXES_JS = """(root) => [...(root || document).querySelectorAll('text')].filter(e => e.getNumberOfChars())
                .map(e => { const b = e.getBBox();
                  return {t: e.textContent.trim(), x0: b.x, x1: b.x + b.width, y0: b.y + b.height * 0.2, y1: b.y + b.height * 0.8}; })"""


def find_overflow(name, widths):
    return [f"{name}: '{r['t'][:40]}' width {r['w']} > {r['max']}" for r in widths
            if r["w"] > r["max"] or r["right"] > W - M + 2]


def find_overlaps(name, boxes):
    """compare the ink area of every pair of text elements"""
    found = []
    for i in range(len(boxes)):
        for j in range(i + 1, len(boxes)):
            a, b2 = boxes[i], boxes[j]
            if min(a["x1"], b2["x1"]) - max(a["x0"], b2["x0"]) > 2 and min(a["y1"], b2["y1"]) - max(a["y0"], b2["y0"]) > 2:
                found.append(f"{name}: '{a['t'][:25]}' overlaps '{b2['t'][:25]}'")
    return found


async def render_and_measure():
    out = ROOT / "png"; out.mkdir(exist_ok=True)
    if async_playwright is None:
        return None
    overflow = []
    async with async_playwright() as p:
        exe = os.environ.get("CHROME_PATH")   # optional: use an installed Chrome when Playwright's download is blocked
        br = await p.chromium.launch(executable_path=exe) if exe else await p.chromium.launch()
        pg = await br.new_page(viewport={"width": W, "height": H})
        for svg in sorted((ROOT / "render").glob("*.svg")):
            await pg.set_content(f"<html><body style='margin:0'>{svg.read_text(encoding='utf-8')}</body></html>")
            await pg.evaluate("document.fonts.ready")
            await pg.wait_for_timeout(200)
            overflow += find_overflow(svg.stem, await pg.evaluate(WIDTHS_JS))
            OVERLAPS.extend(find_overlaps(svg.stem, await pg.evaluate(BOXES_JS)))
            starts = await pg.evaluate("""() => [...document.querySelectorAll('text')].map(e =>
                e.getNumberOfChars() ? Math.round(e.getStartPositionOfChar(0).x * 10) / 10 : null)""")
            fig = ROOT / "figma" / svg.name
            it = iter(starts)
            def fix(m):
                x0 = next(it)
                tag = m.group(0)
                if 'text-anchor="start"' in tag or x0 is None:
                    return tag
                tag = re.sub(r' x="[^"]*"', f' x="{x0}"', tag, count=1)
                return re.sub(r'text-anchor="(middle|end)"', 'text-anchor="start"', tag)
            fig.write_text(re.sub(r"<text\b[^>]*>", fix, fig.read_text(encoding="utf-8")), encoding="utf-8")
            await pg.screenshot(path=str(out / f"{svg.stem}.png"), clip={"x": 0, "y": 0, "width": W, "height": H})
        await br.close()
    return overflow


def draw_card(card, i):
    """one card as (svg opening tag, svg content)"""
    head = f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}">'
    return head, "\n".join(TEMPLATES[card["type"]](card, i))


def qa_report(overflow):
    """QA report as (lines, number of FAILs). overflow is None when there was no browser to measure in."""
    R = T["rules"]
    checks = [("Panel vs. background (non-text)", K["panel"], K["bg_mid"], R["min_nontext_contrast"]),
              ("Accent vs. panel (illustration)", K["accent"], K["panel"], R["min_nontext_contrast"]),
              ("Ink text vs. panel", K["ink"], K["panel"], R["min_text_contrast"]),
              ("Accent large text (>=24px bold) vs. panel", K["accent"], K["panel"], 3.0),
              ("White text vs. background", K["text_on_dark"], K["bg_light"], R["min_text_contrast"]),
              ("Highlight text vs. background", K["accent_dark_bg"], K["bg_light"], R["min_text_contrast"])]
    lines = ["QA REPORT", "", "[Contrast]"]
    for name, a, b, need in checks:
        r = ratio(a, b)
        lines.append(f"  {'PASS' if r >= need else 'FAIL'}  {name}: {r:.1f}:1 (min {need}:1)")
    mn = min(FONT_SIZES)
    lines += ["", "[Font size]", f"  {'PASS' if mn >= R['min_font_px'] else 'FAIL'}  smallest = {mn}px (min {R['min_font_px']}px)",
              "", "[Text overflow]"]
    if overflow is None:
        lines += ["  SKIP  needs a browser: pip install playwright && python -m playwright install chromium"]
    else:
        lines += [f"  FAIL  {o}" for o in overflow] or ["  PASS  no text exceeds its box"]
        lines += ["", "[Text overlap]"] + ([f"  FAIL  {o}" for o in OVERLAPS] or ["  PASS  no text overlaps other text"])
    fails = sum(l.strip().startswith("FAIL") for l in lines)
    lines += ["", f"RESULT: {'PASS' if fails == 0 else str(fails) + ' FAIL'}"]
    return lines, fails


def main():
    errors, warnings = validate(C)
    for w in warnings:
        print(f"WARNING  {w}")
    if errors:
        print("INPUT CHECK FAILED: fix content.json, then build again. Nothing was drawn.")
        for e in errors:
            print(f"  ERROR  {e}")
        sys.exit(2)
    for d in ("figma", "render"):
        (ROOT / d).mkdir(exist_ok=True)
    css = font_css()
    for i, card in enumerate(C["cards"], 1):
        head, inner = draw_card(card, i)
        (ROOT / "figma" / f"card{i:02d}.svg").write_text(head + inner + "</svg>", encoding="utf-8")
        (ROOT / "render" / f"card{i:02d}.svg").write_text(head + css + inner + "</svg>", encoding="utf-8")
    try:
        overflow = asyncio.run(render_and_measure())
    except Exception as e:  # e.g. Chromium not installed
        print(f"WARNING: browser rendering failed ({e.__class__.__name__}).")
        overflow = None

    lines, fails = qa_report(overflow)
    (ROOT / "qa_report.txt").write_text("\n".join(lines), encoding="utf-8")
    print("\n".join(lines))
    import shutil
    shutil.rmtree(ROOT / "render", ignore_errors=True)   # temporary files with embedded fonts
    if overflow is None:
        print("Figma SVGs are in figma/. PNG, carousel PDF and contact sheet were skipped.")
        sys.exit(1 if fails else 0)

    ims = [Image.open(f) for f in sorted((ROOT / "png").glob("card*.png"))]
    s = 0.32; w, h = int(W * s), int(H * s)
    sheet = Image.new("RGB", (w * len(ims) + 10 * (len(ims) + 1), h + 20), "#dddddd")
    for i, im in enumerate(ims):
        sheet.paste(im.resize((w, h)), (10 + i * (w + 10), 10))
    sheet.save(ROOT / "contact_sheet.png")
    pages = [im.convert("RGB") for im in ims]
    pages[0].save(ROOT / "carousel.pdf", save_all=True, append_images=pages[1:], resolution=144)  # LinkedIn upload
    sys.exit(1 if fails else 0)


if __name__ == "__main__":
    main()
