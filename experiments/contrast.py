"""Second moments of reflection-invariant combinations at denominator 25.

See notes/join.md for the strip, lattice and Fourier tail estimates.
"""
from fractions import Fraction as F

from astra import CLASSES, reflection
from charles import cosine, product
from companions import S, ceil, exp_poly, pi_hi, pi_lo, sqrt_box
from small import power

DIFFERENCE = (-1, -1, 1, 0, 1)
TOTAL = (1, 1, 1, 1, 1)


def weights(v):
    """Cosine sums W_n scaled by S, indexed by n mod 25."""
    cos = [cosine(i, 25) for i in range(25)]
    boxes = []
    for n in range(25):
        pieces = [product((s, s), cos[n*a % 25])
                  for s, group in zip(v, CLASSES) for a in group]
        boxes.append(tuple(map(sum, zip(*pieces))))
    return boxes


def node(coeffs, w, xl, xh):
    """Enclose x sum a_n W_n exp(-nx) at a positive mesh point."""
    d = ceil(xh)+1
    ql, qh = power(exp_poly(xh/d, 17)//1, ceil(exp_poly(xl/d, 16)), d)
    assert 0 <= ql <= qh < S
    m = min(len(coeffs)-1, ceil(35/xl))
    l = h = S
    groups = [[0, 0] for _ in range(25)]
    for n in range(1, m+1):
        l, h = l*ql//S, -(-h*qh//S)
        a, b = coeffs[n]*l, coeffs[n]*h
        g = groups[n % 25]
        g[0] += min(a, b)
        g[1] += max(a, b)
    sums = [F(sum(col), S*S) for col in zip(*(product(a, b) for a, b in zip(w, groups)))]
    # |a_n W_n| <= 40 n. Here h/S bounds q^m from above.
    tail = 40*xh*F(h*qh, S*(S-qh))*(m+1+F(qh, S-qh))
    return product((xl, xh), sums), tail


def integrate(coeffs, conductor, v, *, order=2, mesh=8):
    """Positive sign and verified coefficients on the two specified inputs."""
    assert conductor in (234446, 997)
    assert order in (0, 2) and mesh in (8, 10)
    assert len(v) == 5 and all(abs(x) <= 1 for x in v)
    if tuple(v[j] for j in reflection(conductor)) != tuple(v):
        raise ValueError("the half-lattice requires reflection symmetry")
    w = weights(v)
    rl, rh = sqrt_box(conductor, conductor)
    cl, ch = 2*pi_lo/(25*rh), 2*pi_hi/(25*rl)
    assert cl > F(1,2000)
    # The two tails below are independent of the Fourier truncation at each node.
    assert 3840000/(F(8,3)**48-1) < F(1,10**12)
    assert 160*(80**2+2*80+2)/F(8,3)**80 < F(1,10**24)
    cost = F(1,10**12) + F(1,10**24)
    lower = upper = F(0)
    el, eh = exp_poly(F(1, mesh), 17)//1, ceil(exp_poly(F(1, mesh), 16))
    for k in range(0 if order == 0 else 1, 12*mesh+1):
        l, h = power(el, eh, k)
        (a, b), tail = node(coeffs, w, cl*S/h, ch*S/l)
        factor = F(2 if k else 1, mesh)*F(k, mesh)**order
        lower += factor*a
        upper += factor*b
        cost += factor*tail
    return lower-cost, upper+cost, cost


def run(coeffs, conductor):
    print("N", conductor, "M", len(coeffs)-1, "sign +1, denominator 25, step 1/8 through 12")
    result = []
    for v in (DIFFERENCE, TOTAL):
        lo, hi, tail = integrate(coeffs, conductor, v)
        print("v", v, "least period times v.D* / 2, in trillionths",
              lo*10**12//1, ceil(hi*10**12), "included radius <=", ceil(tail*10**12))
        result.append((lo, hi))
    return result
