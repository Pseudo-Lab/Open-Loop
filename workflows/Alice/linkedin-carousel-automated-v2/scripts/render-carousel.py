"""Render approved OpenLoop carousel data. Requires Python and Inkscape CLI."""
import argparse, base64, copy, io, json, shutil, subprocess, tempfile
from pathlib import Path
from functools import lru_cache

from lxml import etree as E
from PIL import Image
from fontTools.ttLib import TTFont
from fontTools.varLib.instancer import instantiateVariableFont
from fontTools.pens.svgPathPen import SVGPathPen
from fontTools.pens.transformPen import TransformPen
import uharfbuzz as hb
from jsonschema import validate
from pypdf import PdfWriter, PdfReader
from pypdf.annotations import Link

ROOT = Path(__file__).resolve().parents[1]
NS = "http://www.w3.org/2000/svg"
XL = "http://www.w3.org/1999/xlink"
def tag(name): return "{%s}%s" % (NS, name)
FONTS = {
    "Hepta Slab": "HeptaSlab.ttf",
    "Inter": "Inter.ttf",
    "Playfair Display": "PlayfairDisplay-Italic.ttf",
}

@lru_cache(maxsize=16)
def face(family, weight):
    font = TTFont(ROOT / "assets/branding/fonts" / FONTS[family])
    axes = {a.axisTag: a.defaultValue for a in font["fvar"].axes} if "fvar" in font else {}
    if "wght" in axes: axes["wght"] = weight
    if axes: font = instantiateVariableFont(font, axes, inplace=True)
    buf = io.BytesIO(); font.save(buf)
    hf = hb.Font(hb.Face(buf.getvalue()))
    upem = font["head"].unitsPerEm
    hf.scale = (upem, upem)
    return font, hf, upem

def shaped(s, family, weight, size, tracking):
    font, hf, upem = face(family, weight)
    buf = hb.Buffer(); buf.add_str(s); buf.guess_segment_properties()
    hb.shape(hf, buf)
    k = size / upem; x = 0; y = 0; out = []
    for info, pos in zip(buf.glyph_infos, buf.glyph_positions):
        out.append((font.getGlyphName(info.codepoint), x+pos.x_offset*k, y+pos.y_offset*k))
        x += pos.x_advance*k + tracking
        y += pos.y_advance*k
    return font, out, max(0, x-tracking), k

def width(s, family, weight, size, tracking):
    return shaped(s, family, weight, size, tracking)[2]

def wrap(s, family, weight, size, tracking, maxwidth):
    lines = []; cur = ""
    for word in s.split():
        trial = (cur+" "+word).strip()
        if width(trial, family, weight, size, tracking) <= maxwidth:
            cur = trial
        else:
            if not cur: return None
            lines.append(cur); cur = word
            if width(cur, family, weight, size, tracking)>maxwidth: return None
    if cur: lines.append(cur)
    return lines

class Slide:
    def __init__(self, name):
        self.root = E.parse(str(ROOT/"assets/svg-templates"/(name+".svg"))).getroot()
        self.g = self.root.find(".//"+tag("g")+"[@id='dynamic-content']")
        self.outlined = copy.deepcopy(self.root)
        self.og = self.outlined.find(".//"+tag("g")+"[@id='dynamic-content']")
    def line(self, s, x, y, family, size, weight, tracking, color, link=None):
        t = E.Element(tag("text"), x=str(x), y=str(y), fill=color)
        t.set("font-family", family); t.set("font-size",str(size))
        t.set("font-weight",str(weight)); t.set("letter-spacing",str(tracking)+"px")
        if family=="Playfair Display": t.set("font-style","italic")
        t.text=s
        live=self.g; outlined=self.og
        if link:
            live=E.SubElement(live,tag("a")); live.set("{"+XL+"}href",link)
        live.append(t)
        font, glyphs, _, k=shaped(s,family,weight,size,tracking)
        gs=font.getGlyphSet()
        for name,gx,gy in glyphs:
            pen=SVGPathPen(gs); gs[name].draw(TransformPen(pen,(k,0,0,-k,x+gx,y-gy)))
            if pen.getCommands(): E.SubElement(outlined,tag("path"),d=pen.getCommands(),fill=color)
    def block(self,s,x,y,maxwidth,maxlines,family,size,minimum,weight,tracking,color,spacing=1.05,center=False,link=None):
        for n in range(size,minimum-1,-1):
            lines=wrap(s,family,weight,n,tracking,maxwidth)
            if lines and len(lines)<=maxlines:
                baseline=y-(len(lines)-1)*n*spacing/2 if center else y
                for i,line in enumerate(lines):
                    self.line(line,x,baseline+i*n*spacing,family,n,weight,tracking,color,link)
                return
        raise ValueError("Text cannot fit without changing approved wording: "+s)
    def cover(self,image):
        out=io.BytesIO()
        with Image.open(image) as im:
            im.convert("RGB").save(out,format="PNG")
        data="data:image/png;base64,"+base64.b64encode(out.getvalue()).decode()
        for r,g in [(self.root,self.g),(self.outlined,self.og)]:
            clip=E.SubElement(r.find(tag("defs")),tag("clipPath"),id="project-cover-clip")
            E.SubElement(clip,tag("rect"),x="540",y="451",width="442",height="232",rx="39")
            img=E.SubElement(g,tag("image"),x="540",y="451",width="442",height="232",preserveAspectRatio="xMidYMid slice")
            img.set("clip-path","url(#project-cover-clip)"); img.set("{"+XL+"}href",data)
    def save(self,live,outlined):
        E.ElementTree(self.root).write(str(live),encoding="UTF-8",xml_declaration=True)
        E.ElementTree(self.outlined).write(str(outlined),encoding="UTF-8",xml_declaration=True)

def render(d, cover, out):
    title=d["project_name"]; H="Hepta Slab"; I="Inter"; P="Playfair Display"
    white="#F6FAF2"; sage="#A6CDB7"; dark="#13222B"; green="#386A58"
    a=Slide("01-what")
    a.block(title,82,390,905,1,H,110,64,400,-5,white)
    a.block(d["what"]["supporting"],82,482,450,3,H,40,35,400,-1,white,1.15)
    a.cover(cover)
    slides=[("01-what",a)]
    for name, label, key in [("02-why","Why?","why"),("03-how","How?","how")]:
        b=Slide(name)
        b.block(title,89,169,545,1,H,56,32,300,-3,white)
        b.line(label,117,380,H,64,500,-3,green)
        b.block(d[key]["headline"],408,375,530,2,H,50,39,300,-1.5,"#000000",1,True)
        for j,p in enumerate(d[key]["points"]):
            middle=[550,689,814][j]
            b.line("%02d"%(j+1),152,middle+11,I,41,700,0,"#EAF4E7")
            b.block(p,408,middle+8,555,2,I,35,29,400,0,sage,1.2,True)
        slides.append((name,b))
    b=Slide("04-learn-more")
    b.line("Learn More",147,380,H,60,300,-6.17904,"#000000")
    b.block(title,609,380,235,3,P,60,44,400,-7.41485,"#000000",1,True)
    y=525
    for role,names in [("BUILDER",d["learn_more"]["builders"]),("RUNNER",d["learn_more"]["runners"])]:
        if not names: continue
        if role == "RUNNER" and len(names) > 1:
            role = "RUNNERS"
        b.line(role,153,y,H,30,700,0,"#000000")
        for j,n in enumerate(names):
            if y+(j//3)*41>680: raise ValueError("Contributor list exceeds available rows; request layout approval.")
            b.block(n,332+(j%3)*207,y+(j//3)*41,201,1,H,30,14,400,0,dark)
        y+=max(1,(len(names)+2)//3)*41+15
    cta_y = max(700, y + 18)
    b.block(d["learn_more"]["cta"],153,cta_y,790,1,H,33,26,400,0,"#285A45")
    link_label = "CLICK LINK"
    link_x, link_y, link_size = 153, cta_y + 44, 32
    b.line(link_label,link_x,link_y,H,link_size,700,0,"#285A45",link=d["github_url"])
    link_width = width(link_label,H,700,link_size,0)
    slides.append(("04-learn-more",b))

    out.mkdir(parents=True,exist_ok=True)
    with tempfile.TemporaryDirectory(dir=out) as tmp:
        tmp = Path(tmp)
        previews = tmp / "preview"
        previews.mkdir()
        sheet = Image.new("RGB", (1080, 1080))
        with PdfWriter() as writer:
            for index, (name, slide) in enumerate(slides):
                outlined = tmp / (name + "-outlined.svg")
                pdf = tmp / (name + ".pdf")
                png = previews / (name + ".png")
                slide.save(tmp / (name + ".svg"), outlined)
                for kind, target in (("pdf", pdf), ("png", png)):
                    subprocess.run(
                        ["inkscape", str(outlined), "--export-area-page",
                         "--export-type=" + kind, "--export-filename=" + str(target)],
                        check=True,
                    )
                writer.append(str(pdf))
                with Image.open(png) as preview:
                    if preview.size != (1080, 1080):
                        raise ValueError(f"Unexpected preview dimensions for {name}: {preview.size}")
                    tile = preview.convert("RGB").resize((540, 540), Image.Resampling.LANCZOS)
                    sheet.paste(tile, (index % 2 * 540, index // 2 * 540))
            page = writer.pages[3]
            x_scale = float(page.mediabox.width) / 1080
            y_scale = float(page.mediabox.height) / 1080
            rect = (link_x * x_scale, (1080 - link_y - 4) * y_scale,
                    (link_x + link_width) * x_scale, (1080 - link_y + link_size) * y_scale)
            writer.add_annotation(3, Link(rect=rect, url=d["github_url"], border=[0, 0, 0]))
            final = tmp / "carousel-final.pdf"
            writer.write(str(final))
        if len(PdfReader(final).pages) != 4:
            raise ValueError("Expected four PDF pages")
        sheet.save(previews / "contact-sheet.png")
        output_previews = out / "preview"
        output_previews.mkdir(exist_ok=True)
        for png in previews.iterdir():
            png.replace(output_previews / png.name)
        for name, _ in slides:
            (tmp / (name + ".svg")).replace(out / (name + ".svg"))
        final.replace(out / final.name)
    print("Generated four SVGs, a PDF, four PNGs and a contact sheet in", out)

def main():
    p=argparse.ArgumentParser(); p.add_argument("data",type=Path); p.add_argument("--output",type=Path,required=True); a=p.parse_args()
    if not shutil.which("inkscape"): raise SystemExit("Inkscape CLI is required on PATH.")
    d=json.loads(a.data.read_text(encoding="utf-8"))
    validate(d,json.loads((ROOT/"schemas/carousel-data.schema.json").read_text()))
    cover=(a.data.parent/d["project_image"]).resolve()
    if not cover.is_file(): raise SystemExit("Missing required project cover image: "+str(cover))
    render(d,cover,a.output)

if __name__=="__main__": main()
