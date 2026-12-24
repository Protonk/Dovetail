"""Exact controls for the joint zero tests and their recorded prefix dates."""
from contextlib import redirect_stdout
from io import StringIO
from pathlib import Path
import shutil
import subprocess
import sys
import tempfile
import unittest

import zero_joint as joint
import zero_squares as squares
from zero_editor import HERE, intervals
from zero_reader import Board
from zero_weights import TRIG


class JointTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.board = Board()
        cls.bins = intervals()
        cls.history = tuple(joint.prefixes(cls.board, cls.bins))

    def test_inputs(self):
        for starts in (self.bins[:1]*2, (0,), (80*10**6,)):
            with self.assertRaises(ValueError):
                list(joint.prefixes(self.board, starts))
        with self.assertRaises(ValueError):
            list(joint.prefixes(Board(48), self.bins[:1]))
        for n in (0, 13, 14, 33, 37, 43, 44, 112, 195):
            bounds, lower = self.history[n]
            self.assertEqual(bounds, self.board.bounds(self.bins[:n]))
            self.assertGreater(lower, 0)
        self.assertEqual(self.history[44],
                         tuple(joint.prefixes(self.board, reversed(self.bins[:44])))[-1])

    def test_packet_alone(self):
        # Neither the original file nor the host's reference row can be imported.
        with tempfile.TemporaryDirectory() as tmp:
            for name in ("zero_weights.py", "zero_reader.py", "zero_square_reader.py"):
                shutil.copyfile(Path(__file__).with_name(name), Path(tmp, name))
            for n, hints, other in ((14, ["--keep", "13=-6", "--keep", "17=-6",
                                          "--keep", "19=-8"], "1 -3 -4 -4 -5 -6 -6 -8"),
                                    (44, [], "-1 -3 -4 -5 -6 -6 -6 -7")):
                for length in (n-1, n):
                    packet = "\n".join(map(str, self.bins[:length]))
                    lines = subprocess.check_output(
                        [sys.executable, "-B", "-E", "-s", "zero_square_reader.py", *hints],
                        text=True, input=packet, cwd=tmp).splitlines()
                    self.assertIn("-1 -3 -4 -5 -6 -6 -6 -8", lines[:-1])
                    self.assertEqual(other in lines[:-1], length < n)
                    if length == n:
                        self.assertEqual(lines[-1], "Surviving rows 1")

    def test_empty_or_invalid(self):
        for reader in ("zero_reader.py", "zero_square_reader.py"):
            for trace, status in ((0, 1), (-999, 2)):
                run = subprocess.run([sys.executable, "-B", Path(__file__).with_name(reader),
                                      "--keep", "13="+str(trace)], capture_output=True,
                                     input=" ".join(map(str, self.bins[:44])), text=True)
                self.assertEqual(run.returncode, status, run.stderr)
                if status == 1:
                    self.assertIn("Inconsistent data or assumptions", run.stderr)

    def test_singletons_and_triples(self):
        self.assertEqual(len(joint.TRIPLES), 4704)
        self.assertEqual(joint.certificate((0,)+(1,)*98, 2)[0], 0)  # equality passes
        bounds, lower = self.history[37]
        slack = joint.slacks(self.board, joint.ROW_B, bounds)
        self.assertEqual(min(slack[1:]), 6396526521)
        self.assertEqual(joint.certificate(slack, lower), (-404262504570, (-6, 32, -26)))
        rival = joint.TARGET[:-1]+(-7,)
        for n, expected in ((111, 7573078), (112, -29721784)):
            bounds, lower = self.history[n]
            slack = joint.slacks(self.board, rival, bounds)
            self.assertGreaterEqual(min(slack[1:]), 0)
            self.assertEqual(joint.certificate(slack, lower), (expected, (1, -49, -48)))

    def test_lobes(self):
        # Bin crossing 9*pi. Neither the positive midpoint mass nor the
        # mass at either endpoint is a valid positive whole-bin debit.
        site = squares.atom(28274333)
        self.assertEqual(site.weight, 0)
        self.assertEqual(squares.charge((1,)+(0,)*49, site), 0)
        # Sine is negative at 32/9. Its sixth power still contributes.
        site = squares.atom(32000000)
        self.assertTrue(0 < site.weight <= site.moments[0][1])
        self.assertEqual(squares.charge((1,)+(0,)*49, site), site.weight)

    def test_autocorrelation(self):
        # Evaluate each witness independently at 1, -1 and i.
        for sign, half in squares.H14 + squares.H44:
            coeff = squares.cosine_coeff(sign, half)
            h = half + tuple(sign*x for x in reversed(half))
            for cosines in ((1,), (1, -1), (1, 0, -1, 0)):
                def evaluate(xs):
                    return sum(x*cosines[i % len(cosines)] for i, x in enumerate(xs))
                imag = evaluate((0,)+h) if len(cosines) == 4 else 0
                self.assertEqual(evaluate(coeff), evaluate(h)**2 + imag**2)
        self.assertEqual(squares.price(((2, 4), (5, 9)), (1, -1)), -1)
        with self.assertRaises(ValueError):
            squares.price(((2, 4),), (1, -1))

    def test_matrix(self):
        # A positive diagonal does not certify positivity. A zero pivot
        # blocks a strict certificate even for a positive semidefinite form.
        self.assertEqual(squares.positive_pivots([[1, 2], [2, 1]]), 1)
        self.assertEqual(squares.positive_pivots([[1, 1], [1, 1]]), 1)
        self.assertEqual(squares.positive_pivots([[2, 1], [1, 2]]), 2)
        # Diagonal correction includes the radius of the mass interval.
        m = squares.lower_matrix(((2, 6), (1, 3)) + ((0, 0),)*48, ())
        self.assertEqual((m[0][0], m[0][1], m[1][1]), (2, 4, 0))

    def test_debits_against_midpoint(self):
        # Using midpoint moments alone would not prove the whole-bin bound.
        # Its upper enclosure must at least accommodate every valid debit.
        for k in self.bins[:44]:
            site = squares.atom(k)
            self.assertEqual(site.cosine[0], (TRIG, TRIG))
            for witness in squares.H14 + squares.H44:
                coeff = squares.cosine_coeff(*witness)
                self.assertLessEqual(squares.charge(coeff, site),
                                     squares.price(site.moments, coeff))

    def test_replays(self):
        for module, name in ((joint, "joint.txt"), (squares, "squares.txt")):
            with redirect_stdout(StringIO()) as out:
                module.replay()
            self.assertEqual(out.getvalue(), (HERE / name).read_text())


if __name__ == "__main__":
    unittest.main()
