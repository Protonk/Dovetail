"""Count zeros in the same complex disc on both inputs. See notes/disc.md."""
from fractions import Fraction as F
from math import factorial

from companions import S, ceil, exp_poly, fourier, pi_hi, pi_lo, sqrt_box
from contrast import node
from four import N, C
from row import N as CONTROL, coefficients
from small import power

R = F(7, 5)
M, DEGREE = 3200, 32


def polynomial(c, conductor):
    """Approximate completed value divided by w for w = ((s-1)/R)^2."""
    assert conductor in (N, CONTROL) and len(c) >= M+1
    rl, rh = sqrt_box(conductor, conductor)
    cl, ch = 2*pi_lo/rh, 2*pi_hi/rl
    assert cl > F(1, 80)
    e_lo = sum(F(1, factorial(k)) for k in range(8))
    assert e_lo**8 > 37*80 and e_lo + F(2, factorial(8)) < F(11, 4)
    assert F(11, 4)**7 < 5**5 and e_lo > F(8, 3)
    assert 2*8192000/(F(8, 3)**60-1) < F(1, 10**17)
    assert 8*6400*(37**2+2*37+2)/F(8, 3)**37 < F(1, 10**7)
    error = 2*(F(1, 10**17)+F(1, 10**7))
    # Taylor error after degree 64 for cosh, since R*8 < 12.
    remainder = F(2*12**65, factorial(65))
    el, eh = exp_poly(F(1, 10), 17)//1, ceil(exp_poly(F(1, 10), 16))
    samples = []
    for k in range(1, 81):
        l, h = power(el, eh, k)
        (a, b), tail = node(c[:M+1], [(S, S)]*25, cl*S/h, ch*S/l)
        mid = ((a+b)*S)//2
        samples.append(mid)
        # cosh(z*k/10)-1 has absolute value at most exp(2*k/10).
        spread = max(F(mid, S)-a, b-F(mid, S))+tail
        error += (spread*F(S, l)**2 + abs(F(mid, S))*remainder)/5
    p = [sum(v*k**(2*j) for k,v in enumerate(samples, 1))*(R/10)**(2*j)
         / (5*S*factorial(2*j)) for j in range(1, DEGREE+1)]
    return p, error


def dominance(p, error):
    """Gap for the degree-two term in P(w) P(-w), including both errors."""
    prod = [F(0)]*(2*len(p)-1)
    for i,x in enumerate(p):
        for j,y in enumerate(p):
            prod[i+j] += (-1)**j*x*y
    return 2*abs(prod[2])-sum(map(abs, prod))-error*(2*sum(map(abs, p))+error)


def evaluate(p, w):
    value = 0
    for coeff in reversed(p):
        value = value*w+coeff
    return value


def run(stein, control):
    print("sign +1, central zero, radius", R, "M", M, "mesh 1/10 through 8")
    for n, c in ((N, stein), (CONTROL, control)):
        p, error = polynomial(c, n)
        gap = dominance(p, error)
        print("N", n, "uniform error in billionths <=", ceil(error*10**9))
        print("degree-two dominance after error, lower bound", gap*1000//1, "/ 1000")
        assert gap > 0
        if n == CONTROL:
            for t, sign in ((F(123, 100), 1), (F(124, 100), -1)):
                value = evaluate(p, -(t/R)**2)
                assert sign*value > error
                print("t", t, "Q in millionths", (value-error)*10**6//1, ceil((value+error)*10**6))
        else:
            r = F(1, 30000)
            gap = 2*F(4076838, 10**6)-2*F(34, 10**10)/r**2-25920*r**2
            print("inner radius", r, "degree-four dominance divided by r^4 >", gap*1000//1, "/ 1000")
            assert gap > 0


if __name__ == "__main__":
    run(fourier(C, M, 1, {2: -1}), coefficients(M, -1))
