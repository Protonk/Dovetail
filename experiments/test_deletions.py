"""§12. Delete a reading before or after receiving named witnesses.

All candidates are binary subspaces. No assertion about realization by twists.
"""
from collections import Counter
from itertools import combinations, product
from unittest import TestCase

from one_pair import span
from test_back_to_13 import TABLE, U, V, row
from test_sol_13 import W, at17, readings
from twist_directions import dot


def spaces():
    return {span(bs) for k in range(5) for bs in combinations(W[1:], k)}


def vanishes(p, R):
    return all(not dot(x, row(p)) for x in R)


class StrikeOut(TestCase):
    @classmethod
    def setUpClass(cls):
        cls.spaces = spaces()
        cls.places = {p for line in TABLE for p, _ in line}
        cls.filled = {R for R in cls.spaces if len(readings(R, at17())) == 4}
        cls.proper = cls.filled - {W}
        cls.zero = {R: {p for p in cls.places if vanishes(p, R)}
                    for R in cls.filled}

    def test_count_twice(self):
        self.assertEqual(Counter(map(len, self.spaces)), {1:1, 2:15, 4:35, 8:15, 16:1})
        self.assertEqual(Counter(len(readings(R, at17())) for R in self.spaces),
                         {1:5, 2:3*(16-5), 4:67-5-3*(16-5)})
        self.assertEqual(Counter((len(R),len(self.zero[R])) for R in self.filled),
                         {(4,3):16, (8,1):12, (16,0):1})
        # Restoring the whole space makes every proposed universal exclusion fail.
        self.assertEqual(self.zero[W], set())

    def check_minimum(self, candidates, expected):
        tests = set().union(*(self.zero[R] for R in candidates))
        self.assertEqual(len(tests), expected)
        self.assertTrue(all(self.zero[R] & tests for R in candidates))
        for p in tests:
            R = tuple(x for x in W if not dot(x, row(p)))
            self.assertIn(R, candidates)
            self.assertEqual(self.zero[R], {p})
        return tests

    def test_all_named_lifts(self):
        self.check_minimum(self.proper, 12)
        A,B = ([x for x in W if readings([x], at17()) == {bit}]
               for bit in [(1,0),(0,1)])
        self.assertEqual((len(A),len(B)), (4,4))
        self.assertEqual({span(pair) for pair in product(A,B)},
                         {R for R in self.filled if len(R) == 4})
        for x,y in product(A,B):
            self.check_minimum({R for R in self.proper if x in R}, 6)
            pairs = {R for R in self.proper if x in R and y in R}
            self.assertEqual(len(pairs), 4)
            self.check_minimum(pairs, 3)

    def test_named_kernel_class(self):
        candidates = {R for R in self.proper if any(x in R for x in (U,V,U^V))}
        self.assertEqual(len(candidates), 12)
        self.check_minimum(candidates, 12)
        for x, line in zip((V,U^V,U), TABLE):
            self.assertEqual(self.check_minimum({R for R in candidates if x in R}, 4),
                             {p for p,_ in line})
