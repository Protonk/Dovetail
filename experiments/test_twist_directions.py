"""Replay the fixed cases and remove individual hypotheses."""
from contextlib import redirect_stdout
from fractions import Fraction as F
from io import StringIO
from pathlib import Path
from unittest import TestCase

import twist_directions as a
import twist_moments as m
import which_ten as w
from small import points, double
from companions import count
from four import C


HERE = Path(__file__).resolve().parents[1]/"reports/direction"


def fifths(p):
    """On 389a1 enumerate actual cosets for i(0,0)+j(1,0)."""
    def add(a,b):
        if a is None or b is None:
            return a if b is None else b
        x,y = a
        u,v = b
        if x==u:
            return double(1,-2,p,x,y) if y==v else None
        slope = (v-y)*pow(u-x,-1,p)%p
        z = (slope**2-1-x-u)%p
        return z, (slope*(x-z)-1-y)%p

    def multiples(a):
        t = None
        for _ in range(6):
            yield t
            t = add(t,a)

    group = {None,*points(1,-2,p)}
    subgroup = {list(multiples(a))[-1] for a in group}
    def coset(a):
        return frozenset(add(a,b) for b in subgroup)
    result = {(i,j):coset(add(a,b)) for i,a in enumerate(list(multiples((0,0)))[:5])
              for j,b in enumerate(list(multiples((1,0)))[:5])}
    return len(group),len(subgroup),result


class Directions(TestCase):
    def test_kim_example(self):
        a,b,c = fifths(41)
        x,y,z = fifths(61)
        self.assertEqual((a,b,x,y),(45,9,70,14))
        self.assertEqual({k for k,v in c.items() if None in v}, {(i,i) for i in range(5)})
        self.assertEqual({k for k,v in z.items() if None in v}, {(i,0) for i in range(5)})
        self.assertEqual((len(set(c.values())),len(set(z.values()))),(5,5))
        self.assertEqual(len({(c[k],z[k]) for k in c}),25)

    def test_inventory(self):
        for name,run in (("first",a.screen),("classes",a.run)):
            with redirect_stdout(StringIO()) as out:
                run()
            self.assertEqual(out.getvalue(),(HERE/(name+".txt")).read_text())

    def test_rows(self):
        for p in (5,11,13,17,83,89,163,227,307,347,409):
            # Independent check of local triviality via actual doubling.
            doubles = {w.add(p,x,x) for x in w.points(p)}
            for mask in range(16):
                local = w.value(p,[(mask>>j)&1 for j in range(4)])
                self.assertEqual(local in doubles,
                                 all(a.dot(mask,f)==0 for _,f in a.rows(p)))
        self.assertEqual(a.rows(227),((75,8),))
        self.assertEqual(a.kernel((8,)),tuple(range(8)))
        self.assertNotEqual(a.kernel((8,)),a.kernel((4,)))
        self.assertNotIn(a.U,a.kernel((8,)))
        self.assertNotIn(a.U^a.V,a.kernel((8,)))
        self.assertIn(a.V,a.kernel((8,)))

    def test_compare(self):
        for d,k in [(1,4),(249,4),(409,4),(921,2)]:
            t,old = a.comparison(d)
            self.assertEqual(a.dimension(t,old),k)
            u,new = a.comparison(d*a.D)
            self.assertEqual(u,t+1)
            self.assertEqual(a.dimension(u,new),3)
            self.assertEqual(new,tuple(x for x in old if x<8))
        self.assertEqual(a.comparison(921),(2,(0,2,4,6)))
        # 681 changes the square class at the old prime 307.
        self.assertEqual([w.symbol(d,307) for d in (681,a.D)],[-1,1])
        with self.assertRaises(ValueError):
            a.dimension(2,tuple(range(16)))
        for d in (227,89*89):
            with self.assertRaises(AssertionError):
                a.comparison(d)

    def test_certificates(self):
        for d,pts in a.POINTS.items():
            x,y,mask,z = pts[0]
            self.assertNotEqual(mask,pts[1][2])
            with self.assertRaises(AssertionError):
                a.point(d,x,y,mask^1,z)
            with self.assertRaises(AssertionError):
                a.point(d,x,y+1,mask,z)
        self.assertEqual(a.point(409,*a.POINTS[409][0]),"1100001")
        self.assertEqual(a.point(921,*a.POINTS[921][1]),"0110000")

    def test_grid(self):
        for j in (1,7,13,89):
            for n in (1,2,3,29):
                value = m.qpower(m.Q//j,n)
                self.assertGreaterEqual(value, m.Q*F(m.Q//j,m.Q)**n)
        # At t=1 the single Fourier term H=e^-1 is between these rationals.
        (l,u),tail,terms = m.sample([0,1]+[0]*51,(m.S,m.S))
        self.assertEqual(terms,52)
        self.assertTrue(36787944*m.Q < (l-tail)*10**8 <= (u+tail)*10**8 < 36787945*m.Q)
        with self.assertRaises(AssertionError):
            m.sample([0,1],(m.S//80000,m.S//80000))

    def test_full_intervals(self):
        base = m.base_coefficients()
        # Check the prime recurrence at both multiplicative primes, plus
        # direct point counts using a different algorithm at good primes.
        self.assertEqual((base[2],base[4],base[117223],base[234446]),(-1,1,1,-1))
        for p in (3,5,17,83,227,307,409,1009,65537,379979):
            self.assertTrue(w.prime(p))
            self.assertEqual(base[p],p+1-count(C,p))
        with redirect_stdout(StringIO()) as out:
            m.run(base)
        self.assertEqual(out.getvalue(),(HERE/"moments.txt").read_text())
        for line in out.getvalue().splitlines()[3:]:
            self.assertGreater(int(line.rsplit("(",1)[1].split(",")[0]),0)
        self.assertTrue(all("(-" in line.rsplit(" ",2)[-2]
                            for line in (HERE/"wide.txt").read_text().splitlines()[5:]))

        # Hide known primes and check the new error budget against exact
        # coefficients, including products with a single hidden prime.
        last = 117223
        hidden = base[:last+1]
        signed,budget = m.extend(hidden,3*last,True)
        self.assertEqual(len(signed),2*last+1)
        for n in range(last+1,3*last+1):
            term = signed[n] if n<len(signed) else 0
            if abs(base[n]-term)>budget[n-last-1]:
                self.fail("tail bound at "+str(n))
        self.assertEqual(signed[2*last],base[2*last])
        p = next(j for j in range(last+1,2*last) if w.prime(j) and base[j])
        self.assertEqual(signed[p],0)
        self.assertGreaterEqual(budget[p-last-1],abs(base[p]))
        with self.assertRaises(AssertionError):
            m.enclose(base,4201,2)
        for name,cases,refine in (("moments",m.EXTRA,False),
                                  ("larger",m.LARGER,False),
                                  ("refined",m.LARGER,True)):
            with redirect_stdout(StringIO()) as out:
                m.run(base,cases,refine)
            self.assertEqual(out.getvalue(),(HERE.parent/"three"/(name+".txt")).read_text())
            for row in out.getvalue().splitlines():
                if row[0].isdigit():
                    lower,upper = map(int,row.rsplit("(",1)[1][:-1].split(","))
                    self.assertGreater(upper,0)
                    self.assertEqual(lower<0,name=="larger" and row.startswith("4201 "))
