"""Finite controls for the three questions. The global theorems are external."""
from contextlib import redirect_stdout
from fractions import Fraction as F
from io import StringIO
from math import prod
from pathlib import Path
from unittest import TestCase

import twist_graphs as g
import twist_directions as td
import which_ten as w


HERE = Path(__file__).resolve().parents[1]/"reports/three"


def doubles(d,p):
    """X coordinates of finite doubles, by tangent slope, without root signs."""
    squares = {y*y%p for y in range(1,p)}
    out = set()
    for x in range(p):
        y2 = td.cubic(x,d)%p
        if y2 in squares:
            m2 = (3*x*x-6*d*x-1264*d*d)**2*pow(4*y2,-1,p)
            out.add((m2+3*d-2*x)%p)
    return out


def add(a,b):
    x,y = a
    u,v = b
    m = F(v-y,u-x) if a!=b else F(3*x*x-2*x-79-y,2*y+x)
    z = m*m+m+1-x-u
    return z,m*(x-z)-y-z


def order(t):
    def v(x):
        return (x & -x).bit_length()-1
    return v(t.numerator)-v(t.denominator)


class Graphs(TestCase):
    def test_records(self):
        for file,run in (("classes",g.run),("narrower",g.screen)):
            with redirect_stdout(StringIO()) as out:
                run()
            self.assertEqual(out.getvalue(),(HERE/(file+".txt")).read_text())

    def test_dense_subgroup(self):
        a,b = w.P[:2]
        self.assertEqual([q[0]%2 for q in (a,b)],[0,1])
        for q,k in ((add(a,a),1),(add(add(b,b),b),2)):
            self.assertEqual(tuple(map(order,q)),(-2*k,-3*k))
        q = add(add(b,b),b)
        for k in (3,4,5):
            q = add(q,q)
            self.assertEqual(order(-q[0]/q[1]),k)
        # Doubling from level one can skip a level.
        self.assertEqual(order(add(add(a,a),add(a,a))[0]),-6)

    def test_quartics(self):
        for i,(x,y) in g.REP.items():
            for m in range(-2,3):
                # Interpolate the residual monic quadratic after removing -P.
                def residual(u):
                    X,Y = x+u,m*u-y-x
                    return F(X**3-X**2-79*X+289-Y*Y-X*Y,u)
                c = (residual(1)+residual(-1))/2-1
                b = residual(1)-1-c
                self.assertEqual(b*b-4*c,g.norm(i,m,1))
            for j,(u,v) in enumerate(w.P,1):
                if x!=u:
                    a,b,n = g.line(i,j)
                    self.assertEqual(a*(u-x),b*(v+x+y))
                    self.assertEqual(n*n,g.norm(i,a,b))
        self.assertEqual(g.quartic(1),(1,2,63,46,9))
        self.assertEqual(g.line(1,2),(16,1,301))
        self.assertEqual(g.root(1,409),109)
        with self.assertRaises(AssertionError):
            g.root(1,17)

    def test_signs(self):
        for d in g.POINTS:
            space,obs = g.classes(d)
            pp = td.factors(d)
            for i,j in obs.items():
                a,b,_ = g.line(i,j)
                signs = []
                for p in pp:
                    v = (a-b*g.root(i,p))%p
                    self.assertTrue(v)
                    signs.append(1 if v in {z*z%p for z in range(p)} else -1)
                self.assertEqual(prod(signs),-1)
            if obs:
                # A represented class can never be excluded by the other lines.
                self.assertTrue(all(g.exclusion(i,pp) is None for i in space if i))
        self.assertEqual(g.residues(2,1,(3,83)),(-1,1))
        self.assertEqual(g.residues(4,2,(3,)),(0,))
        self.assertTrue(all(g.exclusion(i,()) is None for i in g.REP))

    def test_points(self):
        for d,pts in g.POINTS.items():
            x,y,e,i,z = pts[0]
            with self.assertRaises(AssertionError):
                g.point(d,x,y,e,i^1,z)
            with self.assertRaises(AssertionError):
                g.point(d,x,y+1,e,i,z)
            for p in (5,17,47,73,113,137,227,3947):
                xs = doubles(d,p)
                for x,y,e,i,z in pts:
                    is_double = e%p==0 or x*pow(e*e,-1,p)%p in xs
                    self.assertEqual(is_double,not any(g.local(i,p)))
        for p in (59,307,577):
            xs = doubles(1,p)
            for i in range(16):
                q = w.value(p,[(i>>j)&1 for j in range(4)])
                self.assertEqual(q is None or 4*q[0]%p in xs,not any(g.local(i,p)))

    def test_four_rules(self):
        for d,word,p in ((1281,"000",5),(201,"011",227),(1561,"101",113),(3049,"110",47)):
            s,obs = g.classes(d)
            self.assertEqual(len(obs),3)
            self.assertEqual(g.rule(s),word)
            self.assertEqual(g.silent(s),[p])
            self.assertEqual([w.symbol(d,q) for q in (17,5)],[-1,1])
            self.assertEqual(len(g.replies(s)),4)
            self.assertEqual(len(g.replies(range(16))),8)
        left,right = (set(g.classes(d)[0]) for d in (409,4201))
        self.assertEqual(left,{0,td.U,td.V,td.U^td.V})
        self.assertEqual(right,{0,3,4,7})
        self.assertEqual({i^j for i in left for j in right},set(range(16)))
        self.assertEqual(g.silent(left),[])
        self.assertEqual(g.silent(right),[227])
        self.assertEqual(g.silent(g.classes(921)[0]),[227,47])
        self.assertEqual(g.silent(range(16)),[])
        self.assertIsNone(g.rule(left))
        self.assertEqual(g.rule(range(16),17,73),"011")
        self.assertIsNone(g.rule(range(16)))
        self.assertEqual(g.rule((0,1,2,3,6,7,4,5)),"011")  # a third, invisible direction
        self.assertEqual(len(g.replies((0,1,2,3,8,9,10,11))),8)

    def test_choose_the_sites(self):
        # Enumerate all subspaces, including ones where the premise fails.
        spaces = {frozenset([0])}
        for i in range(1,16):
            spaces |= {s.union(i^x for x in s) for s in spaces}
        self.assertEqual(len(spaces),67)
        for s in spaces:
            width = len({g.local(i,17) for i in s})
            n = len(g.silent(s))
            agrees = len(g.replies(s))==width
            self.assertEqual(n,4//width if agrees else 0)
            self.assertEqual(agrees,not any(g.local(i,17)==(0,0,0)
                                           and g.local(i,5)==(1,) for i in s))
        a,b = (g.classes(d)[0] for d in (249,409))
        self.assertNotEqual(g.rule(a,137),g.rule(b,137))
        self.assertEqual(g.rule(a,3947),g.rule(b,3947))
