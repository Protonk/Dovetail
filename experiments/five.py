"""One named twist. Chosen by the question, 18 Dec 2026, without rank data."""
from fractions import Fraction as F
from companions import (S, add_terms, ceil, exp_poly, pi_hi, pi_lo, report,
                        sqrt_box)
from small import coefficients

MODEL = (0,5,1,-50,31)
N, M = 389*25, 300


def run():
    assert MODEL == (0,5,1,-2*5**2,(5**3-1)//4)
    f = lambda t: t**3+2*t*t-8*t+2
    assert all(f(t)%5 for t in range(5))
    assert pow(5,194,389) == 1
    # At 3 the no-local-2-torsion test would fail.
    assert f(1)%3 == 0
    _, base = coefficients(389,1,-2,M)
    a = [v*(0,1,-1,-1,1)[n%5] for n,v in enumerate(base)]
    for p in (2,3,5,7,11):
        ap = p-sum((y*y+y-x**3-5*x*x+50*x-31)%p == 0
                   for x in range(p) for y in range(p))
        assert a[p] == ap
    rl,rh = sqrt_box(N,N)
    cl,ch = 2*pi_lo/rh, 2*pi_hi/rl
    assert (M+1)*cl > 1
    l,u = exp_poly(ch,11)//1, ceil(exp_poly(cl,10))
    print("model", MODEL, "N", N, "M", M, "q bracket times", S, l,u)
    q = F(u,S)
    tail = 2*F(ceil(q**(M+1)*S),S)/(1-q)
    lo,hi = report("f(1)", *add_terms([i*v for i,v in enumerate(a)],l,u),
                   tail*(M+1+q/(1-q)))
    assert hi < 0 or lo > 0
    lo,hi = report("L/2", *add_terms(a,l,u), tail)
    assert lo > 0


if __name__ == "__main__":
    run()
