from contextlib import redirect_stdout
from fractions import Fraction as F
from io import StringIO
from itertools import combinations, product
import unittest

import gram_height as gh
import shared_heights as sh
import three_labels as tl


class SharedHeights(unittest.TestCase):
    def setUp(self):
        self.gram = sh.gram_line()
        self.box = sh.height_box(self.gram)
        self.corners = list(product(*self.box))

    def test_reconstruct_enclosures_from_the_archived_recipe(self):
        g = gh.enclose(6)
        self.assertEqual(self.gram, tuple(x.units(12) for x in (g.a, g.b, g.c, g.d, g.e, g.f)))
        pts = (gh.P[0], gh.P[1], gh.P[3])
        xs = [x for x, _ in pts] + [gh.chord_x(p, q) for p, q in combinations(pts, 2)]
        for x, (lo, hi) in zip(xs, self.box):
            a, b = gh.height(x, 6).units(12)
            self.assertIn(a-lo, (0, 1))
            self.assertIn(hi-b, (0, 1))

    def test_candidate_change_of_basis(self):
        rows = tl.frame(gh.enclose(6), 2)
        original = [(r, tuple((a+c, b+c, 2*c) for a, b, c in m))
                    for r in (32, 64) for m in tl.candidates(rows, r)]
        self.assertEqual(list(sh.candidates()), original)

    def test_first_run(self):
        output = StringIO()
        with redirect_stdout(output):
            sh.report(self.corners)
        self.assertEqual(output.getvalue(), (sh.ARCHIVE / "joint-first.txt").read_text())

    def test_both_signs_strict_and_sensitive_to_the_last_sum(self):
        identity = ((32, 0, 0), (0, 32, 0), (0, 0, 32))
        for e in (-1, 1):
            mixed = sh.matrix((16, 16, 16, 32, 32, 32+e), sh.BASIS)
            self.assertTrue(sh.within(mixed, 32))
            self.assertFalse(sh.within(mixed, 32, F(1, 32)))
            self.assertEqual(sh.cost(mixed, 0), sh.cost(identity, 0))
            self.assertEqual(sh.cost(mixed, 1)-sh.cost(mixed, -1), 2*e)
        copied = (sh.BASIS[0], sh.BASIS[1], sh.BASIS[0])
        g = sh.matrix((16, 16, 16, 32, 32, 32), copied)
        self.assertEqual(sh.cost(g, 0), sh.cost(identity, 0))
        self.assertFalse(sh.within(g, 32))

    def test_equal_totals_different_costs(self):
        positions = (1, -1, 1, -1)
        self.assertEqual(sh.paired(0, positions), ((8,)*4, 24))
        self.assertEqual(sh.paired(F(1, 32), positions), ((8,)*4, F(97, 4)))
        for x in product((-1, 0, 1), repeat=4):
            for t in (F(1, 32), F(-1, 32), 1):
                totals, bill = sh.paired(t, x)
                self.assertEqual(totals, (8,)*4)
                self.assertEqual(bill-sh.paired(0, x)[1], 2*t*(x[0]-x[1])*(x[2]-x[3]))

    def test_separate_box_and_shared_costs(self):
        g = sh.intervals(self.gram)
        for j in (31, 32):
            rows = ((59, 0, 0), (3, 55, 0), (-14, -8, j))
            tests = list(sh.separate_tests(tl.entries(g, 2, rows, 64)))
            self.assertEqual(len(tests), 8)
            self.assertEqual(all(sh.positive(m) for _, _, m in tests), j == 32)
            if j == 31:
                sign, s, m = tests[0]
                self.assertEqual((sign, s), (1, (1, 1, 1)))
                x = (1, 1, 5)
                self.assertEqual(sum(a*b*c for a, row in zip(x, m) for b, c in zip(row, x)),
                                 F(-8810208657169, 4096000000000000))
                # Before rounding the half-units of the mixed entries
                # for printing, the slightly tighter box also fails.
                raw = tl.entries(gh.enclose(6), 2, rows, 64)
                _, _, tighter = next(sh.separate_tests(raw))
                self.assertEqual(sum(a*b*c for a, row in zip(x, tighter) for b, c in zip(row, x)),
                                 F(-8810208611599, 4096000000000000))
        for scale, rows in sh.candidates():
            if scale == 64:
                costs = []
                for corner in self.corners:
                    m = sh.matrix(corner, rows)
                    costs.append(sh.cost(m, 1) - sh.cost(m, -1))
                expected = (-6564, -1238) if rows[2][2] == 62 else (2530, 8050)
                self.assertEqual(sh.millionths(costs, 2*sh.UNIT*64**2), expected)
