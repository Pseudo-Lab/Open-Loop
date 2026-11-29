"""Regression check: run after changing build.py or tokens.json.
Rebuilds every example in a temporary copy and compares the new PNGs with the committed ones.
Usage:  python3 pipeline/regress.py
A card that changed is not always wrong, but a person should look at it before committing.
"""
import pathlib, shutil, subprocess, sys, tempfile
from PIL import Image, ImageChops

KIT = pathlib.Path(__file__).resolve().parent
examples = sorted(p for p in (KIT.parent / "examples").iterdir() if (p / "content.json").exists())
changed = []
for ex in examples:
    with tempfile.TemporaryDirectory() as tmp:
        t = pathlib.Path(tmp)
        shutil.copy(ex / "content.json", t / "content.json")
        subprocess.run([sys.executable, str(KIT / "build.py"), str(t)], capture_output=True)
        for old in sorted((ex / "png").glob("card*.png")):
            new = t / "png" / old.name
            if not new.exists():
                changed.append(f"{ex.name}/{old.name}: not rebuilt"); continue
            diff = ImageChops.difference(Image.open(old).convert("L"), Image.open(new).convert("L"))
            pct = sum(diff.histogram()[41:]) / (diff.width * diff.height) * 100
            status = "CHANGED" if pct > 0.1 else "same"
            print(f"  {status:7}  {ex.name}/{old.name}  ({pct:.2f}% pixels differ)")
            if status == "CHANGED":
                changed.append(f"{ex.name}/{old.name}")
print(f"\nRESULT: {'no visual changes' if not changed else str(len(changed)) + ' card(s) changed: review before committing'}")
sys.exit(1 if changed else 0)
