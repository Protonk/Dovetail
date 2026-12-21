"""Recover two chosen movements from a transported pair of height gaps."""
from argparse import ArgumentParser, ArgumentTypeError
from fractions import Fraction as F
from functools import lru_cache
from itertools import combinations, count
from math import ceil, floor

from gram_height import Interval, chord_x
from one_height import full_height, ruler
from three_visits import D, S, add, scale
from which_ten import P

U = scale(84, S)
R = (0, -3, 1, 0)
M0 = (1, 1, 0, 5)
ACTIONS = {eta - 2*eps: (eps, eta)
           for eps in (0, 1) for eta in (0, 1)}


@lru_cache(maxsize=None)
def calibration(stage):
    _, u, c = ruler(stage, start=U)
    return u, c


def absolute(box):
    low = 0 if box.lo <= 0 <= box.hi else min(abs(box.lo), abs(box.hi))
    return Interval(low, max(abs(box.lo), abs(box.hi)))


def residual(gap_a, gap_b, unsigned=False):
    result = gap_b - gap_a.scale(2)
    return absolute(result) if unsigned else result


def from_heights(boxes, unsigned=False):
    """Heights labelled A−D, A+D, B−D, B+D at the final departures."""
    g_a = (boxes[1] - boxes[0]).scale(F(1, 2))
    g_b = (boxes[3] - boxes[2]).scale(F(1, 2))
    return residual(g_a, g_b, unsigned)


def possible_integer(box, residue):
    low, high = ceil(box.lo), floor(box.hi)
    if residue is None:
        return low <= high
    a, mod = residue
    return low + (a-low) % mod <= high


def candidates(report, stage, unsigned=False, residue=None):
    """Overapproximate all permitted integer transports at this stage."""
    u, c = calibration(stage)
    if c.lo <= 0:
        return list(ACTIONS.values())
    readings = (report, report.scale(-1)) if unsigned else (report,)
    return [action for k, action in ACTIONS.items()
            if any(possible_integer((box-u.scale(k)).over(c), residue)
                   for box in readings)]


def decode(report, unsigned=False, residue=None, last=None):
    """Refine to one action under the stated promises, or use a cutoff."""
    if report.hi-report.lo > 10:
        raise ValueError("use a diagnostic interval of width at most ten")
    if unsigned and report.lo < 0:
        raise ValueError("absolute diagnostic must be nonnegative")
    if residue is not None and residue[1] <= 0:
        raise ValueError("positive residue modulus required")
    if last is None and unsigned:
        if residue is None or 2*residue[0] % residue[1] == 0:
            raise ValueError("unbounded absolute decoding needs a non-self-opposite residue")
    if last is not None and last < 8:
        raise ValueError("use stage eight or later")
    stages = count(8) if last is None else range(8, last+1)
    possible = list(ACTIONS.values())
    for stage in stages:
        current = candidates(report, stage, unsigned, residue)
        possible = [action for action in possible if action in current]
        if len(possible) <= 1:
            return stage, possible
    return stage, possible


@lru_cache(maxsize=None)
def author_inputs(stage):
    xs = [x for x, _ in P] + [chord_x(p, q) for p, q in combinations(P, 2)]
    return tuple(full_height(x, stage) for x in xs)


def coefficients(vector):
    return tuple(vector[i]*(2*vector[i]-sum(vector)) for i in range(4)) + tuple(
        vector[i]*vector[j] for i, j in combinations(range(4), 2))


def signed_gap(vector, stage):
    lower = coefficients(add(vector, scale(-1, D)))
    upper = coefficients(add(vector, D))
    return sum((h.scale(F(y-x, 2)) for h, x, y in zip(author_inputs(stage), lower, upper)),
               Interval(F(0), F(0)))


def author(n, eps, eta, *, unsigned=False, A=M0):
    """Construct B=2A+nR, so the arithmetic transport is exact."""
    origin_b = add(scale(2, A), scale(n, R))
    final_a = add(A, scale(eps, U))
    final_b = add(origin_b, scale(eta, U))
    for stage in count(8):
        first = signed_gap(final_a, stage)
        second = signed_gap(final_b, stage)
        box = residual(first, second, unsigned)
        if box.hi-box.lo <= 9:
            return stage, first, second, box


def run():
    u, c = calibration(8)
    v = u + c.scale(133)
    assert v.lo > 10 and (c-v.scale(6)).lo > 0
    print("stage 8 u,c,u+133c in millionths", u.units(6), c.units(6), v.units(6))
    for action in ACTIONS.values():
        _, _, _, box = author(280, *action, unsigned=True)
        stage, found = decode(box, True, (280, 420))
        assert found == [action]
        print("author n=280, actions", action, "absolute residual", box.units(6),
              "decoded", found, "at stage", stage)


def show(stage, actions):
    if not actions:
        print("no compatible action through stage", stage)
    elif len(actions) == 1:
        print("actions under the transport and reading promises", *actions[0], "stage", stage)
    else:
        print("unresolved through stage", stage, actions)


def rational_input(value):
    try:
        return F(value)
    except (ValueError, ZeroDivisionError) as error:
        raise ArgumentTypeError("expected a rational number with a nonzero denominator") from error


def main():
    parser = ArgumentParser(description=__doc__)
    mode = parser.add_mutually_exclusive_group()
    mode.add_argument("--between", nargs=2, type=rational_input, metavar=("LO", "HI"),
                      help="reader's signed or absolute diagnostic interval")
    mode.add_argument("--heights", nargs=8, type=rational_input,
                      help="four interval endpoint pairs in order A−D,A+D,B−D,B+D")
    mode.add_argument("--author", nargs=3, type=int, metavar=("N", "EPS", "ETA"),
                      help="construct a genuine arrival pair before decoding")
    parser.add_argument("--rival-start", action="store_true", help="author starts from M0−U instead of M0")
    parser.add_argument("--absolute", action="store_true", help="lose the common sign of the diagnostic")
    parser.add_argument("--residue", nargs=2, type=int, metavar=("A", "MODULUS"),
                        help="promise hidden n is A modulo MODULUS")
    parser.add_argument("--last", type=int, default=12, help="last refinement stage")
    parser.add_argument("--promised", action="store_true", help="true transport and interval; refine to uniqueness")
    args = parser.parse_args()
    if args.residue is not None and args.residue[1] <= 0:
        parser.error("positive residue modulus required")
    if args.rival_start and args.author is None:
        parser.error("--rival-start requires --author")
    if args.last < 8:
        parser.error("use stage eight or later")
    if args.promised and args.absolute and (args.residue is None
            or 2*args.residue[0] % args.residue[1] == 0):
        parser.error("unbounded absolute decoding needs a non-self-opposite residue")
    if args.between is None and args.heights is None and args.author is None:
        run()
        return
    if args.between is not None:
        if args.between[1] < args.between[0]:
            parser.error("reversed diagnostic endpoints")
        box = Interval(*args.between)
    elif args.heights is not None:
        if any(args.heights[i+1] < args.heights[i] for i in range(0, 8, 2)):
            parser.error("reversed height endpoints")
        boxes = [Interval(*args.heights[i:i+2]) for i in range(0, 8, 2)]
        box = from_heights(boxes, args.absolute)
    else:
        n, eps, eta = args.author
        if (eps, eta) not in ACTIONS.values():
            parser.error("EPS and ETA must be zero or one")
        if args.residue is not None and (n-args.residue[0]) % args.residue[1] != 0:
            parser.error("author's hidden integer violates the chosen residue")
        start = add(M0, scale(-1, U)) if args.rival_start else M0
        stage, first, second, box = author(n, eps, eta, unsigned=args.absolute, A=start)
        print("author supplied gaps in millionths", first.units(6), second.units(6))
    print("reader diagnostic in millionths", box.units(6))
    try:
        stage, actions = decode(box, args.absolute, args.residue,
                                None if args.promised else args.last)
    except ValueError as error:
        parser.error(str(error))
    show(stage, actions)


if __name__ == "__main__":
    main()
