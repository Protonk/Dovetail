"""Reuse the first strip sum, then count empty annuli from radius 7/5."""
from fractions import Fraction as F
from math import factorial
from pathlib import Path

NOTES = Path(__file__).resolve().parents[1]/"notes"
UNIT = 10**280
OUTER = F(7,5)
QUARTIC = F(8153676,10**6)


def data():
    s = (NOTES/"strip-run.txt").read_text().split("conductor ")[1]
    assert s.startswith("234446 positive sign, samples 960 terms 3982599")
    def read(prefix):
        line, = (l for l in s.splitlines() if l.startswith(prefix))
        return tuple(map(int,line.split()[-2:]))
    return read("finite grid with Fourier and rounding, units 1e-280"), read("x in units 1e-280")


def new_interval():
    finite,_ = data()
    d = F(7,5)
    assert d < F(314,200) and 1-d*d/2 == F(1,50)
    assert 2*78*50**2*(2+d*d) < 1600000  # half the boundary integral
    assert 160*F(314,100)*d > 305*F(2303,1000)
    assert sum(F(2303,1000)**j/factorial(j) for j in range(22)) > 10
    assert F(1600000,10**305-1)+F(4*2001,10**800) < F(1,UNIT)
    return finite[0]-1, finite[1]+1


def radius(j, second=False):
    return OUTER * (F(3,2) if second else 1) / 2**j


def dominates(box, r):
    """The quartic dominates the quadratic and the |z|^6 remainder."""
    assert 0 < r <= 1
    return 2*F(max(map(abs,box)),UNIT) + 25920*r**4 < QUARTIC*r**2


def last(box):
    # Only use the test in the small disc. The two endpoint counts
    # suffice for *all* intermediate annuli.
    j = 16
    assert dominates(box,radius(j))
    while dominates(box,radius(j+1)):
        j += 1
    return j, j+int(dominates(box,radius(j+1,True)))


def model(box, j, s):
    """Split either way between even the larger next radius and the last."""
    assert 0 < radius(j+1,True) < s
    assert s < max(r for r in (radius(j),radius(j,True)) if dominates(box,r))
    # g=(17/2) z^2 (z^2 +/- s^2), exact zero remainder.
    x = F(17,4)*s*s
    assert QUARTIC < F(17,2) < F(9776442,10**6)
    assert -F(box[0],UNIT) >= x and F(box[1],UNIT) >= x
    return x


def report():
    old = data()[1]
    new = new_interval()
    print("Stein, positive sign, x = L''(1)/4, step 1/80, same 960 positive nodes")
    for name,box,s in (("old",old,F(59,10**136)), ("new",new,F(26,10**137))):
        fixed,adaptive = last(box)
        print(name,"units 1e-280", *box)
        print("empty annuli from 7/5, dyadic", fixed,"with second choice",adaptive)
        assert not any(dominates(box,radius(adaptive+1,b)) for b in (False,True))
        print("both signs can split in the next annulus, model |x| in units 1e-280",
              model(box,adaptive,s)*UNIT)
    print("53771 first annulus charge 2 by the saved root isolation")
    assert OUTER/2 < F(123,100) < F(124,100) < OUTER


if __name__ == "__main__":
    report()
