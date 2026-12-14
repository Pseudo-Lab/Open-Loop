"""Validate carousel exports and report text below the mobile review threshold."""
import argparse
import xml.etree.ElementTree as ET
from pathlib import Path

from PIL import Image
from pypdf import PdfReader

SVG = "{http://www.w3.org/2000/svg}"
HREF = "{http://www.w3.org/1999/xlink}href"
SLIDES = ("01-what", "02-why", "03-how", "04-learn-more")
MIN_SIZE = 30


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("output", type=Path)
    output = parser.parse_args().output
    errors = []
    expected_url = None
    for name in SLIDES:
        root = ET.parse(output / (name + ".svg")).getroot()
        if root.get("viewBox") != "0 0 1080 1080":
            errors.append(f"{name}: expected a 1080 × 1080 SVG")
        content = root.find(f"{SVG}g[@id='dynamic-content']")
        for text in content.iter(f"{SVG}text"):
            size = float(text.attrib["font-size"])
            if size < MIN_SIZE:
                errors.append(f"{name}: {text.text!r} is {size:g} px (minimum {MIN_SIZE} px)")
        if name == "04-learn-more":
            link = content.find(f"{SVG}a")
            if link is not None and link.findtext(f"{SVG}text") == "CLICK LINK":
                expected_url = link.get(HREF)

    for name in (*SLIDES, "contact-sheet"):
        with Image.open(output / "preview" / (name + ".png")) as preview:
            if preview.format != "PNG" or preview.size != (1080, 1080):
                errors.append(f"{name}: expected a 1080 × 1080 PNG")

    pdf = PdfReader(output / "carousel-final.pdf")
    if len(pdf.pages) != 4:
        errors.append("Expected four PDF pages")
    else:
        for index, page in enumerate(pdf.pages, start=1):
            if abs(float(page.mediabox.width) - float(page.mediabox.height)) >= 0.01:
                errors.append(f"PDF page {index}: expected a square page")
        annotations = pdf.pages[3].get("/Annots") or []
        urls = []
        for ref in annotations:
            annotation = ref.get_object()
            if annotation.get("/Subtype") == "/Link":
                urls.append(annotation.get("/A", {}).get("/URI"))
        if not expected_url or expected_url not in urls:
            errors.append("04-learn-more: missing CLICK LINK annotation for the GitHub URL")

    if errors:
        raise SystemExit("\n".join(errors))
    print("SVGs, PDF, previews, text sizes and GitHub link verified. Review the slides at phone size.")


if __name__ == "__main__":
    main()
