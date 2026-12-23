from contextlib import redirect_stdout
from fractions import Fraction as F
from io import StringIO
from math import comb, isqrt
from pathlib import Path
from unittest import TestCase

import chebyshev
import cut_prices
import near
import near_audit
import near_figures
import near_stops
import near_packet as p


RECORD = Path(__file__).resolve().parents[1]/'reports'/'near'


class Near(TestCase):
    def saved(self, program, name):
        s = StringIO()
        with redirect_stdout(s):
            result = program()
        self.assertEqual(s.getvalue(), (RECORD/name).read_text())
        return result

    def test_first(self):
        for program, filename in ((near.main, 'first.txt'), (p.main, 'packet-first.txt'),
                                  (near.replay_return, 'return.txt'), (near_audit.main, 'audit.txt')):
            with self.subTest(filename=filename):
                self.saved(program, filename)

    def test_compare(self):
        for m in [*range(1, 65), 128, 139, 140]:
            original, bills, _ = cut_prices.ledger(m)
            raw, proxy = near.row(m)
            self.assertEqual(raw, original)
            self.assertEqual(near.charges(raw, p.radii(m), chebyshev.runge), bills)
            # At an exact square both neighbours count.
            k = isqrt(m//2)
            self.assertEqual(near.peaks(proxy), (k-1, k) if m == 2*k*k else (k,))
            for j in range(m):
                t = F(m-j, m)*F(comb(2*m, m+j), comb(2*m, m))
                self.assertEqual(proxy[j], (2*j+1)*t)
                self.assertLessEqual(m*abs(abs(raw[j])-t), 1304)
            for i, q in bills.items():
                j = m if i == 'P' else i
                self.assertLessEqual(m*abs(m*m*abs(q)/25-proxy[i]), 1500*(2*j+1))

    def test_last_contact(self):
        for m in (9, 139, 140):
            xs = p.radii(m)
            raw = near.row(m)[0]
            bills = near.charges(raw, xs, chebyshev.runge)
            gap = near.margin(bills)
            self.assertGreater(gap, 0)
            self.assertEqual(near.peaks(near.changed(bills, gap)), (0, *near.peaks(bills)))
            self.assertEqual(near.peaks(near.changed(bills, gap/2)), near.peaks(bills))
            self.assertEqual(near.peaks(near.changed(bills, 2*gap)), (0,))
            delta = F(1, 100)
            q = near.charges(raw, xs, lambda x: chebyshev.runge(x)+delta*(x == 0))
            self.assertEqual(q, near.changed(bills, delta))
            self.assertEqual(sum(q.values())-sum(bills.values()), delta)

    def test_finite_prefix(self):
        for M, N in ((1, 0), (2, 4), (2, 5), (3, 9), (6, 14)):
            a, d, sites, L = p.pair(M, N, F(1, 32))
            self.assertEqual(d[1], 1)
            self.assertEqual(p.modes(d)[:1+N//2], (0,)*(1+N//2))
            lower = p.modes(p.mask(sites, L-1))
            self.assertNotEqual(lower[N//2], 0)
            for m in range(1, M+1):
                for x in p.radii(m):
                    self.assertEqual(p.value(a, x*x), p.value(p.G, x*x))
            # Construct an allowance using the absolute derivative coefficients.
            eps = 1/(1+sum(i*abs(x) for i, x in enumerate(d) if i >= 2))
            self.assertLess(sum(eps*i*abs(x) for i, x in enumerate(d) if i >= 2), 1)

    def test_cover(self):
        def verify(a):
            cert = p.decreasing(a, 10)
            self.assertEqual(cert[0][0], 0)
            self.assertEqual(cert[-1][1], 1)
            deriv = tuple(-i*a[i] for i in range(1, len(a)))
            self.assertTrue(all(x[1] == y[0] for x, y in zip(cert, cert[1:])))
            for lo, hi, floor in cert:
                self.assertGreater(floor, 0)
                # Directly substitute lo+(hi-lo)z instead of splitting the polygon.
                restricted = (F(0),)
                for c in reversed(deriv):
                    restricted = p.add((c,), p.times(restricted, (lo, hi-lo)))
                self.assertEqual(min(p.bernstein(restricted[:-1])), floor)
            self.assertEqual(p.value(a, F(0)), 1)
            self.assertEqual(p.value(a, F(1)), 0)

        a = self.saved(p.degree, 'degree-first.txt')
        self.assertEqual(len(a)-1, 7)
        self.assertEqual(p.modes(a)[:3], p.modes(p.G))
        for m in (1, 2):
            for x in p.radii(m):
                self.assertEqual(p.value(a, x*x), p.value(p.G, x*x))
        verify(a)
        verify(p.pair(2, 5, F(1, 32))[0])
        for eps in (F(1, 8), F(1, 16)):
            f = p.pair(2, 5, eps)[0]
            self.assertFalse(p.decreasing(f, 10))
            self.assertGreater(p.value(tuple(i*f[i] for i in range(1, len(f))), F(1, 64)), 0)

    def test_return(self):
        rows = {m: (a, b, net) for m, a, b, net in near.return_trip()}
        self.assertEqual(min(m for m, (a, b, _) in rows.items() if a != b), 10)
        self.assertEqual(min(m for m, (_, _, net) in rows.items() if not net), 3)
        self.assertEqual(rows[12], ((4,), (4,), True))
        self.assertEqual(rows[63], ((13,), (9,), True))
        self.assertEqual(rows[64], ((3,), (9,), True))
        self.assertTrue(all(net for m, (_, _, net) in rows.items() if m >= 11))

    def test_stops(self):
        self.saved(near_stops.main, 'stops.txt')
        for n in (8, 10, 12, 14, 16, 24):
            for m in range(1, 50):
                for j in range(m):
                    if 2*j*j >= 4*m:
                        continue
                    u, q, v, lo, hi, chord, paper, lift, receipts = near_stops.stop(n, m, j)
                    self.assertEqual(q%2, 0)
                    self.assertLessEqual(abs(v-u), F(4, n*n))
                    self.assertLessEqual(12*abs(v-u), 1)
                    self.assertEqual(lift, 'yes')
                    self.assertLessEqual(chord**2, lo)
                    if receipts:
                        self.assertLessEqual(6*abs(v-receipts[0]), 1)
                        self.assertEqual(paper, 'yes' if receipts == (1,) else 'no')
                    if m*4 == n*n:
                        self.assertEqual(q, 2*j*j)
                        self.assertEqual(u, v)
        # A tie goes to the earlier strip. Six around can spend more than 1/12.
        u, q, v, *_ = near_stops.stop(6, 18, 3)
        self.assertEqual(q, 8)
        self.assertGreater(abs(u-v), F(1, 12))
        self.assertEqual(near_stops.stop(16, 160, 10)[6], '?')
        self.assertRaises(ValueError, near_stops.stop, 16, 4, 4)
        self.assertRaises(ValueError, near_stops.stop, 5, 3, 1)
        self.assertRaises(ValueError, near_stops.stop, 8, 100, 98)

    def test_rehearsal(self):
        for m, a, b, _ in near.return_trip():
            if m in (63, 64):
                for j, expected in zip((a[0], b[0]), ((344, 164) if m == 63 else (18, 162))):
                    u, q, v, lo, hi, chord, paper, lift, receipts = near_stops.stop(16, m, j)
                    self.assertEqual(q, expected)
                    self.assertEqual(receipts, ())
                    self.assertLess(chord, 1)
                    self.assertEqual(paper, 'yes' if q == 18 else 'no')
                    self.assertEqual(lift, 'yes')

    def test_illustrations(self):
        from xml.etree import ElementTree
        for draw in (near_figures.difference, near_figures.crest,
                     near_figures.retreat, near_figures.stops):
            svg = draw()
            ElementTree.fromstring(svg)
            path = RECORD.parents[1]/'paper'/f'near-{draw.__name__}.svg'
            self.assertEqual(path.read_text(), svg)

    def test_rulers(self):
        for n in (4, 8, 16, 32):
            self.assertGreater(chebyshev.jump(n)[0], 1)
            self.assertLess(chebyshev.jump(n, True)[1], 1)
            self.assertEqual(n*F(1, n*n), F(1, n))
            self.assertLess(F(8, n)**2+30**2, 81*n*n)
            self.assertGreater(F(8, n)**2+27**2, 81)
        self.assertRaises(ValueError, near.row, 0)
        self.assertRaises(ValueError, p.pair, 2, -1, F(1, 8))
        self.assertRaises(ValueError, p.radii, True)
