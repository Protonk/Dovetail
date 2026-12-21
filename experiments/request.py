"""When did 47 learn that the reviews agree? Which Ten? §§11 and 13.

    python3 -B experiments/request.py
    python3 -B experiments/request.py --start 0
    python3 -B experiments/request.py --start 6 --turn T
    python3 -B experiments/request.py --signed --start 4

Use the two signed comparisons through 4. An invitation selects the author
of the old entry. The walk reader sees only that entry and three marks.
"""
import argparse
from collections import defaultdict
from functools import lru_cache
from itertools import product

import anonymous
from anonymous import D, W
import old_reviews as old
import one_pair
from twist_directions import N, cubic, dot, rows, w as curve

AB = tuple(old.reviews(w) for w in W)
PLAYS = tuple((w, turn, *old.book(w, turn)) for w, turn in product(W, "RT"))
SENDERS = (47, 233)


def displacement(p):
    """Reduce the §11 rational points and read 2(T-K) at level 4."""
    group = anonymous.cycle(p)
    n = len(group)

    def index(i):
        x, y, e = one_pair.twist_point(D, i, one_pair.SLOPES[D][i])
        return group.index((x * pow(e, -2, p) % p, y * pow(e, -3, p) % p))

    move = 2 * (index(9) - index(8)) % n
    return group[move], group[move * (n // 4) % n]


def requests():
    """At 233 compare with X or X+j(P1) according to the private message A.

    Run both possible local marks of the reference. Equality of the
    temporary comparison means '47 writes'. Keep the original B intact.
    """
    p = 233
    group = anonymous.cycle(p)
    n = len(group)
    delta = group.index(displacement(p)[1])
    for ref in anonymous.local(p, 4).points:
        i = group.index(ref)
        yield tuple((i + a*delta) % n == (i + b*(n//2)) % n for a, b in AB)


def view(w, order, after):
    """47 sees A, what they have sent, and the contents opened up to now.
    Both opening orders are allowed on every start.
    """
    a, b = AB[w]
    if order not in ("request", "review"):
        raise ValueError("Open the request or the review first.")
    return a, b if order == "review" else None, (a == b) if after else None


def consistent(w, order, after=False):
    return tuple(z for z in W if view(z, order, after) == view(w, order, after))


def status(starts):
    if not starts:
        raise ValueError("Inconsistent record")
    possible = {AB[z][0] == AB[z][1] for z in starts}
    if len(possible) == 2:
        return "either"
    return "agree" if True in possible else "differ"


def public(w, turn, rule):
    a, b = AB[w]
    return (a if (rule >> w) & 1 else b), a, *old.book(w, turn)


def show(w, turn):
    a, b = AB[w]
    rule = anonymous.truth(lambda z: AB[z][0] == AB[z][1])
    print(f"Actual start {w}, 47 sees {a}, 233 sees {b}.")
    reply = "233 asks 47 to write." if a == b else '233 replies "I write."'
    print(f"47 sends {a} privately.", reply)
    print("Open first    47's view       possible starts             comparisons")
    for order, after in product(("request", "review"), (False, True)):
        starts = consistent(w, order, after)
        when = "after" if after else "before"
        print(f"{order:13} {when:6} request  {str(starts):27} {status(starts)}")
    entry, later, s, r = public(w, turn, rule)
    print("Reader sees m,A,s,r:", entry, later, s, r)
    print("Return:", "RT"[entry ^ later ^ s ^ r])


def succeeds(rule, named=False):
    """Rule bit w is one if 47 writes on start w. Check all actual returns."""
    calls = {}
    for w, turn, s, r in PLAYS:
        choose = (rule >> w) & 1
        a, b = AB[w]
        entry = a if choose else b
        key = entry, a, s, r, choose if named else None
        if calls.setdefault(key, turn) != turn:
            return False
    return True


@lru_cache(None)
def rules(named=False):
    return frozenset(rule for rule in range(1 << 16) if succeeds(rule, named))


def visible(rule, read):
    """Could a chooser using only read implement this rule?"""
    seen = {}
    for w in W:
        choose = (rule >> w) & 1
        if seen.setdefault(read(w), choose) != choose:
            return False
    return True


def outcomes(rule):
    """What can 47 conclude on being asked, knowing only A beforehand?"""
    groups = defaultdict(list)
    for w in W:
        if (rule >> w) & 1:
            groups[AB[w][0]].append(w)
    return {status(rows) for rows in groups.values()}


def exchanges():
    """All maps from A to one bit, then (message,B) to a choice.
    Include rules differing on unreachable inputs.
    """
    for message, respond in product(range(4), range(16)):
        def choose(w):
            a, b = AB[w]
            symbol = (message >> a) & 1
            return (respond >> (2*symbol+b)) & 1
        rule = anonymous.truth(choose)
        if rule in rules() and rule:
            yield message, respond, rule


def linear_requests():
    """Try each linear comparison, asking 47 on one of its values."""
    for mask, value in product(W, (0, 1)):
        rule = anonymous.truth(lambda w: dot(mask, w) == value)
        if rule and rule in rules(True):
            yield mask, value, outcomes(rule)


def places(mask, limit):
    """Good odd primes with just one root and the given row, through the first
    at which the comparison survives through 4. Count directly by abscissa.
    """
    for p in range(3, limit+1, 2):
        if N*D % p and curve.prime(p) and len(rows(p)) == 1 and rows(p)[0][1] == mask:
            squares = defaultdict(int)
            for y in range(p):
                squares[y*y % p] += 1
            n = 1 + sum(squares[cubic(x,D) % p] for x in range(p))
            yield p, rows(p)[0][0], n
            if n % 4 == 0:
                return


def signed(w):
    """Reconstruct 47's information at the instruction and at the opening."""
    for mask, value, result in linear_requests():
        bits = "".join(str(dot(mask, i)) for i in (1, 2, 4, 8))
        print(bits, "ask 47 on", value, ":", ", ".join(sorted(result)))
    print("0101 with one root (prime, root, order):", list(places(10, 1321)))
    for p in (1321, 809):
        group = anonymous.cycle(p)
        k = len(group) // 4
        marks = [group[k*i] for i in range(old.bit(p, 13), 4, 2)]
        print(f"{p}: multiply by {k}, possible marks {marks}")
        a, d = AB[w][0], old.bit(p,w)
        s = old.book(w, "R")[0]  # opening precedes the instruction on return
        print(f"Start {w}, A={a}. Reviewer {47 if d == 0 else 233} writes.")
        at_request = tuple(z for z in W if AB[z][0] == a and old.bit(p,z) == d)
        at_opening = tuple(z for z in at_request if old.book(z, "R")[0] == s)
        print("47 sees the instruction", at_request, status(at_request))
        print(f"47 also sees s={s}", at_opening, status(at_opening))


def audit():
    for p in SENDERS:
        point, mark = displacement(p)
        print(f"{p}: 2(T-K) reduces to {point}, contribution through 4 {mark}")
    checks = tuple(requests())
    print("Temporary reference. Writer from both reference marks at 233.")
    for w, (a,b) in enumerate(AB):
        print(f"{w:2}   A={a} B={b}  ", *(47 if check[w] else 233 for check in checks))

    views = [("no input", lambda w: ()), ("47 alone", lambda w: AB[w][0]),
             ("233 alone", lambda w: AB[w][1]), ("13 alone", lambda w: old.bit(13,w)),
             ("both", lambda w: AB[w]), ("start", lambda w: w)]
    print("Chooser sees    anonymous  can ask 47    signed  can ask 47")
    for name, read in views:
        numbers = []
        for named in (False, True):
            fits = [r for r in rules(named) if visible(r, read)]
            numbers.extend([len(fits), len(fits) - 1])  # exclude always asking 233
        print(f"{name:14}", " ".join(f"{n:10}" for n in numbers))
    for named in (False, True):
        findings = [outcomes(r) for r in rules(named)]
        print("Signed" if named else "Anonymous",
              "rules with at least one invitation on which 47 can conclude")
        for state in ("agree", "differ", "either"):
            print("  ", state, sum(state in t for t in findings))
    paths = list(exchanges())
    print("One-bit exchanges with a guarantee and a request to 47:", len(paths), "of 64")
    print("Distinct writer rules:", len({t[2] for t in paths}))
    print("Possible messages on A=0,1:", sorted({(m & 1, m >> 1) for m, _, _ in paths}))
    show(0, "R")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__,
                                     formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("--start", type=int, choices=W)
    parser.add_argument("--turn", choices=("R", "T"))
    parser.add_argument("--signed", action="store_true",
                        help="Let the chooser use one comparison and reveal the writer.")
    args = parser.parse_args()
    if args.signed:
        if args.turn:
            parser.error("The signed trial stops before the return.")
        signed(args.start or 0)
    elif args.start is None:
        if args.turn:
            parser.error("Give a start with the return instruction.")
        audit()
    else:
        show(args.start, args.turn or "R")
