"""Build preview.html: the card preview that opens in a browser with nothing installed.
Usage:  python3 pipeline/make_preview.py          (Windows: python pipeline\\make_preview.py)
Run it after changing build.py, tokens.json, fonts, assets, pipeline/preview/ or one of the EXAMPLES below.
regress.py fails if preview.html is out of date.

preview.html holds build.py itself plus Pyodide (Python for the browser), so there is no second renderer to maintain.
Pyodide is reused from the existing preview.html. It is downloaded from npm only if that file or version is missing.
"""
import base64, gzip, hashlib, io, json, pathlib, re, tarfile, urllib.request

KIT = pathlib.Path(__file__).resolve().parent
OUT = KIT.parent / "preview.html"
EXAMPLES = ["openloop", "science-agent-leaderboard", "Sim2Real-Walking-Robot", "hf-with-dgx-spark"]   # built into the page
ENGINE_VERSION = "314.0.8"
ENGINE_SHA512 = "74Wq1kXOC+CCEzAfxuRAO701nAcCMLjf8NrwvWpu8S41dVMXwXmLQ05dYB+F4e46AdnGo0oq7YHSVUpHsoarLQ=="   # from npm
ENGINE_FILES = ["pyodide.mjs", "pyodide.asm.mjs", "pyodide.asm.wasm", "python_stdlib.zip", "pyodide-lock.json"]
TEXT = {".py", ".json", ".svg", ".html"}


def read(path):
    """file bytes; text files with \\n line ends, so Windows and Mac checkouts give the same result"""
    data = path.read_bytes()
    return data.replace(b"\r\n", b"\n") if path.suffix in TEXT else data


def kit_files():
    """the part of pipeline/ that the page needs: {relative path: bytes}"""
    tokens = json.loads(read(KIT / "tokens.json"))
    used = [KIT / "build.py", KIT / "tokens.json", KIT / "preview" / "bridge.py", *sorted((KIT / "fonts").glob("*.woff2")),
            *(KIT / a for a in tokens["assets"].values() if (KIT / a).stat().st_size < 200_000)]   # skips the unused wave image
    return {p.relative_to(KIT).as_posix(): read(p) for p in used}


def examples():
    return {n: read(KIT.parent / "examples" / n / "content.json").decode("utf-8") for n in EXAMPLES}


def source_hash():
    h = hashlib.sha256(ENGINE_VERSION.encode())
    parts = {**kit_files(), "page.html": read(KIT / "preview" / "page.html"),
             **{f"examples/{n}": t.encode("utf-8") for n, t in examples().items()}}
    for name in sorted(parts):
        h.update(name.encode() + b"\0" + hashlib.sha256(parts[name]).digest())
    return h.hexdigest()[:16]


def is_current():
    """does preview.html match the files it was made from?"""
    if not OUT.exists():
        return False
    with OUT.open(encoding="utf-8") as f:
        return f'name="source-hash" content="{source_hash()}"' in f.read(2000)


def pack(data):
    return base64.b64encode(gzip.compress(data, 9, mtime=0)).decode()


def embed(obj):
    return json.dumps(obj, ensure_ascii=False).replace("<", "\\u003c")   # can't close the surrounding <script>


def engine():
    if OUT.exists():
        old = OUT.read_text(encoding="utf-8")
        m = re.search(r'<script type="application/json" id="engine">(.*?)</script>', old, re.S)
        if m and f'name="engine-version" content="{ENGINE_VERSION}"' in old[:2000]:
            return m.group(1)
    url = f"https://registry.npmjs.org/pyodide/-/pyodide-{ENGINE_VERSION}.tgz"
    print(f"Downloading {url}")
    tgz = urllib.request.urlopen(url, timeout=120).read()
    if base64.b64encode(hashlib.sha512(tgz).digest()).decode() != ENGINE_SHA512:
        raise SystemExit("The Pyodide download doesn't match the expected checksum. preview.html was not changed.")
    with tarfile.open(fileobj=io.BytesIO(tgz)) as tar:
        return embed({n: pack(tar.extractfile(f"package/{n}").read()) for n in ENGINE_FILES})


def main():
    values = {"SOURCE_HASH": source_hash(), "ENGINE_VERSION": ENGINE_VERSION, "ENGINE": engine(),
              "KIT": embed({n: pack(d) for n, d in kit_files().items()}), "EXAMPLES": embed(examples())}
    page = re.sub(r"\{\{(\w+)\}\}", lambda m: values[m.group(1)], read(KIT / "preview" / "page.html").decode("utf-8"))
    OUT.write_bytes(page.encode("utf-8"))
    print(f"Wrote {OUT.name} ({len(page) / 1e6:.1f} MB)")


if __name__ == "__main__":
    main()
