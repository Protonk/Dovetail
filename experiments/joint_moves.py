"""Which Ten? §13. Can the reviewers forget how they moved?

Run without arguments for the audit. To try a card, name the allowed
pairs of shifts and the published marks in order 47, 233, 263, 1321.

    python3 -B experiments/joint_moves.py --allow 0,0 1,1 --marks 0000
    python3 -B experiments/joint_moves.py --allow 0,0 1,0 --marks 0000 --play
    python3 -B experiments/joint_moves.py --pass-review --marks 000

Each answer comes with a possible original start, shifts and return.
"""
import argparse
from collections import Counter, defaultdict
from dataclasses import dataclass
from itertools import product

import hints
import old_reviews as old
import which_square as sq

W = tuple(sorted(hints.START))
PAIRS = tuple(product(W, repeat=2))


@dataclass(frozen=True)
class Account:
    start: int
    shifts: tuple
    decision: str


def publications(allowed, past=""):
    """Keep every witness. Use class operations, with no decoding formula.

    Key = (earlier openings, four current marks). Only the old reviews
    refer to the original start. The earlier decisions are common knowledge.
    """
    if set(past) - set("RT"):
        raise ValueError("Use R and T for earlier returns.")
    pairs = sorted(set(allowed))
    if not pairs or any(pair not in PAIRS for pair in pairs):
        raise ValueError("Give one or more pairs of offsets in 0..15.")
    records = defaultdict(list)
    for w in W:
        z = hints.START[w]
        earlier = []
        for turn in past:
            middle, z = hints.crossing(z, turn)
            earlier.append(sq.mark(middle, 263))
        for turn in "RT":
            middle, end = hints.crossing(z, turn)
            last = (sq.mark(middle, 263), sq.mark(end, 1321))
            for pair in pairs:
                marks = old.reviews(w, *pair) + last
                records[tuple(earlier), marks].append(Account(w, pair, turn))
    return dict(records)


def passed(past=""):
    """47 sends its comparison to 233. Retain only the last three bits."""
    records = defaultdict(list)
    for (earlier, card), rows in publications([(0, 0), (0, 1)], past).items():
        for account in rows:
            if account.shifts[1] == card[0]:
                records[earlier, card[1:]].append(account)
    return dict(records)


def verdicts(records):
    return {card: "".join(sorted({a.decision for a in accounts}))
            for card, accounts in records.items()}


def components(directions=(1, 8)):
    """Walk the four corners, then join squares by the permitted moves."""
    squares = {w: sq.square(sq.X, sq.Y, hints.START[w]) for w in W}
    label = {orbit: min(w for w in W if squares[w] == orbit)
             for orbit in squares.values()}
    unseen = set(label.values())
    while unseen:
        stack = [min(unseen)]
        group = []
        while stack:
            w = stack.pop()
            if w in unseen:
                group.append(w)
                unseen.remove(w)
                stack.extend(label[squares[w ^ p]] for p in directions)
        yield tuple(sorted(group))


def alternating(x, y):
    """Separate control in the ordered basis e1, f1, e2, f2."""
    return sum(((x >> i) & 1) * ((y >> (i ^ 1)) & 1)
               for i in range(4)) % 2


def audit():
    sizes, codes = Counter(), Counter()
    for pair in PAIRS:
        records = publications([pair])
        sizes.update((len(rows), len({a.decision for a in rows}))
                     for rows in records.values())
        codes[tuple(sorted(verdicts(records).items()))] += 1
    print("Pairs of shifts:", len(PAIRS))
    print("(accounts, decisions) per pair and card:", dict(sizes))
    print("Pairs per distinct table of decisions:", sorted(codes.values()))
    print("Allowed shifts                R only  T only    both")
    for name, allowed in (
        ("stay or both add 1", [(0, 0), (1, 1)]),
        ("stay or 47 adds 1", [(0, 0), (1, 0)]),
        ("stay or 233 adds 1", [(0, 0), (0, 1)]),
        ("stay or both negate", [(0, 0), (13, 13)]),
        ("independent unchanged bits", [(u, v) for u, v in PAIRS
                                        if old.reviews(0, u, v) == (0, 0)]),
        ("match the first change", [(u, v) for u, v in PAIRS
                                    if len(set(old.reviews(0, u, v))) == 1]),
        ("any pair", PAIRS),
    ):
        counts = Counter(verdicts(publications(allowed)).values())
        print(f"{name:28} {counts['R']:7} {counts['T']:7} {counts['RT']:7}")
    for group in components():
        print("Joined squares:", *group, "   readings at 13:",
              *(old.bit(13, w) for w in group))
    # Take one representative with first coordinate zero per square.
    for tests in [(1,), (1, 4), (1, 4, 8)]:
        sizes = Counter(tuple(alternating(t, w) for t in tests) for w in W[::2])
        print("Dimension four, tests", tests, "labels per record:", sorted(sizes.values()))


def pair(arg):
    try:
        u, v = map(int, arg.split(","))
        if (u, v) in PAIRS:
            return u, v
    except ValueError:
        pass
    raise argparse.ArgumentTypeError("Use u,v with both labels in 0..15.")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    policy = parser.add_mutually_exclusive_group()
    policy.add_argument("--allow", nargs="+", type=pair, metavar="u,v")
    policy.add_argument("--pass-review", action="store_true",
                        help="47 sends its comparison to 233, then erases it")
    parser.add_argument("--marks", help="47, 233, 263, 1321 in order. Omit 47 with --pass-review")
    parser.add_argument("--past", default="", help="earlier returns in R,T")
    parser.add_argument("--play", action="store_true", help="call before seeing witnesses")
    args = parser.parse_args()
    if not (args.allow or args.pass_review or args.marks or args.past or args.play):
        return audit()
    if not (args.allow or args.pass_review):
        parser.error("Give --allow or --pass-review.")
    width = 3 if args.pass_review else 4
    if not args.marks or len(args.marks) != width or set(args.marks) - set("01"):
        parser.error(f"Give --marks with {width} bits.")
    if set(args.past) - set("RT"):
        parser.error("Earlier returns must be in R,T.")
    marks = tuple(map(int, args.marks))
    # With today's opening and the past word there is only one possible
    # string of earlier openings. Retrieve it from the actual histories.
    records = passed(args.past) if args.pass_review else publications(args.allow, args.past)
    ((earlier, _), rows), = ((k, v) for k, v in records.items() if k[1] == marks)
    print("Earlier openings:", "".join(map(str, earlier)) or "none")
    print("233 263 1321:" if args.pass_review else "47 233 263 1321:", *marks)
    if args.play:
        call = input("Which return? R, T or ? for both: ").strip().upper()
        if call not in ("R", "T", "?"):
            parser.error("Use R, T or ?.")
    choices = sorted({a.decision for a in rows})
    if args.play:
        right = choices[0] if len(choices) == 1 else "?"
        print("Correct." if call == right else "Try these accounts.")
    # For the private message, show a witness of each erased value.
    if args.pass_review:
        witnesses = [next(a for a in rows if a.shifts[1] == i) for i in (0, 1)]
    else:
        witnesses = [next(a for a in rows if a.decision == t) for t in choices]
    for a in witnesses:
        print(f"{a.decision} fits. Original offset {a.start}, shifts {a.shifts}.")
    print("Compatible accounts:", len(rows))


if __name__ == "__main__":
    main()
