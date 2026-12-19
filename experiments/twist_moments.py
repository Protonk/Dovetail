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
EXTRA = ((177,2), (201,2), (577,2), (849,2))
LARGER = ((1281,2), (1561,2), (3049,2), (4201,2))
BLOCK = 5000
END = 6*LIMIT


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


def extend(base,end,refine=False):
    """Extra signed terms and absolute remainder after the last trace."""
    last = len(base)-1
    assert 117223 <= last < end < (last+1)**2 and base[1]==1
    assert not refine or 2*last<=end
    # A small prime divisor for every composite index beyond last.
    divisor = [0]*(end+1)
    for p in range(2,isqrt(end)+1):
        if divisor[p]==0:
            for i in range(p*p,end+1,p):
                divisor[i] = p
    a = list(base)
    for n in range(last+1,end+1):
        p = divisor[n]
        if p==0:
            a.append(isqrt(4*n))
        else:
            j = n//p
            correction = p*a[j//p] if p!=2 and p!=117223 and j%p==0 else 0
            a.append(a[p]*a[j]-correction)
    signed = []
    if refine:
        for n in range(last+1,2*last+1):
            # Every composite here has all its prime factors in base.
            signed.append(a[n] if divisor[n] else 0)
            if divisor[n]:
                a[n] = 0
    return base+signed, [abs(v) for v in a[last+1:]]


def tail_blocks(base,refine=False):
    assert len(base)==LIMIT+1 and (END-LIMIT)%BLOCK==0
    signed,a = extend(base,END,refine)
    return signed,tuple(sum(a[i:i+BLOCK]) for i in range(0,len(a),BLOCK))


def tail_bound(m,r,q,inverse):
    """Divisor bound through 4m, then 2n. In units 1/Q."""
    R = isqrt(4*m-1)+1
    assert R<=3020
    harmonic = 9 if R<=1233 else 10
    z = qpower(q,m)
    return up(2*R*(R*r+harmonic*S)*z,S) + 2*(4*m+1+inverse)*qpower(z,4)


def sample(a,t,blocks=None):
    """H(v) in units 1/Q. Return the finite interval, tail cost and term count."""
    l,r = t
    inverse = 330000 if blocks is not None else 78000
    assert S < inverse*l and l<=r<=4096*S
    cut = min(LIMIT,up(52*S,l))
    m = len(a)-1 if blocks is not None and cut==LIMIT else cut
    assert 0<m<len(a)
    lo,hi = exp_box(l,r)
    q,qhi = Q*S//hi,up(Q*S,lo)
    assert 0<=q<=qhi<Q and (inverse+1)*(Q-qhi)>=Q
    total = 0
    for i in range(m,0,-1):
        total = (q*(total+(a[i]<<BITS))) >> BITS
    # The global bound 78001 on 1/(1-q) loses too much at late nodes.
    error = up(4*Q**3*(qhi-q),(Q-qhi)**3)
    finite = multiply((total-error,total+m+error),t)
    tail = tail_bound(cut,r,qhi,inverse)
    if cut==LIMIT and blocks is not None:
        assert len(blocks)*BLOCK==END-LIMIT
        z,step = qpower(qhi,LIMIT+1),qpower(qhi,BLOCK)
        cost = 0
        for mass in blocks:
            cost += mass*z
            z = up(z*step,Q)
        tail = min(tail,up(cost*r,S)+tail_bound(END,r,qhi,inverse))
    return finite,tail,m


def enclose(base,d,j,blocks=None):
    assert (d,j) in (CASES+EXTRA+LARGER) and gcd(d,N)==1 and d%8==1
    assert ((d,j) in LARGER)==(blocks is not None)
    assert all(d%(p*p) for p in range(2,isqrt(d)+1))
    assert symbol(-N,d)==1
    assert len(base) in (LIMIT+1,2*LIMIT+1) and base[1]==1
    assert blocks is not None or len(base)==LIMIT+1
    signs = [symbol(i,d) for i in range(d)]
    a = [x*signs[i%d] for i,x in enumerate(base)]
    root_l,root_h = sqrt_box(N,N)
    t = int(2*pi_lo*S/(d*root_h)),ceil(2*pi_hi*S/(d*root_l))
    step = exp_box(S//MESH,S//MESH)
    left = right = tail = terms = 0
    height = 18 if blocks is not None else 16
    for k in range(height*MESH+1):
        if k:
            t = multiply(t,step)
        elif j:
            continue
        (l,u),cost,m = sample(a,t,blocks)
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


def run(base=None,cases=CASES,refine=False):
    if base is None:
        base = base_coefficients()
    assert cases in (CASES,EXTRA,LARGER)
    assert not refine or cases==LARGER
    blocks = None
    if cases==LARGER:
        base,blocks = tail_blocks(base,refine)
    print("E twists, c=2*pi/(d*sqrt(234446)), sign +1, g(z)=c^(-z) Gamma(1+z) L(1+z)")
    print("v=k/8 through %d, up to" % (18 if blocks else 16),len(base)-1,"terms per sample, 128-bit fractional Horner")
    if blocks:
        print("absolute tail blocks of",BLOCK,"through",END,"then divisor and geometric bounds")
    if refine:
        print("include composites only above 380000, omitted primes still charged")
    print("d j terms finite_interval Fourier_tail full_interval in units 1e-6 for g^(j)(0)/j!")
    for d,j in (cases[-1:] if refine else cases):
        print(d,j,*enclose(base,d,j,blocks))


if __name__=="__main__":
    import sys
    if sys.argv[1:]==["--three"]:
        coeffs = base_coefficients()
        run(coeffs,EXTRA)
        run(coeffs,LARGER)
        run(coeffs,LARGER,refine=True)
    elif len(sys.argv)==1:
        run()
    else:
        raise SystemExit("usage: twist_moments.py [--three]")
