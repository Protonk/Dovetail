"""Linear norm witnesses for the class group and an enumeration of Theorem 1."""
from itertools import product
from math import gcd, isqrt, prod

import which_ten as w

LIMIT = isqrt(4*w.disc(w.G)) // 9
PRIMES = tuple(p for p in range(2, LIMIT+1) if w.prime(p))
ORDER = (17, 5, 11, 13)
U = (3, 1, 0, 1)
V = (2, 1, 1, 0)
BASIS = ((1, 0, 0, 0), (0, 1, 0, 0), U, V)
RANGES = (12, 2, 10, 180)


def norm(a, b):
    """Norm of at+b, cross-checked against the resultant."""
    n = b**3 + a*b*b - 64*a*a*b - 170*a**3
    assert n == w.resultant(w.G, (a, b))
    return n


def witness(a, b):
    """Return the unique largest prime and its root if the exponent is one."""
    if a <= 0 or gcd(a,b) != 1:
        raise ValueError("use a primitive linear form with positive leading term")
    rest = abs(norm(a,b))
    assert rest
    for p in PRIMES:
        if rest == p:
            r = -b * pow(a, -1, p) % p
            assert w.poly(w.G, r) % p == 0
            return p, r
        while rest % p == 0:
            rest //= p
    return None


def linear_box(width=17):
    roots = {p: [r for r in range(p) if w.poly(w.G,r) % p == 0] for p in PRIMES}
    forms = {}
    for a in range(1,6):
        for b in range(-width,width+1):
            if gcd(a,b) != 1:
                continue
            hit = witness(a,b)
            if hit:
                forms.setdefault(hit, (a,b))
    return roots, forms


def descent():
    assert LIMIT == 152
    roots, forms = linear_box()
    assert roots[2] == [0,1] and roots[5] == [0]
    assert tuple(n%2 for n in w.G) == (1,1,0,0)
    print("Minkowski floor", LIMIT, "linear prime ideals", sum(map(len,roots.values())))
    print("prime, root = (a,b) with largest norm prime occurring once, or *")
    missing = []
    for p, rr in roots.items():
        if p <= 5 or not rr:
            continue
        assert w.disc(w.G) % p and len(rr) in (1,3)
        print(p, *(str(r)+"="+str(forms.get((p,r), "*")) for r in rr))
        for r in rr:
            if (p,r) not in forms:
                assert len(rr)==3 and all((p,s) in forms for s in rr if s!=r)
                missing.append((p,r))
    assert missing == [(137,32),(139,119)]
    print("use the rational prime for", missing)
    print("norms at (2,15) and (2,17)", norm(2,15), norm(2,17))


def record(v):
    return tuple(w.value(p,v) for p in ORDER)


def records():
    """Add one generator at a time. A duplicate would violate uniqueness."""
    assert abs(w.det(list(BASIS))) == 1
    rows = {(None,)*4}
    for v, stop in zip(BASIS, RANGES):
        step = record(v)
        print(v, step, "coefficient below", stop)
        new = set()
        for r in rows:
            for _ in range(stop):
                assert r not in new
                new.add(r)
                r = tuple(w.add(p,q,x) for p,q,x in zip(ORDER,r,step))
        rows = new
    return rows


def run():
    descent()
    rows = records()
    signs = [{q:w.sign(p,q) for q in w.points(p)} for p in ORDER]
    valid = {r for r in product(*signs) if prod(s[q] for s,q in zip(signs,r))==1}
    assert rows == valid and len(rows)==43200
    print("distinct records",len(rows),"agree exactly with the positive product")
    step = record(tuple(54*n for n in V))
    assert step == record((0,-6,2,0)) == (None,None,None,(6,8))
    print("54V and 2R",step)


if __name__ == "__main__":
    run()
