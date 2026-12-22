"""Exact observations of the two five-unit steps and the staggered meshes.

R = 6, H = 8. All lengths below are in the undoubled metric.
"""
from dataclasses import dataclass
from fractions import Fraction as F

P, Q = (-3, 4), (3, 4)


def dot(p, q):
    return sum(x*y for x, y in zip(p, q))


def chord2(p, q, t):
    return dot(p, p) + 2*t*dot(p, q) + t*t*dot(q, q)


def read(surface, t, lifted, length=9):
    """Reach from departure. t is the fraction of the second step."""
    if not (0 <= t <= 1 and length >= 0) or surface not in ("fold", "roll"):
        raise ValueError("invalid walk or string")
    d = chord2(P, Q, t) if lifted and surface == "fold" else 25*(1+t)**2
    return d <= length**2


@dataclass(frozen=True)
class Mesh:
    n: int
    m: int

    def __post_init__(self):
        if (type(self.n) is not int or type(self.m) is not int or
                self.n < 3 or self.m < 2 or self.m % 2):
            raise ValueError("at least three positions and a positive even strip count")

    def refine(self, r, s):
        if r < 1 or s < 1 or r % 2 != s % 2:
            raise ValueError("the old vertices must survive")
        return Mesh(r*self.n, s*self.m)

    def rise(self):
        """Enclose m times the inward excursion a. Exact for a triangle."""
        q = F(self.m, self.n**2)
        return 27*q, (27 if self.n == 3 else 30)*q

    def length2(self):
        low, high = self.rise()
        return 64 + low**2, 64 + high**2

    def rolled(self, string):
        """Three-valued decision for the endpoint on the smooth roll."""
        if string < 0:
            raise ValueError("negative length")
        low, high = self.length2()
        if high <= string**2:
            return "yes"
        if low > string**2:
            return "no"
        return "?"

    def certificate(self, tolerance):
        """Sufficient bounds on marked distances and area (relative errors)."""
        if not 0 < tolerance < 1:
            raise ValueError("tolerance between zero and one required")
        return (F(2, self.n**2) <= tolerance and
                self.length2()[1] <= 64*(1+tolerance)**2)


def chain(factors):
    mesh = Mesh(3, 2)
    yield mesh
    for r, s in factors:
        mesh = mesh.refine(r, s)
        yield mesh


def report():
    print("S", tuple(x+y for x, y in zip(P, Q)), "T", tuple(x-y for x, y in zip(P, Q)))
    print("t folded^2 rolled^2 reaches(9) fold roll")
    for t in (F(0), F(1, 2), F(4, 5), F(81, 100), F(1)):
        f, r = chord2(P, Q, t), 25*(1+t)**2
        assert r-f == 36*t
        print(t, f, r, *(read(s, t, True) for s in ("fold", "roll")))
    print("endpoint fold yes, rolled replies below. Last column certifies relative error <= 1/100")
    for name, steps in [("twice", [2]*5), ("four", [4]*5), ("eight", [8]*5),
                        ("switch", [2]+[4]*4)]:
        print(name, "n m bounds on m*a, rolled(9), certificate")
        for a in chain((2, j) for j in steps):
            print(a.n, a.m, *a.rise(), a.rolled(9), a.certificate(F(1, 100)))
    a = Mesh(9, 12)
    print("control", a.n, a.m, *a.rise(), a.rolled(9))


if __name__ == "__main__":
    report()
