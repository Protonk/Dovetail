"""Optional replay of the sign and point screens for reports/one."""
from math import gcd, isqrt

from one_pair import PAIRS, REP, factors, linear_roots, local, quartic, root, sign, twist_point, w


def candidates(limit):
    for d in range(9,limit,8):
        pp = factors(d)
        if not pp or 117223 in pp or any(linear_roots(w.H,p)!=() for p in pp):
            continue
        if all(sign(i,j,pp)==1 for i,j in PAIRS):
            assert sign(13,11,pp)==1
            yield d,pp


def lattice(d,i):
    """Reduce the lattice a == b*r (mod d), using a^2 + 25 b^2."""
    r,m = 0,1
    for p in factors(d):
        r += m*((root(i,p)-r)*pow(m,-1,p)%p)
        m *= p
    assert d==m
    a,b,c,e = d,0,r,1
    while True:
        if a*a+25*b*b < c*c+25*e*e:
            a,b,c,e = c,e,a,b
        # Nearest integer with ties to even.
        den = c*c+25*e*e
        k,rem = divmod(a*c+25*b*e,den)
        if 2*rem>den or (2*rem==den and k%2):
            k += 1
        if not k:
            break
        a,b = a-k*c,b-k*e
    assert abs(a*e-b*c)==d and (a-r*b)%d==(c-r*e)%d==0
    return a,b,c,e


def box(d,k):
    out = {}
    coeffs = [(x,y) for x in range(k+1) for y in range(-k,k+1) if gcd(x,y)==1]
    for i in sorted(REP):
        a,b,c,e = lattice(d,i)
        _,_,f,g,h = quartic(i)
        for u,v in coeffs:
            x,y = a*u+c*v,b*u+e*v
            if not y or gcd(x,y)!=1:
                continue
            n = (((x+2*y)*x+f*y*y)*x+g*y**3)*x+h*y**4
            assert n%d==0
            n //= d
            if n>0 and isqrt(n)**2==n:
                out[i] = (x,y,isqrt(n))
                break
    return out


def show(d,k):
    record = box(d,k)
    for i,triple in record.items():
        twist_point(d,i,triple)
    print(d,record,sorted({local(i,17) for i in record}))


if __name__=="__main__":
    import argparse
    parser = argparse.ArgumentParser()
    parser.add_argument("screen",choices=("candidates","million","firstbox","wide","nextbox"))
    name = parser.parse_args().screen
    cap = 1000000 if name in ("nextbox","million") else 100000
    for d,pp in candidates(cap):
        if name in ("candidates","million"):
            print(d,*pp)
        elif name!="wide" or d!=23689:
            show(d,{"firstbox":96,"wide":420,"nextbox":24}[name])
