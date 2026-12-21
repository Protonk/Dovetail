"""Read only the comparison strip. Test the arithmetic separately."""
from fractions import Fraction as F
from itertools import combinations
import json
import subprocess
import sys
from pathlib import Path
import unittest

from prepare_walk import rational
import tuning as t


# In each case X is kW. The edges start at -3 and end at 1 inclusive.
CASES = ((-133, 1, 1, "DDUUU"), (-266, 1, 0, "DUUUU"),
         (0, 0, 0, "DDDUU"), (133, 0, 1, "DDDDU"))


def letters(changes):
    return "".join({"up": "U", "down": "D"}[x] for x in changes)


class Curve(unittest.TestCase):
    def test_enclosures(self):
        self.assertEqual((t.gh.C, t.UPPER), (12364186100, 9579))
        self.assertEqual(t.ERROR.units(8), (1310438455, 1310438456))
        self.assertEqual(t.weights(t.W), (-1680, -1176, -5432, 2520, -840, 3444))
        stage, c, v = t.calibration(1)
        self.assertEqual((stage, c.units(6), v.units(6)),
                         (8, (126472762, 126491318), (13326340, 17010912)))
        self.assertGreater(c.lo/4-v.hi, F("14.6"))
        self.assertGreater(v.lo, t.ERROR.hi)
        changed = t.add(t.scale(8, t.W), t.scale(-1, t.R))
        # Stage eight alone cannot certify every adjacent comparison here.
        self.assertLess(c.lo/4+t.linear(changed, stage).lo, t.ERROR.lo)
        stage, c, residual = t.calibration(8)
        self.assertEqual((stage, c.units(6), residual.units(6)),
                         (9, (126479254, 126483894), (-8409010, -1035229)))
        self.assertGreater(c.lo, 126)
        self.assertGreater(residual.lo, -9)
        self.assertLess(residual.hi, 9)

    def test_direct_abscissas(self):
        for copies in (1, 8):
            digits = []
            for offset in range(-2, 3):
                point = rational(t.scale(-offset, t.R))
                if point is None:
                    digits.append(1)
                else:
                    x, _ = point
                    digits.append(len(str(max(abs(x.numerator), x.denominator))))
            self.assertEqual(digits, [55, 14, 1, 14, 55])
            for i, j in combinations(range(5), 2):
                observed = t.compare(1, 0, 0, copies, copies+i-2, copies+j-2)
                expected = ("equal" if digits[i] == digits[j] else
                            "up" if digits[i] < digits[j] else "down")
                self.assertEqual(observed, expected)

    def test_rescale_both(self):
        for copies in (1, 8):
            for i, j in combinations(range(-7, 8), 2):
                expected = "up" if i+j >= 0 else "down"
                for n, eps, eta, _ in CASES[:2]:
                    self.assertEqual(t.compare(n, eps, eta, copies, i, j, step=copies),
                                     expected)
        # Moving only the departure splits these cases on edge -2.
        self.assertEqual([t.compare(n, e, h, 8, -2, -1) for n, e, h, _ in CASES[:2]],
                         ["down", "up"])
        self.assertEqual(t.compare(-133, 1, 1, 8, -2, 0), "unknown")

    def test_four_copies_miss(self):
        # k=-2, n=-266, m=0. At the proposed site -2 the next
        # step on 4X-jR still goes down, even allowing for digit error.
        x = t.scale(-2, t.W)
        left = t.add(t.scale(4, x), t.scale(2, t.R))
        right = t.add(left, t.scale(-1, t.R))
        diff = tuple(b-a for a, b in zip(t.coefficients(left), t.coefficients(right)))
        delta = sum((h.scale(w) for h, w in zip(t.inputs(9), diff)),
                    t.gh.Interval(F(0), F(0)))
        self.assertLess(delta.hi, -30)
        self.assertLess(delta.hi, -t.ERROR.hi)

    def test_search_both_directions(self):
        for n in (0, -1, 1, -10**23, 10**23+1):
            for k, (e, h) in t.ACTIONS.items():
                for q in (1, 8):
                    m = n-133*k
                    expected = m if q == 1 else 8*m+k
                    found = t.find_turn(lambda j: t.compare(n, e, h, q, j, j+1))
                    self.assertEqual(found, expected)
        with self.assertRaises(ValueError):
            t.find_turn(lambda j: "unknown")


class Reader(unittest.TestCase):
    def test_cut_and_disclosures(self):
        for n, ep, et, word in CASES:
            single = t.play(n, ep, et, 1, -3, 2)
            self.assertEqual(letters(single["changes"]), "DDDUU")
            self.assertEqual(len(t.hear(single)["choices"]), 4)
            if n % 3 == 1:
                self.assertEqual(len(t.hear(single, residue_one=True)["choices"]), 2)
                across = t.compare(n, ep, et, 1, -1, 1)
                self.assertEqual(t.hear(single, residue_one=True, across=across)["choices"],
                                 [[ep, et]])
            full = t.play(n, ep, et, 8, -3, 2)
            self.assertEqual(set(full), {"copies", "start", "changes"})
            self.assertEqual(letters(full["changes"]), word)
            k = et-2*ep
            self.assertEqual(t.hear(full), dict(status="settled", turn=str(k),
                                                choices=[[ep, et]]))
            clipped = t.play(n, ep, et, 8, k-2, k+2, phase=True)
            self.assertEqual(letters(clipped["changes"]), "DDUU")
            self.assertEqual(t.hear(clipped), dict(status="settled", turn_phase=k % 4,
                                                   choices=[[ep, et]]))

    def test_same_clip_different_cycle(self):
        a = t.play(-265, 1, 0, 8, 4, 8)
        b = t.play(0, 0, 0, 8, -2, 2)
        self.assertEqual(a["changes"], b["changes"])
        self.assertEqual(int(a["start"]) % 6, int(b["start"]) % 6)
        self.assertNotEqual(int(a["start"]) % 4, int(b["start"]) % 4)
        # For each period check all residues of m, including periods > 8.
        for d in range(1, 65):
            possibilities = [set() for _ in range(d)]
            for m in range(d):
                for k in t.ACTIONS:
                    possibilities[(8*m+k) % d].add(k)
            self.assertEqual(all(len(x) <= 1 for x in possibilities), d % 4 == 0)

    def test_distant_label(self):
        n = 10**40+1
        j = 8*(n+133)-1
        strip = t.play(n, 1, 1, 8, j-1, j+1)
        self.assertEqual(strip["start"], str(j-1))
        self.assertEqual(t.hear(json.loads(json.dumps(strip)))["turn"], str(j))
        self.assertEqual(t.play(n, 1, 1, 8, j-1, j+1, phase=True),
                         t.play(-133, 1, 1, 8, -2, 0, phase=True))

    def test_unsettled(self):
        for edge, side in (("down", "right"), ("up", "left")):
            self.assertEqual(t.hear(dict(phase=0, copies=8, changes=[edge])),
                             dict(status="open", extend=side))
        base = dict(start="1", copies=8, changes=["down", "up"])
        self.assertEqual(t.hear(base), dict(status="conflict"))  # M=2
        # The phase discards precisely the extra check in this example.
        self.assertEqual(t.hear(dict(phase=1, copies=8, changes=base["changes"])),
                         dict(status="settled", turn_phase=2, choices=[[1, 0]]))
        self.assertEqual(t.hear(dict(base, changes=["up", "down"])),
                         dict(status="conflict"))
        for extra in (dict(k=0), dict(start=1), dict(start="-0"), dict(start="+1"),
                      dict(phase=2), dict(changes=[]), dict(copies=True),
                      dict(changes=["unknown"]), dict(copies=2)):
            with self.assertRaises(ValueError):
                t.hear({**base, **extra})
        for q, phase in ((1, 0), (8, 4), (8, False)):
            with self.assertRaises(ValueError):
                t.hear(dict(phase=phase, copies=q, changes=["down"]))
        with self.assertRaises(ValueError):
            t.hear(base, residue_one=True)
        with self.assertRaises(ValueError):
            t.play(0, 0, 0, 1, -3, 2, phase=True)

    def test_read_public_json_only(self):
        out = subprocess.check_output([sys.executable, "-B", str(Path(t.__file__)), "read"],
            input='{"phase":1,"copies":8,"changes":["down","up","up"]}', text=True)
        self.assertEqual(json.loads(out),
                         {"turn_phase": 2, "status": "settled", "choices": [[1, 0]]})


class Instrument(unittest.TestCase):
    def test_neighbour_turn(self):
        left = [[1+100, 14+100], [14, 1]]
        right = [[14, 1-300], [1, 14-300]]
        self.assertEqual((t.contrast(left), t.contrast(right)), (-26, 26))
        self.assertEqual(t.contrast([row[::-1] for row in left]), 26)

    def test_signal(self):
        data = {(r["centre"], r["radius"], r["kind"]): r for r in t.signal()}
        self.assertEqual(len(data), 22)
        self.assertEqual(data[1, 1, "offsets"]["table"], [[35, 2], [3, 18]])
        for kind in ("exact", "offsets"):
            self.assertEqual([data[x, 1, kind]["contrast"] for x in (0, 1, 2)], [0, 48, 96])
        for kind, pair in (("exact", [48, 96]), ("common", [56, 104]), ("site", [56, 112])):
            self.assertEqual([data[1, r, kind]["contrast"] for r in (1, 2)], pair)
        half = F(1, 2)
        self.assertEqual(data[half, half, "opposed"]["table"], [[4, 4], [4, 4]])
        self.assertEqual(data[1, half, "opposed"]["contrast"], 12)
        self.assertEqual(data[0, half, "exact"]["contrast"], 0)
        for item in t.public_signal():
            table = [[F(x) for x in row] for row in item["table"]]
            self.assertEqual(t.contrast(table), F(item["contrast"]))


if __name__ == "__main__":
    unittest.main()
