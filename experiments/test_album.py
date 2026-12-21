"""Evidence used by the two records and controls for the common count."""
import json
import unittest
from collections import defaultdict
from itertools import product
from pathlib import Path

from album import movements, recordings, slot
from tuning import ACTIONS


class Album(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.data = recordings()

    def test_actual_inputs(self):
        score = (Path(__file__).resolve().parents[1] / "docs/score.js").read_text()
        self.assertEqual(score, "export const score = " + json.dumps(self.data, indent=2) + ";\n")
        self.assertEqual(self.data["reference"]["start"], "0")
        for key, s in self.data["takes"].items():
            k = int(key)
            self.assertEqual(int(s["start"])+2, 8*(2-133*k)+k)
            self.assertEqual(s["changes"], self.data["reference"]["changes"])
        self.assertEqual(self.data["reference"]["changes"], ["down"]*2+["up"]*2)

    def test_listener(self):
        for delay in (0, 1):
            first, second, both = defaultdict(set), defaultdict(set), defaultdict(set)
            for origin, k in product(range(7), ACTIONS):
                a = slot(self.data["reference"], origin)
                b = slot(self.data["takes"][str(k)], origin, delay)
                first[a].add(k)
                second[b].add(k)
                both[a, b].add(k)
                self.assertEqual(movements(a, b, delay), ACTIONS[k])
            self.assertEqual(len(first), 7)
            self.assertEqual(len(second), 7)
            self.assertTrue(all(len(s) == 4 for s in [*first.values(), *second.values()]))
            self.assertEqual(len(both), 28)
            for a, b in product(range(1, 8), repeat=2):
                self.assertEqual(movements(a, b, delay) is None, (a, b) not in both)

    def test_same_sound_different_histories(self):
        for origin in range(7):
            a = slot(self.data["reference"], origin)
            b = slot(self.data["takes"]["-2"], origin)
            self.assertEqual(b, slot(self.data["takes"]["-1"], origin, 1))
            self.assertEqual(movements(a, b), (1, 0))
            self.assertEqual(movements(a, b, 1), (1, 1))
            self.assertEqual(movements(a, a), (0, 0))
            self.assertIsNone(movements(a, 1+(a+2) % 7))

    def test_hidden_origin(self):
        for d in range(1, 65):
            possible = defaultdict(set)
            for m, a, k in product(range(d), range(d), ACTIONS):
                possible[(m+a) % d, (8*m+k+a) % d].add(k)
            self.assertEqual(all(len(s) == 1 for s in possible.values()), d % 7 == 0)
