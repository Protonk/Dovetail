"""Compare registered manuscript displays and one timetable with Lean declarations.

printed.txt names each display by its proof and the TeX to find, independently
of pagination. Edit that entry only after reviewing the new formula. The reader
recognizes a small mathematical vocabulary. Lean checks the generated types.
"""
import argparse
from dataclasses import dataclass
import json
from pathlib import Path
import re
import subprocess

if __package__:
    from . import walk
else:
    import walk

ROOT = Path(__file__).resolve().parents[1]
ORDER = """variable {R : Type} [Lean.Grind.CommRing R] [LE R] [LT R]
  [Std.LawfulOrderLT R] [Std.IsLinearOrder R] [Lean.Grind.OrderedRing R] [DecidableLT R]"""
OPERATORS = {r"\land": "∧", r"\mid": "∣", r"\iff": "↔", r"\Rightarrow": "→",
             r"\ne": "≠", r"\le": "≤", r"\cdot": "*", r"\lor": "∨"}
DOMAINS = {"Z": "Int", "R": "R", "N": "Nat"}

# Special notation belongs to a particular declaration. Moving a display or
# renaming a manuscript must never switch the predicate being checked.
PREDICATES = {
    name+".window": ("R", "R", 1, "(Client."+name+".change {})")
    for name in ("SignSlip", "OrderSlip", "GaugeSlip", "CutSlip")
}
PREDICATES.update({
    "MarkBill.classes": ("B", "Int", 2, "(Client.MarkBill.bill {} {})"),
    "NearScale.date": ("W", "Nat", 2, "(Dovetail.CutPeak.Wins {0} (Client.Runge.score {0}) {1})"),
    "NearScale.retreat": ("C", "Nat", 3, "(Client.Packet.check {} {} {} = true)"),
})


def tokens(source):
    """Discard layout, retaining token boundaries, operators and subscripts."""
    s = source.strip()
    if s.startswith(r"\begin{gathered}") and s.endswith(r"\end{gathered}"):
        s = s[len(r"\begin{gathered}"):-len(r"\end{gathered}")].replace("\\\\", " ")
    # Only single symbols may lose braces. In particular x^12 is not x^{12}.
    s = re.sub(r"(\\mathbb|\^|_)\s*\{\s*([A-Za-z0-9])\s*\}", r"\1 \2 ", s)
    parts = re.findall(r"\\[A-Za-z]+|\\.|[0-9]+|\S", s)
    aliases = {r"\leq": r"\le", r"\geq": r"\ge", r"\neq": r"\ne"}
    layout = {r"\quad", r"\qquad", r"\,", r"\;", r"\!"}
    return tuple(aliases.get(t, t) for t in parts if t not in layout)


def registry(text):
    papers, seen = {}, set()
    current = None
    for line in text.splitlines():
        if not line or line.startswith("#"):
            continue
        if re.fullmatch(r"\[[a-z-]+\]", line):
            current = line[1:-1]
            if current in papers:
                raise ValueError(f"duplicate manuscript {current}")
            papers[current] = {}
            continue
        name, _, tex = line.partition(" ")
        if (current is None or not re.fullmatch(r"[A-Za-z]+\.[A-Za-z]+", name)
                or name in seen or not tex.strip()):
            raise ValueError(f"invalid display registration {line!r}")
        seen.add(name)
        papers[current][name] = tex
    return papers


PAGES = registry(Path(__file__).with_suffix(".txt").read_text())


def statement(source, proof=None):
    """Translate one formula. A binder extends only to its closing parenthesis.

    Each registered display uses a single scalar domain. A numeral takes that
    domain even in a closed subexpression. Exponents are natural numbers.
    """
    parts = list(reversed(tokens(source)))
    words, names, scopes = [], set(), []
    domain = None
    if proof in ("Stop.gaps", "Stop.splitGap", "Stop.copy", "Stop.account"):
        domain = "Int"
        if parts and parts[0] == ".":
            parts.pop(0)
        if proof == "Stop.copy":
            names.update(("x", "y"))
            words.append("∀ x y : Int,")
        if proof == "Stop.account":
            names.update(("a", "b", "A_t", "B_t", "D", "d_t"))
            words.append("∀ a b A_t B_t : Int, let D := a-b; let d_t := A_t-B_t;")
    if proof == "NearScale.retreat":
        domain = "Nat"

    def take(pattern):
        if not parts or not re.fullmatch(pattern, parts[-1]):
            raise ValueError(f"expected {pattern} at {parts[-1:]}")
        return parts.pop()

    def variable():
        x = take("[a-zA-Z]")
        if parts and parts[-1] == "_":
            parts.pop()
            x += "_" + take("t")
        if x not in names:
            raise ValueError(f"unbound variable {x}")
        return x

    def numeral():
        if not domain:
            raise ValueError("no declared domain for numeral")
        return f"({take('[0-9]+')} : {domain})"

    def call(symbol):
        if symbol == r"\gcd":
            scalar, count, fmt = "Int", 2, "(Int.ofNat (Int.gcd {} {}))"
        else:
            take(r"\{")
            letter = take("[BRWC]")
            take(r"\}")
            if proof not in PREDICATES or PREDICATES[proof][0] != letter:
                raise ValueError(f"predicate {letter} not defined for {proof}")
            _, scalar, count, fmt = PREDICATES[proof]
        if scalar != domain:
            raise ValueError(f"expected {scalar} arguments to {symbol}")
        take(r"\(")
        args = []
        for i in range(count):
            if i:
                take(",")
            args.append(numeral() if proof == "NearScale.retreat" else variable())
        take(r"\)")
        return fmt.format(*args)

    start, factor = True, False
    while parts:
        t = parts[-1]
        if t in (r"\forall", r"\exists"):
            if not start:
                raise ValueError("put a nested quantifier in parentheses")
            parts.pop()
            bound = [take("[a-zA-Z]")]
            while parts and parts[-1] == ",":
                parts.pop()
                bound.append(take("[a-zA-Z]"))
            if names.intersection(bound) or len(bound) != len(set(bound)):
                raise ValueError("repeated binder")
            names.update(bound)
            take(r"\\in")
            take(r"\\mathbb")
            scalar = DOMAINS[take("[ZRN]")]
            if domain and domain != scalar:
                raise ValueError("mixed scalar domains")
            domain = scalar
            take(",")
            quantifier = "∀" if t == r"\forall" else "∃"
            words.append(f"{quantifier} {' '.join(bound)} : {domain},")
            continue
        start = False
        if t == ")":
            parts.pop()
            if not scopes:
                raise ValueError("unexpected closing parenthesis")
            names, domain = scopes.pop()
            words.append(")")
            factor = True
        elif t == "^":
            parts.pop()
            exponent = take("[0-9]")
            words.append(f"^ ({exponent} : Nat)")
        elif t in OPERATORS or t in ("+", "-", "=", "<", ">"):
            words.append(OPERATORS.get(t, t))
            parts.pop()
            factor = False
        elif t == "," and proof == "Stop.gaps":
            parts.pop()
            words.append("∧")
            factor = False
        else:
            if factor:
                if t.isdigit():
                    raise ValueError("write an explicit product before a numeral")
                words.append("*")
            factor = True
            if t == "(":
                parts.pop()
                scopes.append((names.copy(), domain))
                words.append("(")
                start, factor = True, False
            elif t in (r"\mathcal", r"\gcd"):
                words.append(call(parts.pop()))
            elif t == "|":
                parts.pop()
                words.append(f"(Dovetail.TwoReadings.magnitude {variable()})")
                take(r"\|")
            elif t.isdigit():
                words.append(numeral())
            else:
                words.append(variable())
    if scopes or not factor:
        raise ValueError("incomplete expression")
    return " ".join(words)


@dataclass(frozen=True)
class Location:
    page: int
    line: int
    tex: str


def visible(source):
    """Leave source line numbers intact while skipping comments and code fences."""
    source = re.sub(r"<!--(?! page -->).*?-->", lambda m: "\n"*m[0].count("\n"),
                    source, flags=re.S)
    fence = None
    lines = []
    for line in source.splitlines():
        marker = re.match(r"^ {0,3}(`{3,}|~{3,})", line)
        if fence:
            if re.fullmatch(r" {0,3}"+fence[0]+"{"+str(len(fence))+",} *", line):
                fence = None
            lines.append("")
        elif marker:
            fence = marker[1]
            lines.append("")
        else:
            lines.append(line)
    return "\n".join(lines)


BLOCK = re.compile(r"^ {0,3}\$\$ *\n(.+?)\n {0,3}\$\$ *$", re.M | re.S)


def locate(paper, source):
    """Require exactly one real display per registered expression in this paper."""
    wanted = {}
    for name, tex in PAGES[paper].items():
        key = tokens(tex)
        if key in wanted:
            raise ValueError(f"{name} duplicates {wanted[key]}")
        wanted[key] = name
    found = {}
    for block in BLOCK.finditer(source):
        name = wanted.get(tokens(block[1]))
        if name is None:
            continue
        line = source.count("\n", 0, block.start(1))+1
        page = source.count("<!-- page -->", 0, block.start(1))+1
        if name in found:
            raise ValueError(f"{paper}.md:{line}: duplicate {name} (also line {found[name].line})")
        found[name] = Location(page, line, block[1])
    missing = set(wanted.values()) - found.keys()
    if missing:
        raise ValueError("\n".join(
            f"{paper}.md: missing or changed display {name}. Expected {PAGES[paper][name]}"
            for name in sorted(missing)))
    return found


def friday(source):
    """Read the dated rows independently of the example's closing sentence."""
    lines = source.splitlines()
    rows = [tuple(c.strip() for c in line.strip().split("|")[1:-1])
            if line.strip().startswith("|") and line.strip().endswith("|") else ()
            for line in lines]
    header = ("Day", "Reports", "Additional evidence received that day")
    if rows.count(header) != 1:
        raise ValueError("expected one dated report table")
    start = rows.index(header)
    days = ("Monday", "Tuesday", "Wednesday", "Thursday", "Friday")
    pairs, evidence = [], {}
    end = start + 2 + len(days)
    if (len(rows) < end or len(rows[start+1]) != 3
            or not all(re.fullmatch(":?-+:?", c) for c in rows[start+1])
            or (end < len(rows) and rows[end])):
        raise ValueError("unexpected report table layout")
    for t, day in enumerate(days):
        row = rows[start+2+t]
        if len(row) != 3 or row[0] != day:
            raise ValueError(f"expected {day} report")
        _, pair, proof = row
        match = re.fullmatch(r"\$\(\s*([0-9]+)\s*,\s*([0-9]+)\s*\)\$", pair)
        if not match:
            raise ValueError(f"invalid {day} report")
        pairs.append(tuple(map(int, match.groups())))
        if t < 3:
            if proof:
                raise ValueError(f"unexpected {day} evidence")
        else:
            left = ("a", r"\le") if t == 3 else ("b", r"\ge")
            parts = tokens(proof)
            if (len(parts) != 5 or parts[0] != "$" or parts[-1] != "$"
                    or parts[1:3] != left or not re.fullmatch("[0-9]+", parts[3])):
                raise ValueError(f"invalid {day} evidence")
            value = int(parts[3])
            evidence[t] = (value, None) if t == 3 else (None, value)
    records = list(walk.date_pairs(pairs, evidence))
    if (pairs != [(2, 6)] + [(4, 4)]*4
            or [r[-1] for r in records] != [None]*4+[(1, 4)]):
        raise ValueError("expected Tuesday's pair first certified on Friday")
    a, b = pairs[-1]
    x, y = pairs[1]
    cap, floor = records[-1][2]
    goal = (f"∀ a b : Int, ({a} ≤ a ∧ b ≤ {b} ∧ a ≤ {cap} ∧ b ≥ {floor}) "
            f"→ (a = {x} ∧ b = {y})")
    return Location(source.count("<!-- page -->", 0, source.index(lines[start]))+1, start+1, goal)


def imports(paper):
    return tuple(dict.fromkeys(name.split(".")[0] for name in PAGES[paper]))


def preamble(paper):
    lines = ["import Client."+module for module in imports(paper)]
    lines.extend(["set_option autoImplicit false", ORDER])
    if "NearScale.retreat" in PAGES[paper]:
        # An altered index must be compared literally, without unfolding a large contest.
        lines.append("attribute [local irreducible] Client.Packet.check")
    return "\n".join(lines)+"\n"


def client(paper, source):
    text = visible(source)
    found = locate(paper, text)
    if paper == "when-may-i-stop":
        # Only the paragraph introducing the signed display supplies its definitions.
        prior = "\n".join(text.splitlines()[:found["Stop.account"].line-2])
        paragraph = prior.rstrip().rsplit("\n\n", 1)[-1]
        definitions = [tokens(t) for t in re.findall(r"\$([^$\n]+)\$", paragraph)]
        for definition in ("D=a-b", "d_t=A_t-B_t"):
            if tokens(definition) not in definitions:
                raise ValueError(f"missing signed difference {definition}")
        found["Stop.friday"] = friday(text)
    lines = []
    for proof, loc in found.items():
        ref = f"{paper}.md:{loc.line} p.{loc.page} {proof}"
        try:
            goal = loc.tex if proof == "Stop.friday" else statement(loc.tex, proof)
        except ValueError as exc:
            raise ValueError(f"{ref}: {exc}") from exc
        lines.extend([f"-- {ref}", f"example : {goal} := Client.{proof}"])
    return preamble(paper)+"\n".join(lines)+"\n"


def read(p):
    return (ROOT/"paper"/(p+".md")).read_text()


def verify(program):
    result = subprocess.run(["lake", "env", "lean", "--json", "--stdin"], cwd=ROOT,
                            text=True, input=program, stdout=subprocess.PIPE)
    if result.returncode:
        lines = program.splitlines()
        errors = []
        for line in result.stdout.splitlines():
            issue = json.loads(line)
            if issue["severity"] == "error":
                i = issue["pos"]["line"] - 1
                loc = lines[i-1][3:] if i > 0 and lines[i-1].startswith("-- ") else f"Lean line {i+1}"
                errors.append(f"{loc}: {issue['data']}")
        raise ValueError("\n".join(errors) or result.stdout or "Lean failed")


if __name__ == "__main__":
    cli = argparse.ArgumentParser(description=__doc__)
    mode = cli.add_mutually_exclusive_group()
    mode.add_argument("--show", choices=PAGES, help="print the obligations for just this manuscript")
    mode.add_argument("--paper", choices=PAGES, help="check one paper with its own imports")
    args = cli.parse_args()
    if args.show:
        print(client(args.show, read(args.show)), end="")
    else:
        targets = ([args.paper] if args.paper else PAGES)
        modules = [module for paper in targets for module in imports(paper)]
        subprocess.run(["lake", "build", *("Client."+m for m in modules)], cwd=ROOT, check=True)
        for title in targets:
            verify(client(title, read(title)))
            print("Checked", title)
