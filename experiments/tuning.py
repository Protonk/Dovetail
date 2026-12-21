"""Change the walked points, keep the decimal instrument on 234446.a1.

The player knows the movements. The reader takes a labelled strip of
comparisons, never a height, an abscissa or the hidden transport as input.
"""
from argparse import ArgumentParser
from fractions import Fraction as F
from functools import lru_cache
import json
import sys

import gram_height as gh
from anchors import gap
from one_height import coefficients, inputs
from other_end import TWELVE
from three_visits import D, add, scale
from transport import ACTIONS, R, U


W = add(U, scale(133, R))
UPPER = max(sum(map(abs, row)) for row in (gh.NUM, gh.DEN))
# Error in a difference of digit counts scaled by log(10), in natural units.
ERROR = gh.log_positive(gh.C * UPPER * 1000).scale(F(1, 3))


def weights(point):
    """g(point) = [H(point+D) - H(point-D)] / 2, in the six heights."""
    plus = coefficients(add(point, D))
    minus = coefficients(add(point, scale(-1, D)))
    return tuple(F(a-b, 2) for a, b in zip(plus, minus))


def linear(point, stage):
    return sum((h.scale(w) for h, w in zip(inputs(stage), weights(point))),
               gh.Interval(F(0), F(0)))


@lru_cache(None)
def calibration(copies):
    """Recompute the inequalities before predicting any comparison."""
    if copies not in (1, 8):
        raise ValueError("use one or eight copies")
    stage = 8 if copies == 1 else 9
    c = linear(R, stage)
    p = linear(W if copies == 1 else add(scale(8, W), scale(-1, R)), stage)
    if c.lo/4 - max(abs(p.lo), abs(p.hi)) <= ERROR.hi:
        raise ArithmeticError("unresolved adjacent comparisons")
    if copies == 1 and p.lo <= ERROR.hi:
        raise ArithmeticError("unresolved comparison across the minimum")
    return stage, c, p


def compare(n, epsilon, eta, copies, i, j, *, step=1):
    """Compare visits i and j on copies*X - step*j*R, X = nR + kU.

    Use the chord of the actual height parabola. No lookup of the predicted
    turn. For arbitrary comparisons a gap too small to certify is unknown.
    """
    if epsilon not in (0, 1) or eta not in (0, 1):
        raise ValueError("the two movements must be bits")
    stage, _, _ = calibration(copies)
    x = add(scale(n, R), scale(eta-2*epsilon, U))
    # 4(H_j-H_i) = step*(j-i)*g(step*(i+j)R - 2*copies*X).
    argument = add(scale(step*(i+j), R), scale(-2*copies, x))
    if i == j or not step or not any(argument):
        return "equal"  # Same point or negatives, hence the same abscissa.
    delta = linear(argument, stage).scale(F(step*(j-i), 4))
    if delta.lo > ERROR.hi:
        return "up"
    if delta.hi < -ERROR.hi:
        return "down"
    return "unknown"


def find_turn(change):
    """First upward edge, assuming all edges before it go down and all
    others go up. A one-sided infinite record need never terminate.
    """
    def up(j):
        answer = change(j)
        if answer not in ("up", "down"):
            raise ValueError(f"unresolved edge {j}")
        return answer == "up"

    if up(0):
        lo, hi = -1, 0
        while up(lo):
            hi, lo = lo, 2*lo
    else:
        lo, hi = 0, 1
        while not up(hi):
            lo, hi = hi, 2*hi
    while hi-lo > 1:
        mid = (hi+lo)//2
        if up(mid):
            hi = mid
        else:
            lo = mid
    return hi


def play(n, epsilon, eta, copies, start, stop, *, phase=False):
    """Public data. Stop is the last visit, so there are stop-start changes."""
    if start >= stop:
        raise ValueError("need two or more visits in increasing order")
    if phase and copies != 8:
        raise ValueError("the four-beat phase uses eight copies")
    changes = [compare(n, epsilon, eta, copies, j, j+1)
               for j in range(start, stop)]
    if any(s not in ("up", "down") for s in changes):
        raise ArithmeticError("unresolved adjacent comparison")
    if phase:
        return {"copies": copies, "phase": start % 4, "changes": changes}
    # Keep a possibly large label lossless in JSON readers.
    return {"copies": copies, "start": str(start), "changes": changes}


def hear(strip, *, residue_one=False, across=None):
    """Use only adjacent comparisons and, optionally, the §29 disclosures.

    'across' compares the right neighbour to the left one. 'residue_one'
    is the extra promise n = 1 mod 3. Neither is needed for eight copies.
    """
    if not isinstance(strip, dict) or set(strip) not in (
            {"copies", "start", "changes"}, {"copies", "phase", "changes"}):
        raise ValueError("expected copies, changes and exactly one of start or phase")
    copies, changes = strip["copies"], strip["changes"]
    if type(copies) is not int or copies not in (1, 8):
        raise ValueError("use one or eight copies")
    phased = "phase" in strip
    if phased:
        start = strip["phase"]
        if copies != 8 or type(start) is not int or not 0 <= start < 4:
            raise ValueError("phase must be 0, 1, 2 or 3 on an eight-copy walk")
    else:
        label = strip["start"]
        if not isinstance(label, str) or str(int(label)) != label:
            raise ValueError("start must be a signed decimal integer string")
        start = int(label)
    if not isinstance(changes, list) or not changes or any(
            x not in ("up", "down") for x in changes):
        raise ValueError("expected a nonempty strip of up and down comparisons")
    if across not in (None, "up", "down", "equal"):
        raise ValueError("invalid comparison across the minimum")
    if copies == 8 and (across is not None or residue_one):
        raise ValueError("the additional disclosures apply to the single copy walk")
    down = changes.count("down")
    if changes != ["down"]*down + ["up"]*(len(changes)-down):
        return {"status": "conflict"}
    if down == 0 or down == len(changes):
        return {"status": "open", "extend": "left" if down == 0 else "right"}
    turn = start + down
    if copies == 8:
        period = 4 if phased else 8
        codes = [k for k in ACTIONS if (turn-k) % period == 0]
    else:
        codes = [k for k in ACTIONS
                 if (not residue_one or (turn+133*k) % 3 == 1)
                 and (not k or across is None or across == ("up" if k < 0 else "down"))]
    if not codes:
        return {"status": "conflict"}
    location = {"turn_phase": turn % 4} if phased else {"turn": str(turn)}
    return {"status": "settled" if len(codes) == 1 else "ambiguous",
            **location, "choices": [list(ACTIONS[k]) for k in codes]}


def contrast(table):
    (a, b), (c, d) = table
    return a-b-c+d


def reversal(x, r, rows=(0, 0), columns=(0, 0), site=lambda t: 0, interaction=0):
    """Read the fifth gap of the signed impulses 12p at each of four visits."""
    def entry(i, j):
        sign = 1 if i == j else -1
        t = x+sign*r
        return gap(TWELVE, t) + rows[i] + columns[j] + site(t) + sign*interaction
    return [[entry(i, j) for j in range(2)] for i in range(2)]


def signal():
    """Exact rational controls, including separate error mechanisms."""
    for x, r in ((0, 1), (1, 1), (2, 1), (1, 2)):
        for name, params in (("exact", {}), ("offsets", dict(rows=(3, -5), columns=(7, -2))),
                             ("common", dict(interaction=2)), ("site", dict(site=lambda t: t*t))):
            table = reversal(x, r, **params)
            yield dict(centre=x, radius=r, kind=name, table=table, contrast=contrast(table))
    half = F(1, 2)
    for x in (0, half, 1):
        for name, error in (("exact", 0), ("opposed", 3)):
            table = reversal(x, half, site=lambda t: error if t < x else -error)
            yield dict(centre=x, radius=half, kind=name, table=table, contrast=contrast(table))


def public_signal():
    """Represent every rational in the JSON as an integer or fraction string."""
    for row in signal():
        yield dict(kind=row["kind"], centre=str(row["centre"]), radius=str(row["radius"]),
                   table=[[str(x) for x in pair] for pair in row["table"]],
                   contrast=str(row["contrast"]))


def bounds():
    print("C, quartic norm", gh.C, UPPER)
    print("error in 10^-8", *ERROR.units(8))
    for copies in (1, 8):
        stage, c, p = calibration(copies)
        print("doublings", stage, "c in millionths", *c.units(6),
              "v" if copies == 1 else "8v-c", *p.units(6))


def demo():
    for n, eps, eta in ((-133, 1, 1), (-266, 1, 0), (0, 0, 0), (133, 0, 1)):
        for copies in (1, 8):
            strip = play(n, eps, eta, copies, -3, 2)
            print("n", n, "copies", copies, "from -3", *strip["changes"], hear(strip))


def main():
    parser = ArgumentParser(description=__doc__)
    sub = parser.add_subparsers(dest="command", required=True)
    for name in ("demo", "bounds", "signal"):
        sub.add_parser(name)
    sender = sub.add_parser("play", help="publish adjacent comparisons as JSON")
    sender.add_argument("n", type=int)
    sender.add_argument("epsilon", type=int, choices=(0, 1))
    sender.add_argument("eta", type=int, choices=(0, 1))
    sender.add_argument("--copies", type=int, choices=(1, 8), default=8)
    sender.add_argument("--start", type=int, default=-3)
    sender.add_argument("--stop", type=int, default=2)
    sender.add_argument("--phase", action="store_true",
                        help="give the start modulo four only (eight copies)")
    reader = sub.add_parser("read", help="read only the public JSON from standard input")
    reader.add_argument("--residue-one", action="store_true")
    reader.add_argument("--across", choices=("up", "down", "equal"))
    args = parser.parse_args()
    try:
        if args.command == "demo":
            demo()
        elif args.command == "bounds":
            bounds()
        elif args.command == "signal":
            print(json.dumps(list(public_signal())))
        elif args.command == "play":
            print(json.dumps(play(args.n, args.epsilon, args.eta, args.copies,
                                  args.start, args.stop, phase=args.phase)))
        else:
            print(json.dumps(hear(json.load(sys.stdin), residue_one=args.residue_one,
                                  across=args.across)))
    except ValueError as error:
        parser.error(str(error))


if __name__ == "__main__":
    main()
