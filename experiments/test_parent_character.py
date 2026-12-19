"""Check the class character against an exhaustive box and the local points."""
from contextlib import redirect_stdout
from io import StringIO
from itertools import product
from pathlib import Path
from unittest import TestCase

import half_ideal as h
import parent_character as c
import parents as m
import which_ten as w


class ParentCharacter(TestCase):
    def test_first_run(self):
        out = StringIO()
        with redirect_stdout(out):
            c.run()
        file = Path(__file__).resolve().parents[1] / "reports/fable-03/first-run.txt"
        self.assertEqual(out.getvalue(), file.read_text())

    def test_boxes(self):
        # Compare the optimized progression with literal enumeration.
        for p,r in ((167,42),(467,455),(487,30)):
            direct = []
            for u,v in product(range(-40,41),repeat=2):
                x = m.Slip(u,v)
                if x.value(r)%p:
                    continue
                n = w.resultant(w.G,x.polynomial())
                q,i = m.strip(abs(n),2)
                if q==p:
                    direct.append((max(abs(u),abs(v)),u,v,n,i))
            self.assertEqual(c.box(p,r,40), (len(direct),min(direct,default=None)))
        self.assertEqual(c.box(467,455,35), (0,None))
        self.assertEqual(c.box(467,455,36)[1], (36,9,-36,3736,3))
        self.assertEqual(c.box(487,30,16)[1], (16,3,-16,1948,2))

    def test_root_exception(self):
        # At 19 taking the residue of omega literally would return zero.
        b = w.poly(w.B,4)
        self.assertEqual(w.symbol((b+40)*(b+32),19), 0)
        self.assertEqual((c.character(19,4),c.point_reading(19,4)), (1,1))
        # At 137 the value of b is not the argument t of delta.
        self.assertEqual((c.character(137,32),c.character(137,63)), (-1,1))

    def test_two_readings(self):
        # Rational points in the kernel at 17, in the basis U,V.
        for u,v in product((0,1),repeat=2):
            row = (3*u+2*v,u+v,v,u)
            self.assertIsNone(w.value(17,row))
            self.assertEqual(w.sign(5,w.value(5,row)), (-1)**u)
            self.assertEqual(w.sign(13,w.value(13,row)), (-1)**v)
            self.assertEqual(w.sign(11,w.value(11,row)), (-1)**(u+v))

    def test_named_points(self):
        out = StringIO()
        with redirect_stdout(out):
            h.run()
        file = Path(__file__).resolve().parents[1] / "reports/fable-03/points-run.txt"
        self.assertEqual(out.getvalue(),file.read_text())
        vectors = dict(h.ROWS)
        self.assertEqual([h.local_sign(v) for _,v in h.ROWS[:7]], [-1,1,1,1,-1,-1,-1])
        self.assertEqual(h.local_sign(vectors["P1+U"],8), 1)
        self.assertEqual(h.ideal_signs(h.coordinates(h.V))[2:4], (1,-1))
        a,b,d = h.coordinates(vectors["5U"])
        self.assertEqual((a*pow(d*d,-1,5))%5, 1)
        self.assertEqual(h.ideal_signs((a,b,d))[1:], (1,-1,-1,1))

    def test_additional_points(self):
        # All 80 nonzero choices of four indices in {-1,0,1}.
        for row in product((-1,0,1),repeat=4):
            abc = h.coordinates(row)
            if not any(row):
                self.assertIsNone(abc)
                continue
            a,b,d = abc
            self.assertEqual(h.ideal_signs(abc)[2], h.local_sign(row))
            for p in (5,11,13,17):
                q = w.value(p,row)
                if d%p==0:
                    self.assertIsNone(q)
                else:
                    x,y = q
                    self.assertEqual((a-4*x*d**2)%p,0)
                    self.assertEqual((b-(8*y+4*x)*d**3)%p,0)

    def test_quartic_on_v(self):
        # psi(lambda) = psi(mu) = i. The factor l^4 has trivial image.
        terms = h.small_factors(h.coordinates(h.V))
        self.assertEqual(terms[0],(2,0,4,1))
        exponents = []
        out = StringIO()
        for p,r,v,sign in terms[1:]:
            hits = h.quartic_witnesses(p,r)
            print(p,r,len(hits),hits[:4],file=out)
            self.assertEqual(v,1)
            exp, = {row[-1] for row in hits}
            exponents.append(exp)
            for _,u,z,n,_,_ in hits:
                self.assertEqual(w.resultant(w.G,(1,u,z)),n)
            self.assertEqual(c.character(p,r),sign)
        file = Path(__file__).resolve().parents[1] / "reports/fable-03/v-first.txt"
        self.assertEqual(out.getvalue(),file.read_text())
        self.assertEqual(exponents,[2,3,1])
        self.assertEqual(sum(exponents)%4,2)
        self.assertEqual(w.sign(13,w.value(13,h.V)),-1)

    def test_quartic_on_basis(self):
        # In coordinates (lambda, lambda/mu), the four half-ideals
        # have classes (0,0), (0,0), (2,0), (0,1).
        for row in product(range(2),repeat=4):
            exponent = 2*row[2]
            self.assertEqual((-1)**(exponent//2), w.sign(13,w.value(13,row)))
            for a,b in product((-1,1),repeat=2):
                image = a**exponent*b**row[3]
                self.assertEqual(image, 1 if b==1 else h.local_sign(row))
