"""Extra prime in Which Ten? Search once, then verify the chosen element exactly."""
from math import isqrt

import which_ten as w

COEFFICIENTS = (16,-52,85)
STEP = (18,54,0,18)


def candidates():
    # Exploratory screen. Signs at three trial arguments are not a proof.
    for a in range(-299,301,4):
        if a%17:
            continue
        for b in range(-300,301,4):
            for c in range(-300,301,4):
                if (a+9*b+81*c)%11 or (a+4*b+16*c)%19:
                    continue
                n = w.resultant(w.G,(c,b,a))
                if n<=0 or n%3553:
                    continue
                k = isqrt(n//3553)
                if k*k*3553==n and all(a*1000000+b*x*1000+c*x*x>0
                                        for x in (-8650,2700,6750)):
                    yield max(abs(a),abs(b),abs(c)),k,a,b,c


def first():
    print("t,b,column",4,w.poly(w.B,4)%19,*(int(w.sign(19,v,6)<0) for v in w.P))
    good = sorted(candidates())
    print("candidates with provisional signs",len(good))
    for v in good:
        print(*v)
    assert good[0][:2]==(85,125) and good[0][4:1:-1]==COEFFICIENTS


def verify():
    c,b,a = COEFFICIENTS
    assert a%4==1 and b%4==c%4==0
    assert c>0 and b*b-4*a*c<0
    norm = w.resultant(w.G,COEFFICIENTS)
    assert norm == 5**6*11*17*19
    print("norm",norm,"quadratic discriminant",b*b-4*a*c)
    for p,r,theta in ((5,0,1),(11,9,10),(17,0,12),(19,4,6)):
        assert w.disc(w.G)%p and w.poly(w.B,r)%p==theta
        assert [i for i in range(p) if w.poly(w.G,i)%p==w.poly(COEFFICIENTS,i)%p==0]==[r]
        print("p, t, root of h",p,r,theta)

    pts = w.points(19)
    assert len(pts)==28
    signs = {x:w.sign(19,x,6) for x in pts}
    assert all(signs[w.add(19,x,y)]==signs[x]*signs[y] for x in pts for y in pts)
    assert all(w.sign(11,q)*w.sign(17,q)*w.sign(19,q,6)==1 for q in w.P)
    assert all(w.sign(5,q)*w.sign(13,q)*w.sign(19,q,6)==1 for q in w.P)
    step = w.value(19,STEP)
    assert step == (8,4) and all(w.value(p,STEP) is None for p in w.SITES)
    cycle = {w.times(19,i,step) for i in range(14)}
    assert len(cycle)==14 and cycle=={q for q in pts if signs[q]==1}
    assert w.times(19,14,step) is None
    assert all({w.add(19,q,d) for d in cycle}=={x for x in pts if signs[q]==signs[x]}
               for q in pts)
    print("step at 5 11 13 17 19",*(w.value(p,STEP) for p in (*w.SITES,19)))
    print("completions",len(cycle),"records",43200*len(cycle))


if __name__=="__main__":
    first()
    verify()
