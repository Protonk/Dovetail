"""Enclose g(0) or g''(0)/2 on positive twists. See reports/direction/bounds.md."""
from math import gcd, isqrt

from charles import trace_lines
from companions import ceil, fourier, pi_hi, pi_lo, sqrt_box
from four import C, N
from strip import S, exp_box, multiply, up
from which_ten import symbol


LIMIT = 380000
MESH = 8
BITS = 128
Q = 1 << BITS
UNITS = 10**6
CASES = ((89,0), (489,0), (249,2), (409,2), (921,2))


def base_coefficients():
    """C counts are optional. 117223 is multiplicative, with no p correction."""
    lines = trace_lines(LIMIT)
    traces = dict(tuple(map(int,l.split())) for l in lines) if lines else None
    if traces:
        assert traces[117223] == 1
    return fourier(C,LIMIT,1,{2:-1,117223:1},traces=traces)


def qpower(q,n):
    """Upper bound for Q*(q/Q)^n, for n >= 0."""
    value = Q
    while n:
        if n%2:
            value = up(value*q,Q)
        n //= 2
        if n:
            q = up(q*q,Q)
    return value


def sample(a,t):
    """H(v) in units 1/Q. Return the finite interval, tail cost and term count."""
    l,r = t
    assert S < 78000*l and l<=r<=4096*S
    m = min(LIMIT,up(52*S,l))
    assert 0<m<len(a)
    lo,hi = exp_box(l,r)
    q,qhi = Q*S//hi,up(Q*S,lo)
    assert 0<=q<=qhi<Q and 78001*(Q-qhi)>=Q
    total = 0
    for i in range(m,0,-1):
        total = (q*(total+(a[i]<<BITS))) >> BITS
    # The global bound 78001 on 1/(1-q) loses too much at late nodes.
    error = up(4*Q**3*(qhi-q),(Q-qhi)**3)
    finite = multiply((total-error,total+m+error),t)
    # Divisor bound through 4m and 2n thereafter.
    R = isqrt(4*m-1)+1
    assert R<=1233
    z = qpower(qhi,m)
    tail = up(2*R*(R*r+9*S)*z,S) + 2*(4*m+1+78000)*qpower(z,4)
    return finite,tail,m


def enclose(base,d,j):
    assert (d,j) in CASES and gcd(d,N)==1 and d%8==1
    assert all(d%(p*p) for p in range(2,isqrt(d)+1))
    assert symbol(-N,d)==1
    assert len(base)==LIMIT+1 and base[1]==1
    signs = [symbol(i,d) for i in range(d)]
    a = [x*signs[i%d] for i,x in enumerate(base)]
    root_l,root_h = sqrt_box(N,N)
    t = int(2*pi_lo*S/(d*root_h)),ceil(2*pi_hi*S/(d*root_l))
    step = exp_box(S//MESH,S//MESH)
    left = right = tail = terms = 0
    for k in range(16*MESH+1):
        if k:
            t = multiply(t,step)
        elif j:
            continue
        (l,u),cost,m = sample(a,t)
        weight = k*k if j else 2 if k else 1
        left += weight*l
        right += weight*u
        tail += weight*cost
        terms += m
    assert t[0] > 100*S
    scale = Q*MESH**(j+1)
    # Grid discretization and omitted samples together cost < 10^-10.
    other = up(scale,10**10)
    finite = left*UNITS//scale, up(right*UNITS,scale)
    bounds = (left-tail-other)*UNITS//scale, up((right+tail+other)*UNITS,scale)
    return terms,finite,up(tail*UNITS,scale),bounds


def run(base=None):
    if base is None:
        base = base_coefficients()
    print("E twists, c=2*pi/(d*sqrt(234446)), sign +1, g(z)=c^(-z) Gamma(1+z) L(1+z)")
    print("v=k/8 through 16, up to",LIMIT,"terms per sample, 128-bit fractional Horner")
    print("d j terms finite_interval Fourier_tail full_interval in units 1e-6 for g^(j)(0)/j!")
    for d,j in CASES:
        print(d,j,*enclose(base,d,j))


if __name__=="__main__":
    run()
