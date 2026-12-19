"""Check a class group upper bound without a table of roots. Python 3.9+."""
from math import isqrt

# Each (b,a) represents t^2 + b*t + a. No prime, root or norm supplied.
CERTIFICATE = (
    (-6,-5), (-6,10), (-3,0), (-6,-4), (4,6), (-5,6), (-2,-3), (-1,6),
    (-6,1), (-1,-4), (4,-14), (-4,3), (-5,2), (-2,-6), (-1,-10), (-1,-14),
    (-5,-10), (0,-10), (6,10), (-6,26), (-2,-22), (-2,-2), (-3,-20),
    (4,-21), (-5,10), (-6,-10), (5,-22), (-1,30), (-4,-20), (3,-15), (3,-18),
)

# One more form per non-inert prime, giving three different positions at
# each complete split and two distinct forms at each single linear factor.
SUPPLEMENT = (
    (-1,-39), (1,-80), (1,-8), (2,-62), (0,-50), (1,-40), (0,-45), (4,-54),
    (2,-70), (1,-72), (4,-49), (1,-50), (-1,-44), (1,-64), (7,-50), (3,-46),
    (3,-30), (0,-49), (-1,-70), (6,-35), (-10,-70), (-1,-38),
)


def norm(a,b,c):
    """Determinant of multiplication by a + bt + ct^2 in Z[t]."""
    x,y,z = a, -170*c, -170*(b+c)
    u,v,w = b, a+64*c, 64*b-106*c
    r,s,t = c, b+c, a+b+65*c
    return x*(v*t-w*s) - y*(u*t-w*r) + z*(u*s-v*r)


def rootless(p):
    """Norm of (T^p - T) reduced modulo f, nonzero iff f has no root mod p."""
    a,b,c = 1,0,0
    for _ in range(p):
        a,b,c = (-170*c)%p, (a+64*c)%p, (b+c)%p
    return norm(a,b-1,c)%p != 0


def different(p, x, y):
    b,a = x
    d,c = y
    return norm(a-c,b-d,0)%p != 0 or norm(a+c,b+d,2)%p != 0


def check(rows):
    # Each obligation belongs to the caller. A row may fail or arrive twice.
    bound = isqrt(4*468892)//9
    required = {p for p in range(6,bound+1)
                if all(p%q for q in range(2,isqrt(p)+1))}
    empty = {p for p in required if rootless(p)}
    owed = required - empty
    first, rejected = {}, []
    for turn, row in enumerate(rows, 1):
        if not (isinstance(row, tuple) and len(row)==2 and
                all(type(v) is int for v in row)):
            rejected.append(turn)
            continue
        b,a = row
        m = abs(norm(a,b,1))
        for q in (2,5):
            while m and m%q == 0:
                m //= q
        if m not in required or m in empty:
            rejected.append(turn)
            continue
        p = m
        prior = first.setdefault(p, row)
        if pow(468892, (p-1)//2, p) == p-1 or different(p, prior, row):
            owed.discard(p)
    return sorted(empty), sorted(owed), rejected


if __name__ == "__main__":
    empty, owed, rejected = check(CERTIFICATE)
    print("No linear factor", empty)
    print("Still owed", owed)
    print("Rejected turns", rejected)
    if not (owed or rejected):
        print("All primes through Minkowski's bound accounted for with", len(CERTIFICATE), "forms")
    longer = CERTIFICATE + SUPPLEMENT
    losses = [i+1 for i in range(len(longer))
              if check(longer[:i]+longer[i+1:]) != (empty, [], [])]
    print("After adding", len(SUPPLEMENT), "forms, single deletions that break coverage", losses)
