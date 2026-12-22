"""Two-test reader for a list of retained zero brackets.

Pass their left endpoints in hundredths on the command line.
The arithmetic functions below are the reader-only routines from the
22 December 2026 working packet, signs.py and trace.py.
No equation, sign producer, private source or zero table is used.
"""
from fractions import Fraction as F
from math import factorial, isqrt, comb

if not __debug__:
    raise RuntimeError("Run without -O")

N = 234446
S = 2**1024
STEP = 32
LAST = 10 * STEP
w = F(2, 5)
pi_lo, pi_hi = F(3141592653589793, 10**15), F(3141592653589794, 10**15)



def atan(d,m):
    return sum(F((-1)**j,(2*j+1)*d**(2*j+1)) for j in range(m))


assert pi_lo < 16 * atan(5, 12) - 4 * atan(239, 13)
assert pi_hi > 16 * atan(5, 13) - 4 * atan(239, 12)


def up(n,d):
    return -(-n//d)

def ceiling(q):
    return up(q.numerator,q.denominator)

def cosine_steps(omega):
    assert 0<omega<=16
    x=omega/STEP
    hi=sum((-x*x)**j/factorial(2*j) for j in range(91))
    lo=hi-x**182/factorial(182)
    c=int(lo*S),ceiling(hi*S)
    assert c[0]>0
    prev=S,S
    now=c
    for k in range(LAST):
        yield now
        a,b=box_product(now,c)
        prev,now=now,(2*a-prev[1],2*b-prev[0])

def box_product(a,b):
    products=[x*y for x in a for y in b]
    return min(products)//S,up(max(products),S)

def f_box(w):
    x=w/6
    assert 0<x<3
    hi=sum((-x*x)**j/factorial(2*j+1) for j in range(17))
    lo=hi-x**34/factorial(35)
    assert lo>0
    return lo**4,hi**4

def exp_bounds(x):
    assert 0<=x<=12
    lo=sum(x**j/factorial(j) for j in range(101))
    return lo,lo+x**101/factorial(101)/(1-x/102)

def cost():
    # Bracket gamma_E by H_m - log m - 1/m and H_m - log m.
    m=100000
    L=F('11.5129254649')
    assert exp_bounds(L)[1]<m<exp_bounds(L+F('0.0000000001'))[0]
    unit=10**17
    h=F(sum(unit//n for n in range(1,m+1)),unit)
    eu_lo,eu_hi=h-L-F('0.0000000001')-F(1,m),h+F(m,unit)-L
    # Bracket log(sqrt(N)/(2*pi*(1-exp(-2/3)))) and log 2.
    v,w=exp_bounds(F(2,3))
    a,b=F('5.0649612453'),F('5.0649612454')
    assert (exp_bounds(a)[1]*2*pi_hi*(1-1/w))**2<N
    assert N<(exp_bounds(b)[0]*2*pi_lo*(1-1/v))**2
    l,r=F('0.69314718055'),F('0.69314718057')
    assert exp_bounds(l)[1]<2<exp_bounds(r)[0]
    # Integrate g(x)/(exp(x)-1), g = 2 - h(x), on 0..2/3.
    # 1/x term for g(0)=-2 on second piece is accounted for by -2 log 2.
    def poly(j):
        return sum(d*(y**(k+j+1)-x**(k+j+1))/(k+j+1)
                   for x,y,g in [(F(0),F(1,3),[0,0,27,-F(81,2)]),
                                 (F(1,3),F(2,3),[-2,18,-27,F(27,2)])]
                   for k,d in enumerate(g) if d and k+j+1)
    z=poly(-1)-poly(0)/2+poly(1)/12
    return 4*(a-eu_hi-r)+2*(z-poly(3)/720),4*(b-eu_lo-l)+2*z

def decimal_box(pair,places):
    a,b=pair
    u=10**places
    def fmt(n):
        k,m=divmod(abs(n),u)
        return ('-' if n<0 else '')+str(k)+'.'+str(m).zfill(places)
    return fmt((a*u)//1),fmt(ceiling(b*u))

def lograt(z):
    # Round out to a denominator 10^16, then bound log by atanh.
    scale=10**16
    def single(y):
        k=0
        while y<1:y*=2;k-=1
        while y>2:y/=2;k+=1
        v=(y-1)/(y+1)
        return k*F('0.69314718056')+2*sum(v**j/j for j in range(1,41,2))
    x=(z*scale)//1
    assert F(1,32)<z<2**20
    # |log 2 - .69314718056|<1e-11 (sharper check below), |k|<=20.
    return single(F(x,scale))-F(3,10**10),single(F(x+1,scale))+F(3,10**10)

def piece(mid,shift):
    # Polynomial for h(x+shift) at mid, in increasing powers of x.
    s=1 if mid+shift>0 else -1
    z=abs(mid+shift)
    c=[2,0,-27,F(81,2)] if z<F(1,3) else [4,-18,27,-F(27,2)] if z<F(2,3) else [0]*4
    return [sum(F(c[j])*comb(j,i)*s**j*shift**(j-i) for j in range(i,4)) for i in range(4)]

def value(p,x):
    return sum(a*x**i for i,a in enumerate(p))

def cos_cost():
    assert exp_bounds(F('0.69314718055'))[1]<2<exp_bounds(F('0.69314718057'))[0]
    m=100000
    H=F(sum(10**17//j for j in range(1,m+1)),10**17)
    logm=lograt(F(m))
    gamma=H-logm[1]-F(1,m),H+F(m,10**17)-logm[0]
    end=F(2,3)+w
    ex=exp_bounds(end)
    u=isqrt(N*10**32)
    left=lograt(F(u,10**16)/(2*pi_hi*(1-1/ex[1])))[0]
    right=lograt(F(u+1,10**16)/(2*pi_lo*(1-1/ex[0])))[1]
    c=value(piece(0,w),F(0))
    lo,hi=c*(left-gamma[1]),c*(right-gamma[0])
    knots=sorted({F(0)}|{i*F(1,3)+d for i in range(-2,3) for d in (w,-w) if i*F(1,3)+d>0})
    area=0
    previous=c
    for a,b in zip(knots,knots[1:]):
        p=[(i+j)/2 for i,j in zip(piece((a+b)/2,w),piece((a+b)/2,-w))]
        assert value(p,a)==previous
        previous=value(p,b)
        area+=sum(d*(b**(k+1)-a**(k+1))/(k+1) for k,d in enumerate(p))
        g=[-d for d in p]
        g[0]+=c
        for i,d in enumerate(g):
            for j,h in [(-1,F(1)),(0,-F(1,2)),(1,F(1,12))]:
                n=i+j+1
                if not d:continue
                if n:
                    lo+=d*h*(b**n-a**n)/n
                    hi+=d*h*(b**n-a**n)/n
                else:
                    l,r=lograt(b/a)
                    lo+=min(d*l,d*r)
                    hi+=max(d*l,d*r)
    assert area==F(1,2) and previous==0 and knots[-1]==end
    # |g| <= 2, reciprocal exponential remainder <= x^3/720.
    err=2*end**4/2880
    return 2*(lo-err),2*(hi+err)


def observations(indices):
    """Enclosed constants and independent mass lower bounds."""
    c0, cw = cost(), cos_cost()
    ell = F('0.69314718055'), F('0.69314718057')
    assert F(2, 3) < ell[0]
    assert exp_bounds(F(2, 3) + w)[1] < 3
    assert 0 < ell[0] - w < ell[1] - w < F(1, 3)
    p = piece(ell[0], -w)
    k = ell[0] * value(p, ell[1]) / 2, ell[1] * value(p, ell[0]) / 2
    assert k[0] > 0

    eta = F(1, 100)
    center_mass = f_box(eta)[0] * (2 - (eta * w)**2 / 2)
    masses = {}
    last = eta
    for i in sorted(indices):
        a, b = F(i, 100), F(i + 1, 100)
        assert last <= a < b < 18 and b < 6 * pi_lo
        last = b
        steps = cosine_steps(w * (a + b) / 2)
        for _ in range(32):
            l, r = next(steps)
        error = w * (b - a) / 2
        mass = 2 * f_box(b)[0]
        masses[i] = (mass * max(0, 1 + F(l, S) - error),
                     mass * max(0, 1 - F(r, S) - error))
    return c0, cw, k, center_mass, masses


def coefficient_bounds(c0, cw, k, plus, minus):
    return min((minus - c0[1] + cw[0]) / x for x in k), max(
        (c0[1] + cw[1] - plus) / x for x in k)


def read(indices, central_count=4):
    assert central_count >= 0
    c0, cw, k, center_mass, masses = observations(indices)
    plus = central_count * center_mass + sum(p for p, m in masses.values())
    minus = sum(m for p, m in masses.values())
    return coefficient_bounds(c0, cw, k, plus, minus)


if __name__ == '__main__':
    import argparse

    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('starts', nargs='*', type=int, help='retained left endpoints in hundredths')
    parser.add_argument('--central-count', type=int, default=4)
    args = parser.parse_args()
    lo, hi = read(args.starts, args.central_count)
    print('a_2 interval', *decimal_box((lo, hi), 9))
    print('multiplicative candidates', [a for a in (-1, 1) if lo <= a <= hi])
