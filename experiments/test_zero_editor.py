"""External analytic hypotheses and exact finite controls are separated in the report."""
from contextlib import redirect_stdout
from io import StringIO
from itertools import product
import subprocess
import sys
import unittest

from zero_editor import HERE, PRIMES, Board, intervals, solve, total, vectors
from zero_reader import allowed, powers
import zero_producer
import zero_cuts
from zero_weights import F, UNIT, archimedean, density, multiplier, witness


def capture(f):
    out = StringIO()
    with redirect_stdout(out):
        f()
    return out.getvalue()


class Editor(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.board = Board()
        cls.s = intervals()
        cls.target, = vectors(cls.board.groups(cls.board.bounds(cls.s)))

    def test_equation_after_reading(self):
        # Direct count including infinity, also using the singular cubic at 2.
        def trace(p):
            return p-sum((y*y+x*y-x**3+x*x+79*x-289) % p == 0
                         for x in range(p) for y in range(p))
        self.assertEqual(self.target, tuple(map(trace, PRIMES)))
        self.assertEqual(dict(powers(2, -1)), {2: -1, 4: 1, 8: -1, 16: 1})
        self.assertEqual(dict(powers(3, -3)), {3: -3, 9: 3})  # a_9 would be 6

    def test_weights(self):
        self.assertEqual(density(F(0)), F(9, 8))
        self.assertEqual(density(F(2, 3)), 0)
        self.assertLess(density(F(1, 2)), 0)
        self.assertEqual(multiplier(19, 19, 45), (0, 0))
        self.assertLess(multiplier(19, 19, 46)[1], 0)
        # A bin crossing the sinc zero at 9*pi cannot certify positive mass.
        self.assertEqual(witness(28, 1, 49), ((0,)*49, (0,)*49))
        l, r = archimedean(234446, 0)
        self.assertTrue(14*UNIT < l <= r < 15*UNIT)

    def test_protocol(self):
        b = self.board
        self.assertEqual(total(b.groups(b.bounds([]))), 78108030)
        for s in [[0], [-1], [80000000], [2, 2]]:
            with self.assertRaises(ValueError):
                b.bounds(s)
        self.assertEqual(b.bounds(self.s), b.bounds(self.s[::-1]))
        with self.assertRaises(ValueError):
            list(b.groups(b.bounds([]), {2: 0}))
        self.assertFalse(list(b.groups(b.bounds(self.s), {2: 1})))
        self.assertFalse(zero_producer.opposite((-1, 1), (2, 3)))

    def test_two_unknowns(self):
        b = self.board
        keep = {13: -6, 17: -6, 19: -8}
        g = list(b.groups(b.bounds(self.s[:37]), keep))
        self.assertEqual(sorted(v[2:4] for v in vectors(g)), [(-4, -5), (-3, -4)])
        for p in (5, 7):
            self.assertEqual(list(vectors(b.groups(b.bounds(self.s[:37]),
                                                  {**keep, p: self.target[PRIMES.index(p)]}))),
                             [self.target])
        self.assertEqual(list(vectors(b.groups(b.bounds(self.s[:38]), keep))), [self.target])

    def test_compare_enumeration(self):
        # A second direct search on the last three slots checks suffix pruning.
        b = self.board
        keep = dict(zip(PRIMES[:5], self.target))
        for t in (37, 109, 167, 168):
            bounds = b.bounds(self.s[:t])
            direct = set()
            for tail in product(*(allowed(p) for p in PRIMES[5:])):
                v = self.target[:5]+tail
                if min(map(min, b.marginals(v, bounds))) >= 0:
                    direct.add(v)
            self.assertEqual(set(vectors(b.groups(bounds, keep))), direct)
        self.assertEqual(len(direct), 1)

    def test_producer(self):
        self.assertEqual(capture(zero_producer.run), (HERE / "witnesses.txt").read_text())

    def test_frontier(self):
        self.assertEqual(capture(solve), (HERE / "ledger.txt").read_text())
        self.assertEqual(capture(zero_cuts.run), (HERE / "cuts.txt").read_text())

    def test_deletion_certificate(self):
        v, limits, proofs, keep = zero_cuts.certify(self.s)
        self.assertEqual(v, self.target)
        self.assertEqual(tuple(map(int, (HERE / "selected.txt").read_text().split())), keep)
        self.assertEqual(len(keep), 102)
        self.assertEqual(len(proofs), 7)
        self.assertTrue(all(row[-1] > 0 for row in proofs))
        src = (HERE.parents[1] / "clients/Client/ZeroEditor.lean").read_text()
        rows = ",\n".join("  ⟨"+", ".join(map(str, zero_cuts.weights(k).values()))+"⟩"
                          for k in self.s)
        self.assertIn("def prices : List Price := [\n"+rows+"\n]", src)
        for lim in limits:
            for j, budget in lim.items():
                self.assertIn(f"charge {'p' if j>0 else 'm'}{abs(j)} lost ≤ {budget}", src)

    def test_other_files(self):
        for folder, name, log in (("depth", "erase", "run"), ("which", "signs", "first-run"),
                                  ("which", "occupancy", "occupancy-run"),
                                  ("which", "refinement", "refinement-run"),
                                  ("which", "controls", None)):
            output = subprocess.check_output([sys.executable, "-B", str(HERE / folder / (name+".py"))],
                                             text=True)
            if log:
                self.assertEqual(output, (HERE / folder / (log+".txt")).read_text())


if __name__ == "__main__":
    unittest.main()
