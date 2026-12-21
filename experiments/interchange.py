"""Which Ten? §§10–13. Move the reference before discarding the ordinates.

    python3 -B experiments/interchange.py --first
    python3 -B experiments/interchange.py --scan
    python3 -B experiments/interchange.py
    python3 -B experiments/interchange.py --keep 47 991
"""
import argparse
from collections import Counter
from functools import lru_cache
from math import lcm

from one_pair import OLD, SLOPES, span, table, twist_point
from twist_directions import N, cubic, dot, factors, rows
from twist_graphs import POINTS, classes
from which_ten import prime

TWIST = 118081
PRIMES = (47, 809, 1321, 233, 263)
A, F, D = (rows(p)[0][1] for p in PRIMES[:3])


@lru_cache(None)
def order(d, p):
    squares = Counter(y*y % p for y in range(p))
    return 1 + sum(squares[cubic(x,d) % p] for x in range(p))


@lru_cache(None)
def witnesses(d):
    """First two points in §10, or K,T from their slopes on 118081."""
    if d == TWIST:
        return tuple(twist_point(d,i,SLOPES[d][i]) for i in (8,9))
    return tuple(row[:3] for row in POINTS[d])


class Reduction:
    """The two rational points on the primed model at a good odd prime."""
    def __init__(self, p, d=TWIST):
        if p < 3 or not prime(p) or N*d % p == 0:
            raise ValueError(f"{p} needs good odd reduction")
        self.p, self.d, self.n = p, d, order(d,p)
        self.odd = self.n // (self.n & -self.n)
        self.U, self.V = (None if e%p == 0 else (x*pow(e,-2,p)%p,y*pow(e,-3,p)%p)
                          for x,y,e in witnesses(d))

    def add(self, a, b, modulus=None):
        # For the precision check use only chords with unit denominator.
        p, d = modulus or self.p, self.d
        if a is None or b is None:
            return b if a is None else a
        x,y = a
        u,v = b
        if x == u and (y+v)%p == 0:
            return None
        if a == b:
            m = (3*x*x-6*d*x-1264*d*d)*pow(2*y,-1,p)
        else:
            m = (v-y)*pow(u-x,-1,p)
        t = (m*m+3*d-x-u)%p
        return t, (m*(x-t)-y)%p

    def mul(self, i, a):
        i %= self.n
        b = None
        while i:
            if i%2:
                b = self.add(a,b)
            a = self.add(a,a)
            i //= 2
        return b

    def point(self, i, j):
        return self.add(self.mul(i,self.U), self.mul(j,self.V))


class Place(Reduction):
    """One root, through 4."""
    def __init__(self, p, d=TWIST):
        super().__init__(p, d)
        if len(rows(p)) != 1 or self.n % 4:
            raise ValueError(f"{p} needs one root and order divisible by 4")
        (root, self.row), = rows(p)
        self.H = d*root % p, 0

    def mark(self, q):
        return self.mul(self.n//4, q)

    def visits(self, ref):
        """The two possible marks when the departure ranges over its fibre."""
        u = self.mark(ref)
        return u, self.add(u,self.H)

    def lift(self):
        """G = second point. Check order separately before the formal parameter."""
        p = self.p
        x,y,e = witnesses(self.d)[1]
        g = x*pow(e,-2,p*p)%(p*p), y*pow(e,-3,p*p)%(p*p)
        r = g
        for _ in range(2,self.n):
            r = self.add(r,g,p*p)
        assert r[0]%p == g[0]%p
        return g, r, (r[0]-g[0])//p*pow(r[1]-g[1],-1,p)%p


def first():
    print('prime, root, mask', [(p,rows(p)) for p in PRIMES])
    print('d, n47,n809,n1321,n233,n263  lift L?   have A,D,F over Rlow   liftable labels')
    for d in (1,*OLD,*SLOPES):
        upper = table(tuple(factors(d)))[1]
        lower = (tuple(range(16)) if d == 1 else
                 classes(d)[0] if d in OLD else span(SLOPES[d]))
        assert set(lower) <= set(upper)
        patterns = {''.join(str(dot(w,b)) for b in (A,D,F)) for w in lower}
        print(d, [order(d,p) for p in PRIMES], 13 in upper,
              sorted(patterns), upper if len(upper)!=16 else '*')
    print('118081. p K T Q=K-34T [n/4]Q H')
    for p in PRIMES[:3]:
        g = Place(p)
        q = g.point(1,-34)
        print(p,g.U,g.V,q,g.mark(q),g.H)


def moves(places, through=None):
    """One pair of coefficients per possible class of iK+jT on 118081.

    Kill odd components by a common odd multiple. For each j, match the
    whole tuple for iK to the tuple for -jT. Iterate one complete period.
    """
    if any(g.d != TWIST for g in places):
        raise ValueError("The rational basis modulo doubles is for 118081")
    powers = [g.n & -g.n for g in places]
    odd = lcm(*(g.n//k for g,k in zip(places,powers)))
    if through is not None:
        if through not in (2,4):
            raise ValueError("Use 2, 4 or the full reduction")
        powers = [through]*len(places)
        odd = 1
    period = max([2,*powers])
    def multiples(which, sign):
        steps = [g.mul(sign*(g.n//k),getattr(g,which)) for g,k in zip(places,powers)]
        v = (None,)*len(places)
        for i in range(period):
            yield i,v
            v = tuple(g.add(a,b) for g,a,b in zip(places,v,steps))
    left = {}
    for i,key in multiples("U",1):
        left.setdefault(key,{}).setdefault(i%2,i)
    out = {}
    for j,key in multiples("V",-1):
        for bit,i in left.get(key,{}).items():
            out.setdefault((bit,j%2), (odd*i,odd*j))
    return out


def fixed(places, through=None):
    return sorted(moves(places, through))


def scan():
    """Keep the first further obstruction per row after fixing 47."""
    first_extra = {}
    print("Row of 13. Prime, order, possible (i,j) modulo two after fixing the reduction.")
    for p in range(3,2001,2):
        if not prime(p) or N*TWIST%p == 0 or len(rows(p)) != 1 or order(TWIST,p)%4:
            continue
        g = Place(p)
        if g.row == rows(13)[0][1]:
            print(p,g.n,fixed([g]))
        if not dot(g.row,8) and (1,0) not in fixed([Place(47),g]):
            first_extra.setdefault(g.row,p)
    print("First extra prime per row blocking K after fixing 47, although both bits allow K.")
    print(sorted(first_extra.items()))


def report(primes):
    places = [Place(p) for p in primes]
    print("Keep", *primes, "on 118081. Possible (i,j) modulo two in iK+jT.")
    for level in (2,4,None):
        basis = moves(places,level)
        example = basis.get((1,0), "impossible")
        print(level or "full", sorted(basis), "exchange 809 and 1321 with (i,j):", example)


def audit():
    print("118081. Prime, order, marked K, marked T, two-torsion point.")
    for p in (13,43,47,479,809,991,1321):
        g = Place(p)
        print(p,g.n,g.mark(g.U),g.mark(g.V),g.H)
    print("47 and 991. T, (order-1)T modulo p^2, parameter divided by p modulo p.")
    for p in (47,991):
        g = Place(p)
        print(p,*g.lift())
    for primes in ([47],[991],[47,991],[13],[43],[479]):
        report(primes)
    print("Matched references on 1281 and 1561. Before and after -3M+5N on 1561.")
    for p in (47,809,1321):
        a,b = Place(p,1281),Place(p,1561)
        ref = b.point(2,1)
        q = b.point(-3,5)
        print(p,a.visits(a.point(1,1)),b.visits(ref),b.visits(b.add(ref,q)))


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__,
                                     formatter_class=argparse.RawDescriptionHelpFormatter)
    mode = parser.add_mutually_exclusive_group()
    mode.add_argument("--first", action="store_true")
    mode.add_argument("--scan", action="store_true")
    mode.add_argument("--keep", type=int, nargs="+", metavar="PRIME")
    args = parser.parse_args()
    if args.first:
        first()
    elif args.scan:
        scan()
    elif args.keep:
        try:
            report(args.keep)
        except ValueError as problem:
            parser.error(str(problem))
    else:
        audit()
