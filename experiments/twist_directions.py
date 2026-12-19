"""Compare 2-Selmer directions under quadratic twists of Stein's curve.

The twist comparison is Mazur--Rubin 3.3. See reports/direction for the
hypotheses, identities in the common cubic and the limits on inference.
"""
from functools import lru_cache
from math import gcd, isqrt

from four import N
from parent_character import mul
import which_ten as w


# Bit i is the coefficient of P_{i+1}. The tested integer points are on
# Y'^2 = d^3 h(X'/d). Each tuple ends with the square root, descending in t.
U, V = 11, 6
D = 227*347
POINTS = {
    249: ((4240,126712,14,(-105,-1062,14326)), (4696,67888,U,(233,-474,-7638))),
    409: ((-16384,48232,U,(1813,-1074,-75358)), (12120,550352,V,(109,78,-4526))),
    921: ((-2792,4171312,4,(39,34,-1482)), (25600,1402984,V,(-57,-262,5798))),
}


def factors(d):
    """Distinct primes of a positive squarefree d, empty for 1 or repeated factors."""
    assert d>0
    left = d
    res = []
    for p in range(2,isqrt(d)+1):
        if left%p==0:
            left //= p
            if left%p==0:
                return []
            res.append(p)
    if left>1:
        res.append(left)
    return res


def dot(x,y):
    return bin(x&y).count("1")%2


@lru_cache(None)
def rows(p):
    assert w.prime(p) and N%p
    return tuple((r,sum((w.sign(p,q,r)<0)<<i for i,q in enumerate(w.P)))
                 for r in range(p) if w.poly(w.H,r)%p==0)


def kernel(forms):
    return tuple(i for i in range(16) if not any(dot(i,a) for a in forms))


def comparison(d):
    """Return total available local dimension and the common Selmer classes."""
    pp = factors(d)
    assert (pp or d==1) and d%8==1 and gcd(d,N)==1
    t = 0
    rr = []
    for p in pp:
        tests = rows(p)
        t += {0:0,1:1,3:2}[len(tests)]
        rr.extend(mask for r,mask in tests)
    return t,kernel(rr)


def dimension(t,common):
    """Prop. 3.3 when the localization cokernel has dimension at most one."""
    size = len(common)
    k = size.bit_length()-1
    assert 1<<k == size
    missing = t-(4-k)
    if missing not in (0,1):
        raise ValueError("the parity and bounds do not determine a dimension")
    return k+missing


def cubic(a,c):
    return ((a-3*c)*a-1264*c*c)*a+18496*c**3


def point(d,X,Y,mask,z):
    assert Y*Y==cubic(X,d)
    assert 0<mask<16
    target = mul((d,6*d,X-46*d),
                 *((1,6,4*x-46) for i,(x,y) in enumerate(w.P) if mask & (1<<i)))
    assert mul(z,z)==target
    # Independently check the local square classes, including the root rule.
    out = []
    for p in (5,11,13,17,227):
        assert d%p
        for r,form in rows(p):
            v = (X-d*r)%p or (3*r*r-6*r-1264)%p
            bit = int(w.symbol(v,p)==-1)
            assert bit==dot(form,mask)
            out.append(str(bit))
    return "".join(out)


def screen():
    print("d square_at_5_17 dim primes:rows_on_P kernel_at_17 all_survivors")
    for d in range(9,2000,8):
        pp = factors(d)
        if not pp:
            continue
        t,kk = comparison(d)
        if t in (1,2) and len(kk)==2**(4-t):
            tags = ",".join(str(p)+":"+".".join(str(v) for _,v in rows(p)) for p in pp)
            line = "".join(s for s,k in (("U",U),("V",V),("W",U^V)) if k in kk)
            print(d,int(all(w.symbol(d,p)==1 for p in (5,17))),t,tags,
                  line or "-",",".join(map(str,kk)))


def run():
    print("p root mask values on P1 P2 U V")
    for p in (3,5,11,13,17,83,89,163,227,307,347,409):
        data = rows(p)
        if not data:
            print(p,"inert")
        for r,x in data:
            print(p,r,x,"".join(str(dot(a,x)) for a in (1,2,U,V)))
    assert rows(227)==((75,8),)
    assert kernel(tuple(v for r,v in rows(17)))==tuple(sorted((0,U,V,U^V)))
    assert all(w.symbol(D,p)==1 for p in (5,17,307))
    assert all(w.symbol(249*921,p)==1 for p in (5,11,13,17,117223))
    print("d sign t common masks Selmer dimension")
    for d in (1,89,489,249,409,921,681,D,249*D,409*D,921*D):
        t,kk = comparison(d)
        print(d,w.symbol(-N,d),t,kk,dimension(t,kk))
        for P in POINTS.get(d,()):
            assert P[2] in kk
            print("  X' Y' mask sqrt, signs 5 11 13 17(0,8,12) 227",*P,point(d,*P))


if __name__=="__main__":
    run()
