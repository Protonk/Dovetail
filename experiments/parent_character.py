"""Fable's proposed character on the cubic in Which Ten? Exact checks."""
from fractions import Fraction

import parents as m
import which_ten as w


# Descending coefficients as in which_ten. The generator t satisfies w.G.
DELTA = (48,-464,945)
PREDICTIONS = ((167,34,-1), (467,441,1), (487,427,1))


def mul(*factors):
    """Product in Z[t]. Use ascending powers for the convolution."""
    x = [1]
    for y in factors:
        z = [0]*(len(x)+len(y)-1)
        for i,a in enumerate(x):
            for j,b in enumerate(reversed(y)):
                z[i+j] += a*b
        while len(z)>3:
            lead = z.pop()
            for i,c in enumerate(w.G[1:],1):
                z[-i] -= lead*c
        x = z
    return tuple([0]*(3-len(x))+x[::-1])


def representative(a):
    # (t-4)(t^2+3t-52)=38. Return omega times the square in the plan.
    inverse = (1,3,-52)
    assert mul((1,-4),inverse) == (0,0,38)
    omega = mul((-1,-6,86),(-1,-6,78))
    z = mul((1,-3),(1,a),inverse)
    numerator = mul(omega,z,z)
    assert all(v%(8*38)**2 == 0 for v in numerator)
    return tuple(v//(8*38)**2 for v in numerator)


def certificate():
    assert representative(-5) == DELTA
    assert mul((4,-27),(12,-35)) == DELTA
    assert [w.resultant(w.G,g) for g in ((4,-27),(12,-35))] == [1,625]
    # Locate the three roots clear of the interval of negative values.
    assert w.poly(w.G,-9)<0<w.poly(w.G,2)
    assert w.poly(w.G,Fraction(35,12)) == Fraction(-625,1728)
    assert w.poly(w.G,Fraction(27,4)) == Fraction(-1,64)
    assert w.poly(w.G,7)>0
    assert [w.poly(w.H,x) for x in (-41,-40,0,21,24)] == [-3644,256,18496,-110,256]
    assert tuple(x%8 for x in DELTA) == (0,0,1)
    assert w.resultant(w.G,DELTA) == 5**4
    # At 5 the degree-two prime has residue norm 3, hence sign -1.
    assert w.poly(DELTA,0)%5 == 0
    assert w.resultant((1,-1,1),DELTA)%5 == 3
    # A second representative is a unit at m.
    assert w.poly(representative(-1),0)%5 == 3


def character(p,r):
    """Degree-one prime of K. Does not require good reduction of the curve."""
    assert p>5 and w.prime(p) and w.poly(w.G,r)%p==0
    value = w.symbol(w.poly(DELTA,r),p)
    assert value in (1,-1)
    return value


def point_reading(p,r):
    assert w.disc(w.H)%p
    b = w.poly(w.B,r)%p
    return w.sign(p,w.P[0],b)*w.sign(p,w.P[2],b)


def box(p,r,width):
    """Count successes and return the first by (width,u,v)."""
    count,first = 0,None
    for u in range(-width,width+1):
        # This progression includes exactly the v's which hit this root.
        start = (width-r*r-u*r)%p-width
        for v in range(start,width+1,p):
            x = m.Slip(u,v)
            q,i = m.strip(abs(x.norm()),2)
            if q==p:
                assert w.resultant(w.G,x.polynomial()) == x.norm()
                count += 1
                key = (max(abs(u),abs(v)),u,v,x.norm(),i)
                if first is None or key<first:
                    first = key
    return count,first


def run():
    certificate()
    for p,b,expected in PREDICTIONS:
        assert b == w.ROOT[p]
        r, = [r for r in range(p) if w.poly(w.G,r)%p==0 and w.poly(w.B,r)%p==b]
        a = w.symbol((b+40)*(b+32),p)
        s = point_reading(p,r)
        assert a == s == character(p,r) == expected
        n,first = box(p,r,512)
        print("p,b,r,omega sign,P1*P3,count,first (width,u,v,N,i)",p,b,r,a,s,n,first)
    original = {(p,r) for p,rr in m.schedule().items() for r in rr}
    observed, failures = set(),set()
    for p,r,x in m.produce(6):
        if not (point_reading(p,r) == character(p,r) == (-1)**m.five_bit(x)):
            failures.add((p,r))
        observed.add((p,r))
    assert observed == original and len(original)==40
    print(len(original),"discrepancies", sorted(failures))
    assert not failures
    print("38 =", mul((1,3,-52),(1,-4))[::-1])
    print("omega =", mul((-1,-6,86),(-1,-6,78))[::-1])
    for a in (-5,-1,3):
        A = representative(a)
        print("s=t+",a,"A=",A[::-1],tuple(v%4 for v in A[::-1]),w.resultant(w.G,A))


if __name__ == "__main__":
    run()
