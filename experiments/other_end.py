"""Start at the Other End. Signed impulses and both running totals, exactly."""
import argparse
from fractions import Fraction as F
from math import comb, factorial

import which_ten as curve


def convolve(left, right):
    out = {}
    for u, a in left:
        for v, b in right:
            out[u+v] = out.get(u+v, 0) + a*b
    return tuple((t, m) for t, m in sorted(out.items()) if m)


PULSE = ((-1, 1), (0, -2), (1, 1))
TWELVE = tuple((u, 12*m) for u, m in PULSE)
TWICE = convolve(PULSE, PULSE)
SIGNALS = {"pulse": PULSE, "twelve": TWELVE, "twice": TWICE,
           "shift": tuple((u+F(1, 2), m) for u, m in TWELVE)}


def pair(signal, page, x):
    """An impulse at x belongs to the left. The right starts at +infinity."""
    if page < 1:
        raise ValueError("the first integral is page one")
    left = right = F(0)
    for u, mass in signal:
        w = F(mass) * (F(x)-u)**(page-1) / factorial(page-1)
        if u <= x:
            left += w
        else:
            right -= w
    return left, right


def differences(signal, page, order, start, step=1):
    """Each observer filters their own trace before either sees the other."""
    if not 0 <= order < page or not step:
        raise ValueError("need a nonzero step and 0 <= order < page")
    left = right = F(0)
    for j in range(order+1):
        a, b = pair(signal, page, start+j*step)
        weight = (-1)**(order-j) * comb(order, j)
        left += weight*a
        right += weight*b
    return left, right


def rivals(j, sites, scale=1):
    """Two impulse lists with identical pairs at these sites on page j+len(sites).

    Their gaps there are scale and scale*(1+product(x-s)). Coefficients
    of polynomials are stored low degree first. See §12 for the construction.
    """
    if j < 1 or not sites or not scale:
        raise ValueError("need a positive page, at least one site and a nonzero scale")
    sites = tuple(map(F, sites))
    n = j+len(sites)
    nodes = [max(sites)+i for i in range(1, n+1)]

    def product(roots):
        p = [F(1)]
        for r in roots:
            p = [a-r*b for a,b in zip([0]+p, p+[0])]
        return p

    def input_for(poly):
        # Match coefficients of sum w_i (x-u_i)^(n-1)/(n-1)!.
        p = poly + [0]*(n-len(poly))
        moments = [F(scale) * (-1)**k * factorial(k) * factorial(n-1-k) * value
                   for k,value in enumerate(reversed(p))]
        for u in nodes:
            basis = product(v for v in nodes if v != u)
            denom = sum(c*u**k for k,c in enumerate(basis))
            yield u, sum(a*b for a,b in zip(basis,moments))/denom

    polynomial = product(sites)
    polynomial[0] += 1
    return tuple(input_for([1])), tuple(input_for(polynomial))


def trial(j, sites):
    n = j+len(sites)
    print("page", n, "at", *sites)
    for signal in rivals(j, sites, 6):
        print("positions", *(u for u,w in signal))
        print("weights", *(w for u,w in signal))
        for x in sites:
            print("at", x, "both totals", *pair(signal,n,x))
        a,b = pair(signal,j,0)
        print("gap on page", j, "at zero", a-b)


def walk():
    """Twelve visits on the first walk in Which Ten?, pp.1–2."""
    start, move = curve.START[0], curve.MOVES[2]
    for i in range(12):
        vector = tuple(n+i*d for n, d in zip(start, move))
        yield tuple(curve.value(p, vector) for p in curve.SITES)


def cut(numbers):
    return [a-2*b+c for a, b, c in zip(numbers, numbers[1:], numbers[2:])]


def show(signal, page, x, order):
    left, right = differences(signal, page, order, x)
    print(f"{page}  {x}  {order}  {left}  {right}  {left-right}")


def replay():
    visits = list(walk())
    print("5, 11, 13, 17, starting with visit 0")
    for i, record in enumerate(visits):
        print(i, *("O" if p is None else p for p in record))
    local = [row[2] for row in visits]
    print("first visits at 13", cut([local.index(point) for point in local]))
    print("visit numbers     ", cut(list(range(len(visits)))))
    for name, signal in SIGNALS.items():
        print(name, signal)
        print("page  x  difference-order  left  right  gap")
        for k in range(1, 6):
            show(signal, k, 0, 0)
        for x in (-1, 1):
            show(signal, 5, x, 0)
        show(signal, 5, 0, 1)
        show(signal, 5, -1, 2)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--signal", choices=SIGNALS)
    parser.add_argument("--rivals", type=F, nargs="+", help="sites on the later page")
    parser.add_argument("--lost", type=int, default=3, help="target page with --rivals")
    parser.add_argument("--page", type=int, default=5)
    parser.add_argument("--at", type=F, default=F(0), help="first position, e.g. -1 or 1/2")
    parser.add_argument("--order", type=int, default=0, help="forward differences at unit spacing")
    args = parser.parse_args()
    if args.rivals and args.lost > 0 and not args.signal and (args.page, args.at, args.order) == (5, 0, 0):
        trial(args.lost, args.rivals)
    elif args.rivals or args.lost != 3:
        parser.error("use --rivals with a positive --lost page and no other options")
    elif args.signal:
        show(SIGNALS[args.signal], args.page, args.at, args.order)
    elif (args.page, args.at, args.order) != (5, 0, 0):
        parser.error("choose a signal to change the measurement")
    else:
        replay()
