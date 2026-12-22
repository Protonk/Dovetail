"""Encode reach requests with a common timetable. Each visit is exact."""
from argparse import ArgumentParser
from fractions import Fraction as F

from lantern import Mesh


def visit(j, yes):
    if type(j) is not int or j < 1 or type(yes) is not bool:
        raise ValueError("positive visit and a binary choice required")
    k = 4**j
    a = Mesh(3*k, (1 if yes else 2)*k)
    r = F(1,k*k)
    s = 8+r
    assert (s**2-64)*k*k == 16+r
    low, high = a.rise()
    assert 3 <= low*k <= high*k <= F(20,3)
    assert (a.rolled(s) == "yes" if yes else a.rolled(s) == "no")
    # One public modulus for every script. Even the angular error tends to zero.
    assert a.certificate(r)
    return a,s


def walk(bits):
    old = Mesh(3,2)
    for j,yes in enumerate(bits,1):
        a,s = visit(j,yes)
        assert old.refine(4,a.m//old.m) == a
        yield j,a,s
        old = a


def pulse(first, visits):
    """The callable first(k) performs its own bounded test at k.
    The one-extra-reach promise requires at most one true value.
    """
    return walk(j == 1 or first(j-2) for j in range(1,visits+1))


def record(rows):
    return "".join("1" if a.rolled(s) == "yes" else "0" for j,a,s in rows)


def report(word):
    print("visit n m string fold roll")
    for j,a,s in walk(b=="1" for b in word):
        print(j,a.n,a.m,s,"yes",a.rolled(s))
    print("controls through visit 15")
    for first in [lambda k: False, lambda k: k == 11]:
        print(record(pulse(first,15)))


if __name__ == "__main__":
    parser = ArgumentParser(description=__doc__)
    parser.add_argument("word",nargs="?",default="10110100010")
    args=parser.parse_args()
    if not args.word or set(args.word)-set("01"):
        parser.error("pass a nonempty word of 0 and 1")
    report(args.word)
