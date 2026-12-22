"""Distances between run boundaries. All marks are visit counts starting at zero."""
from argparse import ArgumentParser
from collections import Counter
from fractions import Fraction as F
from itertools import accumulate, combinations, product
from math import isqrt

BLOOM = (0, 1, 4, 10, 12, 17), (0, 1, 8, 11, 13, 17)
UNSORTED = (0, 1, 2, 3, 5, 7, 8, 11, 12), (0, 1, 2, 4, 5, 6, 9, 11, 12)
ENVELOPES = (0, 1, 3, 4, 5, 10, 12, 14, 17), (0, 1, 3, 8, 10, 12, 13, 14, 17)


def runs(marks):
    return tuple(y-x for x, y in zip(marks, marks[1:]))


def sorted_runs(marks):
    a = runs(marks)
    return tuple(tuple(sorted(a[i::2])) for i in (0, 1))


def distances(marks):
    return tuple(sorted(y-x for x, y in combinations(marks, 2)))


def reconstruct(bag):
    """Every realization on the line, with integer input, origin fixed at min."""
    size = (1+isqrt(1+8*len(bag)))//2
    if not bag or size*(size-1) != 2*len(bag) or min(bag) <= 0:
        return []
    n = max(bag)
    # Each intermediate mark is itself a distance to the origin.
    return [z for mid in combinations(sorted(set(bag)-{n}), size-2)
            for z in [(0,)+mid+(n,)] if distances(z) == tuple(sorted(bag))]


def rivals(n, size, separate):
    """Find the first non-reflected pair with the same file and different bills."""
    seen = {}
    for mid in combinations(range(1, n), size-2):
        z = (0,)+mid+(n,)
        inventory = sorted_runs(z) if separate else tuple(sorted(runs(z)))
        key = distances(z), inventory
        if key in seen and charge(seen[key]) != charge(z):
            # Reversal preserves the charge.
            return seen[key], z
        seen[key] = z
    return None


def amounts(marks, u, reset=False):
    return tuple(sorted(F(u[i]-u[j], u[i]) if reset else u[i]-u[j]
                        for i, j in combinations(marks, 2)))


def identify(amount, u):
    """Use only the received amount and the public residual lengths."""
    if not u or u[-1] <= 0 or any(x < 2*y for x, y in zip(u, u[1:])):
        raise ValueError("need positive reserves and dominance")
    for i, (x, y) in enumerate(zip(u, u[1:])):
        if y <= amount < x:
            return i, u.index(x-amount, i+1)
    raise ValueError("amount outside the bands")


def charge(z):
    return min(max(x, z[-1]-x) for x in z)


def read_from_zero(bag):
    """Decode a nonempty file under the public first-step timetable.

    Reproduce the whole file before accepting. This detects some breaches
    of the timetable, but cannot certify which timetable was actually used.
    """
    ends = [0]
    for r in bag:
        if not 0 < r < 1 or r.numerator != r.denominator-1:
            raise ValueError("not a block share")
        n = r.denominator
        if n % 3:
            continue
        if n % 9:
            raise ValueError("bad first multiplier")
        n //= 9
        d = 0
        while n % 16 == 0:
            n //= 16
            d += 1
        if n != 1 or d == 0:
            raise ValueError("not a tagged duration")
        ends.append(d)
    z = tuple(sorted(ends))
    if len(set(z)) != len(z) or len(z) < 2:
        raise ValueError("missing or repeated origin distances")
    u = [F(1)] + [F(1, 9*16**i) for i in range(1, z[-1]+1)]
    if amounts(z, u, True) != tuple(sorted(bag)):
        raise ValueError("inconsistent distances")
    return z


def first_step():
    count = 0
    for n in range(1, 11):
        u = [F(1)] + [F(1, 9*16**i) for i in range(1, n+1)]
        for mask in range(1 << (n-1)):
            z = (0,) + tuple(i for i in range(1, n) if mask & 1 << (i-1)) + (n,)
            assert read_from_zero(amounts(z, u, True)) == z
            count += 1
    print(count, 'positive words up to ten visits with first envelope fixed')
    for z in ENVELOPES:
        base = [F(1, 16**i) for i in range(z[-1]+1)]
        for label, reserves in [('first', [base[0]]+[r/9 for r in base[1:]]),
                                ('last', base[:-1]+[base[-1]/9]), ('none', base)]:
            try:
                result = read_from_zero(amounts(z, reserves, True))
            except ValueError:
                result = None
            print(' ', z, 'paid at', label, 'decoded as', result)
            if label == 'first':
                assert result == z
            elif label == 'last':
                assert result == tuple(z[-1]-x for x in reversed(z))
            else:
                assert result is None


def family(a, b):
    """Reverse one factor. Check the cancellations as well as the run lists."""
    if min(a, b) <= 0:
        raise ValueError("positive run lengths required")
    c = 3*a+b
    u, v = (a,b,a,a,c,b,2*a,a+b), (a,b,c,2*a,b,a,a,a+b)
    p, q = tuple(accumulate(u, initial=0)), tuple(accumulate(v, initial=0))
    # G = 1+z^a+z^c. H = (1+z^(a+b))(1+z^(5a+2b)).
    g = (0,a,c)
    h = (0,a+b,5*a+2*b,6*a+3*b)
    for z, removed in [(p, 4*a+2*b), (q, 2*a+b)]:
        tally = Counter(i+j for i,j in product(g,h))
        tally.subtract(i+removed for i in g)
        assert all(v >= 0 for v in tally.values()) and +tally == Counter(z)
    assert sorted(u) == sorted(v) and distances(p) == distances(q)
    assert (sorted_runs(p) == sorted_runs(q)) == (b == 2*a)
    assert (charge(p), charge(q)) == (6*a+2*b, 5*a+2*b)
    return p, q


def factors():
    same = []
    for a, b in product(range(1,13), repeat=2):
        p, q = family(a, b)
        if sorted_runs(p) == sorted_runs(q):
            same.append((a,b))
    print('144 pairs. Equal distances and pooled runs throughout. Equal envelopes at', same)
    for a,b in [(1,1),(1,2),(2,4),(7,3)]:
        print('a', a, 'b', b)
        for z in family(a,b):
            print(' ', z, 'price', charge(z), 'runs L R', *sorted_runs(z))


def report():
    for name, (a, b) in [('Bloom', BLOOM), ('one pile', UNSORTED),
                         ('two envelopes', ENVELOPES)]:
        u = [F(1, 16**i) for i in range(a[-1]+1)]
        bag = distances(a)
        assert a != b and a != tuple(a[-1]-x for x in reversed(b))
        assert bag == distances(b)
        assert amounts(a, u, True) == amounts(b, u, True) == tuple(1-u[d] for d in bag)
        assert amounts(a, u) != amounts(b, u)
        print(name, 'distances and multiplicities', sorted(Counter(bag).items()))
        live = reconstruct(bag)
        assert a in live and b in live
        for z in live:
            pairs = sorted(identify(d, u) for d in amounts(z, u))
            assert pairs == list(combinations(z, 2))
            print(' ', z, 'price', charge(z), 'runs L R', *sorted_runs(z))
        one = [z for z in live if sorted(runs(z)) == sorted(runs(a))]
        two = [z for z in one if sorted_runs(z) == sorted_runs(a)]
        print('survive distances, then lengths, then envelopes', len(live), len(one), len(two))
        if name == 'two envelopes':
            assert two == [a, b]
            print('common inventory', *sorted_runs(a))
            for z in two:
                print(' ', z, 'second left run exceeds one', runs(z)[2] > 1)
            print('price when allowed any possible mark', charge(sorted(set(a) | set(b))))
            print('price when mark must belong to both', charge(sorted(set(a) & set(b))))


if __name__ == "__main__":
    parser = ArgumentParser(description=__doc__)
    mode = parser.add_mutually_exclusive_group()
    mode.add_argument("--first-step", action="store_true", help="move the multiplier of twelve")
    mode.add_argument("--factors", action="store_true", help="reverse one factor")
    args = parser.parse_args()
    if args.first_step:
        first_step()
    elif args.factors:
        factors()
    else:
        report()
