"""Check output dimensions and count; human visual review is still required."""
import argparse, xml.etree.ElementTree as ET
from pathlib import Path
from pypdf import PdfReader
p=argparse.ArgumentParser(); p.add_argument("output",type=Path); a=p.parse_args()
for name in ("01-what","02-why","03-how","04-learn-more"):
    root=ET.parse(a.output/(name+".svg")).getroot()
    assert root.get("viewBox")=="0 0 1080 1080", name
pdf=PdfReader(a.output/"carousel-final.pdf")
assert len(pdf.pages)==4
for page in pdf.pages:
    assert abs(float(page.mediabox.width)-float(page.mediabox.height))<0.01
print("Four square SVGs and PDF pages verified; inspect appearance and text before publication.")
