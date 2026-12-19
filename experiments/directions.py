"""Class counts in Which Ten? No rank cap, table of generators or sign test as input."""
from fractions import Fraction
from itertools import product
from math import prod

from companions import count, plus, rhs
import which_ten as w


ORDER = (17, 5, 11, 13)
SHORT = (0, -1267, 17230)
UNIT = tuple(tuple(int(i == j) for j in range(4)) for i in range(4))


def quotient(p):
    """Name each coset by its entire set of representatives."""
    group = w.points(p)
    doubles = {w.add(p, a, a) for a in group}
    coset = {a: frozenset(w.add(p, a, b) for b in doubles) for a in group}
    assert len(group) == len(doubles) * len(set(coset.values()))
    assert all(a in c and len(c) == len(doubles) for a, c in coset.items())
    return coset


def observations():
    assert len(w.points(3)) == 7
    groups = {p: quotient(p) for p in ORDER}
    print("p, affine count, trace, group, doubles, classes")
    for p, g in groups.items():
        n = count(SHORT, p)
        assert len(g) == n
        print(p, n-1, p+1-n, n, len(g[None]), len(set(g.values())))

    def record(vector):
        return tuple(g[w.value(p, vector)] for p, g in groups.items())

    a, b = (record(e)[0] for e in UNIT[:2])
    labels = {groups[17][None]: "0", a: "A", b: "B", record((1, 1, 0, 0))[0]: "A+B"}
    assert len(labels) == 4
    print("coefficients, classes at 17 5 11 13")
    for v in UNIT + ((-1, -1, 0, 1), (0, -1, 1, 0)):
        r = record(v)
        print(v, labels[r[0]], *(int(c != groups[p][None]) for c, p in zip(r[1:], ORDER[1:])))

    sums = list(product((0, 1), repeat=4))
    records = [record(v) for v in sums]
    sizes = [len({r[:i] for r in records}) for i in range(1, 5)]
    assert sizes == [4, 8, 16, 16]
    print("distinct prefixes from the four points", *sizes)
    words = {tuple(w.sign(p, w.value(p, v)) for p in ORDER) for v in sums}
    assert len(words) == 8 and all(prod(word) == 1 for word in words)
    print("selected sign words", len(words), "records above these classes",
          sizes[-1] * prod(len(g[None]) for g in groups.values()))


def normalizations():
    # U = X-1. Both monic cubics, checked at four arguments.
    assert all(w.poly(w.H, u+1) == rhs(SHORT, u) for u in range(4))
    q = 117223
    assert w.disc((1,)+SHORT) == 2**10*q
    a2 = 3-len(w.points(2))  # minimal model required
    aq = q+1-count(SHORT, q)
    assert (a2, aq) == (-1, 1)
    multiplier = Fraction(2-a2, 2) * Fraction(q-aq, q)
    assert multiplier == Fraction(175833, 117223)
    print("bad coefficients", a2, aq, "omission multiplier at 1", multiplier)


def torsion():
    # Tunnell at n=1. All three affine points mod 3 lift to rational 2-torsion.
    curve = (0, -1, 0)
    group = {None, (0, 0), (1, 0), (2, 0)}
    assert count(curve, 3) == len(group)
    assert all(rhs(curve, x) == 0 for x in (-1, 0, 1))
    assert {plus(a, a, 3, curve) for a in group} == {None}
    counts = [sum(2*x*x+y*y+k*z*z == 1 for x,y,z in product(range(-1, 2), repeat=3))
              for k in (8, 32)]
    assert counts == [2, 2]
    print("y^2 = x^3-x at 3, classes", len(group), "torsion dimensions", 2,
          "representation counts at 1", *counts)


def run():
    normalizations()
    observations()
    torsion()


if __name__ == "__main__":
    run()
