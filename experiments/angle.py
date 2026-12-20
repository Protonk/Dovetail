"""Continue two mirrored walks or two loads. Run with --help for other moves."""
from argparse import ArgumentParser
from fractions import Fraction as F

from crossings import after, cross, walk


# A position (x, y, h) denotes (x, y + h*sqrt(3)). No rounded angles.
def move(p, step):
    return tuple(a+b for a, b in zip(p, step))


def squared(p):
    x, y, h = p
    return x*x + y*y + 3*h*h, 2*y*h


def routes():
    return tuple(walk((0, 0, 0), [(4, 0, 0), (F(3, 2), 0, F(s*3, 2))], move)
                 for s in (1, -1))


def separate(a, b):
    left, right = routes()
    later = after([(a, b, 0)], move, squared)
    lost = cross(left, right, squared) - cross(left, right, later)
    return [(i, j, later(x), later(y)) for i, j in lost.indices()
            for x, y in [lost.pair(i, j)]]


def overwrite():
    """The origin stays fixed. Return to the tip of the second vector
    by cancelling the first, and ask for one more step."""
    for angle, sign in ((60, 1), (120, -1)):
        path = walk((0, 0, 0), [(4, 0, 0), (sign*F(3, 2), 0, F(3, 2)),
                                (-4, 0, 0), (1, 0, 0)], move)
        yield angle, tuple(squared(path[i]) for i in (2, 3, 4))


def length_text(value):
    a, b = value
    if b == 0:
        return str(a)
    return f"{a} {'+' if b > 0 else '-'} {abs(b)} sqrt(3)"


# Complex pairs in RMS units. Compute both branches in the original clock.
VOLTAGE = (72, 96)
UNIT = (F(3, 5), F(4, 5))


def conj(z):
    return z[0], -z[1]


def mul(z, w):
    a, b = z
    c, d = w
    return a*c-b*d, a*d+b*c


def norm2(z):
    return z[0]**2 + z[1]**2


def div(z, w):
    return tuple(F(x, norm2(w)) for x in mul(z, conj(w)))


def current(sign):
    return div(VOLTAGE, (F(72, 5), sign*F(96, 5)))


def relative(i):
    return mul(i, conj(UNIT))


def complex_power(v, i):
    return mul(v, conj(i))


def meter(i):
    return complex_power(VOLTAGE, i)[0], norm2(i)


def instantaneous_zero(v, i):
    return 2*v[0]*i[0]


def coordinates(z):
    return "(" + ", ".join(map(str, z)) + ")"


def report(a, b, k):
    print("Parallelogram: sum of diagonal squares", 2*(4**2 + 3**2))
    later = after([(a, b, 0)], move, squared)
    print("Turn / saved squared distance / after", coordinates((a, b)))
    for turn, path in zip(("+60", "-60"), routes()):
        print(turn, length_text(squared(path[-1])), length_text(later(path[-1])))
    print("Distinguished visit pairs:", [(i, j) for i, j, _, _ in separate(a, b)])
    for x, y in [(2, 8), (4, 4)]:
        print("Chord", x, y, "product", x*y, "sum", x+y)
    c = F(1, 2**30)
    print("Small triangle: gap below one", c*c/2, "below half a spacing", c*c/2 < F(1, 2**54))

    extra = mul(UNIT, (0, k))
    print("Extra branch, V frame", coordinates((0, k)), "clock", coordinates(extra))
    print("Z sign / clock current / relative current / complex power / total |I|^2")
    for sign in (1, -1):
        i = current(sign)
        print(sign, coordinates(i), coordinates(relative(i)),
              coordinates(complex_power(VOLTAGE, i)), norm2(move(i, extra)))
    i = current(1)
    print("Wrong, mixed frames:", norm2(move(i, (0, k))))
    j = (0, 1)
    print("At time zero, watts before and after a common quarter turn:",
          instantaneous_zero(VOLTAGE, i), instantaneous_zero(mul(VOLTAGE, j), mul(i, j)))


if __name__ == "__main__":
    parser = ArgumentParser(description=__doc__)
    parser.add_argument("--step", nargs=2, type=F, default=(1, 0), metavar=("EAST", "NORTH"),
                        help="rational components of the third step")
    parser.add_argument("--branch", type=F, default=4, help="extra current in j A relative to V")
    parser.add_argument("--overwrite", action="store_true", help="cancel the first leg, then step east")
    args = parser.parse_args()
    if args.overwrite:
        print("Turn / squared distance / four west / one east")
        for angle, readings in overwrite():
            print(angle, *map(length_text, readings))
    else:
        report(*args.step, args.branch)
