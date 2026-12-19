#!/usr/bin/env python3
"""Independent finite checks for a reading of Dovetail at 714eb78.

Python 3.9+, standard library. Run from the checkout with
    python3 dovetail_check.py notes/euler-more-run.txt
The optional file is the 40-row transcript, read as data. No network access.
This checks the arithmetic inputs to a proof. Hilbert reciprocity, the
valuation argument, and the interpretation of the computations are external.
"""

import argparse
import itertools
import math
import re
from pathlib import Path

POINTS = [(-10, 7), (-9, 19), (-8, 23), (-7, 25)]


def check(ok, message):
    if not ok:
        raise ArithmeticError(message)


def g(t):
    return t**3 - t*t - 64*t + 170


def h(x):
    return x**3 - 3*x*x - 1264*x + 18496


def b(t):
    return 46 - 6*t - t*t


def prime(n):
    return n > 1 and all(n % d for d in range(2, math.isqrt(n)+1))


def jacobi(a, n):
    check(n > 0 and n % 2, 'denominator must be positive and odd')
    a %= n
    r = 1
    while a:
        e = (a & -a).bit_length() - 1
        a >>= e
        if e % 2 and n % 8 in (3, 5):
            r = -r
        if a % 4 == n % 4 == 3:
            r = -r
        a, n = n % a, a
    return r if n == 1 else 0


def times_t(v):
    a, d, e = v
    return (-170*e, a+64*e, d+e)


def mul(v, w):
    cols = [v, times_t(v), times_t(times_t(v))]
    return tuple(sum(u*z for u, z in zip(row, w)) for row in zip(*cols))


def norm(v):
    (a,d,e), (f,i,j), (k,l,m) = v, times_t(v), times_t(times_t(v))
    return a*(i*m-j*l) - d*(f*m-j*k) + e*(f*l-i*k)


def field_checks():
    def disc(a,d,e):
        return a*a*d*d - 4*d**3 - 4*a**3*e - 27*e**2 + 18*a*d*e

    check(all(g(t) % 3 for t in range(3)), 'irreducibility test')
    check(prime(117223) and disc(-1,-64,170) == 4*117223, 'disc g')
    check(disc(-3,-1264,18496) == 256*4*117223, 'disc h')
    B = (46,-6,-1)
    B2 = mul(B,B)
    check(tuple(a-3*d-1264*e for a,d,e in zip(mul(B2,B),B2,B))
          == (-18496,0,0), 'h(b)')
    check(tuple(5*d+113*e for d,e in zip(B2,B)) == (5238-510,-128,-8),
          'twice the first multiplier as a polynomial in b')
    for coeff, places, expected, roots in [
        ((-255,-64,-4), (5,11,13,17), -5**3*11*13*17, (1,10,2,12)),
        ((-28535,960,484), (5,23,167,487), -5*23*167*487, (1,7,34,427))
    ]:
        a,d,e = coeff
        check(norm(coeff) == expected and (a%4,d%4,e%4)==(1,0,0), 'multiplier')
        for p,u in zip(places,roots):
            hits = [t for t in range(p) if g(t)%p==0 and (a+d*t+e*t*t)%p==0]
            check(len(hits)==1 and b(hits[0])%p==u, 'place above '+str(p))
        # First two real roots lie in (-8.7,-8.6) and (2,3).
        # Negative at both implies negative at the third by the norm.
        from fractions import Fraction as F
        for r,s in [(F(-87,10),F(-86,10)), (F(2),F(3))]:
            check(g(r)*g(s)<0, 'isolating interval')
            test = [r,s]
            vertex = F(-d,2*e)
            if r < vertex < s:
                test.append(vertex)
            check(all(a+d*x+e*x*x < 0 for x in test), 'sign')
        print('multiplier', coeff, 'norm', expected, 'roots', roots)


class Fibre:
    """Use X=4x, Y=8y+4x. None denotes the identity."""
    def __init__(self, p):
        self.p = p
        check(prime(p) and (4*117223)%p, 'bad prime')
        self.pts = {None} | {(x,y) for x in range(p) for y in range(p)
                             if (y*y-h(x))%p==0}
        self.n = len(self.pts)
        self.P = [self.convert(t) for t in POINTS]
        self.doubles = {self.add(t,t) for t in self.pts}

    def convert(self, pt):
        if pt is None:
            return None
        x,y = pt
        T = (4*x%self.p,(8*y+4*x)%self.p)
        check(T in self.pts, 'invalid point')
        return T

    def add(self, A, B):
        if A is None:
            return B
        if B is None:
            return A
        p = self.p
        x,y = A
        z,t = B
        if x==z and (y+t)%p==0:
            return None
        m = ((3*x*x-6*x-1264)*pow(2*y,-1,p) if x==z
             else (t-y)*pow(z-x,-1,p))
        X = (m*m+3-x-z)%p
        C = X,(m*(x-X)-y)%p
        check(C in self.pts, 'addition')
        return C

    def multiple(self, n, A):
        B = None
        for _ in range(n):
            B = self.add(B, A)
        return B

    def sign(self, A, root):
        if A is None:
            return 1
        z = (A[0]-root)%self.p
        return jacobi(z or 3*root*root-6*root-1264, self.p)

    def column(self, root):
        check(h(root)%self.p==0, 'wrong root')
        return ''.join('0' if self.sign(t,root)==1 else '1' for t in self.P)

    def cyclic(self):
        primes = [q for q in range(2,self.n+1) if self.n%q==0 and prime(q)]
        return any(all(self.multiple(self.n//q,A) is not None for q in primes)
                   for A in self.pts)


def original():
    fibres = [Fibre(p) for p in (5,11,13,17)]
    roots = [1,10,2,12]
    check([f.n for f in fibres]==[10,18,20,24], 'original sizes')
    cols = [f.column(r) for f,r in zip(fibres,roots)]
    check(cols==['0110','0011','0010','0111'], 'original columns')
    for f,r in zip(fibres,roots):
        kernel = {t for t in f.pts if f.sign(t,r)==1}
        check(len(kernel)*2==f.n and f.doubles <= kernel, 'local kernel')
        if f.p!=17:
            check(kernel==f.doubles, 'local doubling')
        else:
            for pt,expected in [((7,7),1), ((8,2),-1)]:
                A = f.convert(pt)
                check(A not in f.doubles and f.sign(A,r)==expected, 'choice at 17')
    # Grow the actual subgroup, never multiplying out all 86,400 tuples.
    def add(row, other):
        return tuple(f.add(t,u) for f,t,u in zip(fibres,row,other))
    rows = {(None,)*4}
    for v in zip(*(f.P for f in fibres)):
        V = v
        expanded = rows.copy()
        while V not in rows:
            expanded.update(add(x,V) for x in rows)
            V = add(v,V)
        rows = expanded
    check(len(rows)==43200, 'lower bound')
    check(all(math.prod(f.sign(t,r) for f,t,r in zip(fibres,row,roots))==1
              for row in rows), 'original parity')
    print('original columns',cols,'generated records',len(rows))


def comparison():
    data = [(5,10,1,'0110'), (23,30,7,'1011'), (167,154,34,'0011'),
            (467,492,441,'0100'), (487,492,427,'1110')]
    F = {}
    for p,n,r,col in data:
        f = F[p] = Fibre(p)
        check(f.n==n and f.cyclic(), 'group at '+str(p))
        check(f.column(r)==col, 'wrong column at '+str(p))
        check(all((t in f.doubles)==(f.sign(t,r)==1) for t in f.pts), 'double')
    for q in [467,487]:
        sites = [F[p] for p in (5,23,167,q)]
        # In a cyclic factor of order n, [n/l] detects reduction modulo l.
        for l in [2,3,5,7,11,41]:
            active = [f for f in sites if f.n%l==0]
            words = {(None,)*len(active)}
            for i in range(4):
                v = tuple(f.multiple(f.n//l,f.P[i]) for f in active)
                old = words
                for _ in range(l-1):
                    old = {tuple(f.add(x,y) for f,x,y in zip(active,w,v)) for w in old}
                    words = words | old
            expected = l**len(active)
            if l==2 and q==487:
                expected //= 2
                check(all(sum(t is not None for t in w)%2==0 for w in words),'parity')
            check(len(words)==expected,'quotient image')
            print(q,'mod',l,'image size',len(words))
        # [2] of a generator with odd last coordinate supplies the
        # order-two kernel in the last C4 after projection to the 2-part.
        check(any(sites[-1].multiple(246,t) is not None for t in sites[-1].P),
              'lift from mod 2')
        print(q,'generated records',math.prod(f.n for f in sites)//(1 if q==467 else 2))


def twists(path):
    S = {p for p in range(2,14654) if prime(p)} | {117223}
    check(len(S)==1717,'query set')
    F13,F17 = Fibre(13),Fibre(17)
    results = {}
    pattern = r'(None|\(\d+, \d+\)) \((7, 7|8, 2)\) (\d+) (\d+) (\d+) True'
    for line in path.read_text().splitlines()[2:]:
        match = re.fullmatch(pattern,line)
        check(match is not None,'transcript syntax')
        target,row,k,j,bits = match.groups()
        R = None if target=='None' else tuple(map(int,target[1:-1].split(', ')))
        T = tuple(map(int,row.split(', ')))
        m = 8*math.prod(S-({2,17} if R is None else {2,13,17}))
        c = 13 if R==(7,3) else 1
        s = m*m
        a = int(k)*s+1
        F = a**3-3*a*a*s-1264*a*s*s+18496*s**3
        J = F//(c*c)
        d = (c+int(j)*m)**2*J
        check(F==J*c*c and d.bit_length()==int(bits),'transcript length')
        check((d-1)%(8*math.prod(S-{2}))==0 and J>0,'local square')
        left = F13.sign(F13.convert(R),2)*F17.sign(F17.convert(T),12)
        # u=a/s, s=m^2. Multiply the rational numerator by the
        # invertible square (2s)^2 to clear all denominators.
        right = jacobi(2*(5*a*a+113*a*s-5238*s*s),J)
        check(left==right and left in (-1,1),'Jacobi identity')
        results[R,T] = left
    check(len(results)==40 and sum(results.values())==0,'coverage')
    print('40 sign checks passed, 20 of each sign')
    for T in [(7,7),(8,2)]:
        print((5,10),T,results[(5,10),T])


if __name__=='__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('transcript',type=Path,nargs='?')
    args = parser.parse_args()
    field_checks()
    original()
    comparison()
    if args.transcript:
        twists(args.transcript)
    else:
        print('Twist checks skipped. Pass notes/euler-more-run.txt to include them.')
