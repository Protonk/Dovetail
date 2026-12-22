"""Vary the mesh multipliers and the number of consecutive cuts tied together."""
from fractions import Fraction as F
from itertools import product

from lantern import Mesh


def timetable(factors, word):
    if len(factors) != len(word):
        raise ValueError("one bit per visit")
    k, old = 1, Mesh(3, 2)
    for d, bit in zip(factors, word):
        if type(d) is not int or d <= 0 or d % 4 or bit not in (0, 1):
            raise ValueError("this family uses multiples of four and binary letters")
        k *= d
        mesh = Mesh(3*k, k if bit else 2*k)
        assert old.refine(d, mesh.m//old.m) == mesh
        w = F(1, k*k)
        assert mesh.rolled(8+w) == ("yes" if bit else "no")
        assert mesh.certificate(w)
        yield mesh, w
        old = mesh


def report():
    trials = 0
    for factors in product([4, 12], repeat=4):
        for word in product([0, 1], repeat=4):
            rows = list(timetable(factors, word))
            trials += 1
            w = [F(1)] + [r for _, r in rows]
            for start in range(4):
                n = 1
                for end in range(start+1, 5):
                    n *= factors[end-1]**2
                    a, u = w[start]-w[end], w[end]
                    assert a >= u and a/w[start] == F(n-1, n)
                    # If the block is tied, both extreme continuations
                    # are available on either choice of the block.
                    values = (F(0), u, a, a+u)
                    assert min(max(abs(x-y) for y in values) for x in values) == a
    print(trials, 'histories. Every contiguous block checked with both extreme tails.')
    for factors in [(4,), (4, 4), (4, 4, 4), (12,), (4, 12)]:
        last, w = list(timetable(factors, (1,)*len(factors)))[-1]
        print(factors, 'last mesh', last.n, last.m, 'tail', w, 'block price', 1-w)
    # The independent four, three and two example, priced by all sums.
    values = [4*x+3*y+2*z for x,y,z in product((0, 1),repeat=3)]
    print('4 3 2. First piece', 4, 'least error',
          min(max(abs(x-y) for y in values) for x in values))


if __name__ == "__main__":
    report()
