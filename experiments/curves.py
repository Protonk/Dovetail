"""Short integral models. None is the projective identity."""
from dataclasses import dataclass
from fractions import Fraction as F


def show(p):
    return "O" if p is None else f"({p[0]},{p[1]})"


@dataclass(frozen=True)
class Curve:
    A: int
    B: int

    @property
    def disc(self):
        return -16 * (4*self.A**3 + 27*self.B**2)

    def __post_init__(self):
        if type(self.A) is not int or type(self.B) is not int or not self.disc:
            raise ValueError("need nonsingular integral model")

    def check(self, p):
        if p is not None:
            x, y = p
            if not all(type(c) in (F, int) for c in p) or y*y != x**3 + self.A*x + self.B:
                raise ValueError("invalid point")
        return p

    def add(self, p, q):
        self.check(p)
        self.check(q)
        if p is None or q is None:
            return q if p is None else p
        x, y = p
        u, v = q
        if x == u and y == -v:
            return None
        m = F(3*x*x+self.A, 2*y) if p == q else F(v-y, u-x)
        r = m*m - x - u
        return self.check((r, m*(x-r)-y))

    def excludes_torsion(self, p):
        if self.check(p) is None:
            return False
        x, y = p
        return bool(x.denominator != 1 or y.denominator != 1 or
                    (y and (4*self.A**3 + 27*self.B**2) % (y*y)))


def cubes(d, u, v):
    if type(d) is not int or not d or u**3 + v**3 != d:
        raise ValueError("invalid cube input")
    e = Curve(0, -432*d*d)
    return e, e.check((F(12*d, u+v), F(36*d*(u-v), u+v)))


def relation(e, p, q):
    """A negative test only. Failure to find this relation certifies nothing."""
    if e.add(p, p) == e.add(q, q):
        raise ValueError("dependent: 2P - 2Q = O")
    return "unknown"


def demo():
    for d, u, v in [(2, 1, 1), (9, 1, 2)]:
        e, p = cubes(d, u, v)
        r = e.add(p, p)
        print(f"D={d}, u={u}, v={v}, A={e.A}, B={e.B}, Δ={e.disc}, P={show(p)}, 2P={show(r)}")
        if r is None:
            print("order two, reject positive rank witness")
        else:
            s = e.add(p, r)
            assert e.excludes_torsion(s) and s[1] % 5 == 0 and e.disc % 5
            print(f"3P={show(s)}, 5 divides y but not Δ, a ≥ 1, b untested")
    e, p, t, q = Curve(-36, 0), (12, 36), (0, 0), (-3, 9)
    print(f"A=-36 B=0 P={show(p)} T={show(t)} Q={show(q)} P+T={show(e.add(p,t))}",
          f"2P={show(e.add(p,p))} 2Q={show(e.add(q,q))}")
    for candidate in [q, (-3, 10)]:
        try:
            relation(e, p, candidate)
        except ValueError as error:
            print("reject", show(candidate), error)
        else:
            raise AssertionError("bad control")


if __name__ == "__main__":
    demo()
