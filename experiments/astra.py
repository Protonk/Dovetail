"""Control for Astra's five paths. Same 389a1 model and sign as notes/389.md."""
from fractions import Fraction as F

from charles import symbol_boxes
from companions import ceil, count, fourier
from reader import prime
from small import coefficients

MODULUS = 25
CLASSES = tuple(tuple(sorted(pow(a, 5, MODULUS)*pow(6, j, MODULUS) % MODULUS
                             for a in range(1, 5))) for j in range(5))


def reflection(conductor):
    return [CLASSES.index(tuple(sorted(pow(conductor*a, -1, MODULUS) for a in row)))
            for row in CLASSES]


def multipliers(a5):
    return a5-2, (a5-1)**2-5


def control():
    # y^2 + y = x^3 + x^2 - 2x. At odd primes put u = 4x, v = 4(2y+1).
    # Then v^2 = u^3 + 4u^2 - 32u + 16. Keep the original checks at 2 and 389.
    bad, first = coefficients(389, 1, -2, 48)
    cubic = (4, -32, 16)
    traces = {p: p+1-count(cubic, p) for p in range(3, 1601, 2) if p != 389 and prime(p)}
    traces[2] = first[2]  # Good reduction, so a(4) = a(2)^2 - 2.
    c = fourier(cubic, 1600, 1, {389: bad}, traces=traces)
    assert c[:len(first)] == first
    print("389a1 model (0, 1, 1, -2, 0), sign +1, M", len(c)-1)
    print("a5", c[5], "B5(0), B25(0)", multipliers(c[5]))
    print("reflection", reflection(389))
    # Use scale one to enclose Ω⁺ Z_j directly, without estimating the period.
    boxes = symbol_boxes(c, MODULUS, (F(1), F(1)), sign=1, conductor=389)
    print("least period times Z_j in millionths, tails included")
    result = []
    for j, row in enumerate(CLASSES):
        lo, hi = (sum(col) for col in zip(*(boxes[a] for a in row)))
        print(j, row, lo*10**6//1, ceil(hi*10**6))
        result.append((lo, hi))
    return result


if __name__ == "__main__":
    control()
