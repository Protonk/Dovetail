"""Exact finite checks for Which Ten? §§12–13.

Use §§10–11 for W_2=W, the rational plane and the exponent of Sha[2^∞].
No analytic inputs. Labels use weights 1,2,4,8 on P1,...,P4.
"""
import re
from collections import Counter
from itertools import combinations, product
from pathlib import Path
from unittest import TestCase

import one_pair as pair
import quartic_local as q
import twist_graphs as graphs
import which_ten as w
from test_cancellation import D, add_mod, times_mod
from test_keep47 import reduction
from twist_directions import cubic, dot, kernel, rows

U, V, L = 11, 6, 13
PLACES = (5, 19, 13)
ORDERS = (10, 12, 8)
TABLE = (
    ((5,1), (227,75), (113,39), (47,41)),
    ((11,10), (19,6), (233,27), (79,61)),
    ((13,2), (379,168), (23,7), (419,66)),
)


def row(p):
    ((root, mask),) = rows(p)
    return mask


def local_group(p):
    return {None} | {(x,y) for x,y in product(range(p), repeat=2)
                     if (y*y-cubic(x,D)) % p == 0}


def multiple(places, n, record):
    return tuple(times_mod(p,n,P) for p,P in zip(places,record))


def plus(places, A, B):
    return tuple(add_mod(p,P,Q) for p,P,Q in zip(places,A,B))


def record(places, label):
    return tuple(reduction(D,label,p) for p in places)


def basis(v):
    return q.integral(tuple(16*x for x in v))


def power(v):
    return q.divide(q.power_numerator(v),16)


def on_cover(p,e,v):
    delta = q.generators()[D]
    if e:
        delta = q.mul(delta,q.EPS)
    m = q.mul(delta,basis(v))
    a,neg_b,high2,high3 = [x%p for x in power(q.mul(m,basis(v)))]
    if high2 or high3:
        return None
    b = -neg_b%p
    norm = w.resultant(pair.quartic(13),v[::-1])%p
    # The points used here all lie off the poles and branch locus.
    assert b and norm
    jac = [tuple(2*x for x in power(q.mul(m,basis(u)))[2:])
           for u in ((0,1,0,0),(0,0,1,0))]
    minor = w.det(jac)%p
    assert minor
    t,z = a*pow(b,-1,p)%p, norm*pow(b,-2,p)%p
    assert (D*z*z-w.poly(pair.quartic(13),t))%p == 0
    # Eliminate sqrt(d) in the chord between R and -(P-R), retaining z.
    s = t*t+t-2
    alpha = (2*t+1)*s-58
    x = (alpha*alpha*pow(D*z*z,-1,p)-5-4*s)*pow(4,-1,p)%p
    X = 4*D*x%p
    Y = D*(alpha*(4+2*s-4*x)*pow(z,-1,p)-(2+4*t)*D*z)%p
    assert (Y*Y-cubic(X,D))%p == 0
    return (X,Y),minor,t,z


def direct_chord(t,z):
    # Independent check at 13 in F_13[r]/(r^2-2), with r=sqrt(d).
    # The two residual points have abscissas 1+u and 1+conjugate(u).
    # The slope of the chord from R to -(P-R) is -1/2 + alpha/(2*z*r).
    def prod(q,r):
        a,b=q
        c,d=r
        return (a*c+2*b*d)%13,(a*d+b*c)%13
    def add(*args):
        return tuple(sum(v)%13 for v in zip(*args))
    def scale(a,b):
        return prod((a,0),b)
    def conj(a):
        return a[0],-a[1]%13
    u=scale(7,(t*t+t-2,z))
    x=add((1,0),u)
    y=add((11,0),scale(t,u))
    assert add(prod(y,y),prod(x,y)) == add(prod(prod(x,x),x),scale(-1,prod(x,x)),scale(-79,x),(289,0))
    denom=add(x,scale(-1,conj(x)))
    numer=add(y,conj(x),conj(y))
    assert denom[0]==0 and denom[1]
    m=prod(numer,(0,pow(2*denom[1],-1,13)))
    a=add(prod(m,m),m,(1,0),scale(-1,x),scale(-1,conj(x)))
    b=add(prod(m,add(x,scale(-1,a))),scale(-1,y),scale(-1,a))
    X=scale(4*D,a)
    Y=prod((0,D),add(scale(8,b),scale(4,a)))
    assert X[1]==Y[1]==0
    return X[0],Y[0]


class BackTo13(TestCase):
    def setUp(self):
        self.assertTrue(__debug__)
        self.assertEqual(D,118081)

    def test_twelve_primes(self):
        paper = (Path(__file__).resolve().parents[1] / "paper/which-ten.md").read_text()
        table = paper.split("## 12. Which of twelve?")[1].split("<!-- page -->")[0]
        printed = tuple(tuple((int(p),int(r)) for p,r in re.findall(r"(\d+) \((\d+)\)", line))
                        for line in table.splitlines() if line.startswith(r"| $\lambda_"))
        self.assertEqual(printed,TABLE)
        a, _, b = [mask for _, mask in rows(17)]
        self.assertEqual(kernel((a,b)), pair.span((U,V)))
        by_form = {}
        for line in TABLE:
            for (p,r), change in zip(line,(0,b,a,a^b)):
                self.assertTrue(w.prime(p))
                self.assertEqual(rows(p), ((r,row(line[0][0])^change),))
                by_form[row(p)] = p
        self.assertEqual(set(by_form), set(range(16))-set(pair.span((a,b))))
        self.assertEqual(tuple(map(row,PLACES)), (6,2,4))
        spaces = {pair.span(basis) for n in range(5)
                  for basis in combinations(range(1,16),n)}
        candidates = {}
        for R in spaces:
            if len({(dot(x,a),dot(x,b)) for x in R}) != 4:
                continue
            primes = {p for m,p in by_form.items() if all(not dot(x,m) for x in R)}
            self.assertEqual(len(primes)+1, 16//len(R))
            self.assertEqual(bool(primes), not (U in R and V in R))
            candidates[R] = sorted(primes)
        self.assertEqual(len(spaces), 67)
        self.assertEqual(Counter(map(len,candidates)), {4:16,8:12,16:1})
        self.assertEqual(candidates[pair.span((8,9))], [5,13,19])
        self.assertEqual(candidates[pair.span((1,2))], [11,13,227])
        self.assertEqual(candidates[pair.span((1,2,4))], [227])
        # The first pairing on 118081 allows all sixteen. On 1281 it
        # already cuts down to the span of the displayed rational points.
        self.assertEqual(pair.table((D,))[1], tuple(range(16)))
        other = pair.span([graphs.point(1281,*P) for P in graphs.POINTS[1281]])
        self.assertEqual(other, pair.table(tuple(pair.factors(1281)))[1])
        self.assertEqual(candidates[other], [5,11,379])

    def test_same_reduction_different_rational_image(self):
        self.assertEqual(D%13, (4*1281)%13)
        x,y = graphs.POINTS[1281][0][:2]
        self.assertEqual((x,y), (24592,648152))
        self.assertEqual((x%13,y%13), (9,11))
        self.assertEqual((4*x%13,8*y%13), (10,10))
        self.assertEqual(times_mod(13,4,(10,10)), (4,0))
        self.assertIsNone(times_mod(13,8,(10,10)))
        # Transfer the point from 1281. Keeping the zero class at 8
        # would lose all seven non-identity reductions of its multiples.
        G = local_group(13)
        self.assertEqual({times_mod(13,i,(10,10)) for i in range(8)},G)
        self.assertEqual({times_mod(13,8,R) for R in G},{None})
        self.assertEqual([reduction(D,i,13) for i in (8,9)], [None,None])

    def test_signed_covers(self):
        for p,vs,m,x in ((47,((1,0,38,11),(1,0,0,11)),14,42),
                         (113,((1,1,46,108),(1,0,88,107)),30,44)):
            for e,v in enumerate(vs):
                R = on_cover(p,e,v)[0]
                assert times_mod(p,m,R) == (x,p-15 if (p,e)==(47,1) else 15)
        replies = []
        for e in (0,1):
            pts = []
            for v in product(range(13),repeat=4):
                if next((a for a in v if a),0) != 1:
                    continue
                point = on_cover(13,e,v)
                if point:
                    assert direct_chord(point[2],point[3]) == point[0]
                    pts.append((v,point))
            assert len(pts) == 8
            images = {r[0] for _,r in pts}
            assert images == ({(2,1),(10,3)} if not e else {(2,12),(10,10)})
            reply = (3,11 if not e else 2)
            assert {times_mod(13,2,R) for R in images} == {reply}
            assert {times_mod(13,4,R) for R in images} == {(4,0)}
            assert {times_mod(13,8,R) for R in images} == {None}
            replies.append(reply)
            self.assertEqual(pts[0], (((1,0,8,11), ((10,3),4,12,11)),
                                     ((1,5,7,9), ((2,12),8,1,4)))[e])
        X,Y = replies
        assert add_mod(13,Y,times_mod(13,7,X)) == (4,0)
        assert add_mod(13,times_mod(13,7,Y),times_mod(13,7,X)) is None
        # With the common map sign, changing just 47 uses j(P2+L).
        for i in range(16):
            assert dot(i,row(47))^dot(i,row(13)) == dot(i,row(233))
        for i in (2,2^L):
            assert tuple(dot(i,row(p)) for p in (233,31,19)) == (0,0,1)
            assert tuple(dot(i,row(p)) for p in (47,113,13)) == (
                (0,1,0) if i==2 else (1,0,1))

    def test_full_records(self):
        # Choose generators, then check the formulas in the actual groups.
        bases = []
        for p,order in zip(PLACES,ORDERS):
            G = local_group(p)
            self.assertEqual(len(G),order)
            base = next(R for R in sorted(G-{None})
                        if {times_mod(p,j,R) for j in range(order)} == G)
            bases.append([times_mod(p,j,base) for j in range(order)])
        def actual(t):
            return tuple(pts[i] for pts,i in zip(bases,t))
        group = tuple(product(*map(range,ORDERS)))
        target = (None,None,(4,0))
        sha = list(product(range(4),repeat=2))
        T = record(PLACES,9)
        odd = {multiple(PLACES,i,T) for i in range(15)}
        self.assertEqual(len(odd),15)
        self.assertEqual(multiple(PLACES,10,T), (None,(4,16),None))
        self.assertEqual(multiple(PLACES,15,T), (None,)*3)
        sizes = [(10,12,8,480), (10,12,8,480), (5,6,4,120),
                 (5,3,2,30), (5,3,1,15), (5,3,1,15)]
        four = {None,(4,0),(3,2),(3,11)}
        self.assertEqual(local_group(13)-four, {(2,1),(2,12),(10,3),(10,10)})
        levels = {}
        for n in range(1,7):
            def read(t):
                x,y,z = t
                return x%2, y%min(4,2**n), z%min(8,2**n)
            if n==1:
                readings = {tuple(dot(i,row(p)) for p in PLACES) for i in range(16)}
            else:
                # Kummer and the mod-two surjection identify Sha[4] with
                # the last two coordinates mod 4. Include all sixteen.
                f = 2**(n-2)
                image = {(u,v):read((f*(u+v),f*u,f*v)) for u,v in sha}
                readings = set(image.values())
                hits = {key for key,val in image.items() if val==read((0,0,4))}
                self.assertEqual(len(hits), {2:1,3:2,4:8,5:0,6:0}[n])
                self.assertEqual(len(readings), {2:16,3:8,4:2,5:1,6:1}[n])
                if n==3:
                    self.assertEqual(hits, {(0,2),(2,2)})
                    self.assertEqual({k for k,v in image.items() if v==(0,0,0)},
                                     {(0,0),(2,0)})
                if n==4:
                    self.assertEqual(hits, {(u,v) for u,v in sha if v%2})
            H = {actual(t) for t in group if read(t) in readings}
            projections = tuple(len(set(col)) for col in zip(*H))
            self.assertEqual(projections+(len(H),), sizes[n-1])
            self.assertEqual(target in H, n<=4)
            at13 = {z for x,y,z in H if x is None and y is None}
            self.assertEqual(at13, four if n<=3 else {None,(4,0)} if n==4 else {None})
            self.assertTrue(odd <= H)
            levels[n] = H
            if n>=2:
                # Independent route: start from the full parity subgroup
                # and double its actual points, retaining the odd records.
                self.assertEqual(H, {multiple(PLACES,2**(n-2),r) for r in levels[1]})
            self.assertEqual(H==odd, n>=5)
        self.assertEqual(levels[1],levels[2])
        self.assertEqual(len(levels[2]-levels[3]),360)
        zero_coset = {multiple(PLACES,8,r) for r in product(*bases)}
        self.assertEqual(zero_coset,odd)
        self.assertEqual(len(levels[3]-zero_coset),105)
        self.assertEqual(levels[4]-odd, {plus(PLACES,target,r) for r in odd})
        K = record(PLACES,8)
        self.assertEqual(len(levels[5]-{multiple(PLACES,i,K) for i in range(15)}),10)
        paper = (Path(__file__).resolve().parents[1] / "paper/which-ten.md").read_text()
        table = paper.split("## 13. Back to 13")[1].split("<!-- page -->")[0]
        printed = [tuple(map(int, line.split("|")[2:6]))
                   for line in table.splitlines() if line.startswith(("| Through","| Rational"))]
        self.assertEqual(printed,sizes)

    def test_choosing_a_rational_class_in_each_fibre(self):
        K,T = (record(PLACES,i) for i in (8,9))
        I = {multiple(PLACES,i,T) for i in range(15)}
        labelled = {(plus(PLACES,multiple(PLACES,i,K),multiple(PLACES,j,T)),
                     (i%2)*8 ^ (j%2)*9) for i,j in product(range(30),repeat=2)}
        self.assertEqual(labelled, set(product(I,(0,1,8,9))))
        # The multiplier 2^k repeats modulo 15. Replacing it by 3 fails.
        for f in (1,2,4,8):
            self.assertEqual({multiple(PLACES,f,r) for r in I},I)
        self.assertNotIn(T, {multiple(PLACES,3,r) for r in I})

    def test_inclusion_is_not_lifting(self):
        # On (Z/4)^2 an endpoint doubles to L. For any two distinct
        # such images the difference has a half but no fourth root.
        sha = set(product(range(4),repeat=2))
        def times(m,t):
            return tuple(m*x%4 for x in t)
        ends = {x for x in sha if times(2,x)==(0,2)}
        doubles = {times(2,t) for t in sha}
        self.assertEqual(len(ends),4)
        self.assertTrue(ends.isdisjoint(doubles))
        differences = {tuple((a-b)%4 for a,b in zip(y,x))
                       for x,y in combinations(ends,2)}
        self.assertEqual(differences, doubles-{(0,0)})
        self.assertTrue(differences.isdisjoint({times(4,t) for t in sha}))

    def test_uncleared_odd_part(self):
        # Model with trivial rational image. Even when the obstruction map
        # vanishes, the identity coset in C24 never reduces to zero.
        H = set(range(24))
        for _ in range(3):
            H = {2*x%24 for x in H}
        self.assertEqual(H,{0,8,16})
        self.assertEqual({2*x%24 for x in H},H)

    def test_restore_17(self):
        ps = PLACES+(17,)
        K,T = (record(ps,label) for label in (8,9))
        self.assertEqual(K, ((0,1),None,None,(10,4)))
        self.assertEqual(T, ((2,2),(4,16),None,(15,13)))
        zero = (None,)*4
        def order(R):
            return next(i for i in range(1,61) if multiple(ps,i,R)==zero)
        self.assertEqual(order(T),60)
        P = plus(ps,K,multiple(ps,60-12,T))
        Q = multiple(ps,15,T)
        self.assertEqual(P,(None,None,None,(10,4)))
        self.assertEqual(Q,(None,None,None,(15,4)))
        self.assertEqual((order(P),order(Q)),(6,4))
        self.assertEqual(times_mod(17,3,P[3]), (0,0))
        self.assertEqual(times_mod(17,2,Q[3]), (9,0))
        changes = {plus(ps,multiple(ps,i,P),multiple(ps,j,Q))
                   for i in range(6) for j in range(4)}
        self.assertEqual(len(changes),24)
        self.assertEqual({r[3] for r in changes},local_group(17))
        choices = {multiple(ps,i,T) for i in range(15)}
        full = {plus(ps,r,s) for r in choices for s in changes}
        self.assertEqual(len(full),360)
        self.assertEqual(full, {r[:3]+(p,) for r in choices for p in local_group(17)})
        self.assertEqual(len({multiple(ps,i,T) for i in range(60)}),60)
        self.assertEqual({P for P in local_group(13) if times_mod(13,15,P) is None},
                         {None})
