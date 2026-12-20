"""Two roundings of a squared walk length. All grid positions are exact."""
from fractions import Fraction as F

from quarters import to_odd


B = 2**55
A = B**2
M = A + 4*B
PREV = F(1, 2**52)  # distance to the predecessor at both -1 and 2


def square(x, baseline=B):
    return baseline**2 + 9 + 2*baseline*x


def rounded(value, digits=53, rule=round):
    """Only the two exponent ranges adjoining A. Fraction.__round__ ties to even."""
    if not A//2 <= value < 2*A or digits < 2:
        raise ValueError("need a value around 2^110 and at least two digits")
    step = F(2)**((110 if value < A else 111) - digits)
    return step * rule(F(value, step))


def by_input(x):
    """For an exact binary64 horizontal component of the three-unit step."""
    if not -3 <= x <= 3:
        raise ValueError("horizontal component outside the walk")
    return A - 4*B if x < -1 else A if x < 2 else A + 8*B


def report():
    # Offsets of the first result from the midpoint, then of the answer from A.
    samples = (square(2-PREV), M, square(2))
    print("exact minus M:", *(v-M for v in samples))
    print("first operation | offsets from M | final offsets from A in full gaps")
    for p, rule in ((106, round), (107, round), (54, to_odd), (55, to_odd)):
        saved = [rounded(v, p, rule) for v in samples]
        print(p, rule.__name__, "|", *(w-M for w in saved), "|",
              *((rounded(w)-A)/(8*B) for w in saved))
    print("x | direct offset from A in baseline units | by input")
    for x in (-3, -1-PREV, -1, 2-PREV, 2, 3):
        print(x, (rounded(square(x))-A)/B, F(by_input(x)-A, B), sep=" | ")
    print("x | odd at 55 minus A | square after moving to baseline one")
    for x in (1, F(3, 2)):
        print(x, rounded(square(x), 55, to_odd)-A, square(x, 1), sep=" | ")


if __name__ == "__main__":
    report()
