"""Exact controls for reports/cancellation, on the twist by 118081."""
from collections import Counter
from fractions import Fraction
from itertools import product
from math import prod
from unittest import TestCase

import one_pair as pairs
import quartic_local as q
import which_ten as w
from twist_directions import cubic

D, P = 118081, 233
U, V, MARK = 11, 6, 9
# Label, irreducibility prime, two linear roots, remaining quadratic,
# beta (descending powers), square root of its norm, root at D, beta there,
# Legendre symbol at D and bit of [61] on the original representative.
ROWS = (
    (13, 5, (121,137), (1,27,172), (3,-4,-42,84), 932, 24925, 43311, -1, 1),
    (2, 5, (72,210), (1,51,18), (11,-17,10,-2), 932, 103480, 26033, 1, 1),
    (15, 13, (32,205), (1,6,146), (-5,20,286), 466, 105827, 65867, -1, 0),
)
# The ratio of the two linear components is read by the complementary
# quadratic, even over a branch point. The last value is its sign at O.
RATIOS = {
    233: ((121,137), (1,27,172), -1),
    31: ((7,30), (1,8,21), 1),
    19: ((5,7), (1,14,16), -1),
}


def slope(label, R):
    """Homogeneous coordinates, including both poles and the tangent at -B."""
    x,y = pairs.REP[label]
    if R is None or R == (x%P,y%P):
        return 1,0
    u,v = R
    if u == x%P:
        assert v == (-y-x)%P
        return 79+x-3*x*x-y, 2*y+x
    return v+y+x, u-x


def twisted(R, s):
    """Map the original model at 233 to the primed twist coordinates."""
    if R is None:
        return None
    x,y = R
    return 4*D*x%P, D*s*(8*y+4*x)%P


def reduce_point(R):
    return tuple(t.numerator*pow(t.denominator,-1,P)%P for t in R)


def add_finite(A, B):
    """Rational chord or tangent on the twist, for T, 2T and 3T only."""
    x,y = A
    u,v = B
    m = (v-y)/(u-x) if A!=B else (3*x*x-6*D*x-1264*D**2)/(2*y)
    z = m*m+3*D-x-u
    t = m*(x-z)-y
    assert t*t == cubic(z,D)
    return z,t


def add_mod(p, A, B):
    """Primed twist model, including nonsplit 19."""
    if A is None or B is None:
        return B if A is None else A
    x,y = A
    u,v = B
    if x==u and (y+v)%p==0:
        return None
    if x==u:
        m = (3*x*x-6*D*x-1264*D**2)*pow(2*y,-1,p)%p
    else:
        m = (y-v)*pow(x-u,-1,p)%p
    z = (m*m+3*D-x-u)%p
    return z,(m*(x-z)-y)%p


def times_mod(p, n, A):
    B = None
    while n:
        if n%2:
            B = add_mod(p,A,B)
        n //= 2
        A = add_mod(p,A,A)
    return B


class Cancellation(TestCase):
    def test_fields_and_symbols(self):
        self.assertTrue(w.prime(D) and w.prime(P))
        pairs.representatives()
        self.assertEqual(pairs.table((D,))[1], tuple(range(16)))
        self.assertEqual((U^V,U^MARK,V^MARK), (13,2,15))
        for i,l,roots,g,beta,n,r,b,sign,_ in ROWS:
            f = pairs.quartic(i)
            self.assertFalse(any(w.poly(f,t)%l == 0 for t in range(l)))
            self.assertEqual(w.symbol(117223,l),-1)
            self.assertEqual(pairs.root(i,D),r)
            self.assertEqual(w.poly(beta,r)%D,b)
            self.assertEqual(pow(b,(D-1)//2,D),sign%D)
            self.assertEqual(w.resultant(f,beta),n*n)
            self.assertIn(n,(2*P,4*P))
            self.assertTrue(all(w.poly(beta,t)%P == 0 for t in roots))
            self.assertEqual(w.symbol(g[1]**2-4*g[2],P),-1)
            for t in range(5):
                self.assertEqual((w.poly(f,t)-(t-roots[0])*(t-roots[1])*w.poly(g,t))%P,0)
        # Isolate the four real roots of the only totally real quartic.
        ends = (Fraction(-11,2), Fraction(-21,4), -5, -1, Fraction(491,50))
        for j,t in enumerate(ends):
            self.assertGreater((-1)**j*w.poly(pairs.quartic(15),t),0)
            self.assertGreater(w.poly(ROWS[2][4],t),0)
        # Losing the prime D reverses two of the three answers.
        self.assertEqual([h ^ int(s<0) for *_,s,h in ROWS], [0,1,1])
        self.assertEqual([h for *_,h in ROWS], [1,1,0])

    def test_every_reduction(self):
        group = w.points(P)
        self.assertEqual(len(group),244)
        H, = [R for R in group if R is not None and w.times(P,2,R) is None]
        self.assertEqual((4*H[0])%P,27)
        self.assertEqual(w.disc(w.H),2**10*117223)
        self.assertEqual(117223%8,7)
        for label,_,roots,g,*_,h in ROWS:
            x,y = pairs.REP[label]
            self.assertEqual(w.times(P,61,(x%P,y%P)),H if h else None)
            cases = Counter()
            hits = Counter()
            for R in group:
                a,b = slope(label,R)
                symbol = w.symbol(a*a+g[1]*a*b+g[2]*b*b,P)
                cases[symbol,w.times(P,122,R)] += 1
                for r in roots:
                    if (a-b*r)%P == 0:
                        hits[r] += 1
            self.assertEqual(cases,{(1,None):122,(-1,H):122})
            # A raw product of the two linear factors vanishes here.
            self.assertEqual(hits,{r:1 for r in roots})
        for x,y in w.P:
            self.assertEqual(w.times(P,122,(x%P,y%P)),H if x%2==0 else None)

    def test_mark_and_its_replacement(self):
        X,Y,e = pairs.twist_point(D,MARK,pairs.SLOPES[D][MARK])
        T = Fraction(X,e**2), Fraction(Y,e**3)
        self.assertEqual((X,Y,e),(726084106992,178143960147476552,481))
        self.assertEqual((T[0]/(4*D)).numerator%2,0)
        triple = add_finite(T,add_finite(T,T))
        self.assertTrue(T[1]>0 and triple[1]>0)
        self.assertEqual([s for s in range(P) if (s*s-D)%P==0], [79,154])
        for s in (79,154):
            pre = {twisted(R,s):R for R in w.points(P)}
            self.assertEqual(len(pre),244)
            def read(n,R):
                return twisted(w.times(P,n,pre[R]),s)
            A = (136,176)
            minus = (136,57)
            self.assertEqual(read(61,reduce_point(T)),A)
            self.assertEqual(read(61,reduce_point(triple)),minus)
            self.assertEqual(read(2,A),(48,0))
            self.assertEqual(read(2,minus),(48,0))
            for y in (A[1],minus[1]):
                self.assertEqual(next(i for i in range(1,P) if pow(y,i,P)==1),232)
            for i in (U,V,MARK):
                x,y = pairs.REP[i]
                B = twisted((x%P,y%P),s)
                self.assertEqual(read(122,B),(48,0))
                self.assertIn(read(61,B),(A,minus))

    def test_comparison_at_two(self):
        xi = q.generators()[D]
        self.assertTrue(q.compare(xi))
        self.assertEqual(q.reduced(q.mul(xi,(7,0,0,0))),q.reduced(q.mul((7,7,7,6),(7,7,7,6))))
        for t in range(0,8,2):
            self.assertEqual((t*t+2*t-3)%8,5)
        self.assertEqual([w.poly(pairs.quartic(13),t)%32 for t in range(1,32,2)],
                         [8,4,8,20]*4)
        S = (2,1,1,0)
        SS = q.mul(S,S)
        self.assertEqual(SS,(-60,28,14,8))
        units = [(1,-j,0,0) for j in (0,2,4,6)]
        units.extend(q.divide(q.mul((t,-1,0,0),SS),4) for t in (3,11))
        for unit in units:
            self.assertTrue(q.compare(q.mul(unit,xi)))
        # Both local slope choices exist, but copying one across the two
        # places gives incompatible signs for a single global lift.
        for t,root in ((3,2),(-2,22)):
            self.assertEqual(w.poly(pairs.quartic(13),t),root**2)
            self.assertEqual(w.symbol(w.poly(ROWS[0][3],t),P),1 if t==3 else -1)
        self.assertEqual(D%8,1)
        self.assertEqual(w.symbol(D,P),1)

    def test_two_causes_for_each_sum(self):
        # Coordinates on a free (Z/4)^4 with the bit [122] fixed.
        # All lifts of this bit to Z/4 are allowed, not just one choice.
        bit = [pairs.local(i,P)[0] for i in pairs.BASIS]
        self.assertEqual(bit,[1,0,1,0])
        def coords(i):
            return tuple(int(bool(i&j)) for j in pairs.BASIS)
        def lifts(i):
            return [tuple(a+2*b for a,b in zip(coords(i),coords(j))) for j in range(16)]
        def shift(X):
            return tuple((x+2*m)%4 for x,m in zip(X,coords(MARK)))
        def parity(i):
            return sum(a*b for a,b in zip(bit,coords(i)))%2
        for high in product(range(2),repeat=4):
            def end(X):
                return sum((b+2*h)*x for b,h,x in zip(bit,high,X))%4
            # Two arrangements can be compared before naming either half.
            for i,X in enumerate(lifts(U)):
                for j,Y in enumerate(lifts(U)):
                    self.assertEqual((end(X)-end(Y))%4,2*parity(i^j))
            matched = 0
            for Z in lifts(U^V):
                matched += end(Z)==0
                outcomes = Counter()
                for X in lifts(U):
                    Y = tuple((z-x)%4 for z,x in zip(Z,X))
                    self.assertEqual((end(shift(X)),end(shift(Y))),(-end(X)%4,-end(Y)%4))
                    self.assertEqual(tuple((x+y)%4 for x,y in zip(shift(X),shift(Y))),Z)
                    outcomes[end(X),end(Y)] += 1
                self.assertEqual(outcomes, {(1,3):8,(3,1):8} if end(Z)==0
                                 else {(1,1):8,(3,3):8})
            self.assertEqual(matched,8)

    def test_three_primes(self):
        # p, n, H abscissa, the halves, row mask, s on points 8 and 9.
        for p,n,x,halves,row,m8,m9 in (
                (233,61,48,((136,57),(136,176)),5,None,(136,176)),
                (31,9,3,((25,5),(25,26)),12,(25,26),(25,26)),
                (19,3,14,((16,2),(16,17)),2,None,None)):
            self.assertTrue(w.prime(p) and D%p and 117223%p)
            original = w.points(p)
            mask = sum(1<<j for j,(a,b) in enumerate(w.P)
                       if w.times(p,len(original)//2,(a%p,b%p)) is not None)
            self.assertEqual(mask,row)
            self.assertEqual(pairs.rows(p),((x*pow(D,-1,p)%p,row),))
            group = {None} | {(a,b) for a in range(p) for b in range(p)
                              if (b*b-cubic(a,D))%p==0}
            self.assertEqual(len(group),4*n)
            self.assertEqual({R for R in group if times_mod(p,2,R) is None},{None,(x,0)})
            self.assertEqual({R for R in group if times_mod(p,2,R)==(x,0)},set(halves))
            for label,expected in ((8,m8),(9,m9)):
                a,b,e = pairs.twist_point(D,label,pairs.SLOPES[D][label])
                R = (a*pow(e,-2,p)%p,b*pow(e,-3,p)%p) if e%p else None
                self.assertIn(R,group)
                self.assertEqual(times_mod(p,n,R),expected)
            # All projective slopes on C_13 over the residue field.
            roots,g,base = RATIOS[p]
            self.assertEqual(w.symbol(g[1]**2-4*g[2],p),-1)
            for t in range(5):
                self.assertEqual((w.poly(pairs.quartic(13),t)
                                  -prod(t-r for r in roots)*w.poly(g,t))%p,0)
            slopes = {None:set(), (x,0):set()}
            for t in [None]+list(range(p)):
                f = 1 if t is None else w.poly(pairs.quartic(13),t)
                if w.symbol(D*f,p)<0:
                    continue
                ratio = w.symbol(D*(1 if t is None else w.poly(g,t)),p)
                if f%p==0:
                    self.assertEqual(ratio,base)
                    slopes[None].add(t)
                    continue
                if t is None:
                    u = 4*D%p
                else:
                    s = t*t+t-2
                    v = (2*t+1)*s-58
                    u = D*(v*v*pow(f,-1,p)-5-4*s)%p
                readings = {times_mod(p,n,R) for R in group if R and R[0]==u}
                self.assertEqual(len(readings),1)
                self.assertEqual(readings,{None if ratio==base else (x,0)})
                slopes[readings.pop()].add(t)
            if p==19:
                self.assertEqual(slopes,{None:{5,7,10,13}, (x,0):{1,15,16}})
            if p==31:
                self.assertEqual(slopes,{None:{None,2,4,7,8,9,15,27,29,30},
                                         (x,0):{0,3,6,11,12,13,18,23,26}})

    def test_eight_representatives(self):
        xi = q.generators()[D]
        a,b = (-2,-1,0,0),(-5,-1,0,0)
        factors = (xi,a,b,q.EPS)
        def polynomial(x):
            return tuple(k//16 for k in reversed(q.power_numerator(x)))
        self.assertEqual(tuple(map(polynomial,factors)),
                         ((36,174,384,-3241),(0,0,-1,-2),(0,0,-1,-5),
                          (732022,3468336,7273680,-68130577)))
        for f,n in zip(factors,(D,22**2,34**2,1)):
            self.assertTrue(all(k%16==0 for k in q.power_numerator(f)))
            self.assertEqual(w.resultant(pairs.quartic(13),polynomial(f)),n)
        self.assertEqual(pairs.linear_roots(pairs.quartic(13),D),(24925,))
        self.assertEqual(w.poly(polynomial(xi),24925)%D,0)
        # Over 2 these elements need no further unit ambiguity.
        S = (2,1,1,0)
        def unit(line):
            return q.divide(q.mul(line,q.mul(S,S)),4)
        t = (-17,-5,0,0)
        self.assertEqual(pairs.line(13,2),(-17,5))
        root = (82329,-790,-10883,-6646)
        self.assertEqual(q.mul(root,root),q.mul(q.EPS,t))
        self.assertEqual(polynomial(q.mul(xi,t)),(-1122,-5418,-11923,101177))
        for x,r,z in ((xi,7,(7,7,7,6)), (unit(b),3,(7,5,7,6)),
                      (q.mul(unit(t),q.EPS),1,(7,6,6,4))):
            self.assertIn((r,0,z),q.compare(x))
        z = (142,3,9,-4)
        self.assertEqual(q.mul(q.mul(a,t),(322,-25,0,0)),q.mul(z,z))
        for u,v,k in ((1,0,1),(-2,1,22),(-17,5,654),(322,25,108266)):
            self.assertEqual(pairs.norm(13,u,v),k*k)
        self.assertEqual([((-2-r)//2)%8 for r in (864,504)],[7,3])
        # All eight classes have different signatures. Replacing the
        # generator by epsilon times itself reverses just the last bit.
        for bits in product(range(2),repeat=3):
            x = xi
            for take,f in zip(bits,factors[1:]):
                if take:
                    x = q.mul(x,f)
            for bit,(p,(roots,_,base)) in zip(bits,RATIOS.items()):
                ratio = w.symbol(prod(w.poly(polynomial(x),r) for r in roots),p)
                self.assertEqual(ratio,base*(-1)**bit)

    def test_eight_classes(self):
        def bits(i):
            return tuple(pairs.local(i,p)[0] for p in (233,31,19))
        self.assertEqual(bits(U), (1,1,1))
        self.assertEqual(bits(V), (1,1,1))
        self.assertEqual(bits(8), (0,1,0))
        self.assertEqual(bits(8^9), (1,0,0))
        self.assertEqual(bits(U^9), (0,0,1))
        for i in range(16):
            self.assertEqual({j for j in range(16) if bits(j)==bits(i)},{i,i^13})
        known = pairs.span((8,9))
        self.assertEqual({bits(i) for i in known},{(a,b,0) for a in (0,1) for b in (0,1)})
        # The three rational possibilities if class 13 is present or absent.
        for extra,count in (((),0),((U,),0),((13,),4),((13,U),8)):
            image = pairs.span((8,9)+extra)
            self.assertEqual(len({bits(i) for i in image}) if 13 in image else 0,count)

    def cover_residue(self, p, e, v, minor):
        """Check a smooth point of D_e and return a, b, N(v) modulo p."""
        def basis(v):
            return q.integral(tuple(16*x for x in v))
        def power(x):
            return q.divide(q.power_numerator(x),16)
        delta = q.generators()[D]
        if e:
            delta = q.mul(delta,q.EPS)
        m = q.mul(delta,basis(v))
        a,neg_b,c,h = (k%p for k in power(q.mul(m,basis(v))))
        self.assertEqual((c,h),(0,0))
        derivative = [tuple(2*k for k in power(q.mul(m,basis(unit)))[2:])
                      for unit in ((0,1,0,0),(0,0,1,0))]
        self.assertEqual(w.det(derivative)%p,minor)
        self.assertNotEqual(minor,0)
        return a,(-neg_b)%p,w.resultant(pairs.quartic(13),v[::-1])%p

    def test_two_covers_at_the_three_primes(self):
        # p, e, v, minor in v1,v2, t and abscissa on the twist (§11).
        certificates = (
            (233,0,(1,2,189,72),143,225,49),
            (233,1,(1,0,178,157),223,141,112),
            (31,0,(1,2,20,8),9,27,0),
            (31,1,(1,0,25,17),18,4,17),
            (19,0,(1,2,4,7),14,10,4),
            (19,1,(1,3,9,1),11,16,6),
        )
        for p,e,v,minor,t,x in certificates:
            a,b,n = self.cover_residue(p,e,v,minor)
            self.assertEqual(a*pow(b,-1,p)%p,t)
            f = w.poly(pairs.quartic(13),t)
            self.assertEqual(f%p,D*n*n*pow(b,-4,p)%p)
            s = t*t+t-2
            self.assertEqual(D*(((2*t+1)*s-58)**2*pow(f,-1,p)-5-4*s)%p,x)
            ys = [y for y in range(p) if (y*y-cubic(x,D))%p==0]
            self.assertEqual(len(ys),2)
            mult = {233:61,31:9,19:3}[p]
            readings = {times_mod(p,mult,(x,y)) for y in ys}
            self.assertEqual(readings,{(14,0)} if (p,e)==(19,1) else {None})

    def test_relative_sign_on_the_two_covers(self):
        # v in the power basis, minor for v1,v2, a,b, Nv, t,z, D, sign.
        certificates = (
            (47,0,(1,0,38,11),6,32,31,1,45,9,(25,33),1),
            (113,0,(1,1,46,108),107,87,48,74,23,89,(67,100),1),
            (47,1,(1,0,0,11),20,44,39,19,18,26,(30,27),-1),
            (113,1,(1,0,88,107),72,21,41,67,108,84,(33,85),1),
        )
        signs = {}
        for p,e,v,minor,a,b,n,t,z,point,sign in certificates:
            order,h,x,row = {47:(56,39,42,1),113:(120,70,44,15)}[p]
            group = {None} | {(u,y) for u in range(p) for y in range(p)
                              if (y*y-cubic(u,D))%p==0}
            self.assertEqual(len(group),order)
            self.assertEqual(pairs.rows(p),((h*pow(D,-1,p)%p,row),))
            self.assertEqual({R for R in group if times_mod(p,2,R)==(h,0)},
                             {(x,15),(x,p-15)})
            self.assertEqual(self.cover_residue(p,e,v,minor),(a,b,n))
            self.assertEqual((a*pow(b,-1,p)%p,n*pow(b,-2,p)%p),(t,z))
            self.assertEqual((w.poly(pairs.quartic(13),t)-D*z*z)%p,0)
            for root in (r for r in range(p) if (r*r-D)%p==0):
                for orient in (1,-1):
                    u = (t*t+t-2+root*z*orient)*pow(2,-1,p)%p
                    R = (1+u)%p,(t*u-15)%p
                    rx,ry = w.add(p,w.times(p,2,R),(1,p-15))
                    actual = 4*D*rx%p,D*root*(8*ry+4*rx)%p
                    self.assertEqual(actual,(point[0],point[1]*orient%p))
                    self.assertIn(actual,group)
                    self.assertEqual(times_mod(p,order//4,actual),(x,15*sign*orient%p))
                    signs[e,orient,p] = sign*orient
            self.assertEqual(sum((r*r-D)%p==0 for r in range(p)),2)
        for e,orient in product((0,1),(1,-1)):
            self.assertEqual(signs[e,orient,47]*signs[e,orient,113],(-1)**e)
            # Choosing the orientation again at just one place reverses it.
            self.assertEqual(signs[e,-orient,47]*signs[e,orient,113],-(-1)**e)
        # Compare the two possible identifications, up to global reversal.
        for i in (2,15):
            self.assertEqual(tuple(pairs.local(i,p)[0] for p in (233,31,19)),(0,0,1))
            self.assertEqual(tuple(pairs.local(i,p)[0] for p in (47,113)),
                             (0,1) if i==2 else (1,0))
        self.assertEqual((2^MARK,15^MARK),(U,V))
