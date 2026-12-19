"""One entry of the Cassels--Tate pairing. See reports/one for the proof."""
from fractions import Fraction
from functools import lru_cache
from itertools import combinations
from math import gcd, isqrt, prod

from twist_graphs import (REP, TESTS, actual, classes, local, norm, quartic,
                          representatives, silent)
from twist_directions import U, V, comparison, cubic, factors, rows
import which_ten as w


BASIS = (1,2,4,8)
PAIRS = tuple(combinations(BASIS,2))
OLD = (201,249,409,849,1281,1561,3049,4201)
# Integral primitive slope numerator, denominator, square root after dividing by d.
SLOPES = {
    23689: {2:(3,-4,1), 11:(-5,3,1), 13:(-18,1,2), 14:(-5,-4,1)},
    118081: {8:(-265,-24,247), 9:(821,-145,481)},
    132697: {3:(2128,-1233,57161), 9:(-12347,2318,67175), 10:(2857,-701,4606)},
    341929: {8:(28,15,2), 9:(-100,241,1127), 11:(290,97,49), 6:(167,-22,1)},
}
SITES = (17,5,47,113,227)


@lru_cache(None)
def line(i,j):
    """The line from -P to Q, with P of mask i and Q of mask j."""
    x,y = REP[i]
    u,v = REP[j]
    a,b = v+y+x,u-x
    assert b
    g = gcd(a,b)*(1 if b>0 else -1)
    a,b = a//g,b//g
    n = norm(i,a,b)
    assert n>0 and isqrt(n)**2==n and n%117223
    return a,b


def trim(f):
    while f and not f[-1]:
        f.pop()
    return f


def remainder(g,f,p):
    """Monic f. Both polynomials given in ascending powers."""
    while len(g)>=len(f):
        a = g.pop()
        for i in range(1,len(f)):
            g[-i] = (g[-i]-a*f[-i-1])%p
    return trim(g)


@lru_cache(None)
def linear_roots(poly,p):
    """Compute gcd(poly, X^p-X). Return None in degree at least two."""
    assert poly[0]==1
    f = list(poly[::-1])
    z = [1]
    for bit in bin(p)[2:]:
        g = [0]*(2*len(z)-1)
        for i,a in enumerate(z):
            for j,b in enumerate(z):
                g[i+j] += a*b
        if bit=="1":
            g = [0]+g
        z = remainder([a%p for a in g],f,p)
    z += [0,0]
    z[1] = (z[1]-1)%p
    trim(z)
    while z:
        a = pow(z[-1],-1,p)
        z = [v*a%p for v in z]
        f,z = z,remainder(f,z,p)
    if len(f)==1:
        return ()
    if len(f)==2:
        return ((-f[0])%p,)
    return None


def root(i,p):
    assert p>2 and p!=117223 and linear_roots(w.H,p)==()
    r, = linear_roots(quartic(i),p)
    assert w.poly(quartic(i),r)%p==0
    return r


@lru_cache(None)
def unit(i,j,p):
    """Hensel lift until the unit part of the line can be read."""
    r = root(i,p)
    a,b = line(i,j)
    f = quartic(i)
    der = sum((4-k)*c*r**(3-k) for k,c in enumerate(f[:-1]))
    power,order = 1,0
    while (a-b*r)%(power*p)==0:
        power *= p
        order += 1
        assert norm(i,a,b)%power==0
        r = (r-w.poly(f,r)*pow(der,-1,p))%(power*p)
        assert w.poly(f,r)%(power*p)==0
    assert order%2==0
    return order,r,(a-b*r)//power


def sign(i,j,primes):
    if i*j==0 or i==j:
        return 1
    return prod(w.symbol(unit(i,j,p)[2],p) for p in primes)


def table(primes):
    """Compute all ordered entries. Reconstruct them from six independent entries."""
    entries = {(a,b):int(sign(a,b,primes)<0) for a,b in PAIRS}
    def value(i,j):
        return sum(v*((bool(i&a) and bool(j&b)) ^ (bool(i&b) and bool(j&a)))
                   for (a,b),v in entries.items())%2
    for i in REP:
        for j in REP:
            assert sign(i,j,primes)==(-1)**value(i,j)
    radical = tuple(i for i in range(16) if not any(value(i,j) for j in BASIS))
    vrow = sum(i*value(i,V) for i in BASIS)
    assert value(U,V)==int(sign(U^V,U,primes)<0)
    return "".join(map(str,entries.values())),radical,vrow


def twist_point(d,i,triple):
    """Recover Q minus its conjugate, up to sign, from the slope equation."""
    a,b,k = triple
    assert k>0 and b and gcd(a,b)==1 and norm(i,a,b)==d*k*k
    t,z = Fraction(a,b),Fraction(k,b*b)
    x,y = REP[i]
    s = t*t+t+1-3*x
    A = (2*t+1)*s-2*(2*y+x)
    X = (A/z)**2+d*(3-8*x-4*s)
    e = isqrt(X.denominator)
    assert e*e==X.denominator
    n = X.numerator
    m = isqrt(cubic(n,d*e*e))
    assert m>0 and m*m==cubic(n,d*e*e)
    for p in SITES+(11,):
        assert actual(d,n,e,p)==local(i,p)
    return n,m,e


def span(masks):
    out = {0}
    for i in masks:
        out |= {j^i for j in out}
    return tuple(sorted(out))


def run():
    representatives()
    print("basis masks 1 2 4 8, entries ordered",PAIRS)
    for d in (1,)+OLD+tuple(SLOPES):
        pp = factors(d)
        assert (pp or d==1) and comparison(d)==(0,tuple(range(16)))
        assert all(d%p for p in SITES)
        entries,rad,vrow = table(tuple(pp))
        if d==1:
            known = tuple(range(16))
        elif d in OLD:
            known = classes(d)[0]
            assert rad==known
        else:
            known = span(SLOPES[d])
            for i,t in SLOPES[d].items():
                print("  d mask slope X Y e",d,i,t,*twist_point(d,i,t))
        assert set(known)<=set(rad)
        places = [w.symbol(d,p) for p in SITES]
        widths = len({local(i,17) for i in known})
        print("d",d,"local square signs",*places,"prime/unique root",
              [(p,root(U^V,p)) for p in pp])
        print("  matrix",entries,"V row",vrow,"4-Selmer image",rad)
        print("  exhibited",known,"width at 17",widths,"still possible",silent(known))
        if widths==4 and vrow:
            prime, = silent(known)
            assert rows(prime)[0][1]==vrow and rad==known
    print("reverse line at 37, order lifted_root unit",*unit(U,U^V,37))


if __name__=="__main__":
    run()
