"""Compare the degree-one prime generators in reports/fable-04 at all places over 2."""
from ast import literal_eval
from functools import lru_cache
from itertools import product
from pathlib import Path


HERE = Path(__file__).resolve().parents[1]/"reports/fable-04"
ONE = (1,0,0,0)
TAU = (0,1,0,0)


def power_numerator(x):
    """Ascending powers of tau, common denominator 16."""
    a,b,c,d = x
    return 16*a, 16*b+8*c+2*d, 8*c-4*d, 2*d


def integral(v):
    """Coordinates on 1, tau, (tau^2+tau)/2, (tau^3-2*tau^2+tau)/8."""
    a,b,c,d = v
    D = d//2
    C = (c+4*D)//8
    B = (b-8*C-2*D)//16
    result = (a//16,B,C,D)
    assert power_numerator(result) == tuple(v)
    return result


def divide(x,n):
    assert all(a%n == 0 for a in x)
    return tuple(a//n for a in x)


def mul(x,y):
    u,v = power_numerator(x),power_numerator(y)
    out = [0]*7
    for i,j in product(range(4),repeat=2):
        out[i+j] += u[i]*v[j]
    for k in (6,5,4):
        for j,c in enumerate((-256,120,3,-2)):
            out[k-4+j] += c*out[k]
    return integral(divide(out[:4],16))


def reduced(x,r=1):
    return tuple(r*t%8 for t in x)


@lru_cache(None)
def squares():
    return {reduced(mul(x,x)):x for x in product(range(8),repeat=4)}


EPS = integral((-1090089232,116378880,55493376,11712352))


def compare(y):
    """For a unit y above 2, test rational scalars and global units modulo squares."""
    assert mul(y,y) != (0,0,0,0)
    # y is a unit mod 2 precisely when it has an inverse in the finite ring.
    assert any(all((a-b)%2==0 for a,b in zip(mul(y,v),ONE))
               for v in product(range(2),repeat=4))
    return [(r,e,squares()[z]) for r in (1,3,5,7) for e,u in enumerate((ONE,EPS))
            for z in [reduced(mul(y,u),r)] if z in squares()]


def records():
    for name in ("quartic-both.txt","extra.txt"):
        for line in (HERE/name).read_text().splitlines():
            if " num " in line:
                head,values = line.split(" num ")
                v,g = values.split(" char ")
                yield int(head.split()[0]),literal_eval(v),literal_eval(g.split(" res ")[0])


def generators():
    return {d:integral(v) for d,v,_ in records()}


def clearing(d):
    # Return a linear element A and a square adjustment S^2/k.
    if d == 341929:
        s = TAU
        for i in (-1,-1,-1,1,1):
            s = mul(s,(i,1,0,0))
        return (-88,-27,0,0),s,8192
    assert d == 274481
    q = integral(tuple(16*i for i in (-116,-4,1,1)))
    return (10,13,0,0),mul((-1,1,0,0),q),32


def corrected(d,x):
    a,s,k = clearing(d)
    return divide(mul(mul(s,s),mul(a,x)),k)


def local():
    data = generators()
    print("eps basis",EPS,"res",reduced(EPS))
    for d,x in data.items():
        print(d,x,reduced(x),"match 118081",compare(mul(x,data[118081])))


def linear(d):
    data = generators()
    print("S",clearing(d)[1])
    y = corrected(d,data[d])
    print("B",y,"res",reduced(y),"matches",compare(y))
    if d == 341929:
        for i,x in data.items():
            print(i,compare(mul(x,data[d])))
    else:
        print("compare with 118081")
        y = corrected(d,data[118081])
        print("B",y,"res",reduced(y),"matches",compare(y))


if __name__=="__main__":
    local()
    linear(341929)
    linear(274481)
