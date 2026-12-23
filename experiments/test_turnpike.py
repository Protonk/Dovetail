from contextlib import redirect_stdout
from io import StringIO
from itertools import combinations
from pathlib import Path
from unittest import TestCase

from run_distances import ENVELOPES, charge, distances, reconstruct
from turnpike import (F, SLIPS, allowance, conflict, literal, main, near,
                      placements, signature, triples)


class Rulers(TestCase):
    def test_search(self):
        live, tree = placements(SLIPS)
        self.assertEqual(live, reconstruct(SLIPS))
        self.assertEqual(live[:2], list(ENVELOPES))
        self.assertEqual([charge(z) for z in live], [10, 9, 9, 10])
        self.assertEqual({triples(z) for z in live}, {(1, 2, 0, 0, 1, 0, 1, 0)})
        self.assertEqual(tree[0, 1, 3, 5, 13, 14, 17], (11, {6: {8: 1}, 11: {6: 1, 8: 1}}))
        self.assertIsNone(allowance(live, lambda z: z))
        self.assertEqual(allowance(live[:1]), 0)
        self.assertEqual(allowance(live), 5)
        self.assertEqual(conflict(live, 4), ENVELOPES)
        self.assertEqual(placements((1, 1, 3))[0], [])
        with self.assertRaises(ValueError):
            allowance([])

    def test_ends(self):
        for d in range(1, 10):
            rulers = [(0,)+mid+(d,) for n in range(d)
                      for mid in combinations(range(1, d), n)]
            for k in range(d+2):
                forward, backward = {}, {}
                for z in rulers:
                    short, full = signature(z, k), literal(z, k)
                    self.assertEqual(forward.setdefault(short, full), full)
                    self.assertEqual(backward.setdefault(full, short), short)

    def test_both_parts(self):
        for j, a, b, k in [(0, (0, 1, 4), (0, 2, 4), 2),
                            (1, (0, 1, 3, 5), (0, 2, 3, 5), 3)]:
            self.assertEqual(signature(a, k)[j], signature(b, k)[j])
            self.assertNotEqual(literal(a, k), literal(b, k))

    def test_large(self):
        for scale in (1, 2, 7, 10**30):
            live, _ = placements(tuple(x*scale for x in SLIPS))
            self.assertEqual(allowance(live), 4*scale+1)

    def test_real(self):
        for h in (F(1, 10), -F(1, 10**10)):
            z = near(ENVELOPES[1], h)
            self.assertEqual(tuple(map(round, distances(z))), SLIPS)
            self.assertEqual(charge(z), 9-h)

    def test_first(self):
        out = StringIO()
        with redirect_stdout(out):
            main()
        root = Path(__file__).resolve().parents[1]
        self.assertEqual(out.getvalue(), (root/'reports/turnpike/first.txt').read_text())
