"""Read the displayed propositions on the six new pages as Lean goals.

One small vocabulary. Only the binder names, single-letter variables,
numerals, relations, polynomial operations and absolute values below
cross the boundary. A proof is supplied by a separately written client.
"""
import argparse
from pathlib import Path
import re
import subprocess

ROOT = Path(__file__).resolve().parents[1]
PAGES = {
    "which-ten": ("Halves", {101: ("coordinate", "minor"), 102: ("old",)}),
    "start-at-the-other-end": ("Fifth", {32: ("readings", "price", "reprice"), 33: ("nearest",)}),
    "how-deep": ("Rulers", {39: ("determinant", "price", "allowance"), 40: ("shear",)}),
}

BINDER = r"\\(forall|exists)\s+([A-Za-z](?:,[A-Za-z])*)\\in\\mathbb ([ZR]),"
OPERATORS = {r"\land": "∧", r"\mid": "∣", r"\iff": "↔", r"\Rightarrow": "→",
             r"\ne": "≠", r"\le": "≤", r"\cdot": "*"}
TOKEN = re.compile(r"(?:" + BINDER + r")|\\[A-Za-z]+|[0-9]+|[A-Za-z]|[()+^=<>-]|\|[A-Za-z]\|")
ORDER = """variable {R : Type} [Lean.Grind.CommRing R] [LE R] [LT R]
  [Std.LawfulOrderLT R] [Std.IsLinearOrder R] [Lean.Grind.OrderedRing R] [DecidableLT R]"""


def statement(source):
    """Preserve grouping and binder order. Leave type checking to Lean."""
    s = source.strip()
    if s.startswith(r"\begin{gathered}") and s.endswith(r"\end{gathered}"):
        s = s[len(r"\begin{gathered}"):-len(r"\end{gathered}")].replace("\\\\", " ")
    s = re.sub(r"\\quad\b", " ", s)
    names, words = set(), []
    multiply = False
    while s.strip():
        s = s.lstrip()
        m = TOKEN.match(s)
        if not m:
            raise ValueError(f"unsupported display at {s[:30]!r}")
        t, s = m.group(0), s[m.end():]
        if m[1]:
            variables = m[2].split(",")
            if len(set(variables)) != len(variables) or names.intersection(variables):
                raise ValueError("repeated binder")
            names.update(variables)
            quantifier = "∀" if m[1] == "forall" else "∃"
            domain = "Int" if m[3] == "Z" else "R"
            words.append(f"{quantifier} {' '.join(variables)} : {domain},")
            multiply = False
            continue
        atom = t.isdigit() or t in names or t.startswith("|")
        if multiply and (atom or t == "("):
            words.append("*")
        if t.startswith("|") and t[1] in names:
            words.append(f"(magnitude {t[1]})")
        elif t in OPERATORS:
            words.append(OPERATORS[t])
        elif t in names or t.isdigit() or t in "()+^=<>-":
            words.append(t)
        else:
            raise ValueError(f"unknown token {t}")
        multiply = atom or t == ")"
    return " ".join(words)


def client(paper, source):
    module, pages = PAGES[paper]
    pieces = source.split("<!-- page -->")
    lines = ["import Client."+module, "open Dovetail.TwoReadings", ORDER]
    for number, proofs in pages.items():
        page = pieces[number-1]
        displays = re.findall(r"^\$\$\n(.+?)\n\$\$$", page, re.M | re.S)
        if len(displays) != len(proofs) or page.count("$$") != 2*len(proofs):
            raise ValueError(f"check displays on {paper} p.{number}")
        for tex, name in zip(displays, proofs):
            lines.append(f"-- {paper} p.{number}\nexample : {statement(tex)} := Client.{module}.{name}")
    return "\n".join(lines)+"\n"


def read(p):
    return (ROOT/"paper"/(p+".md")).read_text()


def verify(program):
    subprocess.run(["lake", "env", "lean", "--stdin"], cwd=ROOT, check=True,
                   text=True, input=program)


if __name__ == "__main__":
    cli = argparse.ArgumentParser(description=__doc__)
    mode = cli.add_mutually_exclusive_group()
    mode.add_argument("--show", choices=PAGES, help="print the obligations for just this manuscript")
    mode.add_argument("--paper", choices=PAGES, help="check one paper with its own imports")
    args = cli.parse_args()
    if args.show:
        print(client(args.show, read(args.show)), end="")
    else:
        target = PAGES[args.paper][0] if args.paper else "Join"
        subprocess.run(["lake", "build", "Client."+target], cwd=ROOT, check=True)
        for title in ([args.paper] if args.paper else PAGES):
            verify(client(title, read(title)))
            print("Checked", title)
