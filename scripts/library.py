#!/usr/bin/env python3
"""Offline catalogue, page reader and explicit opt-in cache population."""
import argparse
import hashlib
import html
import json
import os
from pathlib import Path
import re
import shutil
import subprocess
import sys
from urllib.parse import unquote

ROOT = Path(__file__).resolve().parents[1]
os.chdir(ROOT)
DB = json.loads(Path("sources/manifest.json").read_text())["sources"]
LOCAL = Path("sources/local")
INDEX = Path("sources/README.md")


def index():
    lines = ["""# Reading room

Each key links to the assigned edition or its landing page. PDF numbers count from one, including covers. The [manifest](manifest.json) gives the exact files, dates, alternate links, checksums, versions and gaps. A PDF status records acquisition and identity review only. For the passages actually used, start with [the six readings](../notes/readings.md) and [the audit](../notes/audit.md).

Run from the repository root.

```sh
./scripts/read STEIN 10
./scripts/read ZIMMER 13 --render
./scripts/read --find 'primary part' POONEN
./scripts/read --find 'Theorem 1.8'
./scripts/fetch-sources WILES STEIN
```

The reader prints text by default. Rendering writes a PNG to the private cache and prints its path. Check formulas against the image. PDF text and optional OCR can lose signs and exponents. HTML line breaks are approximate. For web or sibling entries with several files use `--file 2` etc. A missing PDF gives a locator, never an inferred passage.

## Missing passages
"""]
    for key, entry in DB.items():
        if entry["status"] in ("metadata", "citation") or key == "DOL":
            lines.append(f"- **{key}** {entry['gap']}")
    lines.extend(["", "## Catalogue", "", "Key | Work and version | Passage | Copy | Question",
                  "---|---|---|---|---"])
    for key, e in DB.items():
        page = f" · PDF {e['pdf_page']}" if e["status"] == "pdf" else ""
        lines.append(f"[{key}]({e['url']}) | {e['author']}, *{e['title']}*, {e['version']} | "
                     f"{e['passage']}{page} | {e['status']} | {e['question']}")
    return "\n".join(lines)+"\n"


def sha(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def prose(text):
    """Ignore fenced examples and mathematics in the notation used in our sources."""
    fence = None
    lines = []
    for line in text.splitlines():
        if fence:
            if re.fullmatch(r" {0,3}"+fence+r"\s*", line):
                fence = None
            continue
        block = re.match(r" {0,3}(\x60{3,}|~{3,})", line)
        if block:
            fence = block[1][0]+"{"+str(len(block[1]))+",}"
        else:
            lines.append(line)
    text = "\n".join(lines)
    text = re.sub(r"(?ms)^\s*\\\[\s*$.*?^\s*\\\]\s*$", " ", text)
    text = re.sub(r"(?ms)^\s*\$\$\s*$.*?^\s*\$\$\s*$", " ", text)
    return re.sub(r"(\x60+).*?\1|(?<!\\)\$[^\n$]+\$|\\\(.*?\\\)", " ", text)


def check_references(doc, text):
    content = prose(text)
    for bracket in re.findall(r"\[([^][\n]+)\]", content):
        if re.fullmatch(r"[A-Z][A-Z0-9-]*", bracket) and bracket not in DB:
            sys.exit(f"unknown reference {bracket} in {doc}")
        for pin in re.finditer(r"\b([A-Z][A-Z0-9-]*)@(\d+(?:\s*[-–,]\s*\d+)*)", bracket):
            key, pages = pin.groups()
            files = DB.get(key, {}).get("files", [])
            last = files[0].get("pages", 0) if files else 0
            for span in pages.split(","):
                ends = list(map(int, re.split("[-–]", span)))
                if len(ends) > 2 or not 1 <= ends[0] <= ends[-1] <= last:
                    sys.exit(f"unknown reference {key} {span} in {doc}")
    for link in re.findall(r"\]\(([^)]+)\)", content):
        if link.startswith("https://"):
            continue
        file, _, anchor = unquote(link).partition("#")
        path = doc.parent/file if file else doc
        if not path.exists():
            sys.exit(f"broken link {link} in {doc}")
        if anchor and path.suffix == ".md":
            data = path.read_text()
            titles = re.findall(r"^#{1,6} +(.+?) *$", data, re.M)
            labels = (re.sub(r"\[([^\]]+)\]\([^)]+\)", r"\1", t.lower()) for t in titles)
            anchors = {re.sub(r"[^\w -]", "", t).replace(" ", "-") for t in labels}
            anchors.update(re.findall(r'(?:id|name)="([^"]+)"', data))
            if anchor not in anchors:
                sys.exit(f"missing heading {link} in {doc}")


def validate():
    if INDEX.read_text() != index():
        sys.exit("index out of sync, run scripts/read --index")
    seen = set()
    count = 0
    for key, e in DB.items():
        if not all(e.get(s) for s in ("author", "title", "version", "url", "question", "passage", "status")):
            sys.exit("incomplete citation "+key)
        if e["status"] == "pdf" and not 1 <= e["pdf_page"] <= e["files"][0]["pages"]:
            sys.exit("bad PDF page "+key)
        if e["status"] in ("metadata", "citation"):
            print("UNAVAILABLE offline full text", key)
        elif not e["files"]:
            sys.exit("missing file record "+key)
        for f in e["files"]:
            path = Path(f["path"])
            if path in seen or not re.fullmatch("[0-9a-f]{64}", f["sha256"]) or not f["url"].startswith("https://"):
                sys.exit("invalid file record "+key)
            seen.add(path)
            if f["role"] != "sibling" and (path.parent != LOCAL or path.is_symlink()):
                sys.exit("unsafe path "+str(path))
            if not path.exists():
                print("SKIP optional file", path)
                continue
            if sha(path) != f["sha256"]:
                sys.exit("hash mismatch "+str(path))
            if path.suffix == ".pdf" and not path.read_bytes().startswith(b"%PDF-"):
                sys.exit("not PDF "+str(path))
            count += 1
    docs = {Path("AGENTS.md"), Path("README.md"), Path("CLAIMS.md"), INDEX,
            Path("ocaml/README.md"), Path("ocaml/OBSERVATIONS.md")}
    for folder in ("notes", "onboarding", "paper", "teaching", "experiments", "Dovetail", "clients"):
        docs.update(Path(folder).rglob("*.md"))
    # Check each sitting's own pages. Deeper folders contain unedited reader
    # packets whose links can refer to their original isolated checkouts.
    reports = Path("reports")
    docs.update(reports.rglob("README.md"))
    docs.update(reports.glob("*/*.md"))
    docs.update((reports / "flight/cards").glob("*.md"))
    docs.update((reports / "sol-unsigned-01/return").glob("*.md"))
    for doc in sorted(docs):
        if doc.parent == reports / "opus-01" and re.search(r'-\d+\.md$', doc.name):
            continue
        check_references(doc, doc.read_text())
    print(f"{len(DB)} source keys, {count}/{len(seen)} optional files matched SHA-256")


def extract(path, f):
    if path.suffix != ".pdf":
        return
    dest = path.with_suffix(".txt")
    if not dest.exists():
        tmp = dest.with_suffix(".extracting")
        subprocess.run(["pdftotext", "-layout", str(path), str(tmp)], check=True)
        if tmp.read_text().count("\f") != f["pages"]:
            raise ValueError("pagination mismatch")
        tmp.replace(dest)
    if f.get("ocr") and not path.with_suffix(".ocr").exists() and shutil.which("tesseract"):
        pages = []
        for i in range(1, f["pages"]+1):
            img = raster(path, i)
            pages.append(subprocess.check_output(["tesseract", "stdin", "stdout"], input=img).decode())
        path.with_suffix(".ocr").write_text("\f".join(pages))


def fetch(keys):
    LOCAL.mkdir(exist_ok=True)
    failed = 0
    for key in keys:
        entry = DB[key]
        if entry["status"] in ("metadata", "citation"):
            print("SKIP full text", key, entry["gap"])
        for f in entry["files"]:
            if f["role"] == "sibling":
                continue
            path = Path(f["path"])
            if path.parent != LOCAL or path.is_symlink():
                sys.exit("unsafe destination")
            try:
                if not path.exists():
                    tmp = path.with_suffix(path.suffix+".part")
                    cmd = ["curl", "-fsSL", "--proto", "=https", "--max-time", "150",
                           "--retry", "2", "-o", str(tmp)]
                    if not tmp.exists() or subprocess.call(cmd+["-C", "-", f["url"]]) != 0:
                        subprocess.run(cmd+[f["url"]], check=True)
                    if sha(tmp) != f["sha256"]:
                        tmp.replace(path.with_suffix(path.suffix+".changed"))
                        raise ValueError("edition changed, inspect .changed before repinning")
                    tmp.replace(path)
                if sha(path) != f["sha256"]:
                    raise ValueError("existing file changed, preserved")
                extract(path, f)
                print("verified", path)
            except (ValueError, OSError, subprocess.CalledProcessError) as err:
                print("FAILED", key, err, file=sys.stderr)
                failed += 1
    return int(failed > 0)


def raster(path, i):
    return subprocess.check_output(["pdftoppm", "-f", str(i), "-l", str(i), "-singlefile",
                                    "-scale-to", "1700", "-png", str(path)])


def pages(path, f):
    if path.suffix == ".pdf":
        for suffix in (".ocr", ".txt"):
            cache = path.with_suffix(suffix)
            if cache.exists():
                return cache.read_text().split("\f")[:f["pages"]]
        return subprocess.check_output(["pdftotext", "-layout", str(path), "-"]).decode().split("\f")[:-1]
    text = path.read_text()
    if path.suffix == ".html":
        text = re.sub(r'<(script|style).*?</\1>', '', text, flags=re.S | re.I)
        text = html.unescape(re.sub('<[^>]*>', ' ', text))
        text = re.sub(r'[ \t]+', ' ', text)
    return [text]


def main():
    if sys.argv[1:2] == ["--fetch"]:
        keys = sys.argv[2:] or list(DB)
        if set(keys)-DB.keys():
            sys.exit("unknown source key")
        return fetch(keys)
    parser = argparse.ArgumentParser()
    parser.add_argument("key", nargs="?", choices=DB)
    parser.add_argument("page", nargs="?", type=int)
    parser.add_argument("--file", type=int, default=1)
    parser.add_argument("--index", action="store_true")
    parser.add_argument("--check", action="store_true")
    parser.add_argument("--find")
    parser.add_argument("--render", action="store_true")
    args = parser.parse_args()
    if args.index:
        INDEX.write_text(index())
        return 0
    if args.check:
        return validate()
    if not (args.key or args.find):
        parser.error("provide key or --find")
    for key in ([args.key] if args.key else DB):
        e = DB[key]
        if not args.find and (not 1 <= args.file <= len(e["files"]) or
                              (args.page and e["status"] != "pdf")):
            sys.exit(f"{key} {e['passage']} {e['url']} — requested file/page unavailable")
        for i, f in enumerate(e["files"], 1):
            path = Path(f["path"])
            if not args.find and args.file != i:
                continue
            if not path.exists():
                if args.find:
                    print("SKIP", path, file=sys.stderr)
                    continue
                sys.exit("missing "+str(path)+" "+e["url"])
            if not args.find:
                p = args.page if args.page is not None else (e["pdf_page"] if "pages" in f else 1)
                if not 1 <= p <= f.get("pages", 1):
                    sys.exit("page out of range")
                print(key, e["status"], e["passage"], path, "page", p)
                if args.render:
                    if "pages" not in f:
                        sys.exit("render needs PDF")
                    out = path.with_suffix(f".{p}.png")
                    out.write_bytes(raster(path, p))
                    print(out.resolve())
                else:
                    print(pages(path, f)[p-1])
                return
            for page, body in enumerate(pages(path, f), 1):
                for line in body.splitlines():
                    match = re.search(re.escape(args.find), line, re.I)
                    if match:
                        print(f"{key} file {i} page {page}", line[max(0, match.start()-70):match.end()+120].strip())


if __name__ == "__main__":
    sys.exit(main())
