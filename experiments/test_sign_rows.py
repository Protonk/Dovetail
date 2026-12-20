from contextlib import redirect_stdout
from io import StringIO
from itertools import combinations, product
import unittest

import shared_heights as h
import sign_rows as sr


def dot(u, v):
    return sum(x*y for x, y in zip(u, v))


class Instructions(unittest.TestCase):
    def setUp(self):
        self.box = h.height_box(h.gram_line())
        self.corners = list(product(*self.box))

    def test_replay(self):
        first = StringIO()
        with redirect_stdout(first):
            sr.report()
            sr.copies()
        self.assertEqual(first.getvalue(), (h.ARCHIVE / "sign-first.txt").read_text())
        more = StringIO()
        with redirect_stdout(more):
            sr.split()
        self.assertEqual(more.getvalue(), (h.ARCHIVE / "sign-split.txt").read_text())

    def test_same_command_two_triples(self):
        self.assertEqual(sr.verdict((-2, 0)), "yes")
        self.assertEqual(sr.verdict((0, 2)), "?")
        common = set(product((1,), (1,-1), (1,-1)))
        for j, points in sr.triples():
            answers = {}
            for row in sr.rows(2):
                signs = row[:3]
                joint, separate = sr.bounds(points, signs, self.corners)
                answers[sr.word(signs)] = sr.verdict(joint)
                if joint[1] > 0:
                    common.discard(signs)
                self.assertLessEqual(separate[0], joint[0])
                self.assertLessEqual(joint[1], separate[1])
                if j == 32 and signs == (1,-1,1):
                    self.assertLess(joint[1], 0)
                    self.assertGreater(separate[1], 0)
                    self.assertEqual(h.millionths(joint, 64**2*h.UNIT), (-7065, -7))
            self.assertEqual(answers, {"+++": "yes" if j == 31 else "no",
                                       "++-": "no" if j == 31 else "yes",
                                       "+-+": "yes", "+--": "?"})
        self.assertEqual(common, {(1,-1,1)})

    def test_polarization_and_column_cancellation(self):
        for _, points in sr.triples():
            for t in self.corners:
                g = h.matrix(t, points)
                total = 0
                for w in sr.rows(2):
                    actual = sr.excess(points, w[:3], t)
                    self.assertEqual(actual, sum(w[i]*w[j]*g[i][j]
                                                 for i,j in combinations(range(3), 2)))
                    total += actual
                self.assertEqual(total, 0)

    def test_free_one_input(self):
        # Maximize directly over endpoints, without the coefficient rule in --split.
        points = dict(sr.triples())[32]
        def terms(t):
            g = h.matrix(t, points)
            return -g[0][1], g[0][2], -g[1][2]

        shared = max(sum(terms(t)) for t in self.corners)
        self.assertEqual(shared, -30789620120)
        for i, (lo, hi) in enumerate(self.box):
            def apart(t):
                a, b = [terms(t[:i]+(x,)+t[i+1:]) for x in (lo, hi)]
                return sum(max(l, r) for l,r in zip(a,b))
            best = max(apart(t) for t in self.corners)
            coeffs = [row[i] for row in sr.split_terms()]
            penalty = min(sum(max(c,0) for c in coeffs), sum(max(-c,0) for c in coeffs))
            self.assertEqual(best - shared, penalty*(hi-lo))
            self.assertEqual(best > 0, i < 5)


class DisjointBlocks(unittest.TestCase):
    def test_rows_and_shifts(self):
        for k in range(5):
            a = 2**k
            rows = sr.rows(k)
            self.assertEqual(len(set(rows)), a)
            self.assertEqual(rows[0], (1,)*a)
            self.assertTrue(all(len(w) == a for w in rows))
            self.assertTrue(all(dot(x,y) == 0 for x,y in combinations(rows,2)))
            self.assertTrue(all(sum(w) == 0 for w in rows[1:]))
            available = {tuple(int(i == j) for i in range(a)) for j in range(a)}
            used = set(available)
            tests = list(sr.comparisons(k))
            self.assertEqual(2*len(tests), a*k)
            for u,v,p,m in tests:
                available.remove(u)
                available.remove(v)
                self.assertEqual(p, tuple(x+y for x,y in zip(u,v)))
                self.assertEqual(m, tuple(x-y for x,y in zip(u,v)))
                self.assertTrue(all(x*y == 0 for x,y in zip(u,v)))
                available.update((p,m))
                used.update((p,m))
            self.assertEqual(available, set(rows))
            self.assertEqual(len(used), a*(k+1))

    def test_cumulative_error_is_sharp(self):
        # Each join spends exactly e. The initial costs can differ.
        for k,e in product(range(5), (0, 3)):
            a = 2**k
            costs = {tuple(int(i == j) for i in range(a)): j+1 for j in range(a)}
            budget = sum(costs.values())
            for u,v,p,m in sr.comparisons(k):
                costs[p] = costs[u]+costs[v]+e
                costs[m] = costs[u]+costs[v]
            self.assertEqual(sum(costs[w] for w in sr.rows(k)),
                             a*budget + a*(a-1)*e//2)

    def test_interchangeable_blocks(self):
        def profile(w):
            return (w.count(1), w.count(-1))

        for k in range(1, 6):
            tests = list(sr.comparisons(k, interchangeable=True))
            self.assertEqual(len(tests), 2*k-1)
            self.assertTrue(set(tests) <= set(sr.comparisons(k)))
            known = {(1, 0)}
            for u,v,p,m in tests:
                self.assertIn(profile(u), known)
                self.assertIn(profile(v), known)
                known.update([profile(p), profile(m)])
            self.assertEqual(len(known), 1+2*k)
            self.assertTrue(all(profile(w) in known for w in sr.rows(k)))

    def test_mismatched_sides(self):
        # The second stage silently increases the same two-slot costs.
        charged = {}
        mismatches = set()
        for u,v,p,m in sr.comparisons(2):
            if sum(x != 0 for x in u) == 1:
                old, new = 1, 2
            else:
                old, new = 3, 6
            for side in (u,v):
                if side in charged and charged[side] != old:
                    mismatches.add(side)
            charged[p] = charged[m] = new
            self.assertEqual(new+new, 2*(old+old))
        self.assertEqual(len(mismatches), 4)
        self.assertTrue(all(charged[w] > 4 for w in sr.rows(2)))

    def test_omit_any_one(self):
        for k in range(1, 5):
            a = 2**k
            table = sr.rows(k)
            for omitted in table:
                def c(x):
                    return sr.omitted_cost(x, omitted)
                for u,v,p,m in sr.comparisons(k):
                    self.assertEqual(c(p)+c(m), 2*(c(u)+c(v)))
                self.assertEqual([w for w in table if c(w) <= a*a], [omitted])

    def test_balanced_representative_needs_symmetry(self):
        p,b,other,_ = sr.rows(2)
        self.assertEqual((sum(b), sum(other)), (0, 0))
        self.assertEqual([sr.omitted_cost(w, other) for w in (p,b,other)], [20,20,4])
        for cost in (lambda w: sr.omitted_cost(w, p),
                     lambda w: dot(w,w)+sum(w)**2):
            budget = 4*cost((1,0,0,0))
            self.assertEqual(cost(p)+3*cost(b), 4*budget)
            self.assertEqual([cost(w) for w in sr.rows(2)[1:]], [cost(b)]*3)

    def test_any_three_preselected_rows(self):
        # Up to overall sign there are eight choices, hence 56 three-row lists.
        choices = list(product((1,), *[(1,-1)]*3))
        for chosen in combinations(choices, 3):
            z = next(z for z in product((-1,0,1), repeat=4)
                     if any(z) and all(dot(z,w) == 0 for w in chosen))
            size = dot(z,z)

            def cost(x):
                return (2*size*dot(x,x) + sum((a*b)**2 for a,b in zip(z,x))
                        - dot(z,x)**2)

            units = [tuple(int(i == j) for i in range(4)) for j in range(4)]
            self.assertEqual([cost(x) for x in units], [2*size]*4)
            self.assertEqual([cost(x) for x in chosen], [9*size]*3)
            self.assertLessEqual(min(map(cost, sr.rows(2))), 8*size)
