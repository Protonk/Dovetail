"""Run after lake build Client. Compare the definitions, separately from proofs."""
from fractions import Fraction as F
from math import factorial
from pathlib import Path
from subprocess import PIPE, run

import cut_prices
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


def main():
    want = [entry for m in DEGREES for entry in expected(m)]
    got = list(rows())
    if len(want) != len(got):
        raise ValueError("wrong number of cuts")
    for x, y in zip(want, got):
        if x != y:
            raise ValueError(f"discrepancy at half-degree {x[0]}, cut {x[1]}")
    print(f"Matched four rows at {len(got)} cuts across {len(DEGREES)} grids.")


if __name__ == '__main__':
    main()
