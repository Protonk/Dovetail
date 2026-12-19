"""Two evaluations of a class character. Rational arithmetic on Y^2=h(X)."""
from fractions import Fraction
from math import gcd, isqrt

import parent_character as c
import parents as m
import which_ten as w

U = (3,1,0,1)
V = (2,1,1,0)
ROWS = (
    ("U", U), ("V", V), ("H", (18,54,0,18)), ("R", (0,-3,1,0)),
    ("U+V", (5,2,1,1)), ("P1+U", (4,1,0,1)), ("5U", (15,5,0,5)),
    ("P1", (1,0,0,0)), ("P2", (0,1,0,0)), ("P3", (0,0,1,0)), ("P4", (0,0,0,1)),
)


def add(a,b):
    if a is None or b is None:
        return b if a is None else a
    x,y = a
    u,v = b
    if x==u and y==-v:
        return None
    slope = (3*x*x-6*x-1264)/(2*y) if x==u else (v-y)/(u-x)
    z = slope*slope+3-x-u
    return z, slope*(x-z)-y


def coordinates(vector):
    """X=A/d^2, Y=B/d^3 on the transformed equation."""
    assert len(vector)==4
    point = None
    for n,(x,y) in zip(vector,w.P):
        base = (Fraction(4*x), Fraction((8*y+4*x)*(-1 if n<0 else 1)))
        n = abs(n)
        while n:
            if n%2:
                point = add(point,base)
            n //= 2
            if n:
                base = add(base,base)
    if point is None:
        return None
    x,y = point
    d = isqrt(x.denominator)
    assert d*d==x.denominator and d**3==y.denominator
    assert y*y==w.poly(w.H,x)
    return x.numerator,y.numerator,d


def ideal_signs(abc):
    """Evaluate the half-ideal, with separate changes at odd units and at 5."""
    a,b,d = abc
    n,i = m.strip(abs(b),2)
    n,j = m.strip(n,5)
    assert gcd(n,d*(24*d*d-a))==1
    # t = (152-X*7)/(24-X). Clear 24-X twice, preserving square classes.
    x = a+40*d*d
    y = 49*a-984*d*d
    sign = w.symbol(x*y,n)
    no_unit = w.symbol(-y*(24*d*d-a),n)
    assert sign and no_unit
    return i,j,(-1)**j*sign,(-1)**j*no_unit,sign


def small_factors(abc):
    """Literal comparison for small B. No large factorization needed."""
    a,b,d = abc
    n = abs(b)
    assert n<=10**10
    terms = []
    p = 2
    while n>1:
        if p*p>n:
            p = n
        if n%p==0:
            n,v = m.strip(n,p)
            roots = [r for r in range(p) if w.poly(w.G,r)%p==0
                     and (a-d*d*w.poly(w.B,r))%p==0] if p<1000 else [
                         (152*d*d-7*a)*pow(24*d*d-a,-1,p)%p]
            r, = roots
            assert (a-d*d*w.poly(w.B,r))%p==0
            sign = 1 if p==2 else -1 if p==5 else c.character(p,r)
            terms.append((p,r,v,sign))
        p += 1
    return terms


def local_sign(vector, root=12):
    return w.sign(5,w.value(5,vector))*w.sign(17,w.value(17,vector),root)


def quartic_witnesses(p,r,width=300):
    """At a prime of V's ideal, return the norm and exponent of i for psi."""
    assert p>5 and w.prime(p) and w.poly(w.G,r)%p==0
    hits = []
    for u in range(-width,width+1):
        for v in range((width-r*r-u*r)%p-width,width+1,p):
            z = m.Slip(u,v)
            n = z.norm()
            q,i = m.strip(abs(n),2)
            q,j = m.strip(q,5)
            if q!=p:
                continue
            # If v is even and u odd, the term ut has valuation one
            # at l. If both are even, d does not divide z.
            ell = 0 if v%2 else 1 if u%2 else i
            d = i-ell
            a = j if v%5==0 else 0
            b = (j-a)//2
            assert min(ell,d,a,b)>=0 and a+2*b==j
            assert (d>0) == (z.value(1)%2==0)
            assert (b>0) == ((u%5,v%5)==(4,1))
            exp = (-ell+2*d-a+b)%4
            hits.append((max(abs(u),abs(v)),u,v,n,(ell,d,a,b),exp))
    return sorted(hits)


def run():
    print("point | v2(B) v5(B) | local ideal | root8 no_unit omit5 | A B d")
    for name,vector in ROWS:
        abc = coordinates(vector)
        i,j,actual,drop,omit = ideal_signs(abc)
        left = local_sign(vector)
        assert actual==left
        data = " ".join(map(str,abc)) if max(v.bit_length() for v in abc)<500 else (
            "bit lengths "+" ".join(str(v.bit_length()) for v in abc))
        print(name,"|",i,j,"|",left,actual,"|",local_sign(vector,8),drop,omit,"|",data)
        if abs(abc[1])<=10**10:
            terms = small_factors(abc)
            assert actual==(-1)**sum(v for p,r,v,s in terms if s<0)
            print("  (p,t,v,sign)",terms)


if __name__ == "__main__":
    run()
