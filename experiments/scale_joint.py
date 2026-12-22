"""The three observations on one equation. See reports/scale/ for the translations."""
import argparse
import json

from comparison_check import check, check_scale
from comparison_search import search, search_scale
from machine import packet
from scale_rings import data, new_interval, radius, UNIT

COLUMNS = ["scale", "joined", "positive", "negative", "radius2", "area", "unseen"]
LO, HI, BASE = 1685016146742988, 1685016146743047, 10**15
PRICE = 10**270
# A direction in the closed inequalities on the nonzero branch.
# The last entry reserves a split in the unseen tail.
ZERO = [0, BASE, 0, (LO+HI)//2, (LO+HI)//2, 0, 5265*10**11, 2*BASE]


def table(sign, *, old=False, loan=None, minimum=True, use_sum=False):
    if sign not in (-1,1):
        raise ValueError("choose the sign of the proposed nonzero reading")
    box = data()[1] if old else new_interval()
    limit = -box[0] if sign == -1 else box[1]
    r2 = (radius(446) if old else radius(451,True))**2
    rows = [
        [UNIT, -limit, 0, 0, 0, 0, 0, 0],
        [1,0,-1,0,0,0,0,0], [-1,0,1,0,0,0,0,0],
        [sign,0,0,-1,1,0,0,0], [-sign,0,0,1,-1,0,0,0],
        [0,LO,0,-BASE,0,0,0,0], [0,-HI,0,BASE,0,0,0,0],
        [0,LO,0,0,-BASE,0,0,0], [0,-HI,0,0,BASE,0,0,0],
        [-1,0,0,0,0,4,0,0], [1,0,0,0,0,-5,0,0],
        [0,-r2.numerator,0,0,0,r2.denominator,0,0],
        [0,-527,0,0,0,0,1000,0],
        [0,2,0,0,0,0,0,-1], [0,-2,0,0,0,0,0,1],
    ]
    if minimum:
        rows.append([0,526,0,0,0,0,-1000,0])
    if loan is not None:
        if type(loan) is not int or loan <= 0:
            raise ValueError("positive integer required for the hypothetical comparison")
        rows.append([0,0,0,-loan,-loan,0,1,0] if use_sum else [-loan,0,0,0,0,0,1,0])
    return packet(COLUMNS, rows)


def dot(a,b):
    return sum(i*j for i,j in zip(a,b))


def tight_rows(problem, z):
    if len(z) != len(problem["columns"]) or z[0] != 0 or z[1] <= 0:
        raise ValueError("need zero magnitude and positive scale")
    active = []
    for i,r in enumerate(problem["rows"]):
        value = dot(r,z)
        if value > 0:
            raise ValueError(f"proposed direction violates row {i+1}")
        if value == 0:
            active.append(i)
    return active


def lift(problem, z, v):
    """The multiplier from ActiveRows.lift_active, followed by the ordinary verifier."""
    rows = problem["rows"]
    active = tight_rows(problem,z)
    check({**problem, "rows": [rows[i] for i in active]}, {"vector":v})
    k = max([0]+[dot(r,v) for r in rows])
    full = [a+k*b for a,b in zip(v,z)]
    proposal = {"base":{"vector":full}, "direction":{"vector":z[1:]}}
    check_scale(problem,proposal)
    return proposal


def witness(sign, problem):
    # The quartic 9 z²(z² ± r²) gives m = (9/2) times the scaled squared radius.
    return lift(problem, ZERO, [9,0,9,9 if sign>0 else 0,9 if sign<0 else 0,2,0,0])


def report():
    for sign in (1,-1):
        p = table(sign)
        rows = p["rows"]
        active = [i+1 for i in tight_rows(p,ZERO)]
        print("sign", sign, "tight rows (one-based)", active)
        print("combined", check_scale(p, witness(sign,p))["result"],
              "independent search", check_scale(p, search_scale(p))["result"])
        for name,opts in [
            ("old interval + loan",dict(old=True,loan=PRICE)),
            ("new interval + loan",dict(loan=PRICE)),
            ("ten times the allowance",dict(loan=10*PRICE)),
            ("remove height minimum",dict(loan=PRICE, minimum=False)),
            ("pay from the sum",dict(loan=PRICE,use_sum=True))]:
            q = table(sign,**opts)
            print(name, check(q,search(q))["result"],
                  "scale",check_scale(q,search_scale(q))["result"])
        # A manual nonnegative combination. Only the strip, minimum and loan enter.
        limit = -rows[0][1]
        weights = [526]+[0]*(len(rows)-2)+[limit,1000*limit]
        total = check(table(sign,loan=PRICE),{"weights":weights})["sum"]
        print("conditional sum on magnitude, units 1e270",total[0]//PRICE)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--sign", type=int, choices=(-1,1), default=1)
    parser.add_argument("--emit", choices=("table","witness"))
    opts = parser.parse_args()
    if opts.emit:
        p = table(opts.sign)
        print(json.dumps(p if opts.emit=="table" else witness(opts.sign,p)))
    else:
        report()
