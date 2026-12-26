"""Build one companion article, preserving the cited page breaks."""
import argparse
import json
import os
from pathlib import Path
import re
import shutil
import subprocess
import sys
import tempfile
from textwrap import indent

ROOT = Path(__file__).resolve().parent
ARTICLES = ("which-ten", "start-at-the-other-end", "how-deep", "lift-the-string",
            "when-may-i-stop", "which-prime")

# Same article dimensions, title, links and typefaces as Toromi's lifetime paper.
HEADER = r"""
\usepackage{float}
\floatplacement{figure}{H}
\makeatletter
\renewcommand{\@maketitle}{%
  \begin{center}
    {\LARGE\@title\par}\vspace{.25em}
    {\normalfont\normalsize\@author\par}
  \end{center}}
\makeatother
\renewenvironment{abstract}
  {\small\setlength{\parskip}{2pt}\noindent\textbf{\abstractname.}\enspace\ignorespaces}
  {\par\medskip}
\newenvironment{opening}
  {\small\setlength{\parskip}{2pt}\setlength{\LTpre}{4pt}\setlength{\LTpost}{4pt}
   \renewcommand{\arraystretch}{.92}
   \setlength{\abovedisplayskip}{5pt}\setlength{\belowdisplayskip}{5pt}}
  {\par}
"""
MONO = ("Scale=0.85,BoldFont=DejaVuSansMono-Bold.ttf,"
        "ItalicFont=DejaVuSansMono-Oblique.ttf,BoldItalicFont=DejaVuSansMono-BoldOblique.ttf")


def article(source):
    title, subtitle, author, text = source.split("\n\n", 3)
    abstract, sep, body = text.partition("\n\n---\n\n")
    fields = {"title": title.removeprefix("# "), "subtitle": subtitle, "author": author}
    front = "\n".join(f"{key}: {json.dumps(value, ensure_ascii=False)}"
                      for key, value in fields.items())
    if sep:
        front += "\nabstract: |\n" + indent(abstract.removeprefix("## Abstract\n\n"), "  ")
        text = body
    figures = set(re.findall(r"!\[[^\n]*?\]\(([a-z0-9-]+)\.svg\)", text))
    for name in sorted(figures):
        text = text.replace(f"({name}.svg)", f"({name}.pdf)")
    pages = text.split("<!-- page -->")
    if sep and not text.startswith("## Introduction\n"):
        # A multi-page introduction uses the same body type throughout.
        pages[0] = ("~~~{=latex}\n\\begin{opening}\n~~~\n\n" + pages[0]
                    + "\n~~~{=latex}\n\\end{opening}\n~~~\n")
    return "---\n" + front + "\n---\n\n" + "\n\\clearpage\n".join(pages), len(pages), figures


def check_footnotes(source, pdf):
    """Require each audited link on the PDF page where it is printed.
    Wrapped links can generate more than one annotation for the same URL."""
    expected = set()
    for number, page in enumerate(source.split("<!-- page -->"), 1):
        for note in re.findall(r"^\[\^\w+\]: (.+)$", page, re.M):
            expected.update((number, url) for url in re.findall(r"\]\(([^)]+)\)", note))
    urls = subprocess.check_output(["pdfinfo", "-url", pdf], text=True)
    found = {(int(n), url) for n, url in
             re.findall(r"^ *(\d+) +Annotation +(\S+)", urls, re.M)}
    if expected - found:
        raise SystemExit(f"Missing footnote links by page: {sorted(expected-found)}")


def build(work, name):
    subprocess.run([sys.executable, "-B", ROOT.parent / "experiments/printed.py",
                    "--paper", name], check=True)
    manuscript = ROOT / (name + ".md")
    original = manuscript.read_text(encoding="utf-8")
    source, pages, figures = article(original)
    # Fix the timestamp at noon UTC on the draft date for reproducible local builds.
    stamp = "1798200000" if name == "which-prime" else "1798027200"
    env = dict(os.environ, SOURCE_DATE_EPOCH=stamp, FORCE_SOURCE_DATE="1", TZ="UTC")
    if "DEJAVU_FONT_DIR" in env:
        for style in ("", "-Bold", "-Oblique", "-BoldOblique"):
            shutil.copy(Path(env["DEJAVU_FONT_DIR"]) / f"DejaVuSansMono{style}.ttf", work)
    for figure in sorted(figures):
        subprocess.run(["rsvg-convert", "--format=pdf", "-o", f"{figure}.pdf",
                        ROOT / f"{figure}.svg"], cwd=work, env=env, check=True)
    subprocess.run([
        "pandoc", "--from=markdown+tex_math_dollars", "--to=latex", "--standalone",
        "--pdf-engine=xelatex", "--shift-heading-level-by=-1", "--wrap=none",
        "--fail-if-warnings", "--syntax-highlighting=none",
        "-V", "papersize=letter", "-V", "geometry=margin=0.85in", "-V", "fontsize=11pt",
        "-V", "header-includes=" + HEADER, "-V", "monofont=DejaVuSansMono.ttf",
        "-V", "monofontoptions=" + MONO, "-V", "colorlinks=true",
        "-V", "urlcolor=blue", "-V", "linkcolor=blue", "-V", "filecolor=blue",
        "-o", "article.tex",
    ], input=source, text=True, cwd=work, env=env, check=True)
    for _ in range(2):
        run = subprocess.run(["xelatex", "-no-shell-escape", "-halt-on-error",
                              "-interaction=nonstopmode", "article.tex"], cwd=work, env=env,
                             stdout=subprocess.PIPE, stderr=subprocess.STDOUT, text=True)
        if run.returncode:
            raise SystemExit("\n".join(run.stdout.splitlines()[-35:]))
    log = (work / "article.log").read_text()
    errors = re.findall(r"^.*(?:Missing character:|Overfull \\[hv]box|undefined references|"
                        r"Reference .* undefined|Rerun to get).*$", log, re.M)
    if errors:
        raise SystemExit("\n".join(errors))
    pdf = work / "article.pdf"
    fonts = subprocess.check_output(["pdffonts", pdf], text=True).splitlines()[2:]
    if not fonts or any(line.split()[-5] != "yes" for line in fonts):
        raise SystemExit("Expected embedded fonts throughout the article")
    info = subprocess.check_output(["pdfinfo", pdf], text=True)
    if not re.search(rf"^Pages:\s+{pages}$", info, re.M):
        raise SystemExit(f"Check page references. Expected {pages} pages.\n{info}")
    check_footnotes(original, pdf)
    shutil.copyfile(pdf, manuscript.with_suffix(".pdf"))
    print(f"Built {name}, {pages} pages with embedded fonts.")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("article", nargs="+", choices=ARTICLES)
    articles = parser.parse_args(sys.argv[1:] or [ARTICLES[0]]).article
    # Every article uses the same audited graph. Keep each TeX job isolated.
    subprocess.run([ROOT.parent / "scripts/connections", "--paper"], check=True)
    for name in articles:
        with tempfile.TemporaryDirectory() as directory:
            build(Path(directory), name)
