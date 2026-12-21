"""Which Ten? One more prime on 118081. All reductions include infinity.

    python3 -B experiments/another.py --keep 2467 4253 --add 1877
    python3 -B experiments/another.py --entry 2 --add 1877
    python3 -B experiments/another.py --read 1767 --add 1877
    python3 -B experiments/another.py --denominator 61009 --modulus 1 --add 47
    python3 -B experiments/another.py --try-z 1 -11 33
    python3 -B experiments/another.py --try-z 1 --multiplier 3003
"""
import argparse
from functools import lru_cache
from itertools import product
from math import isqrt, lcm
from typing import NamedTuple, Optional

from interchange import A, N, TWIST, Place, Reduction, moves, order, prime, rows, witnesses

# Each row is a possible old pair followed by a possible new prime.
# These are inputs. Calculate the conditions, including which additions work.
MENU = ((991,12413,15139), (47,5333,23081), (2467,4253,16001), (4931,14699,15013))
PAIRS = tuple(product(range(1,8,2), range(0,8,2)))
ANY = (0, 1)
PLACES = (19, 127, 991, 47)


def fixed_movement(z, multiplier=273):
    """Observe multiplier*(K - 2zT) through 13² and at the four named places."""
    if multiplier % 2 == 0:
        raise ValueError("an exchange needs an odd multiplier")
    # For (X',Y')=(x/e²,y/e³), t=-X'/Y'=-xe/y. Both points reduce to O
    # at 13. The group law adds their t/13 coefficients modulo 13 (p.35).
    k, t = [(-x*(e//13)*pow(y,-1,13)) % 13 for x,y,e in witnesses(TWIST)]
    coefficient = multiplier*(k - 2*z*t) % 13
    points = tuple(Reduction(p).point(multiplier, -2*z*multiplier) for p in PLACES)
    return coefficient, points


def meet(left, right):
    """Intersect residue classes with power-of-two moduli. None is empty."""
    if left is None or right is None:
        return None
    if left[1] > right[1]:
        left, right = right, left
    a, m = left
    b, n = right
    assert n % m == 0
    return right if b % m == a else None


@lru_cache(None)
def restriction(p):
    """All z for which the odd part of the order kills K - 2zT at p."""
    g = Reduction(p)
    target = g.mul(g.odd, g.U)
    step = g.mul(2*g.odd, g.V)
    m, point = 1, step
    while point is not None:
        m *= 2
        point = g.add(point, point)
    point = None
    for b in range(m):
        if point == target:
            return b, m
        point = g.add(point, step)
    return None


class Record(NamedTuple):
    """Only the congruence is needed to decide. Keep an odd factor to build."""
    condition: Optional[tuple[int, int]]
    factor: int

    def add(self, p):
        return Record(meet(self.condition, restriction(p)),
                      lcm(self.factor, Reduction(p).odd))

    def witness(self):
        if self.condition is not None:
            return self.factor, -2*self.condition[0]*self.factor
        return None


def keep(primes):
    record = Record(ANY, 1)
    for p in primes:
        record = record.add(p)
    return record


def restore(b):
    """Start again without the protected names. The factor is public."""
    if b not in range(4):
        raise ValueError("choose an entry from 0 through 3")
    return Record((b,4), lcm(*(Reduction(p).odd for row in MENU for p in row[:2])))


def from_zeros(primes, modulus):
    """The primes can include extra zeros of the same successful point."""
    full = keep(primes)
    if full.condition is None:
        raise ValueError("no exchange can have all these zeros")
    a,m = full.condition
    if modulus <= 0 or m % modulus:
        raise ValueError("the promised modulus must divide the observed one")
    # Drop excess precision, but keep an odd multiple for every possible old place.
    return Record((a % modulus,modulus), full.factor)


def from_denominator(den, modulus):
    """Assume the reduced X' denominator of an exchange. Intended for small examples."""
    if den <= 0 or isqrt(den)**2 != den:
        raise ValueError("expected a positive square denominator")
    # The integral monic cubic forces every pole of X' to have even order.
    zeros = [p for p in range(3,isqrt(den)+1,2)
             if den%p == 0 and N*TWIST%p and prime(p)]
    result = from_zeros(zeros,modulus)
    # The old promise might have extended to p^k for 2k the pole order.
    factor = result.factor
    for p in zeros:
        extra = 1
        remaining = isqrt(den)//p
        while remaining%p == 0:
            remaining //= p
            extra *= p
        factor = lcm(factor, Reduction(p).odd*extra)
    return Record(result.condition, factor)


def entry(i, j):
    """iK + jT modulo eighth multiples, for an exchange."""
    if i%2 != 1 or j%2:
        raise ValueError("an exchange requires i odd, j even")
    return -i*(j//2) % 4


def x(point):
    return None if point is None else point[0]


def readings(g):
    """All X' coordinates of odd-part multiples. Only use if 8 kills both."""
    if g.mul(8*g.odd,g.U) or g.mul(8*g.odd,g.V):
        raise ValueError("coefficients modulo eight do not suffice")
    return {(entry(i,j), x(g.mul(g.odd,g.point(i,j)))) for i,j in PAIRS}


def decode(abscissa):
    values = {b for b,t in readings(Reduction(2833)) if t == abscissa}
    if len(values) != 1:
        raise ValueError("no exchange with that abscissa at 2833 after multiplication by 45")
    return values.pop()


def candidates(limit, roots):
    for p in range(3,limit+1,2):
        if prime(p) and N*TWIST%p and len(rows(p)) == roots:
            yield p


def first():
    print('d=',TWIST, 'Y^2=X^3-3dX^2-1264d^2X+18496d^3, K,T=',witnesses(TWIST))
    print('First run. In prime order through 6000. One root, mask A, 8 divides order. c = K/T through 8')
    for p in candidates(6000,1):
        if rows(p)[0][1] != A or order(TWIST,p)%8:
            continue
        g = Place(p)
        h = g.n//8
        cs = [c for c in range(8) if g.mul(h,g.point(1,-c)) is None]
        print(p, rows(p),g.n, g.n & -g.n, cs, g.mul(h,g.U), g.mul(h,g.V))


def search():
    groups = [[] for _ in range(4)]
    for p in candidates(23081,1):
        if rows(p)[0][1] != A or order(TWIST,p)%16 != 8:
            continue
        b,m = restriction(p)
        assert m == 4
        groups[b].append(p)
        print(p, rows(p),order(TWIST,p),2*b)
        if all(len(group)>=3 for group in groups):
            break
    print(groups)
    assert tuple(tuple(group[:3]) for group in groups) == MENU


def split():
    for p in (991,47):
        print("cyclic",p,sorted(readings(Reduction(p))))
    for p in candidates(10000,3):
        g = Reduction(p)
        h = g.odd
        u,v = g.mul(h,g.U),g.mul(h,g.V)
        if g.mul(8,u) or g.mul(8,v):
            continue
        pairs = readings(g)
        size = len({t for _,t in pairs})
        print(p,g.n,h,u,v,len(pairs),size,size == len(pairs))
        if size == len(pairs):
            print("row",p,rows(p),g.n,h,u,v)
            for i,j in PAIRS:
                print((i,j),entry(i,j),g.mul(h,g.point(i,j)))
            return


def report():
    print("p, root and mask, order, odd part, hK, hT, (residue, modulus)")
    for row in (*MENU, (883,1877,2833)):
        for p in row:
            g = Reduction(p)
            print(p, rows(p),g.n,g.odd,g.mul(g.odd,g.U),g.mul(g.odd,g.V),restriction(p))
    print("Old pair, coefficients, entry, then keep all three in this order:",
          [p for _,_,p in MENU])
    for a,b,_ in MENU:
        i,j = moves([Place(a),Place(b)])[1,0]
        print(a,b,(i,j),entry(i,j), [int(keep([a,b,p]).condition is not None) for _,_,p in MENU])
    print("At 2833 read X'(45Q). Entry and possible abscissae:")
    for b in range(4):
        print(b, sorted(t for k,t in readings(Reduction(2833)) if b==k))
    print("One Q, two possible old lists. Try 1877.")
    for ps in ((2467,4253),(2467,883)):
        r = keep(ps)
        print(ps,r,r.add(1877))


def main():
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    mode = parser.add_mutually_exclusive_group()
    mode.add_argument('--keep', nargs='+', type=int, metavar='P')
    mode.add_argument('--entry', type=int, choices=range(4))
    mode.add_argument('--read', type=int, metavar='X', help="X' of 45Q at 2833")
    mode.add_argument('--denominator', type=int, help="reduced denominator of X'(Q), for small examples")
    mode.add_argument('--try-z', type=int, nargs='+', metavar='Z',
                      help="observe H(K - 2zT) for each listed integer z")
    parser.add_argument('--multiplier', type=int, metavar='H',
                        help="odd H for --try-z (default 273)")
    parser.add_argument('--modulus', type=int, help="largest modulus promised, with --denominator")
    for name, fn in [('first',first), ('search',search), ('split',split)]:
        mode.add_argument('--'+name, action='store_const', const=fn, dest='run')
    parser.add_argument('--add', nargs='+', type=int, metavar='P')
    args = parser.parse_args()
    try:
        if args.try_z is not None:
            if args.add or args.modulus is not None:
                parser.error("--try-z takes only --multiplier")
            h = 273 if args.multiplier is None else args.multiplier
            print(f"H = {h}. At 13, t/13 mod 13 is zero exactly when we keep 13².")
            print("z | t/13 |", " | ".join(map(str, PLACES)))
            for z in args.try_z:
                coefficient, points = fixed_movement(z,h)
                print(" | ".join(str(v) if v is not None else "O"
                                 for v in (z,coefficient,*points)))
            return
        if args.multiplier is not None:
            parser.error("--multiplier needs --try-z")
        if (args.modulus is None) != (args.denominator is None):
            parser.error("give --denominator and --modulus together")
        if args.denominator is not None:
            r = from_denominator(args.denominator,args.modulus)
        elif args.keep:
            r = keep(args.keep)
        elif args.read is not None or args.entry is not None:
            b = decode(args.read) if args.read is not None else args.entry
            r = restore(b)
        elif args.add:
            parser.error("start with --keep, --entry, --read or --denominator")
        else:
            return (args.run or report)()
        print("z (residue, modulus), coefficients of K,T. None means impossible.")
        print("start",r.condition,r.witness())
        for p in args.add or ():
            r = r.add(p)
            print("add",p,r.condition,r.witness())
    except ValueError as e:
        parser.error(str(e))


if __name__ == "__main__":
    main()
