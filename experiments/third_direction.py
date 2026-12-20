"""The third point against increasing quotient depth and rounding precision."""
import argparse
from dataclasses import dataclass
from functools import lru_cache

import which_ten as w
from crossings import UNKNOWN, compare, walk
from gram_height import C, K, R, ROWS, enclose
from stein_walks import add, reduce_at, scale


P1, P2, P4 = (1,0,0,0), (0,1,0,0), (0,0,0,1)
Q = add(P1,P2)
PRIMES = (5,11,13,17,47,227)


@dataclass(frozen=True)
class Triple:
    third: tuple

    @property
    def points(self):
        return P1, P2, self.third

    @property
    def offset(self):
        return add(self.third,scale(-1,Q))

    @property
    def t(self):
        if self.offset != scale(self.offset[3],P4):
            raise ValueError("expected a displacement along P4")
        return self.offset[3]


BASE = Triple(Q)


def paths(last_n=8, last_k=9, odd=1):
    if odd <= 0 or odd % 2 == 0 or last_n < 0 or last_k < 1:
        raise ValueError("need odd positive multiplier, n >= 0 and k >= 1")
    def advance(state, multiplier):
        return Triple(add(Q,scale(multiplier,state.offset)))
    return (walk(Triple(add(Q,scale(odd,P4))), [2]*last_n, advance),
            walk(1, [1]*(last_k-1), lambda k,inc: k+inc))


@lru_cache(None)
def image(p,k):
    """All multiples in the finite group. The full group matters here."""
    if not w.prime(p) or 234446 % p == 0 or k < 0:
        raise ValueError("need good prime and nonnegative depth")
    if not k:
        return frozenset(w.points(p))
    return frozenset(w.add(p,x,x) for x in image(p,k-1))


def local(state,k,p):
    return reduce_at(p,state.offset) in image(p,k)


def rational(state,k):
    # Exact for these displacements only. P4 is a non-double and E(Q)[2]=0.
    return state.t % (1 << k) == 0


def same_point(state,p):
    return reduce_at(p,state.third) == reduce_at(p,Q)


def first_stable(p):
    """Once the sets stop shrinking they are the odd-order subgroup."""
    k = 0
    while image(p,k+1) != image(p,k):
        k += 1
    return k


def first_invisible(p):
    k = first_stable(p)
    return next(n for n,state in enumerate(paths(k)[0]) if local(state,k,p))


def volume2(state,gram):
    return gram.volume2().scale(state.t**2)


def zero_volume(state,gram):
    if state.t == 0:
        return True
    if volume2(state,gram).lo > 0:
        return False
    return UNKNOWN


def rounds_away(state,k,gram):
    """Does the last coefficient of the scaled unit normal round to zero?

    Use scale 2^(k-1). Leave ties undecided. The dependent triple has no
    third unit normal.
    """
    if state.t == 0 or gram.plane().lo <= 0 or gram.volume2().lo <= 0:
        return UNKNOWN
    square = gram.normal2().scale(state.t**2)
    if square.lo > 4**k:
        return True
    if square.hi < 4**k:
        return False
    return UNKNOWN


def volume_sheet(last_n=8, last_m=6, odd=1):
    """First row is the dependent control. Each column adds one doubling."""
    if last_m < 0:
        raise ValueError("negative stage")
    visits = paths(last_n,odd=odd)[0]
    points = walk(BASE,(t.offset for t in visits),lambda _,v: Triple(add(Q,v)))
    stages = walk(0,[1]*last_m,lambda m,inc: m+inc)
    return compare(points,stages,lambda t,m: zero_volume(t,enclose(m)))


def sheets(primes=PRIMES, stage=6, last_n=8, last_k=9, odd=1):
    a,b = paths(last_n,last_k,odd)
    sites = tuple(primes)
    gram = enclose(stage)
    return (compare(a,b,rational),
            compare(a,b,lambda t,k: all(local(t,k,p) for p in sites)),
            compare(a,b,lambda t,k: rounds_away(t,k,gram)))


def pixels(sheet):
    key = {True: '+', False: '.', UNKNOWN: '?'}
    return ' '.join(''.join(key[x] for x in row) for row in sheet.rows)


def inspect(n,k,primes=PRIMES,stage=6,odd=1):
    if n < 0 or k < 1:
        raise ValueError("need n >= 0 and k >= 1")
    global_sheet, finite, rounding = sheets(primes,stage,n,k,odd)
    t,depth = global_sheet.pair(n,k-1)
    print("triples", BASE.points, t.points, "depth", depth)
    print("same global class", global_sheet[n,k-1], "same local classes", finite[n,k-1])
    for p in primes:
        print(p, "Q", reduce_at(p,Q), "Q_n", reduce_at(p,t.third),
              "same class", local(t,k,p))
    gram = enclose(stage)
    print("Gram determinant in 10^-6", volume2(t,gram).units(6))
    print("same zero volume", zero_volume(t,gram))
    print("scale", 2**(k-1), "third coordinate rounds to zero", rounding[n,k-1])


def report():
    print("E y^2+xy=x^3-x^2-79x+289", w.P)
    print("group at 3",len(image(3,0)),"P4 non-double at 17",reduce_at(17,P4) not in image(17,1))
    print("p |E| stabilization k / first invisible n / full equality n=0..8")
    a,b = paths()
    for p in PRIMES:
        print(p,len(image(p,0)),first_stable(p),first_invisible(p),
              ''.join('+' if same_point(t,p) else '.' for t in a))
    print("R / Bezout rows / C / K",R,ROWS,C,K)
    print("m / det2 / det3 / normal^2 in 10^-6 / volume zero?")
    for m in range(7):
        g = enclose(m)
        print(m,g.plane().units(6),g.volume2().units(6),
              g.normal2().units(6) if g.plane().lo > 0 else "?",zero_volume(a[0],g))
    print("Gram a,b,c,d,e,f in 10^-12",*(i.units(12) for i in vars(g).values()))
    print("dependent determinant",volume2(BASE,g).units(6))
    print("rows n=0..8, columns k=1..9, + yes / . no / ? unresolved")
    for name,s in zip(("global","local","rounds to zero"),sheets()):
        print(name,s.count(),pixels(s))
    print("next global level k=n+1, local primes detecting the difference")
    for n,t in enumerate(a):
        print(n, [p for p in PRIMES if not local(t,b[n],p)])


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--pair", type=int, nargs=2, metavar=("N","K"))
    parser.add_argument("--primes", type=int, nargs="+")
    parser.add_argument("--odd", type=int, help="positive odd factor in the displacement")
    parser.add_argument("--stage", type=int, help="duplications used to enclose heights")
    args = parser.parse_args()
    if args.pair:
        inspect(*args.pair, args.primes or PRIMES,
                6 if args.stage is None else args.stage, 1 if args.odd is None else args.odd)
    elif any(x is not None for x in (args.primes,args.odd,args.stage)):
        parser.error("choose --pair N K before changing an input")
    else:
        report()
