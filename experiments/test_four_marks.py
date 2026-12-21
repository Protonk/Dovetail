import unittest
from collections import Counter
from itertools import combinations, combinations_with_replacement
from four_marks import (G, T, ZERO, adaptive_labels, add, conflicting_point, distinguishes,
                  generated, is_chain, labels, nonempty_families, replies, subgroups, succeeds)


class Four(unittest.TestCase):
    def test_exhaustion_and_choices(self):
        groups = subgroups()
        self.assertEqual(len(groups), 22)
        self.assertEqual(Counter(len(labels(h)) for h in groups),
                         {0: 15, 1: 4, 2: 2, 4: 1})
        for h in groups:
            self.assertIn(ZERO, h)
            self.assertTrue(all(add(x,y) in h for x in h for y in h))
            self.assertEqual(T not in h, bool(labels(h)))
            self.assertEqual(conflicting_point((h,)) is None, bool(labels(h)))
            for k in range(4):
                self.assertEqual(succeeds(h, k), k in labels(h))

    def test_pairwise_incompatibility_of_maximal_models(self):
        models = [generated([(2*k, 1)]) for k in range(4)]
        for a,b in combinations(models, 2):
            point = conflicting_point((a,b))
            self.assertIsNotNone(point)
            self.assertTrue(point in a and add(point,T) in b
                            or point in b and add(point,T) in a)

    def test_unknown_subgroup(self):
        h0, h2 = (generated([(2*k,1)]) for k in (0,2))
        x = (0,1)
        self.assertTrue(x in h0 and add(x,T) in h2)
        self.assertNotIn(add(x,T), h0)
        self.assertNotIn(x, h2)
        self.assertEqual(labels(h0), {0})
        self.assertEqual(labels(h2), {2})

    def test_feasible_family(self):
        feasible = [h for h in subgroups() if T not in h]
        chains = Counter()
        for family in nonempty_families(feasible):
            common = set.intersection(*(set(labels(h)) for h in family))
            chain = is_chain(family)
            self.assertEqual(conflicting_point(family) is None, bool(common))
            self.assertEqual(bool(common), chain)
            if chain:
                chains[len(family)] += 1
        self.assertEqual(chains, {1: 7, 2: 10, 3: 4})


    def test_two_adaptive_queries(self):
        for h in subgroups():
            if T not in h:
                self.assertTrue(adaptive_labels(h))
                self.assertLessEqual(adaptive_labels(h), labels(h))
        self.assertEqual(replies(generated([(0, 1)]), (0, 2)), (True,))
        self.assertEqual(replies(generated([(2, 1)]), (0, 2)), (False,))

    def test_fixed_query_lower_bound(self):
        models = [generated([(2*k, 1)]) for k in range(4)]
        for size in (1, 2):
            for sites in combinations_with_replacement(G, size):
                self.assertFalse(distinguishes(models, sites), sites)
        self.assertTrue(distinguishes(models, ((0, 2), (0, 1), (2, 1))))
