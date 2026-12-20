"""What do repeated copies force? Exact finite models for rank pp.192–193."""
from fractions import Fraction as F

SIZES = (1, 2, 4, 8, 16, 32, 33)


def dense(rho):
    """Every pair of distinct coordinate axes has inner product rho."""
    return lambda x: (1-rho)*sum(t*t for t in x) + rho*sum(x)**2


def matched(rho):
    """Only the corresponding axes in the two halves interact."""
    def evaluate(x):
        n = len(x)//2
        if len(x) != 2*n:
            raise ValueError("two equal halves required")
        return sum(t*t for t in x) + 2*rho*sum(x[i]*x[i+n] for i in range(n))
    return evaluate


def plus(x, y, sign=1):
    if len(x) != len(y):
        raise ValueError("different dimensions")
    return tuple(a+sign*b for a, b in zip(x, y))


def mixed(f, x, y):
    return f(plus(x, y)) - f(x) - f(y)


def gap(f, x, y):
    return f(x) + f(y) - F(f(plus(x, y)) + f(plus(x, y, -1)), 2)


def defect(f, x, y, z):
    """Direct loss of additivity and its value from four parallelograms.
    Requires even f. The first gap occurs twice by symmetry."""
    a = mixed(f, plus(x, y), z) - mixed(f, x, z) - mixed(f, y, z)
    b = (2*gap(f, x, y) + gap(f, plus(x, y, -1), z)
         - gap(f, plus(x, z), y) - gap(f, plus(y, z), x))
    return a, b


def copies(f, n):
    """One mixed pair, all n by n pairs, and cost per occupied slot."""
    if n < 1:
        raise ValueError("positive number of copies required")
    x, y = (1,)*n + (0,)*n, (0,)*n + (1,)*n
    e = (1,) + (0,)*(2*n-1)
    h = (0,)*n + e[:n]
    return mixed(f, e, h), mixed(f, x, y), F(f(plus(x, y)), 2*n)


def report():
    print("n / first B / combined B / value per slot on the all-ones vector")
    for label, build in [("every pair 1/n", lambda n: dense(F(1, n))),
                         ("every pair 1/32", lambda n: dense(F(1, 32))),
                         ("matched pairs 1/32", lambda n: matched(F(1, 32)))]:
        print(label)
        for n in SIZES:
            print(n, *copies(build(n), n))


if __name__ == "__main__":
    report()
