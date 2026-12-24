"""Run after lake build Client. Compare the definitions, separately from proofs."""
from fractions import Fraction as F
from math import factorial
from pathlib import Path
from subprocess import PIPE, run

import cut_prices
from exact_string import pin, reaches
from near import charges
from near_packet import G, pair, radii, value
from point_value import centre

ROOT = Path(__file__).resolve().parents[1]
DEGREES = (*range(1, 13), 63, 64, 139, 140)

PROGRAM = """import Client.Runge
import Client.Packet
open Client
def display (a : Rat) := toString a.num ++ "/" ++ toString a.den
#eval show IO Unit from do
  for n in [DEGREES] do
    let a := Packet.bills n true
    let b := Packet.bills n false
    for i in List.range (n+1) do
      let runge := display (Runge.score n i)
      let square := display (Runge.quadratic n i)
      IO.println s!"{n} {i} {runge} {square} {a[i]!} {b[i]!}"
"""


def rows():
    code = PROGRAM.replace("DEGREES", ", ".join(map(str, DEGREES)))
    out = run(["lake", "env", "lean", "--stdin"], input=code, text=True, cwd=ROOT,
              check=True, stdout=PIPE).stdout
    for line in out.splitlines():
        m, j, runge, square, a, b = line.split()
        yield int(m), int(j), F(runge), F(square), int(a), int(b)


def expected(m):
    xs = radii(m)
    raw, ledger, _ = cut_prices.ledger(m)
    square = charges(raw, xs, lambda x: 1-x*x)
    f = pair(2, 5, F(1, 32))[0]
    scale = (-1)**(m+1)*centre(2*m)*factorial(2*m)*2**(2*m)*288*(2*m)**22
    a, b = (charges(raw, xs, lambda x: value(poly, x*x)) for poly in (f, G))
    for key in raw:
        yield (m, m if key == 'P' else key, m*m*abs(ledger[key])/25,
               m*m*abs(square[key]), scale*a[key], scale*b[key])


def decisions(want):
    """Exercise the actual predicates on positive and negative calls."""
    def strict(values, index):
        return 0 <= index < len(values) and all(
            abs(value) < abs(values[index]) for i, value in enumerate(values) if i != index)

    lean = ["import Client.Packet", "import Client.ExactString", "open Client"]
    answers = []
    for m in (11, 12, 63, 64):
        rows = [row for row in want if row[0] == m]
        a, b = ([row[column] for row in rows] for column in (4, 5))
        j, k = (max(range(len(xs)), key=lambda i: abs(xs[i])) for xs in (a, b))
        for x, y in ((j, k), (j, 0), (0, k), (j, 9 if k != 9 else 8), (m+1, k), (j, m+1)):
            expected = (len(a) == len(b) == m+1 and sum(a) == sum(b) == 0
                        and strict(a, x) and strict(b, y))
            lean.append(f"#eval Packet.check {m} {x} {y}")
            answers.append(str(expected).lower())
    for m, j in ((127, 1), (128, 1), (129, 1), (384, 3), (3266, 69), (3267, 70)):
        lean.append(f"#eval 2*ExactString.station {m} {j}")
        answers.append(str(pin(m, j)))
    for n, m, s in ((3, 2, 8), (3, 2, 9), (3, 2, 10), (8, 2, 10), (9, 12, 9), (8, 2, 20)):
        lean.append(f"#eval ExactString.scan {n} ({s*s-64}/{(6*m)**2}:Rat)")
        answers.append(str(reaches(n, m, s)).lower())
    out = run(["lake", "env", "lean", "--stdin"], input="\n".join(lean), text=True,
              cwd=ROOT, check=True, stdout=PIPE).stdout.splitlines()
    if len(out) != len(answers):
        raise ValueError("wrong number of predicate checks")
    for call, result, answer in zip(lean[3:], out, answers):
        if result != answer:
            raise ValueError(f"{call} gave {result}, expected {answer}")
    print(f"Matched {len(answers)} packet, pin and string decisions.")


def main():
    want = [entry for m in DEGREES for entry in expected(m)]
    got = list(rows())
    if len(want) != len(got):
        raise ValueError("wrong number of cuts")
    for x, y in zip(want, got):
        if x != y:
            raise ValueError(f"discrepancy at half-degree {x[0]}, cut {x[1]}")
    print(f"Matched four rows at {len(got)} cuts across {len(DEGREES)} grids.")
    decisions(want)


if __name__ == '__main__':
    main()
