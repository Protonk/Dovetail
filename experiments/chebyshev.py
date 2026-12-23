"""Can a table of responses to steps price a smooth error? Exact arithmetic."""
from fractions import Fraction as F
from math import prod, factorial


def atan_bounds(q, terms):
    """arctan(1/q), bracketed by consecutive alternating sums."""
    t = sum(F((-1)**j, (2*j+1)*q**(2*j+1)) for j in range(terms))
    return sorted((t, t+F((-1)**terms, (2*terms+1)*q**(2*terms+1))))


def pi_bounds():
    a, b = atan_bounds(5, 18)
    c, d = atan_bounds(239, 6)
    return 16*a-4*d, 16*b-4*c


def jump(n, average=False):
    """n even. At x=sin(pi/n) evaluate the first n modes, 0 through n-1."""
    if n <= 0 or n % 2:
        raise ValueError("positive even n required")
    a, b = pi_bounds()
    lo, hi = F(0), F(0)
    for k in range(1, n, 2):
        w = F(2, k) * (1-F(k, n) if average else 1)
        x = k*a/n
        s = sum((-1)**j*x**(2*j+1)/factorial(2*j+1) for j in range(15))
        # Taylor through degree 30, plus moving the argument to the left.
        radius = x**31/factorial(31) + k*(b-a)/n
        lo += w*(s-radius)
        hi += w*(s+radius)
    assert lo >= 0
    return F(1, 2)+lo/b, F(1, 2)+hi/a


def runge(x):
    return 1/(1+25*x*x)


def nodal(n, t, cosine):
    """x times the monic nodal polynomial, t=x^2, up to a constant."""
    if n <= 0 or n % 2:
        raise ValueError("positive even n required")
    if not cosine:
        return t*prod(t-F(2*j, n)**2 for j in range(1, n//2+1))
    # v_j = x U_{2j-1}(x)
    u, v = 0, 2*t
    for _ in range(1, n//2):
        u, v = v, (4*t-2)*v-u
    return (t-1)*v


def error(n, x, cosine=False):
    """Interpolated minus true. Evaluate at the pole using its square."""
    return -runge(x)*nodal(n, x*x, cosine)/nodal(n, F(-1, 25), cosine)


def weights(n, x):
    """Lagrange readout at x on n+1 equally spaced nodes."""
    nodes = [F(2*i, n)-1 for i in range(n+1)]
    return [(y, prod((x-z)/(y-z) for z in nodes if z != y)) for y in nodes]


def steps(samples, x):
    """Error on 1[y >= t] for every cut t in the augmented ordered file."""
    rows = dict(samples)
    if len(rows) != len(samples) or sum(rows.values()) != 1:
        raise ValueError("distinct sites and unit total weight required")
    rows[x] = rows.get(x, 0)-1
    tail, cuts = 0, []
    for y, w in sorted(rows.items(), reverse=True):
        tail += w
        cuts.append((y, tail))
    return cuts[::-1]


def account(cuts, f):
    return sum((f(y)-f(z))*r for (z, _), (y, r) in zip(cuts, cuts[1:]))


def report(n):
    x = 1-F(1, n)
    samples = weights(n, x)
    cuts = steps(samples, x)
    direct = sum(w*runge(y) for y, w in samples)-runge(x)
    assert direct == account(cuts, runge) == error(n, x)
    y, peak = max(cuts, key=lambda item: abs(item[1]))
    fixed = account(cuts, lambda t: int(t > 0))
    mass = sum(abs(w) for _, w in samples)
    return direct, error(n, x, True), y, peak, fixed, mass


def interval(pair, digits=12):
    scale = 10**digits
    a, b = pair
    return f"[{a*scale//1}, {-(-b*scale//1)}] / 10^{digits}"


def main():
    print("n, projected unit step, averaged unit step")
    for n in (8, 16, 32, 64):
        print(n, interval(jump(n)), interval(jump(n, True)))
    print("n, uniform and cosine Runge errors, largest absolute step's site and signed error,")
    print("   step at zero (strict), sum of absolute weights. Errors are readout minus target.")
    for n in (8, 16, 32, 64):
        values = report(n)
        print(n, " ".join(str(v) if j == 2 else interval((v, v), 18)
                          for j, v in enumerate(values)))


if __name__ == "__main__":
    main()
