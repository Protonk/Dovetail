"""Independent checks for the exchange at one more prime. Use the descent of §11."""
from contextlib import redirect_stdout
from io import StringIO
from itertools import combinations, product
from math import lcm
from pathlib import Path
import re
from unittest import TestCase

import another as a
from interchange import TWIST, Place, Reduction, fixed, moves, rows, witnesses
from test_cancellation import add_finite, add_mod, times_mod
from twist_directions import cubic
from which_ten import symbol

ROOT = Path(__file__).resolve().parents[1]
PAPER = ROOT / "paper"
OLD = tuple(p for row in a.MENU for p in row[:2])
NEW = tuple(row[2] for row in a.MENU)


def direct(p, i, j):
    """Reduce the rational coordinates afresh without using the group order."""
    def part(t, k):
        x,y,e = t
        if e%p == 0:
            return None
        v = (y if k>=0 else -y)*pow(e,-3,p)%p
        return times_mod(p, abs(k), (x*pow(e,-2,p)%p, v))
    k,t = witnesses(TWIST)
    return add_mod(p,part(k,i),part(t,j))


class Another(TestCase):
    def test_records(self):
        for name in ("first","search","split","record"):
            with redirect_stdout(StringIO()) as out:
                (a.report if name=="record" else getattr(a,name))()
            self.assertEqual(out.getvalue(), (PAPER/f"another-{name}.txt").read_text())

    def test_inputs(self):
        self.assertEqual(witnesses(TWIST), ((3073803620,81934764268439308,247),
                                           (726084106992,178143960147476552,481)))
        for p in (*OLD,*NEW,883,1877,2833):
            g = Reduction(p)
            n = p+1+sum(symbol(cubic(x,TWIST),p) for x in range(p))
            self.assertEqual(g.n,n)
            self.assertEqual(g.odd%2,1)
            self.assertEqual(g.U,direct(p,1,0))
            self.assertEqual(g.V,direct(p,0,1))
            if p != 2833:
                self.assertEqual(direct(p,0,n//2),Place(p).H)
        for b,row in enumerate(a.MENU):
            for p in row:
                g = Place(p)
                self.assertEqual(g.row,1)
                self.assertEqual(g.n,8*g.odd)
                self.assertIsNone(direct(p,g.odd,-2*b*g.odd))
                self.assertEqual(a.restriction(p),(b,4))

    def test_table_and_printed_movements(self):
        text = (PAPER/'which-ten.md').read_text().split("## 15. Keep one more prime")[1]
        page = text.split("<!-- page -->")[0]
        cells = re.findall(r"(\d+) \((\d+), (\d+)\)",page)
        self.assertEqual([tuple(map(int,cell)) for cell in cells],
                         [(p,rows(p)[0][0],Reduction(p).odd) for row in a.MENU for p in row])
        for p in (47,5333,23081):
            self.assertIsNone(direct(p,2899*14175,2899*9450))
        self.assertEqual(direct(23081,14175,9450),(20700,1670))
        for p in (47,991):
            self.assertIsNotNone(direct(p,1,2))
        self.assertIsNone(direct(47,14,28))
        self.assertTrue(all(direct(47,m,2*m) is not None for m in range(1,14)))

    def test_the_names_can_actually_be_forgotten(self):
        groups = {b:[] for b in range(4)}
        for size in range(1,9):
            for ps in combinations(OLD,size):
                r = a.keep(ps)
                self.assertEqual(r.condition is not None,
                                 (1,0) in moves([Place(p) for p in ps]))
                if r.condition is None:
                    continue
                b,m = r.condition
                self.assertEqual(m,4)
                groups[b].append(ps)
                # The reader gets only b. Include further, finer requests.
                for extra in ((883,), (1877,), (883,1877), (2833,), (13,NEW[b])):
                    restored = a.restore(b)
                    for p in extra:
                        restored = restored.add(p)
                    self.assertEqual(restored.condition,a.keep(ps+extra).condition)
                    if restored.condition:
                        for p in ps+extra:
                            self.assertIsNone(direct(p,*restored.witness()))
        for b,(p,q,_) in enumerate(a.MENU):
            self.assertEqual(groups[b],[(p,),(q,),(p,q)])

    def test_one_witness_and_all_sixteen_continuations(self):
        for b,(p,q,_) in enumerate(a.MENU):
            old = [Place(p),Place(q)]
            self.assertEqual(fixed(old),[(0,0),(1,0)])
            ij = moves(old)[1,0]
            self.assertEqual(a.entry(*ij),b)
            self.assertEqual(a.keep([p,q]).condition,(b,4))
            for c,r in enumerate(NEW):
                self.assertEqual((1,0) in moves(old+[Place(r)]),c==b)
                self.assertEqual((1,0) in moves(old+[Place(r)],4),c%2==b%2)
                # No original point returned by this search already meets its third request.
                self.assertIsNotNone(direct(r,*ij))
                repaired = tuple(Place(r).odd*k for k in ij)
                self.assertEqual(all(direct(t,*repaired) is None for t in (p,q,r)),b==c)
                fresh = a.restore(b).add(r).witness()
                self.assertEqual(fresh is not None,b==c)
                if fresh:
                    self.assertEqual(a.entry(*fresh),b)
                    for t in (p,q,r):
                        self.assertIsNone(direct(t,*fresh))
            # Every possible representation through 8, including both orientations.
            for i,j in a.PAIRS:
                self.assertEqual(direct(p,i*Place(p).odd,j*Place(p).odd) is None,
                                 a.entry(i,j)==b)
                for u in (1,3,5,7):
                    self.assertEqual(a.entry(u*i,u*j),a.entry(i,j))

    def test_one_abscissa(self):
        p = 2833
        self.assertEqual(rows(p),((820,3),(2249,9),(2600,10)))
        self.assertEqual(direct(p,180,0),(1223,0))
        self.assertEqual(direct(p,0,180),(1582,0))
        self.assertIsNone(direct(p,360,0))
        self.assertIsNone(direct(p,0,360))
        self.assertEqual(len({direct(p,45*i,45*j) for i,j in product(range(8),repeat=2)}),64)
        marks = []
        for i,j in a.PAIRS:
            x = direct(p,45*i,45*j)[0]
            self.assertEqual(a.decode(x),a.entry(i,j))
            marks.append(x)
        self.assertEqual(len(set(marks)),8)
        client = (ROOT/'clients/Client/Promises.lean').read_text()
        table = client.split('def x (i j : Z) : Nat :=')[1].split('[')[1].split(']')[0]
        self.assertEqual(list(map(int,table.split(','))),marks)
        # The two cyclic measurements lose different pairs.
        by_row = lambda p: {b:t for b,t in a.readings(Reduction(p))}
        self.assertEqual(by_row(991),{0:None,1:259,2:148,3:259})
        self.assertEqual(by_row(47),{0:42,1:None,2:42,3:39})
        self.assertRaises(ValueError,a.decode,0)
        self.assertRaises(ValueError,a.entry,1,1)
        self.assertRaises(ValueError,a.readings,Reduction(883))

    def test_cyclic_collisions_even_after_restoring_odd_part(self):
        for p in (*OLD,*NEW,883,1877):
            b = a.restriction(p)[0]
            h = a.restore(0).add(p).factor
            left,right = (h,2*(1-b)*h),(-h,2*(1+b)*h)
            self.assertEqual(direct(p,*left),direct(p,*right))
            self.assertNotEqual(a.entry(*left),a.entry(*right))
            for ij in (left,right):
                for t in a.MENU[a.entry(*ij)][:2]:
                    self.assertIsNone(direct(t,*ij))
        # Other case of the proof. At 113, T=34K.
        h = lcm(a.restore(0).factor,15)
        self.assertEqual(direct(113,h,0),direct(113,-67*h,2*h))
        self.assertNotEqual(a.entry(h,0),a.entry(-67*h,2*h))

    def test_general_rule_against_old_method(self):
        sites = (13,43,47,479,809,883,991,1321,1877,2467,4253)
        for length in range(4):
            for ps in combinations(sites,length):
                old = moves(list(map(Place,ps)))
                r = a.keep(ps)
                self.assertEqual(r,a.keep(reversed(ps)))
                self.assertEqual((1,0) in old,r.condition is not None)
                if r.condition is not None:
                    i,j = r.witness()
                    self.assertEqual((i%2,j%2),(1,0))
                    self.assertTrue(all(direct(p,i,j) is None for p in ps))
        # Also check places outside the old routine, including noncyclic groups.
        for p in (5,11,17,19,23,29,53,109,137,2833):
            g = Reduction(p)
            condition = a.restriction(p)
            for z in range(g.n//g.odd):
                self.assertEqual(direct(p,g.odd,-2*z*g.odd) is None,
                                 condition is not None and z%condition[1]==condition[0])
        self.assertIsNone(a.restriction(2833))
        self.assertEqual(a.restriction(13),a.ANY)
        self.assertRaises(ValueError,a.restriction,TWIST)

    def test_same_point_different_promises(self):
        h = lcm(303,519,55)
        self.assertEqual(h,2883045)
        for p in (2467,4253,883):
            self.assertIsNone(direct(p,h,-4*h))
        self.assertEqual(direct(1877,h,-4*h),(373,1195))
        self.assertEqual(a.restriction(883),(2,8))
        self.assertEqual(a.restriction(1877),(6,16))
        left = a.keep([2467,4253]).add(1877)
        right = a.keep([2467,883]).add(1877)
        self.assertEqual(left.condition,(6,16))
        self.assertIsNone(right.witness())
        for p in (2467,4253,1877):
            self.assertIsNone(direct(p,*left.witness()))
        self.assertIsNotNone(direct(883,*left.witness()))
        # Give the observer the same three zeros in both cases.
        zeros = (2467,4253,883)
        for m,answer in ((4,left),(8,right)):
            recovered = a.from_zeros(zeros,m).add(1877)
            self.assertEqual(recovered.condition,answer.condition)
            if recovered.condition:
                for p in (2467,4253,1877):
                    self.assertIsNone(direct(p,*recovered.witness()))
                self.assertIsNotNone(direct(883,*recovered.witness()))

    def test_denominator(self):
        from fractions import Fraction
        x,_,e = witnesses(TWIST)[0]
        den = Fraction(x,e**2).denominator
        self.assertEqual(den,61009)
        self.assertEqual(a.from_denominator(den,1),a.keep([13,19]))
        r = a.from_denominator(den,1).add(47)
        self.assertEqual(r.witness(),(21,-42))
        for p in (13,19,47):
            self.assertIsNone(direct(p,*r.witness()))
        self.assertEqual(direct(19,7,-14),(4,16))
        self.assertEqual(direct(47,7,0),(42,32))
        self.assertRaises(ValueError,a.from_denominator,den,2)
        self.assertRaises(ValueError,a.from_denominator,den*2,1)
        self.assertRaises(ValueError,a.from_zeros,[47,991],4)

    def test_precision_at_13(self):
        from fractions import Fraction
        k,t = [(Fraction(x,e**2),Fraction(y,e**3)) for x,y,e in witnesses(TWIST)]
        def multiple(n,point):
            if n == 1:
                return point
            half = multiple(n//2,point)
            result = add_finite(half,half)
            return add_finite(result,point) if n%2 else result
        def depth(point):
            den = point[0].denominator
            k = 0
            while den%169 == 0:
                den //= 169
                k += 1
            return k
        self.assertEqual(depth(k),1)
        self.assertEqual(depth(multiple(13,k)),2)
        shifted = add_finite(k,multiple(2,(t[0],-t[1])))
        repaired = multiple(21,shifted)
        self.assertEqual(depth(repaired),1)
        # Its abscissa has a huge denominator. Read the one prime needed here.
        self.assertEqual(depth(multiple(13,shifted)),2)
        self.assertEqual(a.from_denominator(13**4,1).factor,13)
