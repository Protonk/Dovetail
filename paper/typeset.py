"""Optional PDF build from the Markdown paper. Requires Pandoc and Python dependencies."""
from io import BytesIO
from pathlib import Path
import subprocess
import tempfile

from pypdf import PdfReader, PdfWriter
from reportlab.pdfgen import canvas
import typst


ROOT = Path(__file__).resolve().parent

STYLE = r"""
#set document(title: "Which Ten?", author: "Dovetail")
#set page(width: 595pt, height: 842pt, margin: (top: 71pt, bottom: 62pt, x: 59pt))
#set text(font: "Libertinus Serif", size: 12.4pt, lang: "en", fill: rgb("#172939"))
#set par(leading: 0.56em, justify: true, first-line-indent: 0pt)
#set block(spacing: 0.96em)
#set table(stroke: none, inset: (x: 12pt, y: 4.2pt),
  fill: (x, y) => if y == 0 {rgb("#d7e8e6")} else if calc.odd(y) {rgb("#f1f5f5")})
#set list(indent: 0.3em, body-indent: 0.55em, spacing: 0.45em)
#show table: set text(size: 11.5pt)
#show link: set text(fill: rgb("#00665f"))
#show heading.where(level: 1): set text(size: 34pt)
#show heading.where(level: 2): set text(size: 22pt)
#show heading: set text(fill: rgb("#114942"))
#show raw.where(block:true): set text(size: 9.5pt)
#show math.equation.where(block: true): set block(above: 0.58em, below: 0.58em)
"""


def section(src):
    p = subprocess.run(["pandoc", "-f", "markdown+tex_math_dollars", "-t", "typst",
                        "--wrap=none", "--fail-if-warnings"], input=src, text=True,
                       stdout=subprocess.PIPE, check=True)
    return p.stdout.replace("table.hline(),", "table.hline(stroke: 0.5pt + rgb(\"#729e99\")),").replace(
        "#emph[Simultaneous", "#text(size: 13pt, fill: rgb(\"#315c58\"))[#emph[Simultaneous").replace(
        "its quadratic twists]", "its quadratic twists]]")


def folio(number, total):
    buf = BytesIO()
    c = canvas.Canvas(buf, pagesize=(595,842), invariant=True)
    c.setFillColorRGB(.07,.29,.26)
    c.setFont("Helvetica-Bold", 8.6)
    c.drawString(59,801,"D O V E T A I L")
    c.setFont("Helvetica", 8.6)
    c.drawRightString(536,801,"ARITHMETIC     /     WHICH TEN?")
    c.setLineWidth(.55)
    c.setStrokeColorRGB(.50,.66,.64)
    c.line(59,792,536,792)
    c.line(59,47,536,47)
    c.drawString(59,31,"WORKING PAPER     /     19 DECEMBER 2026")
    c.drawRightString(536,31,f"{number:02}    /    {total:02}")
    c.save()
    return PdfReader(buf).pages[0]


def main():
    parts = (ROOT/"which-ten.md").read_text().split("<!-- page -->")
    sections = [section(p) for p in parts]
    with tempfile.TemporaryDirectory() as work:
        tmp = Path(work)/"paper.typ"
        (Path(work)/"chords.svg").write_bytes((ROOT/"chords.svg").read_bytes())
        tmp.write_text(STYLE+"\n#pagebreak()\n".join(sections))
        pdf = PdfReader(BytesIO(typst.compile(str(tmp))))
    writer = PdfWriter(clone_from=pdf)
    for n,p in enumerate(writer.pages,1):
        p.merge_page(folio(n,len(writer.pages)))
    with (ROOT/"which-ten.pdf").open("wb") as out:
        writer.write(out)
    print(len(parts), "sections on", len(writer.pages), "pages")


if __name__=="__main__":
    main()
