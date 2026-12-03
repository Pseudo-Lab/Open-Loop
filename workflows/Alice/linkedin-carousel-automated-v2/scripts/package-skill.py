"""Rebuild the downloadable skill from this canonical directory."""
from pathlib import Path
from zipfile import ZipFile, ZIP_STORED
ROOT=Path(__file__).resolve().parents[1]
target=ROOT.parent/(ROOT.name+".zip")
paths=[ROOT/"SKILL.md",ROOT/"requirements.txt"]
for directory in ("assets","references","schemas","scripts"):
    paths.extend(p for p in (ROOT/directory).rglob("*") if p.is_file() and "__pycache__" not in p.parts and p.suffix!=".pyc")
with ZipFile(target,"w",compression=ZIP_STORED) as z:
    for p in sorted(paths):
        z.write(p,ROOT.name+"/"+p.relative_to(ROOT).as_posix())
print(target)
