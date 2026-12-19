"""One signed area that must vanish, and a false converse on a second curve."""
from fractions import Fraction as F
from itertools import groupby
from math import gcd, prod

from all_cuts import SCALE, SIZE, cover, encloser, series
from companions import S, ceil, count, fourier, moments, plus, rhs
from height import bounds
from reader import prime

ODD = (0, 0, 1, -7, 6)
EVEN = (1, 0, 0, -10, 1)
THREE = ((0, 2), (1, 0), (2, 0))
TWO = ((-3, 4), (0, 1))


def local(model, bad):
    a,b,d,e,g = model
    h, j, k = a*a+4*b, a*d+2*e, d*d+4*g
    cubic = (h, 8*j, 16*k)
    delta = -h*h*((h*k-j*j)//4)-8*j**3-27*k*k+9*h*j*k
    assert all(prime(p) for p in bad) and len(set(bad)) == len(bad)
    assert abs(delta) == prod(bad) and gcd(h*h-24*j, delta) == 1
    a2 = 2-sum((y*y+a*x*y+d*y-x**3-b*x*x-e*x-g)%2 == 0
               for x in range(2) for y in range(2))
    traces = {p:p+1-count(cubic,p) for p in bad}
    assert all(abs(v) == 1 for v in traces.values())
    sign = -prod(-v for v in traces.values())
    print("model", model, "delta", delta, "bad traces", traces, "a2", a2, "sign", sign)
    return cubic, abs(delta), traces, a2, sign


def independence(model, points, cubic, n):
    lifted = [(4*x, 4*(2*y+model[0]*x+model[2])) for x,y in points]
    assert all(v*v == rhs(cubic,u) for u,v in lifted)
    witness = [None]*(1 << len(lifted))
    odd = None
    for p in range(3, 80, 2):
        if not prime(p) or n%p == 0:
            continue
        if not odd and count(cubic,p)%2:
            odd = p
        doubles = {plus((x,y),(x,y),p,cubic) for x in range(p) for y in range(p)
                   if (y*y-rhs(cubic,x))%p == 0}
        doubles.add(None)
        for mask in range(1, len(witness)):
            if witness[mask]:
                continue
            total = None
            for i,(x,y) in enumerate(lifted):
                if mask >> i & 1:
                    total = plus(total, (x%p,y%p), p, cubic)
            if total not in doubles:
                witness[mask] = p
        if odd and all(witness[1:]):
            break
    return odd, witness[1:]


def profile(cells):
    cells = list(cells)
    for label, group in groupby(cells, key=lambda item:item[0]):
        part = list(group)
        print(label, part[0][1], part[-1][2], "cells", len(part),
              "margin", min(t[3] for t in part)*SCALE//1)
    return cells


def odd_cells(coeffs, n):
    cl, ch = bounds(n)[:2]
    assert 32*cl > 2
    def density(lo, hi, units):
        assert not units
        a,b = F(cl*lo*S//1, S), F(ceil(ch*hi*S), S)
        p, (low,high) = series(coeffs,a,b,derivative=True)
        return p, (-high,-low)
    return cover(density, False, marks=(1,2,4,8,16,32))


def second(coeffs, n, *, bound=41, cutoff=1024):
    cl,ch,_,hi = bounds(n)
    q = F(hi, S)
    omitted = 2*F(ceil(q**len(coeffs)*S), S)/(1-q)
    ((cells,a,b,r),) = moments(coeffs, cl, ch, hi, omitted, bound, cutoff, 64, [2])
    print("weighted area in trillionths", (a-r)*SCALE//1, ceil((b+r)*SCALE),
          "cells", cells, "included tail radius <=", ceil(r*SCALE))
    return a-r,b+r


def coefficients(cubic, bad, a2, size):
    return fourier(cubic, size, 1, bad, traces={2:a2, **{
        p:p+1-count(cubic,p) for p in range(3,size+1,2) if prime(p)}})


def run():
    records = {}
    print("signs and lower margins in trillionths, through", SIZE)
    for model, factors, pts in ((ODD,(5077,),THREE), (EVEN,(19,3313),TWO)):
        cubic,n,bad,a2,sign = local(model, factors)
        odd, masks = independence(model, pts, cubic, n)
        print("points", pts, "odd count at", odd, "masks", masks)
        assert odd and all(masks)
        coeffs = coefficients(cubic, bad, a2, SIZE)
        print("a5", coeffs[5])
        if model == ODD:
            assert sign == -1
            print("density divided by t, derivative with respect to t")
            records[n] = profile(odd_cells(coeffs,n))
        else:
            assert sign == 1 and coeffs[5] == -4 and 125*bounds(n)[0] > F(3,2)
            box = encloser(coeffs,n)
            print("base tail")
            base = profile(cover(box, False))
            print("unit tail")
            units = profile(cover(box, True))
            records[n] = base, units, second(coeffs,n)
    return records


if __name__ == "__main__":
    run()
