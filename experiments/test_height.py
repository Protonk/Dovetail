"""Integer controls for the zero-sum weights and the common-height estimate."""
from collections import Counter
from contextlib import redirect_stdout
from io import StringIO
from pathlib import Path
from unittest import TestCase

import height as h

HERE = Path(__file__).resolve().parents[1] / "notes"


class Height(TestCase):
    def test_projection(self):
        # Each difference of frequencies n-r produces a sum of M roots.
        # If it makes a full polygon (possibly repeated), that sum vanishes.
        for m in (25, 125):
            size = m//5
            edge = size//2
            for n in range(2*m+1):
                total = [0, 0]
                for r in range(-edge, edge+1):
                    if r == 0:
                        continue
                    counts = Counter(((n-r)*(1+5*j)) % m for j in range(size))
                    if len(counts) > 1:
                        self.assertEqual(len(set(counts.values())), 1)
                        self.assertEqual({(k+5*(n-r)) % m for k in counts}, set(counts))
                        continue
                    angle, = counts
                    self.assertEqual(angle % size, 0)
                    a, b = [(4,0),(-1,1),(-1,-1),(-1,-1),(-1,1)][angle//size]
                    total[0] += a
                    total[1] += b
                self.assertEqual(h.multiplier(n,m), tuple(total))
            self.assertEqual(h.multiplier(0,m), (0,0))
            self.assertTrue(all(h.multiplier(n,m) == (4,0) for n in range(1,edge+1)))
            self.assertEqual(h.multiplier(edge+1,m), (-1,1))

    def test_enclosures(self):
        with redirect_stdout(StringIO()) as first:
            data = h.run()
        self.assertEqual(first.getvalue(), (HERE/"height-run.txt").read_text())
        with redirect_stdout(StringIO()) as later:
            tight = h.refine()
        self.assertEqual(later.getvalue(), (HERE/"height-refine.txt").read_text())
        plain, wide = data[h.four.N]
        other, direct = data[h.row.N]
        self.assertLess(plain[1], 0)
        self.assertGreater(other[0], 0)
        self.assertTrue(wide[0] < tight[0] < tight[1] < 0 < wide[1])
        self.assertGreater(direct[0]-h.allowance(h.row.N, h.DENOM), 0)
        self.assertLess(-tight[0], h.allowance(h.four.N, h.DENOM))
