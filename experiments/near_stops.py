"""What does the nine-unit string reveal at a rounded stopping pin?

Use only the bounds 27 <= n^2 a <= 30. The interval may straddle
the threshold. A successful string test alone supplies no destination.
"""
from fractions import Fraction as F


def stop(n, m, j):
    if any(type(i) is not int for i in (n, m, j)) or n < 4 or n % 2 or m < 1 or not 0 <= j < m:
        raise ValueError('even count at least four and a central interval required')
    u = F(2*j*j, m)
    ask = n*n*u/4
    earlier = 2*(ask//2)
    q = earlier if ask-earlier <= 1 else earlier+2
    if q > n**3:
        raise ValueError('requested pin beyond the lantern')
    v = F(4*q, n*n)
    chord = F(8*q, n**3)
    lo, hi = (chord**2 + F(q*b, n*n)**2 for b in (27, 30))
    paper = 'yes' if hi <= 81 else ('no' if lo > 81 else '?')
    lift = 'yes' if chord <= 9 else 'no'
    receipt = tuple(c for c in (1, 3) if 12*abs(u-c) <= 1)
    return u, q, v, lo, hi, chord, paper, lift, receipt


def main():
    print("n m j | u q v | squared paper bounds | chord | paper lifted | certified targets")
    for data in [(16, 128, 8), (16, 128, 14), (16, 63, 13), (16, 64, 3),
                 (16, 63, 9), (16, 64, 9), (6, 18, 3), (16, 160, 10)]:
        print(*data, *stop(*data))


if __name__ == '__main__':
    main()
