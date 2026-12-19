"""A deterministic floating-point search for candidates only, no table input."""
from math import exp, gcd, isqrt, pi, sqrt

from companions import count, fourier
from reader import prime


def factors(n):
    for p in range(3, isqrt(n)+1, 2):
        if n % p:
            continue
        yield p
        while n % p == 0:
            n //= p
    if n > 1:
        yield n


def candidates():
    for a in range(-200, 201):
        for b in range(-900, 901):
            delta = a*a-b-64*a**3-432*b*b+72*a*b
            if not (25000 <= abs(delta) <= 375000 and delta % 2 and
                    gcd(1-48*a, delta) == 1 and delta % 5):
                continue
            cubic = (1, 16*a, 64*b)
            if count(cubic,5) != 10:
                continue
            points = []
            for x in range(-30, 91):
                disc = x*x+4*(x**3+a*x+b)
                if disc > 0 and isqrt(disc)**2 == disc:
                    points.append((x, (isqrt(disc)-x)//2))
            if len(points) < 2:
                continue
            ps = list(factors(abs(delta)))
            conductor = 1
            for p in ps:
                conductor *= p
            if not 25000 <= conductor <= 375000:
                continue
            a2 = 2-sum((y*y+x*y-x**3-a*x-b) % 2 == 0 for x in range(2) for y in range(2))
            bad = {p: p+1-count(cubic,p) for p in ps if p <= 800}
            coeffs = fourier(cubic, 800, 1, bad,
                             traces={2: a2, **{p:p+1-count(cubic,p) for p in range(3,801) if prime(p)}})
            c = 2*pi/sqrt(conductor)
            def tail(k):
                return sum(v*exp(-c*k*j)/j for j,v in enumerate(coeffs[1:], 1))
            center = sum(v*exp(-c*j) for j,v in enumerate(coeffs))
            if abs(tail(1)) < 0.002 and center > 0.1 and tail(2) < -0.01:
                yield a, b, delta, ps, conductor, points, round(center, 4), round(tail(2), 4)


if __name__ == "__main__":
    hits = list(candidates())
    print("floating hits", len(hits), "in search order")
    for hit in hits:
        print(*hit)
