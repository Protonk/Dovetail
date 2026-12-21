"""One comparison without a signature. Which Ten? §§11 and 13, d = 118081.

    python3 -B experiments/anonymous.py
    python3 -B experiments/anonymous.py --card 0100
    python3 -B experiments/anonymous.py --card 0000 --solution R

Cards give the old entry, the new comparison, the opening and the return.
Use actual class operations for the last two marks. The paper supplies the
identification of W and the local comparison by the test for a non-double.
"""
import argparse
from collections import Counter, defaultdict
from dataclasses import dataclass
from functools import lru_cache
from itertools import product
from math import gcd

import hints
import old_reviews as old
from twist_directions import cubic
from which_square import mark

D = 118081
W = range(16)
WRITERS = (47, 233)
SITES = WRITERS + (13,)
LEVELS = (4, 8, 16)


@lru_cache(None)
def cycle(p):
    """Find a generator on the primed model by drawing successive chords."""
    points = {(x, y) for x, y in product(range(p), repeat=2)
              if (y*y - cubic(x, D)) % p == 0}
    for x, y in sorted(points):
        path = [None, (x, y)]
        while len(path) <= len(points) + 1:
            u, v = path[-1]
            if u == x and (y + v) % p == 0:
                break
            if u == x:
                slope = (3*x*x - 6*D*x - 1264*D*D)*pow(2*y, -1, p)
            else:
                slope = (v-y)*pow(u-x, -1, p)
            z = (slope*slope + 3*D - x - u) % p
            path.append((z, (slope*(x-z) - y) % p))
        if len(path) == len(points) + 1 and set(path[1:]) == points:
            return tuple(path)
    raise ValueError("Expected a cyclic group at this place")


@dataclass(frozen=True)
class Local:
    order: int
    multiplier: int
    points: frozenset
    full: bool
    unsigned: bool


@lru_cache(None)
def local(p, through):
    """Test all possible reference representatives and both parities of N.

    Exponents index the enumerated cyclic group. Inclusion multiplies a
    representative by through/4. Quotient by through times the group.
    """
    if p not in SITES or through not in LEVELS:
        raise ValueError("Use 47, 233 or 13 through 4, 8 or 16")
    group = cycle(p)
    n = len(group)
    modulus = gcd(n, through)
    k = n // modulus
    image = {v: group[k*v % n] for v in range(modulus)}
    assert len(set(image.values())) == modulus
    marks, full, unsigned = set(), set(), set()

    def read(i):
        return (i * (through // 4)) % modulus

    def abscissa(i):
        pt = image[read(i)]
        return None if pt is None else pt[0]

    # The inverse image of L at level 4 has the prescribed parity.
    for i in range(old.bit(p, 13), n, 2):  # 13 here is the label of L
        marks.add(image[read(i)])
        for j in range(n):
            # At level 4 the offset adds twice a local representative.
            b = i + 2*j
            full.add((j % 2, int(read(i) != read(b))))
            unsigned.add((j % 2, int(abscissa(i) != abscissa(b))))
    for relation in (full, unsigned):
        assert relation in ({(0, 0), (1, 1)}, {(0, 0), (1, 0)})
    return Local(n, k, frozenset(marks), (1, 1) in full, (1, 1) in unsigned)


@dataclass(frozen=True)
class Play:
    offset: int
    writer: int
    entry: int
    turn: str
    opening: int
    returned: int


def plays():
    return tuple(Play(w, p, old.bit(p, w), turn, *old.book(w, turn))
                 for w, p, turn in product(W, WRITERS, "RT"))


def cards(cases, through, ask, cover=False):
    """The second comparison is with X, even if the first writer repeats."""
    info = local(ask, through)
    live = info.unsigned if cover else info.full
    groups = defaultdict(list)
    for t in cases:
        answer = old.bit(ask, t.offset) if live else 0
        groups[t.entry, answer, t.opening, t.returned].append(t)
    return dict(groups)


def fixed(rows, field):
    return len({getattr(t, field) for t in rows}) == 1


def winning(cases, through, sites=WRITERS, cover=False):
    """Which single public requests work on every play in this set?"""
    if not cases:
        raise ValueError("No compatible play")
    return tuple(p for p in sites if all(fixed(rows, "turn")
                 for rows in cards(cases, through, p, cover).values()))


def truth(f):
    """Bit w of an integer gives f(w)."""
    return sum(int(f(w)) << w for w in W)


@lru_cache(None)
def archives(keep47, forget_past):
    """Every one-bit function of the original start that suffices.

    For each collision on the other public data, different answers require
    different stored bits. One earlier return already realizes both parities.
    """
    buckets = defaultdict(list)
    for w in W:
        z = hints.START[w]
        current = {z}
        if forget_past:
            current = {hints.crossing(z, letter)[1] for letter in "RT"}
        for point, turn in product(current, "RT"):
            mid, end = hints.crossing(point, turn)
            key = (old.bit(47, w) if keep47 else None,
                   mark(mid, 263), mark(end, 1321))
            buckets[key].append((w, turn))
    separate = {(w, v) for bucket in buckets.values()
                for w, a in bucket for v, b in bucket if w <= v and a != b}
    return frozenset(f for f in range(1 << 16)
                     if all(((f >> w) ^ (f >> v)) & 1 for w, v in separate))


def policies(keep47=True, forget_past=False):
    """All writer choices on W, even allowing a chooser who sees the start.

    A set bit selects 233. The retained value must be the chosen raw mark.
    """
    a, b = (truth(lambda w: old.bit(p, w)) for p in WRITERS)
    good = archives(keep47, forget_past)
    return {rule for rule in range(1 << 16) if (a ^ (rule & (a ^ b))) in good}


def origin(m, a, c):
    """Which reviews match m? The caller supplies 47 and 13 through 8."""
    if not c:
        return "both"
    return "47" if m == a else "233"


def messages():
    """Fix the public card. Try every possible report on the remaining plays.

    The second demand is to preserve the author's name whenever the
    original reviews differ. Here the reporter may see even the solution.
    """
    groups = defaultdict(list)
    for t in plays():
        groups[t.entry, t.opening, t.returned].append(t)

    def target(t):
        a, b = old.reviews(t.offset)
        return t.turn, t.writer if a != b else None

    for key, rows in sorted(groups.items()):
        counts = []
        for size, task in ((2, lambda t: t.turn), (3, target)):
            values = [task(t) for t in rows]
            wins = names = 0
            for outputs in product(range(size), repeat=len(rows)):
                decode = {}
                if all(decode.setdefault(k, v) == v for k, v in zip(outputs, values)):
                    wins += 1
                    names += any(len({t.writer for t, k in zip(rows, outputs) if k == j}) == 1
                                 for j in set(outputs))
            counts.append((wins, names))
        # Use only the two actual signed comparisons and m for this report.
        m = key[0]
        answers = defaultdict(set)
        for t in rows:
            name = origin(m, old.bit(47, t.offset), old.bit(13, t.offset))
            answers[name].add(t.turn)
        yield key, tuple(counts), {a: "".join(sorted(b)) for a, b in answers.items()}


def show_messages():
    print("Per public triple, counts of successful reporting rules.")
    print("The next column counts those ever forcing a writer on this triple.")
    print("Binary must decide the turn. Ternary must also name the writer on disagreement.")
    print("m s r    binary  names    ternary  names      actual return if matching")
    print("                                             both      47     233")
    for key, ((two, n), (three, m)), answers in messages():
        print(*key, f"{two:9} {n:6} {three:10} {m:6}",
              f"{answers['both']:>8} {answers['47']:>7} {answers['233']:>7}")


def audit():
    print("Local checks. Multipliers act on the representative AFTER inclusion.")
    print("p    order   through   multiply   full   abscissa   possible points")
    for p, level in product(SITES, LEVELS):
        t = local(p, level)
        print(f"{p:3} {t.order:6} {level:9} {t.multiplier:10} {int(t.full):6}"
              f" {int(t.unsigned):10}   " + " ".join(sorted(
                  "O" if u is None else str(u) for u in t.points)))

    games = plays()
    print("Winning requests with the writer known or hidden, both entry values.")
    for level in LEVELS:
        for first in (*WRITERS, None):
            cases = [t for t in games if first is None or t.writer == first]
            print("through", level, "writer", first or "?", "requests", winning(cases, level),
                  "restore 13", winning(cases, level, SITES))
    print("Anonymous card. Count all plays by old entry and fresh 47 through 8.")
    for m, a in product((0, 1), repeat=2):
        sub = [r for k, r in cards(games, 8, 47).items() if k[:2] == (m, a)]
        sources = Counter(t.writer for row in sub for t in row)
        print(m, a, "writers", dict(sorted(sources.items())), "forced returns",
              sum(fixed(r, "turn") for r in sub), "of", len(sub))
    print("All 65536 one-bit archives and all 65536 writer rules on W.")
    print("keep 47   forgotten past   good archives   good writer rules")
    for keep, past in product((False, True), repeat=2):
        print(f"{keep!s:7}   {past!s:14}   {len(archives(keep, past)):13}"
              f"   {len(policies(keep, past)):17}")
    good = policies()
    for p in WRITERS:
        bit = truth(lambda w: old.bit(p, w))
        universe = (1 << 16) - 1
        print("Good choices using only", p, "out of four:", sorted(
            good & {0, bit, universe ^ bit, universe}))


def main():
    parser = argparse.ArgumentParser(description=__doc__,
                                     formatter_class=argparse.RawDescriptionHelpFormatter)
    select = parser.add_mutually_exclusive_group()
    select.add_argument("--messages", action="store_true", help="test two and three replies")
    select.add_argument("--card", help="entry, next comparison, opening and return, e.g. 0100")
    parser.add_argument("--through", choices=LEVELS, type=int, default=8)
    parser.add_argument("--ask", choices=SITES, type=int, default=47)
    parser.add_argument("--cover", action="store_true", help="hide both ordinates on the new reading")
    parser.add_argument("--writer", choices=WRITERS, type=int, help="reveal the original writer")
    parser.add_argument("--solution", choices=("R", "T"), help="reveal the return")
    args = parser.parse_args()
    if args.card is None:
        if args.writer or args.solution or args.cover or args.through != 8 or args.ask != 47:
            parser.error("Supply a --card to inspect a play.")
        return show_messages() if args.messages else audit()
    if len(args.card) != 4 or set(args.card) - set("01"):
        parser.error("Enter four bits.")
    key = tuple(map(int, args.card))
    matches = [t for t in cards(plays(), args.through, args.ask, args.cover).get(key, ())
               if args.writer in (None, t.writer) and args.solution in (None, t.turn)]
    if not matches:
        print("No compatible play.")
        return
    for p, turn in product(WRITERS, "RT"):
        offsets = sorted(t.offset for t in matches if t.writer == p and t.turn == turn)
        if offsets:
            print(f"Writer {p}, return {turn}, departure offsets", *offsets)


if __name__ == "__main__":
    main()
