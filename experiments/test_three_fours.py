"""Controls for the packets in reports/sol-23."""
import csv
import hashlib
import io
import itertools
import unittest
from contextlib import redirect_stdout
from fractions import Fraction
from math import prod

from three_fours import RECORD, file_b, run, two_or_cubic, v


class Fours(unittest.TestCase):
    def test_packet(self):
        with (RECORD / "times.csv").open() as f:
            dated = {}
            for row in csv.DictReader(f):
                path = RECORD / row["seat"] / row["page"]
                self.assertEqual(hashlib.sha256(path.read_bytes()).hexdigest(), row["sha256"])
                dated[row["seat"], row["page"]] = row["modified_utc"]
        for seat in ("points", "digits", "disc"):
            pages = ["page", "first", "answer", "test", "request", "commission", "review", "return"]
            if seat == "digits":
                pages += ["prediction", "audit"]
            times = [dated[seat, p+".md"] for p in pages]
            self.assertEqual(times, sorted(times))

    def test_replay(self):
        buf = io.StringIO()
        with redirect_stdout(buf):
            run()
        self.assertEqual(buf.getvalue(), (RECORD / "replay.txt").read_text())
        record = RECORD.parents[1] / "notes" / "segments-run.txt"
        self.assertEqual(record.read_text().splitlines()[-1],
                         "coefficients mod 3125 [0, 0, 625, 1250, 2401]")
        for t in (0, 1):
            with self.assertRaises(ValueError):
                two_or_cubic([(t, 9)])
        with self.assertRaises(ValueError):
            two_or_cubic([])

    def test_precisions(self):
        for u in range(1, 25):
            if u % 5:
                self.assertEqual(file_b(5*u), (4, True))
                self.assertEqual(file_b(25*u), (9, False) if u%5 in (2,3) else (8, True))
                self.assertEqual(file_b(125*u), (10, True))
        # The next digit at 50 really is lost at the supplied precision.
        answers = {v(50**2*(625 + 3125*j + 1250*50 + 2401*50**2)) for j in range(5)}
        self.assertIn(9, answers)
        self.assertGreater(max(answers), 9)

    def test_equalities_are_stronger(self):
        ts = (5, 25, 125)
        self.assertEqual([file_b(t) for t in ts], [(4, True), (8, True), (10, True)])
        # Drop the middle slip, drop the last, or keep only lower bounds.
        for b, readings in [(5, [4, 7, 10]), (0, [4, 8, 12]), (-25, [4, v(0), 11])]:
            self.assertEqual([v(t**3*(t+b)) for t in ts], readings)
        # A finite exact transcript through M can hide order two.
        for m in range(1, 9):
            for i in range(1, m+1):
                t = 5**i
                self.assertEqual(v(t**4 + 5**(2*m+1)*t**2), 4*i)

    def test_lists(self):
        menu = [(t, file_b(t)[0]) for t in (5, 25, 125, 625, 50, -50, 175)] + [(50, 8)]
        for size in range(1, len(menu)+1):
            for slips in itertools.combinations(menu, size):
                sites = two_or_cubic(slips)
                # Compare with evaluating every candidate cubic, including duplicates.
                rivals = [j for j,_ in slips
                          if all(v(t**3*(t-j)) >= l for t,l in slips)]
                if len(sites) == 1:
                    self.assertIn(sites[0], rivals)
                else:
                    self.assertFalse(rivals)
                    u, w = sites
                    self.assertEqual(v(u)+v(w), 4)
                    self.assertTrue(all(max(l for t,l in slips if t == a) >
                                        3*v(a)+v(u-w) for a in sites))
        for t in (50, -50):
            self.assertEqual(v(t**3*(t-50)), v(0) if t == 50 else 8)
        self.assertEqual(v(175**3*(175-50)), 9)

    def test_point_columns(self):
        rows = ("101", "011", "010")
        cols = list(map("".join, zip(*rows)))
        self.assertEqual(cols, ["100", "011", "110"])
        def images(columns):
            return {tuple(sum(b*int(x) for b,x in zip(bits,coordinate))%2
                          for coordinate in zip(*columns))
                    for bits in itertools.product((0, 1), repeat=3)}
        self.assertEqual(len(images(cols)), 8)
        self.assertEqual(len(images(["100", "011", "011"])), 4)

    def test_reflected_rival(self):
        # Exact rational instance of the formal construction, beta = 3.
        sites = (5, 25, 125, 50, -50)

        def y(t):
            return t*t / (1+t)

        def series(t, change):
            x = 1+t
            q = y(t)
            return (1+x**3) * (q*q + change*5*q*prod(q-y(Fraction(u)) for u in sites))

        for u in sites + (625,):
            t = Fraction(u)
            for change in (0, 1):
                self.assertEqual(series(t, change), (1+t)**3 * series(-t/(1+t), change))
            self.assertEqual(series(t, 0) == series(t, 1), u in sites)
        self.assertNotEqual(10*prod(-y(Fraction(u)) for u in sites), 0)

    def test_exact_disc_rival(self):
        # One concrete instance of Ivo's finite-list construction.
        small = Fraction(1, 10**134)
        samples = (Fraction(123,100), Fraction(124,100), small/10, small**2)
        def p(x):
            return prod(1+x/y**2 for y in samples)
        t = min(samples)/2
        radii = (small, Fraction(7,5), t)
        e = min([Fraction(1, 10**269)] + [4*r**2/p(r*r) for r in radii])
        self.assertTrue(0 < e/2 < Fraction(1503655355747, 10**280))
        self.assertTrue(all(e*p(-y*y) == 0 for y in samples))
        self.assertTrue(all(e*p(r*r) < 9*r*r for r in radii))
        self.assertTrue(e*p(0) > 0 > e*p(-t*t)-9*t*t)
        self.assertFalse(10*p(1) < 9)


if __name__ == "__main__":
    unittest.main()
