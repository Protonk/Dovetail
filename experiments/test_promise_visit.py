"""Exact controls for the reading of pp.67–75 and the new exercise on 118081."""
from math import lcm
from pathlib import Path
from subprocess import check_output
import sys
from unittest import TestCase

from another import N, TWIST, Reduction, fixed_movement, keep, restriction, witnesses, x
from test_another import direct
from twist_directions import cubic
from which_ten import prime, symbol


OLD = 2883045  # Q = OLD (K - 4T)
NEW = (1787, 1801, 1877)
REPORT = Path(__file__).resolve().parents[1]/"reports/opus-sol-03"


def trial():
    """Replay the finite search after Sol's second account. None is O."""
    yield "q, group order, h, condition, R, 55R (None = O)"
    for q in range(3,501,2):
        if not prime(q) or N*TWIST % q == 0 or direct(q,OLD,-4*OLD) is not None:
            continue
        a,m = restriction(q)
        if 4 % m == 0:
            g = Reduction(q)
            points = [direct(q,i,-12*i) for i in (3092721,55*3092721)]
            yield " ".join(map(str, (q,g.n,g.odd,(a,m),*points)))


def precision():
    """Replay the search prompted by Opus's return to 13K."""
    yield "q, order, h, condition, 273(K-2T) where 13K is O (None = O)"
    for q in range(3,10001,2):
        if prime(q) and N*TWIST % q and direct(q,13,0) is None:
            g = Reduction(q)
            yield f"{q} {g.n} {g.odd} {restriction(q)} {direct(q,273,-546)}"


class PromiseVisit(TestCase):
    def test_packet(self):
        path = REPORT/"givens.md"
        rows = [line.split("|")[1:-1] for line in path.read_text().splitlines()
                if line.startswith("| ") and line[2].isdigit()]
        self.assertEqual([int(r[0]) for r in rows], [2467, 4253, 883, *NEW])
        for row in rows:
            p, n, h = map(int, row[:3])
            self.assertEqual(n, p+1+sum(symbol(cubic(i,118081),p) for i in range(p)))
            self.assertEqual(h, n//(n & -n))
            points = [direct(p,h,0)] + [direct(p,0,h*2**i) for i in range(7)]
            self.assertEqual([v.strip() for v in row[3:]],
                             ["O" if q is None else str(q).replace(" ","") for q in points])
            self.assertEqual(direct(p,OLD,-4*OLD) is None, p not in NEW)

    def test_signed_target(self):
        self.assertEqual(direct(1801,27,0), (150,243))
        self.assertEqual(direct(1801,0,28*27), (150,1558))
        self.assertEqual(direct(1801,0,36*27), (150,243))
        # Opus doubles the target once in each group.
        self.assertEqual(direct(1801,2*27,0), direct(1801,0,8*27))
        self.assertEqual(direct(1877,2*59,0), direct(1877,0,-8*59))
        self.assertEqual(direct(1877,0,28*59), (894,731))
        self.assertEqual(direct(1877,0,12*59), (985,460))
        for k in (lcm(303,519,55,27), 303*519*55*27):
            for p in (2467,4253,883,1801):
                self.assertIsNone(direct(p,k,-36*k))
                self.assertEqual(direct(p,k,-28*k) is None, p in (2467,4253))
        for k in (lcm(303,519,59), 303*519*59):
            for p in (2467,4253,883,1877):
                self.assertEqual(direct(p,k,-12*k) is None, p != 883)

    def test_one_unsigned_reading(self):
        for second, m, expected in ((4253,4,[False,True,True]), (883,8,[False,True,False])):
            old = keep([2467,second])
            self.assertEqual(old.condition, (2,m))
            for p,answer in zip(NEW, expected):
                n = p+1+sum(symbol(cubic(i,118081),p) for i in range(p))
                h = n//(n & -n)
                # Decision input from the old point is just x(hQ), with O distinct.
                target = x(direct(p,h*OLD,-4*h*OLD))
                orbit = {x(direct(p,0,2*m*h*c)) for c in range(n//h)}
                self.assertEqual(target in orbit, answer)
                self.assertEqual(old.add(p).witness() is not None, answer)
            self.assertIsNone(old.add(1801).add(1877).witness())

    def test_which_correction(self):
        # At m = 4, H(sQ - 8cT) with s,c each ±1 works exactly when c = s.
        H = lcm(303,519,59)
        for s in (-1,1):
            self.assertEqual(direct(1877,59*s*OLD,-4*59*s*OLD), (1511,137*s % 1877))
            for c in (-1,1):
                ij = H*s*OLD, H*(-4*s*OLD-8*c)
                for p in (2467,4253):
                    self.assertIsNone(direct(p,*ij))
                self.assertEqual(direct(1877,*ij), None if c == s else (1544,0))

    def test_two_refusals(self):
        self.assertIsNone(direct(1787,111,0))
        self.assertEqual(direct(1787,0,8*111), (855,0))
        self.assertEqual(restriction(1787), (0,8))
        self.assertEqual(restriction(2467), (2,4))
        self.assertIsNone(keep([2467,1787]).condition)
        self.assertEqual(direct(2833,45,0), (724,1317))
        self.assertEqual([direct(2833,0,90*i) for i in range(5)],
                         [None,(2300,2266),(1582,0),(2300,567),None])
        self.assertIsNone(restriction(2833))

    def test_extra_promise(self):
        self.assertEqual("\n".join(trial())+"\n", (REPORT/"trial-first.txt").read_text())
        self.assertEqual(72+sum(symbol(cubic(i,118081),71) for i in range(71)), 85)
        self.assertIsNone(direct(71,1,-4))
        self.assertEqual(restriction(71), (0,1))
        for second in (4253,71):
            old = keep([2467,second])
            self.assertEqual(old.condition, (2,4))
            self.assertEqual(old.add(1877).condition, (6,16))
        k = 3092721
        self.assertEqual(direct(71,k,-12*k), (1,63))
        for a in (5,17,55):
            self.assertIsNotNone(direct(71,a*k,-12*a*k))
        # Multiply the old proposal, or change z while keeping its residue at 1877.
        for i,z in ((85*k,6), (k,342)):
            for p in (2467,4253,71,1877):
                self.assertIsNone(direct(p,i,-2*z*i))
            self.assertIsNotNone(direct(883,i,-2*z*i))

    def test_same_precision_three_histories(self):
        self.assertEqual("\n".join(precision())+"\n", (REPORT/"precision-first.txt").read_text())
        self.assertEqual(128+sum(symbol(cubic(i,118081),127) for i in range(127)), 143)
        self.assertEqual(direct(127,1,0), (91,85))
        self.assertEqual(direct(127,0,1), (66,102))
        self.assertEqual(direct(127,0,6), (52,7))
        self.assertEqual(direct(127,0,7), (62,34))
        self.assertEqual(direct(127,0,11), (122,52))
        self.assertEqual(direct(127,0,13), (26,114))
        self.assertIsNone(direct(47,1,-34))
        self.assertIsNone(direct(47,0,56))
        self.assertEqual(direct(47,0,8), (41,33))
        self.assertEqual(direct(47,0,28), (39,0))
        # First formal coefficient t/13 mod 13, t = -X'/Y'. Both points reduce to O.
        k,t = [(-a*(e//13)*pow(b,-1,13)) % 13 for a,b,e in witnesses(TWIST)]
        self.assertEqual((k,t), (3,9))
        self.assertNotEqual(21*(k-2*t) % 13, 0)
        for q in (19,127,991):
            self.assertIsNone(direct(q,13,0))
            old = keep([13,q])
            self.assertEqual(old.condition, (0,4 if q == 991 else 1))
            self.assertEqual(old.add(47).witness() is not None, q != 991)
        self.assertEqual(direct(127,273,-546), (29,91))
        self.assertEqual(direct(991,273,-546), (292,849))
        joint = [z for z in range(44)
                 if all(direct(p,273,-546*z) is None for p in (19,47,127))]
        self.assertEqual(joint, [33])
        for i,z in ((273,1), (3003,1), (273,-11)):
            self.assertEqual(i*(k-2*z*t) % 13, 0)
            for p in (13,19,47,127,991):
                expected = p != 991 and (p != 127 or (i,z) != (273,1))
                self.assertEqual(direct(p,i,-2*z*i) is None, expected)

    def test_fixed_multiplier(self):
        self.assertRaises(ValueError, fixed_movement, 1, 546)
        self.assertEqual(fixed_movement(1,21)[0], 10)
        for z in range(-44,45):
            for h in (273,3003):
                coefficient, points = fixed_movement(z,h)
                self.assertEqual(coefficient, 0)
                self.assertEqual(points, tuple(direct(p,h,-2*h*z) for p in (19,127,991,47)))
                q19, q127, q991, q47 = points
                self.assertIsNone(q19)
                self.assertEqual(q127 is None, h == 3003 or z % 11 == 0)
                self.assertEqual(q47 is None, z % 4 == 1)
                self.assertFalse(q991 is None and q47 is None)
        command = [sys.executable, "-B", str(Path(__file__).with_name("another.py")), "--try-z"]
        rows = check_output(command+["1","-11"], text=True).splitlines()
        self.assertEqual(rows[-3:], ["z | t/13 | 19 | 127 | 991 | 47",
                                     "1 | 0 | O | (29, 91) | (292, 849) | O",
                                     "-11 | 0 | O | O | (292, 849) | O"])
        self.assertIn("1 | 0 | O | O | (292, 142) | O",
                      check_output(command+["1","--multiplier","3003"], text=True))

    def test_before_thirteen(self):
        self.assertEqual(direct(127,0,55), (91,85))
        self.assertIsNone(direct(127,1,-55))
        self.assertEqual(direct(19,1,22), (4,16))
        self.assertIsNone(direct(47,1,22))
        self.assertIsNone(direct(19,1,-66))
        self.assertEqual(direct(47,1,-66), (13,4))
        # Reproduce the first thirteen representatives tested, before multiplying.
        rows = []
        for z in range(33,33+13*44,44):
            points = [direct(p,1,-2*z) for p in (19,127,47)]
            rows.append(f"{z} {z%13} {(3-18*z)%13} " + " ".join(map(str,points)))
        self.assertEqual(rows, (REPORT/"before-273.txt").read_text().splitlines()[-13:])
        # One period in b. At b = 0 we need the factor at 127, at b = -3 at 13.
        for b in range(-6,7):
            z = 297+924*b
            a, (q19,q127,_,q47) = fixed_movement(z,1)
            self.assertIsNone(q19)
            self.assertIsNone(q47)
            self.assertEqual(a == 0, b == 0)
            self.assertEqual(q127 is None, b == -3)
            self.assertEqual(q127, direct(127,1,-2*z))
            c, (r19,r127,_,r47) = fixed_movement(z,13)
            self.assertEqual((c,r19,r127,r47), (0,None,None,None))
        self.assertEqual(direct(127,1,-594), (37,96))
        self.assertEqual(fixed_movement(-2475,1)[0], 2)
