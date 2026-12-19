"""Check the quartic certificates from the fourth Fable visit without a search."""
from ast import literal_eval
from contextlib import redirect_stdout
from io import StringIO
from math import gcd, prod
from pathlib import Path
from unittest import TestCase

from one_pair import (U, V, cubic, factors, local, quartic, root, span,
                      table, twist_point, w)
from test_twist_graphs import doubles
import quartic_local as q


HERE = Path(__file__).resolve().parents[1]/"reports/fable-04"
F = quartic(U^V)


def check_integral(num, characteristic):
    """Ascending coefficients over 16 in the record. Check the norm polynomial."""
    assert len(characteristic) == 5 and characteristic[0] == 1
    a,b,c,e = num
    # Both sides are degree at most four. A monic integral characteristic
    # polynomial proves integrality even with a denominator at 2.
    for x in range(-2,3):
        assert w.resultant(F,(-e,-c,-b,16*x-a)) == 16**4*w.poly(characteristic,x)


def check_generator(d, num, characteristic):
    assert d % 8 == 1 and gcd(d,234446) == 1
    pp = factors(d)
    assert pp and prod(pp) == d
    check_integral(num, characteristic)
    assert characteristic[-1] == d
    rr = tuple(root(U^V,p) for p in pp)
    assert all(w.poly(num[::-1],r)%p == 0 for p,r in zip(pp,rr))
    return pp,rr


class QuarticIdeal(TestCase):
    def test_field_and_norm(self):
        self.assertEqual(F,(1,2,-3,-120,256))
        self.assertTrue(all(w.poly(F,x)%5 for x in range(5)))
        disc = w.resultant(F,(4,6,-6,-120))
        self.assertEqual(disc,2**10*117223)
        self.assertEqual(w.symbol(disc,5),-1)
        for x in range(5):
            self.assertEqual(w.poly(F,6+x), w.poly((1,26,249,924,1156),x))
        self.assertNotEqual(924%17,0)
        # Omitting the numerator's constant 6 destroys the norm at 193.
        with self.assertRaises(AssertionError):
            check_generator(193,(0,32,-40,8),(1,-150,26114,4154,193))

    def test_generator_with_and_without_lift(self):
        signs = {}
        for d,v,f in q.records():
            pp,rr = check_generator(d,v,f)
            signs[d] = prod(w.symbol(6-r,p) for p,r in zip(pp,rr))
            self.assertEqual(U^V in table(tuple(pp))[1], d!=193)
        self.assertEqual(signs,{193:-1,118081:1,132697:1,341929:1,23689:1,274481:1,468841:1})
        self.assertEqual(table((193,))[1], (0,))

    def test_units_and_dyadic_roots(self):
        check_integral((0,8,8,0),(1,-4,161,-1996,5952))
        check_integral((0,2,-4,2),(1,-39,917,-1951,1156))
        u = q.power_numerator(q.EPS)
        check_integral(u,(1,7890960,73940432691102,15278992,1))
        self.assertEqual(sum(u)//16%17,7)
        self.assertEqual(w.poly(F,1)%17,0)
        self.assertEqual(w.symbol(7,17),-1)
        self.assertEqual(w.poly(F,2)%3,0)
        self.assertEqual(w.symbol(-1,3),-1)
        roots = [r for r in range(2**14) if w.poly(F,r)%2**14==0]
        self.assertEqual({r%1024 for r in roots},{864,504})
        self.assertTrue(all(w.poly((4,6,-6,-120),r)%16==8 for r in roots))
        def residues(x):
            v = q.power_numerator(x)
            return [w.poly(v[::-1],r)//16%8 for r in (864,504)]
        self.assertEqual(residues(q.EPS),[7,7])
        data = q.generators()
        self.assertEqual(residues(data[341929]),[5,1])
        self.assertEqual(residues(data[118081]),[7,7])
        self.assertEqual(residues(data[274481]),[5,5])

    def test_complete_local_comparison(self):
        data = q.generators()
        with redirect_stdout(StringIO()) as out:
            q.local()
            q.linear(341929)
            q.linear(274481)
        self.assertEqual(out.getvalue(), "".join((HERE/f).read_text()
                         for f in ("local.txt","linear.txt","control.txt")))
        y = q.mul(data[118081],data[274481])
        z = (-1,1,-1,-2)
        self.assertEqual(q.reduced(q.mul(y,q.EPS),5), q.reduced(q.mul(z,z)))
        self.assertEqual([v[:2] for v in q.compare(y)],[(5,1)])
        self.assertFalse(q.compare(q.mul(data[118081],data[341929])))
        self.assertTrue(q.compare(q.corrected(341929,data[341929])))
        self.assertFalse(q.compare(q.corrected(274481,data[274481])))
        with self.assertRaises(AssertionError):
            q.compare((2,0,0,0))

    def test_matched_points(self):
        for d in (118081,341929,274481):
            self.assertEqual([w.symbol(d,p) for p in (17,5,47,113,227)], [1,1,1,1,-1])
            self.assertEqual(table(tuple(factors(d)))[1],tuple(range(16)))
        pts = {8:(-2319,-958,17565),9:(-7542,1405,18681),2:(365,-62,411),13:(10,-13,6)}
        self.assertEqual(span(pts),tuple(range(16)))
        for i,triple in pts.items():
            result = twist_point(274481,i,triple)
            if i == 13:
                self.assertEqual(result,(32223532,236720960884,3))
                for p in (17,5,47,113,227):
                    self.assertEqual(32223532*pow(9,-1,p)%p in doubles(274481,p),p==17)
        twist_point(341929,13,(-88,27,32))

    def test_principal_with_17_filled(self):
        rows = (HERE/"quartic-points.txt").read_text().splitlines()
        self.assertEqual(len(rows),8)
        for offset,d in [(0,63889),(4,871249)]:
            header,data,*points = rows[offset:offset+4]
            self.assertIn(f"twist {d} ",header)
            v,f,entries = map(literal_eval, data.split("num over 16 ")[1].replace(
                              " entries "," char ").split(" char "))
            pp,rr = check_generator(d,v,f)
            self.assertEqual(prod(w.symbol(6-r,p) for p,r in zip(pp,rr)),-1)
            bits,radical,vrow = table(tuple(pp))
            self.assertEqual(tuple(map(int,bits)),entries)
            self.assertEqual(radical,(0,5,10,15))
            self.assertEqual(vrow,15)
            known = []
            for line in points:
                label,rest = line.split(" slope ")
                i = int(label.split()[1])
                known.append(i)
                slope,xy = rest.split(" point ")
                x,y,e = literal_eval(xy.split(" 17 ")[0])
                self.assertEqual(twist_point(d,i,literal_eval(slope)),(x,y,e))
                self.assertEqual(cubic(x,d*e*e),y*y)
                for p in (5,11,17,47,113,227):
                    double = e%p==0 or x*pow(e*e,-1,p)%p in doubles(d,p)
                    self.assertEqual(double,not any(local(i,p)))
            self.assertEqual(span(known),radical)
            self.assertEqual(len({local(i,17) for i in radical}),4)
            self.assertEqual([p for p in (5,47,113,227)
                              if not any(local(i,p)[0] for i in radical)], [113])
            self.assertNotIn(U^V,radical)
