from contextlib import redirect_stdout
from io import StringIO
from itertools import combinations, product
from pathlib import Path
from unittest import TestCase

from diary_strips import changes, diary, first, key, main, share, stretch
from run_distances import ENVELOPES
from turnpike import F, histogram, word


class DiaryStrips(TestCase):
    def test_saved(self):
        out = StringIO()
        with redirect_stdout(out):
            main()
        root = Path(__file__).resolve().parents[1]
        self.assertEqual(out.getvalue(), (root/'reports/turnpike/diary.txt').read_text())

    def test_per_strip(self):
        for n in range(1, 8):
            for p in map(''.join, product('01', repeat=n)):
                for r in (0, 1):
                    q = key(p, r, True)
                    for s in (p, p.translate(str.maketrans('01', '10'))):
                        self.assertEqual(q, key(s, r, True))
                    self.assertEqual(key(changes(p), r, False), key(changes(q), r, False))
        a, b = map(diary, ENVELOPES)
        self.assertEqual(a[1:5], b[12:16][::-1])
        for z in ENVELOPES:
            self.assertEqual(changes(diary(z)), word(z)[1:-1])
        self.assertEqual([histogram(changes(s), 5)['01010'] for s in (a, b)], [2, 1])
        self.assertEqual([first(a, b, r, e) for e, r in product((0, 1), repeat=2)],
                         [4, 5, 6, 6])

    def test_dilations(self):
        # Include ties that survive even the full strip, and differences at width one.
        for n in range(1, 6):
            for a, b in combinations(map(''.join, product('01', repeat=n)), 2):
                for r, e in product((0, 1), repeat=2):
                    k = first(a, b, r, e)
                    for d in (2, 3):
                        expect = k if k in (None, 1) else (k-2)*d+2
                        self.assertEqual(first(stretch(a, d), stretch(b, d), r, e), expect)

    def test_pencil(self):
        u = F(1, 16**17)
        self.assertEqual(min(share(d)-share(d-1) for d in range(2, 18)), 15*u)
        mid = (share(17)+share(16))/2
        self.assertEqual([abs(share(d)-mid) for d in (16, 17)], [15*u/2]*2)
