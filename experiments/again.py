"""Exact replays from the two walks, the fifth page, seven slips and one lantern."""
from collections import Counter
from fractions import Fraction as F
from functools import lru_cache
from itertools import combinations, product

import which_ten as walk
from other_end import pair, rivals
from zero_seven import MENU, choices, experiment


def fibres(readings):
    """Indices of original tickets giving each reading, in first occurrence order."""
    groups = {}
    for i, reading in enumerate(readings):
        groups.setdefault(reading, []).append(i)
    return tuple(tuple(g) for g in groups.values())


def scores(readings, tickets):
    """Forced originals and exact matches under a uniform draw within each cell."""
    groups = fibres(readings)
    forced = tuple(g[0] for g in groups if len(g) == 1)
    hits = 0
    outputs = Counter()
    for g in groups:
        assert tickets % len(g) == 0
        for i, t in product(g, range(tickets)):
            j = g[t % len(g)]
            outputs[j] += 1
            hits += i == j
    assert outputs == {i: tickets for i in range(len(readings))}
    assert hits == tickets*len(groups)
    return forced, F(hits, tickets*len(readings))


def columns():
    for start in walk.START:
        for_k = [tuple(a+k*d for a, d in zip(start, walk.MOVES[2])) for k in range(10)]
        pts = [walk.value(13, row) for row in for_k]
        assert len(set(pts)) == 10
        yield tuple(None if p is None else p[0] for p in pts)


def working_bits(cols):
    cols = tuple(tuple(c) for c in cols)
    return [b for b in product((0, 1), repeat=10)
            if all(len(set(zip(c, b))) == 10 for c in cols)]


def days(col, bit):
    return (range(10), tuple(zip(col, bit)), col, (None,)*10)


FILES = tuple(product((1, 2), repeat=2))
A, B = rivals(3, (-1, 1), 6)


def signal(u, v):
    return tuple((x, (u-v)*a+v*b) for (x, a), (_, b) in zip(A, B))


def gap(file, page, x):
    left, right = pair(signal(*file), page, x)
    return left-right


def interior(n, permit=False):
    x = F(n, n+1)
    radius = 1-x*x if permit else F(12, n+8)
    return {file: gap(file, 5, x) for file in FILES}, radius


def midpoint(n, u):
    """Common reading when the margin (half separation less radius) is nonpositive."""
    centres, radius = interior(n)
    a, b = centres[u, 1], centres[u, 2]
    return (a+b)/2, abs(a-b)/2-radius


OLD = ((), (39,), (38,))  # white, grey, black
TAILS = choices(MENU[2:])
AUDIT = ((42, True), (40, False), (41, False))


@lru_cache(None)
def diary(tail):
    """At each date store just the answers for all still permitted continuations."""
    _, answers, _, _ = experiment()
    observations = []
    for day in range(39, 45):
        seen = tuple(i for i in tail if i <= day)
        future = choices(tuple(i for i in MENU if i > day))
        observations.append(tuple(tuple(answers[o+seen+z] for z in future) for o in OLD))
    return tuple(observations)


def last_day(states):
    return max(day for day, row in enumerate(states, 39) if len(set(row)) == len(OLD))


def black_dates(evidence):
    evidence = tuple((i, arrived) for i, arrived in evidence)
    return sorted({last_day(diary(t)) for t in TAILS
                   if all((i in t) == arrived for i, arrived in evidence)})


def tables():
    """Six equally likely settings, two possible final replies AB and A.

    For each common table give the output counts and the exact matches,
    first with 44 withheld, then with 44 delivered. No other late slip arrives.
    """
    rows = [r for r in product(range(7), repeat=3) if sum(r) == 6]
    # Each state at 44 is a truth table with just one possible continuation.
    outcomes = [tuple(len(state[0]) for state in diary(t)[-1]) for t in ((), (44,))]
    for ab, a in product(rows, repeat=2):
        results = []
        for outcome in outcomes:
            laws = [ab if size == 2 else a for size in outcome]
            counts = tuple(map(sum, zip(*laws)))
            hits = sum(law[i] for i, law in enumerate(laws))
            results.append((counts, hits))
        yield (ab, a), tuple(results)


def best_tables():
    blind, pooled, separate = [], [], ([], [])
    for table, results in tables():
        for available, (counts, hits) in zip(separate, results):
            if counts == (6, 6, 6):
                available.append(hits)
        total = sum(hits for _, hits in results)
        if all(counts == (6, 6, 6) for counts, _ in results):
            blind.append((total, table))
        if tuple(map(sum, zip(*(counts for counts, _ in results)))) == (12, 12, 12):
            pooled.append((total, table))
    return blind, pooled, separate


STOPS = tuple(k if k <= 5 else k-10 for k in range(10))
STRIPS = tuple(88-12*j for j in STOPS)


def distances(station):
    return tuple(abs(q-station) for q in STRIPS)


def collisions(station, u, n, permit=False):
    """Closed error intervals overlap iff both tickets can give one report."""
    d = distances(station)
    centres, radius = interior(n, permit)
    readings = [centres[u, 1 if j <= 0 else 2] for j in STOPS]
    return [(i, k) for i, k in combinations(range(10), 2)
            if d[i] == d[k] and abs(readings[i]-readings[k]) <= 2*radius]


def run():
    cols = tuple(columns())
    bits = working_bits(cols)
    print("Which Ten? common bits", *("".join(map(str, b)) for b in bits))
    for name, col in zip("LR", cols):
        print(name, "x at 13", *("O" if x is None else x for x in col))
        print("days 0..3 forced:matches/10",
              *(f"{len(f)}:{10*p}/10" for f, p in (scores(d, 10) for d in days(col, bits[0]))))

    print("Start at the Other End, files (1,1) (1,2) (2,1) (2,2)")
    print("D3 at zero", *(gap(file, 3, 0) for file in FILES))
    print("twice D5 at 1", *(2*gap(file, 5, 1) for file in FILES))
    print("days 1..6 half separation less radius", *(midpoint(n, 1)[1] for n in range(1, 7)))
    print("day 5 u=1 midpoint", midpoint(5, 1)[0], "day 6 permitted radius", interior(6, True)[1])

    _, answers, rows, _ = experiment()
    print("How Deep? rows, selections, suffixes", len(rows), len(answers), len(TAILS))
    diaries = [diary(t) for t in TAILS]
    print("black diaries", len({tuple(row[2] for row in d) for d in diaries}))
    print("last day 39..43 counts", *sorted(Counter(map(last_day, diaries)).items()))
    cases = Counter((len(set(row)), int(18*scores(row, 6)[1])) for d in diaries for row in d)
    print("cells, matches/18, cases", *((r, m, count) for (r, m), count in sorted(cases.items())))
    print("audit +42 -40 -41", *(black_dates(AUDIT[:i]) for i in range(4)))
    d = diary((42,))
    print("last through 45 without, with restored colour", last_day(d+(d[-1],)), last_day(d+(d[0],)))
    blind, pooled, separate = best_tables()
    print("blind, pooled, informed matches/36", max(blind)[0], max(pooled)[0], sum(map(max, separate)))
    print("pooled winner AB,A in sixths", *max(pooled)[1])

    print("Lift the String, strip counts", *STRIPS)
    for station, col in zip((88, 82), cols):
        assert fibres(distances(station)) == fibres(col)
        print("station", station, "ambiguous pairs at u=1 days 1..5",
              *(len(collisions(station, 1, n)) for n in range(1, 6)))
    short = [q for q in STRIPS if q*q*904 <= 81*256**2]
    assert short == [q for q in STRIPS if q*q*729 <= 81*256**2]
    print("largest chord", F(max(STRIPS), 512), "on paper within nine", *short)
    print("station 82 day 6 ambiguous pairs with permit", len(collisions(82, 1, 6, True)))


if __name__ == "__main__":
    run()
