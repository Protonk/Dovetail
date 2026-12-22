"""Host calculations for the fixed experimental file. Never deal this file."""
from itertools import combinations
from pathlib import Path

from zero_reader import PRIMES, Board, allowed, projections, total, vectors

HERE = Path(__file__).resolve().parents[1] / "reports" / "zero-editor"


def intervals():
    return tuple(map(int, (HERE / "positive.txt").read_text().split()))


def first(n, passes):
    """First true tick of a monotone predicate, or n+1 if still false."""
    l, r = -1, n+1
    while r-l > 1:
        i = (l+r)//2
        if passes(i):
            r = i
        else:
            l = i
    return r


def individual(board, history, target):
    """When can we first infer each trace if told all seven others?"""
    out = {}
    for i, p in enumerate(PRIMES):
        changes = []
        for a in allowed(p):
            if a != target[i]:
                v = target[:i]+(a,)+target[i+1:]
                def fails(t):
                    return min(map(min, board.marginals(v, history[t]))) < 0
                changes.append((first(len(history)-1, fails), a))
        out[p] = max(changes)
    return out


def minimal_keeps(required, candidates, target):
    """A disclosure must meet the difference set of every surviving rival."""
    fixed = frozenset(required)
    others = [p for p in PRIMES if p not in fixed]
    differences = [{p for p, a, b in zip(PRIMES, v, target) if a != b}
                   for v in candidates if v != target]
    answers = []
    for n in range(len(others)+1):
        for ps in combinations(others, n):
            keep = fixed.union(ps)
            if any(s <= keep for s in answers):
                continue
            if all(keep & s for s in differences):
                answers.append(keep)
    return answers


def frontier(board, history, target):
    """All minimal disclosures at all dates, without scanning 2^8 masks per date."""
    last = len(history)-1
    singles = individual(board, history, target)
    dates = sorted({0, last+1} | {t for t, _ in singles.values()})
    for t, end in zip(dates, dates[1:]):
        # A surviving rival differing at just p forces disclosure of p.
        keep = {p: a for p, a in zip(PRIMES, target) if singles[p][0] > t}
        rivals = list(vectors(board.groups(history[t], keep)))
        assert target in rivals
        while t < end:
            choices = minimal_keeps(keep, rivals, target)

            def rejected(i, v):
                return min(map(min, board.marginals(v, history[i]))) < 0

            stop = min([end] + [first(end-1, lambda i: rejected(i, v))
                                for v in rivals if v != target])
            assert stop > t
            yield t, stop-1, choices, rivals
            t = stop
            if t < end:
                rivals = [v for v in rivals if not rejected(t, v)]


def solve():
    s = intervals()
    b = Board()
    hist = [b.bounds(s[:t]) for t in range(len(s)+1)]
    target, = vectors(b.groups(hist[-1]))
    print("primes", *PRIMES)
    print("full", *target)
    print("prime, first unique tick given the other seven, last rival just before it")
    for p, (t, a) in individual(b, hist, target).items():
        print(p, t, a)
    print("ticks, minimal prime disclosures, most erasable")
    for start, end, masks, rivals in frontier(b, hist, target):
        print(start, end, " or ".join(str(sorted(m)) for m in masks),
              len(PRIMES)-min(map(len, masks)))
        if len(rivals) > 1:
            print("survivors with only individually forced disclosures", sorted(rivals))
    print("no disclosures, joint count and projections")
    for t in (0, 20, 29, 36, 37, 38, 39, 48, 89, 109, 162, 163, 166, 167, 168, 195):
        g = list(b.groups(hist[t]))
        print(t, total(g), list(map(len, projections(g))))
        if total(g) <= 4:
            print("last two coordinates", sorted(v[-2:] for v in vectors(g)))
    print("all witnesses, last mode, joint count, final two coordinates")
    for m in range(45, 50):
        board = Board(m)
        g = list(board.groups(board.bounds(s)))
        print(m, total(g), *projections(g)[-2:])


if __name__ == "__main__":
    solve()
