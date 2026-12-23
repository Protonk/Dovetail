"""Exact turnpike with a second instrument. No dependence on a source cache."""
from collections import Counter
from fractions import Fraction as F

from run_distances import charge, distances, reconstruct


COPIES = (3, 4, 3, 3, 3, 1, 3, 1, 3, 2, 2, 2, 2, 2, 0, 1, 1)
SLIPS = tuple(d for d, c in enumerate(COPIES, 1) for _ in range(c))


def placements(bag):
    """Largest residual search. The empty tuple denotes a leaf in the log."""
    if not bag or min(bag) <= 0:
        raise ValueError("need at least one positive distance and no others")
    end, target = max(bag), Counter(bag)
    log = {}

    def visit(z):
        if z in log:
            return
        left = target - Counter(distances(z))
        if not left:
            log[z] = ()
            return
        m = max(left)
        log[z] = m, {}
        for x in sorted({m, end-m}):
            deficit = Counter(abs(x-y) for y in z) - left
            log[z][1][x] = dict(sorted(deficit.items()))
            if not deficit:
                visit(tuple(sorted(z+(x,))))
    visit((0, end))
    return sorted(z for z, trace in log.items() if not trace), log


def word(z):
    return ''.join(str(int(i in z)) for i in range(z[-1]+1))


def folded(p):
    return min(p, p[::-1])


def histogram(text, k, label=folded):
    return Counter(label(text[i:i+k]) for i in range(len(text)+1-k))


def literal(z, k):
    return tuple(tuple(sorted(histogram(word(z), j).items())) for j in range(1, k+1))


def signature(z, k):
    """On a common span. Never build the word, even at full width."""
    if (not z or z[0] != 0 or any(x >= y for x, y in zip(z, z[1:]))
            or not 0 <= k <= z[-1]+1):
        raise ValueError("invalid marks or width")
    if k == 0:
        return ()
    ends = tuple(sorted((tuple(x for x in z if x < k-1),
                         tuple(z[-1]-x for x in reversed(z) if z[-1]-x < k-1))))
    gaps = tuple(y-x for x, y in zip(z, z[1:]))
    both = Counter(folded(gaps[i:j]) for i in range(len(z))
                   for j in range(i, len(z)) if z[j]-z[i] < k)
    return ends, tuple(sorted(both.items()))


def conflict(live, k, target=charge):
    if not live or any(z[-1] != live[0][-1] for z in live):
        raise ValueError("need realizations of common span")
    seen = {}
    for z in live:
        other = seen.setdefault(signature(z, k), z)
        if target(z) != target(other):
            return other, z
    return None


def allowance(live, target=charge):
    """Least width deciding the target in every class, or None if impossible."""
    if not live:
        raise ValueError("inconsistent file")
    lo, hi = 0, live[0][-1]+1
    if conflict(live, hi, target):
        return None
    while lo < hi:
        mid = (lo+hi)//2
        if conflict(live, mid, target):
            lo = mid+1
        else:
            hi = mid
    return lo


def triples(z):
    return tuple(sum(x+d in z and x+2*d in z for x in z)
                 for d in range(1, z[-1]//2+1))


def near(z, h):
    return tuple(x+h if x == 8 else x for x in z)


def main():
    live, log = placements(SLIPS)
    assert live == reconstruct(SLIPS)
    print("placed | m, possible x with missing copies (one orientation)")
    for z, trace in log.items():
        if len(z) == 2 or z[1] == 1:
            print(z, trace or "complete")
    for z in live:
        text = word(z)
        print(z, text, charge(z), triples(z))
        for p in ('11011', '01010', '00011'):
            print(' ', p, [i for i in range(len(text)-4) if folded(text[i:i+5]) == p])
    for j, h in enumerate(literal(live[0], 4), 1):
        print(j, h)
    assert len({literal(z, 4) for z in live}) == 1
    print("orientation", allowance(live, lambda z: z))
    for a in (1, 2, 7, 10**30):
        scaled = [tuple(a*x for x in z) for z in live]
        print("scale", a, "first", allowance(scaled), "prices", list(map(charge, scaled)))
    for h in (F(1, 10), F(1, 10**10)):
        for shift in (h, -h):
            z = near(live[1], shift)
            assert tuple(map(round, distances(z))) == SLIPS
            print("shift", shift, "true bill", charge(z))
    for e in (F(1, 6), F(1, 3)):
        print("e", e, "residual bands", 3*e, 1-3*e)


if __name__ == '__main__':
    main()
