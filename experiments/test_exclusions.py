"""Exact controls for arbitrary words, forced actions and a common reversal."""
from collections import Counter
from itertools import combinations_with_replacement, product
from pathlib import Path
import subprocess
import sys
import unittest
from four_marks import G, T, ZERO, add, generated, labels, replies, subgroups
from exclusions import (MAXIMAL, calibrated_labels, certificate, complementary,
                        reversed_answers, reversed_distinguishes, scaled, transcript)


class Exclusions(unittest.TestCase):
    def test_all_transcripts_and_subgroups(self):
        counts = Counter()
        for h in subgroups():
            for first, second in product((False, True), repeat=2):
                k, a, b = transcript(first, second)
                self.assertEqual(a, add(scaled(b, 2), T))
                self.assertEqual(b, ((2*k+4) % 8, 1))
                self.assertEqual(all(certificate(h, first, second)[1]), k in labels(h))
                if T not in h:
                    self.assertFalse(a in h and b in h)
                    counts[(a in h, b in h)] += 1
        self.assertEqual(counts, {(False, False): 12, (True, False): 12,
                                  (False, True): 4})

    def test_each_exclusion_is_essential(self):
        for first, second in product((False, True), repeat=2):
            k, _, _ = transcript(first, second)
            expectations = ((MAXIMAL[k], (True, True, True)),
                            (MAXIMAL[(k+1) % 4], (True, False, True)),
                            (MAXIMAL[(k+2) % 4], (True, True, False)),
                            (generated([T]), (False, True, True)))
            for h, truth in expectations:
                self.assertEqual(certificate(h, first, second), (k, truth))

    def test_opposed_actions_on_multiples(self):
        feasible = [h for h in subgroups() if T not in h]
        for h, rival in product(feasible, repeat=2):
            for x in G:
                if x in h and add(x, T) in rival:
                    for n in range(-8, 9):
                        self.assertEqual(replies(h, scaled(x, n)), (True,))
                        self.assertEqual(replies(rival, scaled(x, n)), (n % 2 == 0,))
        free = generated([])
        x = (0, 1)
        self.assertEqual(replies(free, x), (False, True))
        self.assertEqual(replies(free, scaled(x, 2)), (False, True))
        self.assertEqual(replies(free, add(x, T)), (False, True))

    def test_global_reversal_bounds(self):
        for h in subgroups():
            if T not in h:
                self.assertTrue(calibrated_labels(h))
                self.assertLessEqual(calibrated_labels(h), labels(h))
        for h, x in product(MAXIMAL, G):
            self.assertEqual(reversed_answers(h, (x,)), {(False,), (True,)})
        for size in (1, 2, 3):
            for sites in combinations_with_replacement(sorted(G), size):
                self.assertFalse(reversed_distinguishes(sites), sites)
        self.assertTrue(reversed_distinguishes((ZERO, (0, 2), (0, 1), (2, 1))))

    def test_global_reversal_of_zero_trigger(self):
        h0 = MAXIMAL[0]
        first = (0, 2) not in h0
        second_site = (0, 1) if first else (2, 1)
        second = second_site not in h0
        self.assertEqual(replies(h0, second_site), (False, True))
        self.assertEqual(certificate(h0, first, second), (1, (True, False, True)))

    def test_complementary_counterfeit(self):
        for k, h in enumerate(MAXIMAL):
            self.assertTrue(complementary(k, ZERO))
            for x in G:
                self.assertNotEqual(complementary(k, x), complementary(k, add(x, T)))
                self.assertIn(complementary(k, x), replies(h, x))
            for rival in MAXIMAL:
                if rival != h:
                    self.assertTrue(any(complementary(k, x) not in replies(rival, x)
                                        for x in G))

    def test_calibrated_branch_only(self):
        for h in subgroups():
            if T in h:
                continue
            for flip, first_word, second_word in product((False, True), repeat=3):
                first = first_word ^ flip
                second = second_word ^ flip
                site = (0, 1) if first else (2, 1)
                branch_safe = (first in replies(h, (0, 2))
                               and second in replies(h, site))
                k, _, _ = transcript(first, second)
                self.assertEqual(k in labels(h), branch_safe)

        # A reversed speaker answers the calibrated branch correctly but fails elsewhere.
        origin_word = False
        first_word = second_word = False
        k, _, _ = transcript(first_word ^ (not origin_word),
                             second_word ^ (not origin_word))
        self.assertIn(k, labels(MAXIMAL[0]))
        self.assertNotIn(True ^ (not origin_word), replies(MAXIMAL[0], (0, 3)))

    def test_reader_command(self):
        script = str(Path(__file__).with_name("exclusions.py"))
        result = subprocess.run([sys.executable, "-B", script, "move", "move",
                                 "--model", "1"], capture_output=True, text=True)
        self.assertEqual(result.returncode, 0, result.stderr)
        self.assertIn("(4, 2) inside", result.stdout)
        self.assertIn("label fails", result.stdout)
        for args in (("yes", "stay"), ("stay",), ("--model", "zero")):
            result = subprocess.run([sys.executable, "-B", script, *args],
                                    capture_output=True, text=True)
            self.assertEqual(result.returncode, 2)
            self.assertIn("error:", result.stderr)
