"""Finite calculations for When May I Stop? No curve table or answer file."""
from fractions import Fraction as F

import dated389


def circle(size, step, width):
    """One period. Each unit interval contributes its left end and midpoint.
    All cuts are at integers so a midpoint represents the entire open cell.
    '=' is the disputed left boundary, '+' the interior and '.' a miss.
    """
    for k in range(2*size):
        x = F(k, 2)
        word = ''.join('.=+'[1+(v > size-width)-(v < size-width)]
                       for v in ((x+j*step) % size for j in range(size)))
        first = lambda chars: next((n for n, c in enumerate(word, 1) if c in chars), None)
        yield x, first('=+'), first('+'), word


def estimates():
    return (F(-1, 4), F(3, 8), F(5, 16)) + (F(1, 4),)*3


def intervals(seq):
    lo = hi = None
    for n, x in enumerate(seq):
        r = F(1, 2**n)
        lo = x-r if n == 0 else max(x-r, lo)
        hi = x+r if n == 0 else min(x+r, hi)
        if lo > hi:
            raise ValueError('incompatible estimates')
        yield n, x, r, lo, hi, int(x > 0), (hi-lo)/2


def run():
    for args in ((55, 16, 2), (31, 9, 1)):
        print('Circumference, step, width', *args)
        print('Start (half integer represents the open unit cell), first dates, visits')
        for row in circle(*args):
            print(*row)
    print('Stage, estimate, allowance, lower, upper, choice, minimax error')
    for row in intervals(estimates()):
        print(*row)
    print('Curve and evidence')
    dated389.run()


if __name__ == '__main__':
    run()
