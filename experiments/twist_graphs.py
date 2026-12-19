"""Exact witnesses and exclusions for reports/three. No analytic input."""
from functools import lru_cache
from math import gcd, isqrt, prod

import which_ten as w
import twist_directions as td
from parent_character import mul


# The first four masks are 1,2,4,8 in the basis P1,...,P4 on Stein.
REP = {1:w.P[0], 2:w.P[1], 4:w.P[2], 8:w.P[3],
       14:(0,17), 13:(1,14), 7:(5,-2), 11:(4,3), 3:(6,-1),
       12:(22,83), 6:(38,207), 10:(7,3), 9:(8,7), 5:(27,118), 15:(13,30)}
# X' and Y' have denominators e^2 and e^3. The last tuple gives z in
# descending powers of t, including the factor e in the square-root identity.
POINTS = {
    177: ((3232,52840,1,4,(9,22,-270)), (5632,203320,1,3,(-47,-250,3770))),
    201: ((3568,75752,1,4,(3,10,102)), (5248,100648,1,3,(53,-2,-2462))),
    577: ((20632,1707760,1,3,(-93,-510,7790)),
          (424856,112473296,5,9,(557,-2,-24462))),
    849: ((10288,1662776,1,1,(-11,-74,946)), (16792,190864,1,11,(-13,-1470,10926))),
    1281: ((24592,648152,1,14,(-219,-2610,22114)), (25432,304912,1,1,(1,-26,202))),
    1561: ((37888,1150568,1,3,(-93,-366,6542)),
           (38900,1522676,1,15,(-4709,-20622,352126))),
    3049: ((-122152,708944,1,14,(-2611,-16546,230738)),
           (60784,891880,1,4,(-13,-150,390))),
    4201: ((68208,10413848,1,4,(51,106,-1658)), (81980,2966276,1,7,(-145,-3766,32774))),
}
for d,pair in td.POINTS.items():
    POINTS[d] = tuple((x,y,1,i,z) for x,y,i,z in pair)


# Candidate functions 0, b, a, a+b on the two coordinates at 17.
TESTS = ((0,0,5),(0,1,227),(1,0,113),(1,1,47))


def local(i,p):
    return tuple(td.dot(form,i) for _,form in td.rows(p))


def actual(d,x,e,p):
    """Signs from the numerator of X', including poles and roots."""
    assert d%p and gcd(x,e)==1
    bits = []
    for r,_ in td.rows(p):
        value = (x-d*e*e*r)%p
        if not value:
            value = (3*r*r-6*r-1264)%p
        assert value
        bits.append(int(w.symbol(value,p)<0))
    return tuple(bits)


def point(d,x,y,e,i,z):
    assert 0<i<16 and e>0 and y*y==td.cubic(x,d*e*e)
    c = d*e*e
    target = mul((c,6*c,x-46*c),
                 *((1,6,4*u-46) for j,(u,v) in enumerate(w.P) if i & (1<<j)))
    assert mul(z,z)==target and any(z)
    for p in (5,11,13,17,47,73,113,137,227,3947):
        assert actual(d,x,e,p)==local(i,p)
    return i


def representatives():
    # The old descent bounds this space by 16. These four bits separate it.
    assert len({(local(i,17),local(i,5),local(i,11)) for i in range(16)})==16
    assert set(REP)==set(range(1,16))
    for a,b,p in TESTS:
        assert len(td.rows(p))==1
        for i in range(16):
            x,_,y = local(i,17)
            assert local(i,p)==(local(i,5)[0] ^ (a*x) ^ (b*y),)
    for i,(x,y) in REP.items():
        assert y*y+x*y==x**3-x*x-79*x+289
        for p in (17,5,11):
            assert actual(1,4*x,1,p)==local(i,p)


@lru_cache(None)
def quartic(i):
    x,y = REP[i]
    c = 1-3*x
    f = (1,2,2*c+1,2*c-4*(2*y+x),c*c-4*(3*x*x-x-79+y))
    derivative = tuple((4-k)*a for k,a in enumerate(f[:-1]))
    assert w.resultant(f,derivative)==1024*117223
    return f


def norm(i,a,b):
    return sum(c*a**(4-j)*b**j for j,c in enumerate(quartic(i)))


@lru_cache(None)
def line(i,j):
    """Primitive slope a/b through -REP[i] and P_j, j one-based."""
    x,y = REP[i]
    u,v = w.P[j-1]
    a,b = v+y+x,u-x
    assert b
    g = gcd(a,b)*(1 if b>0 else -1)
    a,b = a//g,b//g
    n = norm(i,a,b)
    assert n>0 and isqrt(n)**2==n
    return a,b,isqrt(n)


@lru_cache(None)
def root(i,p):
    assert not td.rows(p)  # good odd and inert in the cubic
    r, = (t for t in range(p) if w.poly(quartic(i),t)%p==0)
    return r


def residues(i,j,primes):
    a,b,_ = line(i,j)
    return tuple(w.symbol(a-b*root(i,p),p) for p in primes)


def exclusion(i,primes):
    """A zero residue gives no certificate. Try another line."""
    for j,(u,v) in enumerate(w.P,1):
        if u!=REP[i][0] and prod(residues(i,j,primes))==-1:
            return j
    return None


def classes(d):
    """Check all cosets, returning the plane and one obstruction per other coset."""
    t,s = td.comparison(d)
    assert w.symbol(-td.N,d)==1
    a,b = (point(d,*rec) for rec in POINTS[d])
    plane = {0,a,b,a^b}
    assert len(plane)==4 and plane<=set(s)
    obstructed = {}
    covered = set(plane)
    if t==0:
        primes = td.factors(d)
        for i in (1,2,4,8,14,7,5):
            if i in covered:
                continue
            j = exclusion(i,primes)
            if j:
                obstructed[i] = j
                covered.update(i^x for x in plane)
        assert len(obstructed)==3
    else:
        assert t==2 and td.dimension(t,s)==2
    assert covered==set(s)
    return tuple(sorted(plane)),obstructed


def replies(space,p=17,q=5):
    return {(local(i,p),local(i,q)) for i in space}


def silent(space):
    return [p for a,b,p in TESTS if all(local(i,p)==(0,) for i in space)]


def rule(space,p=17,q=5):
    assert len(td.rows(p))==3 and len(td.rows(q))==1
    pairs = replies(space,p,q)
    if len(pairs)!=4 or len({x for x,y in pairs})!=4:
        return None
    f = dict(pairs)
    return "".join(str(f[x][0]) for x in ((1,1,0),(0,1,1),(1,0,1)))


def screen():
    """Exploratory retry of the inert screen. Supersets need not be subgroups."""
    representatives()
    print(REP)
    for d in range(9,6000,8):
        pp = td.factors(d)
        if not pp or w.symbol(d,5)!=1 or td.comparison(d)[0]!=0:
            continue
        ok = [0]+[i for i in range(1,16) if exclusion(i,pp) is None]
        width = len({local(i,17) for i in ok})
        label = rule(ok) if width==len(ok)==4 else ""
        print(d,w.symbol(d,17),ok,width,*([label] if label else []))


def run():
    representatives()
    planes = {}
    for d in sorted(POINTS):
        space,obstructed = classes(d)
        planes[d] = space
        pp = td.factors(d)
        print("d",d,"primes",pp,"local square signs",w.symbol(d,17),w.symbol(d,5),
              "Selmer size",len(td.comparison(d)[1]))
        for rec in POINTS[d]:
            print("  X Y e mask z",*rec)
        for i,j in obstructed.items():
            print("  exclude",i,"helper",j,"a b sqrtNorm",*line(i,j),
                  "roots",*(root(i,p) for p in pp),"signs",*residues(i,j,pp))
        print("  rational",space,"size at 17",len({local(i,17) for i in space}),
              "size at 17,5",len(replies(space)),"rule",rule(space) or "-",
              "zero on all rational classes",silent(space))
    for p in (5,11,13,17,47,73,113,137,227,3947):
        print("prime",p,"(root,mask)",td.rows(p))
    for p in (137,3947):
        for d in (249,409):
            assert w.symbol(d,p)==w.symbol(d,5)==1
            print("d",d,"rule at",p,"and 5",rule(planes[d],p))
    for q in (5,11,13,73):
        print("Stein 17 and",q,"bits on U,V",*local(td.U,q),*local(td.V,q),
              "joint size",len(replies(range(16),17,q)))


if __name__=="__main__":
    import sys
    if sys.argv[1:]==["--screen"]:
        screen()
    elif len(sys.argv)==1:
        run()
    else:
        raise SystemExit("usage: twist_graphs.py [--screen]")
