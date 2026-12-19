"""The conductor-53771 equation at 7. See notes/switch-input.md."""
from charles import M, period, polynomial, symbols
from companions import count
from reader import prime
from row import CUBIC, N, coefficients, local


def image(p):
    """Good Frobenius with no fixed line, then a nontrivial transvection."""
    squares = {t*t % p for t in range(p)}
    r = s = None
    for q in range(3, 5000, 2):
        if q == p or N % q == 0 or not prime(q):
            continue
        size = count(CUBIC, q)
        d = ((q+1-size)**2-4*q) % p
        if r is None and d not in squares:
            r = q
            print("irreducible at", r, "trace", q+1-size, "discriminant mod", p, d)
        if s is None and q % p == 1 and size % p == 0 and size % (p*p):
            s = q
            print("transvection at", s, "count", size)
        if r and s:
            return r, s
    raise ValueError("missing residual witness", p)


def run():
    p = 7
    c = coefficients(M, local())
    print("N", N, "M", M, "sign +1, p", p, "trace", c[p])
    assert c[p] == 2
    image(p)
    omega = period(CUBIC, (-25, 5, 17))
    small, large = (symbols(c, m, omega, conductor=N) for m in (p, p*p))
    for m, z in ((p, small), (p*p, large)):
        assert all(z[a] == z[pow(N*a, -1, m)] for a in z)
        assert sum(z.values()) == 0
    for a, v in small.items():
        assert sum(large[a+p*i] for i in range(p)) == c[p]*v
    w, coeffs = polynomial(p, c[p], small, large)
    print("weights", w, "coefficients mod", p, coeffs)
    return small, large, coeffs


if __name__ == "__main__":
    run()
