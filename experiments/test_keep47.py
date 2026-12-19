"""Exact certificates for reports/keep47. No external ranks or Selmer routines."""
from itertools import product
from math import gcd, isqrt
from unittest import TestCase

import one_pair as pair
import quartic_local as q
import which_ten as w
from test_cancellation import add_mod, times_mod

D, OTHER = 118081, 274481
TARGET = (18110,45860,1,0)
A = ((36,102,288,809), (102,288,809,2270),
     (288,809,2270,6335), (809,2270,6335,17492))
B = ((114,324,919,2584), (324,919,2584,7285),
     (919,2584,7285,20518), (2584,7285,20518,55635))
# Pencil parameter, point on that quadric, polar coefficients, value mod d, sign.
PLANES = (
    (None,(12,-1,-1,0),(42,127,377,1103),90762,-1),
    (6,(-253,-57,57,0),(5073,12933,35450,100529),26979,1),
    (-5,(-112,6,21,-3),(-1488,-3678,-9886,-21006),29571,-1),
    (3,(59,-1,-2,-1),(69,218,625,2603),30000,1),
)
SLOPES = {2:(365,-62,411),8:(-2319,-958,17565),
          9:(-7542,1405,18681),13:(10,-13,6)}


def dot(u,v):
    return sum(a*b for a,b in zip(u,v))


def polar(M,v):
    return tuple(dot(row,v) for row in M)


def value(M,v):
    return dot(v,polar(M,v))


def pencil(d,t):
    """Matrix of the tau^3 coefficient in (t-tau) xi v^2 in the power basis."""
    u = q.generators()[d]
    if t is not None:
        u = q.mul(u,(t,-1,0,0))
    coeffs = []
    for _ in range(7):
        coeffs.append(q.divide(q.power_numerator(u),16)[3])
        u = q.mul(u,q.TAU)
    return tuple(tuple(coeffs[i+j] for j in range(4)) for i in range(4))


def jacobian_minor(A,B,v,p):
    # Drop the common factor 2 in both derivatives.
    return w.det([list(polar(M,v)[:2]) for M in (A,B)])%p


def first_point(M,bound):
    """Solve for the constant coefficient, clearing the denominator."""
    a = M[0][0]
    for rest in product(range(-bound,bound+1),repeat=3):
        if not any(rest):
            continue
        y = (0,)+rest
        b = dot(M[0],y)
        delta = b*b-a*value(M,y)
        if delta>=0 and isqrt(delta)**2==delta:
            v = (-b+isqrt(delta),)+tuple(a*i for i in rest)
            return tuple(i//gcd(*v) for i in v)


def first_residue(A,B,p):
    """Set v=(x,y,1,0) and eliminate x^2 before solving for x."""
    a,b = A[0][0], B[0][0]
    C = tuple(tuple(a*s-b*r for r,s in zip(row,col)) for row,col in zip(A,B))
    for y in range(p):
        den = 2*(C[0][1]*y+C[0][2])%p
        if den:
            x = -(C[1][1]*y*y+2*C[1][2]*y+C[2][2])*pow(den,-1,p)%p
            v = (x,y,1,0)
            if value(A,v)%p==value(B,v)%p==0:
                return v


def reduction(d,i,m):
    slope = pair.SLOPES[D][i] if d==D else SLOPES[i]
    x,y,e = pair.twist_point(d,i,slope)
    if gcd(e,m)>1:
        assert w.prime(m)
        return None
    return x*pow(e,-2,m)%m,y*pow(e,-3,m)%m


def check_twist_inputs(test,x):
    # The recorded quartic and its twist data are fixed before choosing tangents.
    test.assertEqual(pair.factors(x),[D] if x==D else [83,3307])
    test.assertEqual(x%8,1)
    test.assertEqual(w.symbol(x,17),1)
    test.assertEqual(pair.comparison(x)[0],0)
    pp = tuple(pair.factors(x))
    test.assertEqual(pair.table(pp)[1],tuple(range(16)))
    test.assertEqual(pair.quartic(13),(1,2,-3,-120,256))
    for t in range(5):
        test.assertEqual(w.det(pencil(x,t)),x*pair.norm(13,t,1))


class Fixed47(TestCase):
    def test_pencil(self):
        check_twist_inputs(self,D)
        self.assertEqual((pencil(D,None),pencil(D,6)),(A,B))
        self.assertEqual(first_residue(A,B,D),TARGET)
        self.assertEqual([value(M,TARGET) for M in (A,B)],[D*6665110,D*21244945])
        self.assertEqual(jacobian_minor(A,B,TARGET,D),85102)
        for t,P,L,a,s in PLANES:
            M = pencil(D,t)
            k = {None:1,6:34,-5:34,3:2}[t]
            self.assertEqual(w.det(M),D*k*k)
            self.assertEqual(gcd(*P),1)
            self.assertEqual(value(M,P),0)
            self.assertEqual(polar(M,P),L)
            self.assertEqual(dot(L,TARGET)%D,a)
            self.assertEqual(pow(a,(D-1)//2,D),s%D)
            if t in (None,6):
                self.assertEqual(first_point(M,1),P)
        self.assertEqual(pair.line(13,11),(6,1))
        self.assertEqual(pair.line(13,8),(-5,1))
        self.assertEqual((pair.norm(13,-5,1),pair.norm(13,6,1)),(34**2,34**2))
        # Rescaling the second plane by 7 transfers a sign outside d.
        u,v = PLANES[0][3],PLANES[1][3]
        self.assertEqual(23261**2%D,v)
        self.assertEqual(17523**2%D,7*u%D)
        self.assertEqual(w.symbol(7,D),-1)
        self.assertEqual(w.symbol(u*v,D),-1)
        self.assertEqual(w.symbol(u*7*v,D),1)
        self.assertEqual(w.symbol(D,7),-1)
        self.assertEqual(w.symbol(u*7*v,D)*w.symbol(D,7),-1)
        # Another primitive tangent on the same member.
        alt = (7576,-285,-228,-171)
        self.assertEqual(gcd(*alt),1)
        self.assertEqual(value(B,alt),0)
        self.assertEqual(w.symbol(dot(polar(B,alt),TARGET),D),1)

    def test_residual_points_and_rulings(self):
        # Compare the old sign on E with each product on D_0. The geometric
        # identification of the two families of lines is proved in §11.
        results = {}
        for t,xs in ((6,(4,38)),(-5,(-7,27)),(3,(5,7))):
            s = t*t+t-2
            root = isqrt(pair.norm(13,t,1))
            self.assertEqual(root**2,pair.norm(13,t,1))
            self.assertEqual(tuple(2*(x-1) for x in xs),(s-root,s+root))
            points = [(x,t*(x-1)-15) for x in xs]
            for x,y in points:
                self.assertEqual(y*y+x*y,x**3-x*x-79*x+289)
            self.assertEqual(w.add(19,*[(x%19,y%19) for x,y in points]),(1,14))
            matrix = pencil(D,t)
            zero = next(P for slope,P,*_ in PLANES if slope==t)
            residue = dot(polar(matrix,zero),TARGET)
            base = dot(polar(A,PLANES[0][1]),TARGET)
            sign = w.symbol(residue*base,D)
            self.assertEqual([w.sign(19,R,6) for R in points],[sign,sign])
            results[t] = (w.det(matrix),sign)
        # The same square factor in the determinant permits opposite tests.
        self.assertEqual(results[6][0],results[-5][0])
        self.assertEqual([results[t][1] for t in (6,-5,3)],[-1,1,-1])

    def test_reference_member(self):
        # Either pole has positive sign. Using the member at 6 in place
        # of infinity reverses every comparison, including its own.
        self.assertEqual([w.sign(19,R,6) for R in (None,(1,14))],[1,1])
        values = {t:dot(polar(pencil(D,t),zero),TARGET)%D
                  for t,zero,*_ in PLANES}
        def compare(t,base):
            return w.symbol(values[t]*pow(values[base],-1,D),D)
        self.assertEqual(compare(6,6),1)
        for t in values:
            self.assertEqual(compare(t,6),-compare(t,None))

    def test_independent_power_basis(self):
        # Reduce polynomials directly, independently of quartic_local's basis.
        def shifted(c):
            a,b,c,e = c
            return (-256*e,a+120*e,b+3*e,c-2*e)
        u = (-3241,384,174,36)
        for i in range(7):
            for j in range(4):
                k = i-j
                if 0<=k<4:
                    self.assertEqual(A[j][k],u[3])
                    self.assertEqual(B[j][k],8*u[3]-u[2])
            u = shifted(u)
        # Wrong sign on the cubic term of F chooses the wrong pencil member.
        wrong = tuple(tuple(b-4*a for a,b in zip(r,s)) for r,s in zip(A,B))
        self.assertEqual(w.det(wrong),D*6**2)
        self.assertNotEqual(value(wrong,PLANES[1][1]),0)

    def test_even_valuations_at_seven(self):
        # Primitive local vectors on one quadric can have nonunit tangent value.
        # Follow the isotropic vector along the quadric via a second vector.
        for M,(_,P,L,_,_) in zip((A,B),PLANES):
            seen = set()
            for u in product(range(7),repeat=4):
                b,c = dot(L,u),value(M,u)
                X = tuple(c*x-2*b*y for x,y in zip(P,u))
                t = dot(L,X)
                if t%7**3 and any(x%7 for x in X):
                    self.assertEqual(value(M,X),0)
                    seen.add(sum(t%7**k==0 for k in range(1,4)))
            self.assertEqual(seen,{0,2})

    def test_row_is_forced(self):
        self.assertEqual(pair.span((8,9)),(0,1,8,9))
        self.assertEqual(pair.silent((0,1,8,9)),[5])
        self.assertEqual(len({pair.local(i,17) for i in (0,1,8,9)}),4)
        admitted = []
        for signs in product(range(2),repeat=6):
            def form(x,y):
                return sum(s for s,(i,j) in zip(signs,pair.PAIRS)
                           if (bool(x&i) and bool(y&j)) ^ (bool(x&j) and bool(y&i)))%2
            rad = [x for x in range(16) if all(form(x,y)==0 for y in pair.BASIS)]
            if 8 in rad and 9 in rad and len(rad)<16:
                admitted.append(signs)
                self.assertEqual(rad,[0,1,8,9])
                self.assertEqual(form(pair.U,pair.V),1)
                for x in range(16):
                    self.assertEqual(form(x,13),pair.local(x,19)[0])
                    self.assertEqual(form(x,6),pair.local(x,5)[0])
                    self.assertEqual(form(x,13),pair.local(x,47)[0]^pair.local(x,113)[0]
                                     ^pair.local(x,31)[0])
        self.assertEqual(admitted,[(0,0,0,1,0,0)])
        for w0 in (2,15):
            self.assertEqual(pair.local(w0,19),(1,))
        # A difference from the known plane can reproduce both readings.
        for i,j in ((2,8),(15,9)):
            self.assertEqual([pair.local(i,p) for p in (47,113)],
                             [pair.local(j,p) for p in (47,113)])
            for p in (19,31):
                self.assertNotEqual(pair.local(i,p),pair.local(j,p))

    def test_levels(self):
        # On a cyclic factor of Sha of order four, the map from level n
        # to level k multiplies by 2^(n-k). Its inclusion is the identity.
        def image(n,k):
            return {(2**(n-k)*x)%4 for x in range(4) if 2**n*x%4==0}
        self.assertEqual(image(2,1),{0,2})
        self.assertEqual(image(3,1),{0})
        self.assertEqual(image(3,2),{0,2})
        self.assertEqual(image(4,2),{0})

    def test_matching_both_ways(self):
        known = pair.span((8,9))
        def bit(i,p):
            return pair.local(i,p)[0]
        for source,target in product(range(16),repeat=2):
            changes = (source^target,source^target^13)
            fixed, = (i for i in changes if not bit(i,47))
            same19 = bit(source,19)==bit(target,19)
            same233 = bit(source,233)==bit(target,233)
            self.assertEqual(sum(i in known for i in changes),int(same19))
            self.assertEqual(fixed in known,same19 and same233)
            if fixed in known:
                self.assertEqual(fixed,8*bit(fixed,31))
                self.assertEqual(bit(fixed,31),bit(fixed,113))
        # Same 19, opposite 233. A rational matching exists but reverses 47.
        self.assertEqual((bit(9,19),bit(9,233),bit(9,47)),(0,1,1))
        # The move 2T changes 31 too. The move 2(T-K) isolates 233 in the triple.
        self.assertEqual([bit(9,p) for p in (233,31,19,47)],[1,1,0,1])
        self.assertEqual([bit(9^8,p) for p in (233,31,19,47)],[1,0,0,1])

    def test_full_local_pairs(self):
        # First entry is K, second T. Use the exact points with positive Y'.
        for p,n,i,k,t,h,xy,minus,leading in (
              (47,56,9,(16,11),(35,43),(39,0),(458,607),(364,2166),35),
              (113,120,8,(93,20),(83,34),(70,0),(2918,1602),(7890,11958),78)):
            self.assertEqual((reduction(D,8,p),reduction(D,9,p)),(k,t))
            G = reduction(D,i,p)
            self.assertEqual(times_mod(p,34,G),k if i==9 else t)
            self.assertEqual(next(j for j in range(1,n+1) if times_mod(p,j,G) is None),n)
            self.assertEqual(times_mod(p,n//2,G),h)
            self.assertEqual(p+1+sum(w.symbol(pair.cubic(x,D),p) for x in range(p)),n)
            m = p*p
            X = reduction(D,i,m)
            self.assertEqual(X,xy)
            P = X
            for _ in range(2,n):
                P = add_mod(m,P,X)
            self.assertEqual(P,minus)
            self.assertEqual((P[0]-X[0])%p,0)
            self.assertEqual((P[0]-X[0])//p*pow(P[1]-X[1],-1,p)%p,leading)
        self.assertEqual(gcd(56*47,120*113),8)
        self.assertEqual(gcd(34**2-1,8),1)
        self.assertEqual(gcd(34**2-1,56*120),105)

    def test_translation(self):
        for p,n,moved,read in (
                (47,14,None,None),(113,30,(44,15),(70,0)),
                (233,61,(112,103),None),(31,9,(23,30),(3,0)),(19,3,(4,16),None)):
            K,T = (reduction(D,i,p) for i in (8,9))
            minus = (T[0],-T[1]%p)
            delta = times_mod(p,2,add_mod(p,K,times_mod(p,34,minus)))
            self.assertEqual(delta,moved)
            self.assertEqual(times_mod(p,n,delta),read)
        self.assertIsNone(reduction(D,8,19))
        self.assertEqual(reduction(D,9,19),(4,16))
        self.assertIsNone(times_mod(19,3,(4,16)))

    def test_permitted_translation(self):
        check_twist_inputs(self,OTHER)
        self.assertEqual(pair.span(SLOPES),tuple(range(16)))
        for i,num,den in ((8,1695471528405604,17565),(9,3096444704131672,18681),
                          (2,-425070586532,411),(13,32223532,3)):
            x,y,z = pair.twist_point(OTHER,i,SLOPES[i])
            self.assertEqual((x,z),(num,den))
            self.assertGreater(y,0)
        for p,n,before,after in (
                (233,61,None,None),(31,9,None,None),(19,7,(4,0),None),
                (47,14,(8,3),(8,3)),(113,30,(69,112),(69,1))):
            # On this control d splits at each prime, use the original group law.
            self.assertEqual(len(w.points(p)),4*n)
            roots = [s for s in range(p) if (s*s-OTHER)%p==0]
            self.assertEqual(len(roots),2)
            for s in roots:
                pre = {None:None}
                for r in w.points(p):
                    if r:
                        x,y = r
                        pre[4*OTHER*x%p,OTHER*s*(8*y+4*x)%p] = r
                post = {v:k for k,v in pre.items()}
                K,T,P,H = (pre[reduction(OTHER,i,p)] for i in (8,9,2,13))
                Z = w.add(p,H,w.times(p,2,w.add(p,T,w.times(p,-1,K))))
                N = w.add(p,P,w.times(p,-6,T))
                Y = w.add(p,Z,w.times(p,2,N))
                self.assertEqual((post[w.times(p,n,Z)],post[w.times(p,n,Y)]),(before,after))
                if p==47:
                    self.assertEqual((post[Z],post[Y]),((5,10),(5,10)))

    def test_second_product_on_control(self):
        # Both twisting primes on the control give a positive quotient.
        A,B = pencil(OTHER,None),pencil(OTHER,6)
        P,Q = (12,-1,-1,0),(15,-3,4,1)
        self.assertEqual((value(A,P),value(B,Q)),(0,0))
        for p,v,minor,expected in ((83,(48,75,1,0),59,(52,34)),
                                    (3307,(2234,2114,1,0),45,(161,2501))):
            self.assertEqual(first_residue(A,B,p),v)
            self.assertEqual(jacobian_minor(A,B,v,p),minor)
            self.assertTrue(all(value(M,v)%p==0 for M in (A,B)))
            a,b = (dot(polar(M,R),v)%p for M,R in ((A,P),(B,Q)))
            self.assertEqual((a,b),expected)
            self.assertEqual((w.symbol(a,p),w.symbol(b,p)),(-1,-1))
