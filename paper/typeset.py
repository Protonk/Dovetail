"""Build Which Ten? as a standalone article, preserving the cited page breaks."""
import json
import os
from pathlib import Path
import re
import shutil
import subprocess
import tempfile

ROOT = Path(__file__).resolve().parent
SOURCE = ROOT / "which-ten.md"
FIGURE = ROOT / "chords.svg"

# Same article dimensions, title, links and typefaces as Toromi's lifetime paper.
HEADER = r"""
\usepackage{float}
\floatplacement{figure}{H}
\makeatletter
\renewcommand{\@maketitle}{%
  \begin{center}
    {\LARGE\@title\par}\vspace{.5em}
    {\normalfont\normalsize\@author\par}
  \end{center}\vspace{.5em}}
\makeatother
"""
MONO = ("Scale=0.85,BoldFont=DejaVuSansMono-Bold.ttf,"
        "ItalicFont=DejaVuSansMono-Oblique.ttf,BoldItalicFont=DejaVuSansMono-BoldOblique.ttf")


def article(source):
    title, subtitle, author, text = source.split("\n\n", 3)
    fields = {"title": title.removeprefix("# "), "subtitle": subtitle, "author": author}
    front = "\n".join(f"{key}: {json.dumps(value, ensure_ascii=False)}"
                      for key, value in fields.items())
    pages = text.replace("(chords.svg)", "(chords.pdf)").split("<!-- page -->")
    return "---\n" + front + "\n---\n\n" + "\n\\clearpage\n".join(pages), len(pages)


def build(work):
    # Fix the timestamp at noon UTC on the draft date for reproducible local builds.
    env = dict(os.environ, SOURCE_DATE_EPOCH="1797681600", FORCE_SOURCE_DATE="1", TZ="UTC")
    if "DEJAVU_FONT_DIR" in env:
        for style in ("", "-Bold", "-Oblique", "-BoldOblique"):
            shutil.copy(Path(env["DEJAVU_FONT_DIR"]) / f"DejaVuSansMono{style}.ttf", work)
    subprocess.run(["rsvg-convert", "--format=pdf", "-o", "chords.pdf", FIGURE],
                   cwd=work, env=env, check=True)
    source, pages = article(SOURCE.read_text(encoding="utf-8"))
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
    shutil.copyfile(pdf, SOURCE.with_suffix(".pdf"))
    print(f"Built {pages} pages with embedded fonts.")


if __name__ == "__main__":
    with tempfile.TemporaryDirectory() as directory:
        build(Path(directory))
