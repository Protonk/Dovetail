"""Read the displayed propositions on the registered pages as Lean goals.

One small vocabulary. Only the binder names, single-letter variables,
numerals, relations, polynomial operations, gcd, absolute values and
the defined delivery, bill, Runge winner and integer contest predicates
cross the boundary.
"""
import argparse
from pathlib import Path
import re
import subprocess

ROOT = Path(__file__).resolve().parents[1]
PAGES = {
    "when-may-i-stop": ("Stop", {4: ("gaps", "splitGap"), 7: ("copy",), 10: ("account",)}),
    "which-ten": ("Halves", {101: ("coordinate", "minor"), 102: ("old",),
                             103: ("difference", "cyclic")}),
    "start-at-the-other-end": ("Fifth", {32: ("readings", "price", "reprice"),
                                         33: ("shared", "ratio"), 34: ("nearest",)}),
    "how-deep": ("Rulers", {39: ("determinant", "price"), 40: ("column",),
                            41: ("receipt",), 42: ("shear",)}),
    "lift-the-string": ("Lantern", {3: ("slips",), 4: ("correction", "mirror"),
                                   5: ("rate",), 6: ("nine",), 8: ("witch",),
                                   9: ("accumulated",), 10: ("ticket",),
                                   12: ("string", "writeBit")}),
}

SLIPS = {
    "which-ten": ("SignSlip", {104: ("parity",), 105: ("centre",), 106: ("window",),
                                107: ("factor",)}),
    "start-at-the-other-end": ("GaugeSlip", {35: ("contrast",), 36: ("signed",), 37: ("window",),
                                             38: ("precision",)}),
    "how-deep": ("OrderSlip", {43: ("crossing",), 44: ("window",), 45: ("opening",),
                                46: ("marks",), 47: ("factors",)}),
    "lift-the-string": ("CutSlip", {15: ("reserve",), 16: ("lastPiece",),
                                   17: ("window",), 18: ("share",), 19: ("marked",),
                                   20: ("readShare",), 21: ("gap",)}),
}
TURN = {
    "lift-the-string": ("Diary", {22: ("pencil",), 23: ("change",), 24: ("blocks",)}),
    "which-ten": ("MarkFile", {108: ("centre",), 109: ("largest",)}),
    "start-at-the-other-end": ("GridLabel", {39: ("residual",), 40: ("transfer",)}),
    "how-deep": ("MarkBill", {48: ("classes",), 49: ("extension",)}),
}


CUTS = {
    "lift-the-string": ("CutString", {25: ("difference",), 26: ("balance",), 27: ("bound",)}),
    "which-ten": ("CutOrder", {110: ("cubic",), 111: ("receipts", "late"), 112: ("fee",)}),
    "start-at-the-other-end": ("CutSum", {41: ("account",), 42: ("three",), 43: ("frequency",)}),
    "how-deep": ("CutScale", {51: ("fold",), 52: ("rates",), 53: ("trial",),
                              54: ("remainder",), 55: ("peak",)}),
}


NEAR = {
    "which-ten": ("NearSheet", {113: ("ruler",), 114: ("rank",), 115: ("drop",),
                                116: ("localStep",), 117: ("tail",), 118: ("quote",), 119: ("mask",)}),
    "start-at-the-other-end": ("NearIndex", {44: ("lead",), 45: ("order",), 46: ("rise",),
                                              47: ("back",), 48: ("crest", "errors")}),
    "how-deep": ("NearScale", {56: ("slope",), 57: ("fourth",), 58: ("date",),
                               59: ("peak",), 60: ("scale",), 61: ("retreat",)}),
    "lift-the-string": ("NearPins", {28: ("steps",), 29: ("strip",), 30: ("rounding",),
                                     31: ("bit",), 32: ("rehearsal",)}),
}


AGAIN = {
    "which-ten": ("AgainTen", {120: ("path",), 121: ("side",), 122: ("rate",), 123: ("twice",)}),
    "start-at-the-other-end": ("AgainSignal", {49: ("outside",), 50: ("touch",), 51: ("visit",), 52: ("repair",)}),
    "how-deep": ("AgainDesk", {62: ("previous",), 63: ("first",), 64: ("blind",), 65: ("pooled",)}),
    "lift-the-string": ("AgainPins", {33: ("pins",), 34: ("station",), 35: ("separate",), 36: ("rival",)}),
}


SEAM = {
    "which-ten": ("SeamNames", {124: ("basis",), 125: ("bounds",), 126: ("dates",), 127: ("witness",)}),
    "start-at-the-other-end": ("SeamSignal", {53: ("budget",), 54: ("pitch",), 55: ("width",), 56: ("mass",)}),
    "how-deep": ("SeamGaps", {66: ("least",), 67: ("earlier",), 68: ("splitGap",), 69: ("shelf",)}),
    "lift-the-string": ("SeamString", {37: ("meter",), 38: ("lifted",), 39: ("visit",), 40: ("charge",)}),
}


EXACT = {
    "which-ten": ("ExactNames", {128: ("nine",), 129: ("pair",), 130: ("gap",), 131: ("errors",)}),
    "start-at-the-other-end": ("ExactSignal", {57: ("arrows",), 58: ("debit",), 59: ("books",), 60: ("ray",)}),
    "how-deep": ("ExactPrice", {70: ("desk",), 71: ("index",), 72: ("turn",), 73: ("strict",), 74: ("clock",), 75: ("mixture",)}),
    "lift-the-string": ("ExactString", {41: ("root",), 42: ("pins",), 43: ("side",), 44: ("diagonal",)}),
}


def imports(paper):
    if paper == "when-may-i-stop":
        return (PAGES[paper],)
    original = PAGES[paper], SLIPS[paper], TURN[paper], CUTS[paper], NEAR[paper], AGAIN[paper], SEAM[paper]
    return original + ((EXACT[paper],) if paper in EXACT else ())


BINDER = r"\\(forall|exists)\s+([A-Za-z](?:,[A-Za-z])*)\\in\\mathbb ([ZRN]),"
OPERATORS = {r"\land": "∧", r"\mid": "∣", r"\iff": "↔", r"\Rightarrow": "→",
             r"\ne": "≠", r"\le": "≤", r"\cdot": "*", r"\lor": "∨"}
GCD = r"\\gcd\(([A-Za-z]),([A-Za-z])\)"
TOKEN = re.compile(r"(?:" + BINDER + "|" + GCD + r")|\\mathcal\{R\}\(([a-z])\)|\\mathcal\{B\}\(([a-z]),([a-z])\)|"
                   r"\\mathcal\{W\}\(([a-z]),([a-z])\)|\\mathcal\{C\}\(([0-9]+),([0-9]+),([0-9]+)\)|"
                   r"\\[A-Za-z]+|[0-9]+|[A-Za-z]|[()+^=<>-]|\|[A-Za-z]\|")
ORDER = """variable {R : Type} [Lean.Grind.CommRing R] [LE R] [LT R]
  [Std.LawfulOrderLT R] [Std.IsLinearOrder R] [Lean.Grind.OrderedRing R] [DecidableLT R]"""


def statement(source, paper=None):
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
            domain = {"Z": "Int", "R": "R", "N": "Nat"}[m[3]]
            words.append(f"{quantifier} {' '.join(variables)} : {domain},")
            multiply = False
            continue
        atom = t.isdigit() or t in names or t.startswith("|") or bool(m[4])
        if multiply and (atom or t == "("):
            words.append("*")
        if m[6] and m[6] in names and paper in SLIPS:
            words.append(f"(Client.{SLIPS[paper][0]}.change {m[6]})")
        elif m[7] and m[7] in names and m[8] in names and paper == "how-deep":
            words.append(f"(Client.MarkBill.bill {m[7]} {m[8]})")
        elif m[9] in names and m[10] in names and paper == "how-deep":
            words.append(f"(Dovetail.CutPeak.Wins {m[9]} (Client.Runge.score {m[9]}) {m[10]})")
        elif m[11] and paper == "how-deep":
            words.append(f"(Client.Packet.check {m[11]} {m[12]} {m[13]} = true)")
        elif m[4] and m[4] in names and m[5] in names:
            words.append(f"(Int.ofNat (Int.gcd {m[4]} {m[5]}))")
        elif t.startswith("|") and t[1] in names:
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
    pieces = source.split("<!-- page -->")
    groups = imports(paper)
    lines = ["import Client."+module for module, _ in groups]
    lines.extend(["open Dovetail.TwoReadings", ORDER])
    if paper == "how-deep":
        # Compare the three printed arguments literally. Unfolding the
        # contest on a changed index would retry a large integer computation.
        lines.append("attribute [local irreducible] Client.Packet.check")
    for module, pages in groups:
        lines.extend(goals(module, pages, paper, pieces))
    return "\n".join(lines)+"\n"


def stop_statement(tex, name, page):
    """The mark computations, copied trial and signed identity in When May I Stop?"""
    tex = tex.removesuffix(".")
    if name == "copy":
        return statement(r"\forall x,y\in\mathbb Z, " + tex)
    if name in ("gaps", "splitGap"):
        code = statement(tex.replace(r",\qquad", r"\land "))
        return re.sub(r"\b[0-9]+\b", r"(\g<0> : Int)", code)
    if name != "account" or "$D=a-b$ and $d_t=A_t-B_t$" not in page:
        raise ValueError("check signed differences")
    expanded = tex.replace("D", "(a-b)").replace("d_t", "(A-B)")
    expanded = expanded.replace("A_t", "A").replace("B_t", "B")
    return statement(r"\forall a,b,A,B\in\mathbb Z, " + expanded)


def goals(module, pages, paper, pieces):
    for number, proofs in pages.items():
        page = pieces[number-1]
        displays = re.findall(r"^\$\$\n(.+?)\n\$\$$", page, re.M | re.S)
        if len(displays) != len(proofs) or page.count("$$") != 2*len(proofs):
            raise ValueError(f"check displays on {paper} p.{number}")
        for tex, name in zip(displays, proofs):
            goal = stop_statement(tex, name, page) if module == "Stop" else statement(tex, paper)
            yield f"-- {paper} p.{number}\nexample : {goal} := Client.{module}.{name}"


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
        targets = ([name for name, _ in imports(args.paper)] if args.paper
                   else ["Lantern", "FourSlips", "Turnpike", "Diary", "CutJoin", "CutString", "NearJoin", "AgainJoin", "SeamJoin", "ExactJoin", "Stop"])
        subprocess.run(["lake", "build", *("Client."+t for t in targets)], cwd=ROOT, check=True)
        for title in ([args.paper] if args.paper else PAGES):
            verify(client(title, read(title)))
            print("Checked", title)
