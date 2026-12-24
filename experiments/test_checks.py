from fractions import Fraction as F
from unittest import TestCase
from curves import Curve, cubes, relation
from walk import Evidence, accumulate, dates, histories, reports, run, validate
from reader import Reply, foil, query, reader, run as observe
from controls import bad_tail, weights, coverage
from small import MODELS, coefficients, enclosure


def trace(name, budget=5, stop=False, delay=0, guard=False):
    return run(histories(delay, budget)[name], budget, stop, guard)


class Streams(TestCase):
    def test_two_dates(self):
        history = [(2,6)] + [(4,4)]*5
        for extra in ({}, {2:(4,None)}, {3:(None,4)}, {4:(5,3)}):
            self.assertTrue(all(row[-1] is None for row in dates(reports(history),extra)))
        old = list(dates(reports(history),{3:(4,None),4:(None,4)}))
        self.assertEqual([r[-1] for r in old], [None]*4+[(1,4)]*2)
        self.assertEqual(old[:3],list(dates(reports(history[:3]),{})))
        self.assertEqual(list(dates(reports([(0,None),(0,0)]),{0:(0,None)}))[-1][-1],(1,1))
        self.assertEqual(list(dates(reports([(0,1),(0,1)]),{1:(0,1)}))[-1][-1],(0,1))
        for later in ((5,4),(4,2)):
            with self.assertRaisesRegex(ValueError,"date 6"):
                list(dates(reports(history+[later]),{3:(4,4)}))

    def test_hidden(self):
        self.assertEqual(trace("meeting", stop=True), trace("later", stop=True))
        self.assertEqual(trace("meeting")[2:4], (2, None))
        self.assertEqual(trace("later")[2:4], (2, 3))
        self.assertEqual(trace("later", 22, delay=19)[3], None)
        self.assertEqual(trace("later", 23, delay=19)[3], 22)
        self.assertEqual(trace("later", stop=True, guard=True)[4], "a = b = 2")
        self.assertIn("contradicted", trace("later", guard=True)[4])

    def test_jump(self):
        for stop in (True, False):
            self.assertEqual(trace("jump", stop=stop)[2:4], (2, 2))

    def test_timeout(self):
        for n in (0, 1, 3, 21):
            self.assertEqual(trace("separated", n), trace("postponed", n))
            self.assertIn("timeout", trace("separated", n)[4])

    def test_prefix(self):
        def stream():
            yield (0, 0)
            raise AssertionError("peeked past prefix")
        run(stream(), 1, False)
        run(stream(), 4, True)

    def test_rejection(self):
        for bad in [[(1, 2), (0, 2)], [(0, 1), (0, 2)], [(0, 1), (0, None)]]:
            self.assertRaises(ValueError, run, bad, 2, False)
        for interval in [(0, 1), (-1, 0), (-1, 1), (0, 0), (2, 1)]:
            self.assertRaises(ValueError, validate, Evidence(0, "derivative", 3, interval))
        self.assertRaises(ValueError, validate, Evidence(0, "points", 2, (-3, -2)))

    def test_dates(self):
        log = [[], [Evidence(1, "derivative", 7, (F(1, 1000), 1))],
               [Evidence(2, "derivative", 8, (-1, -1))],
               [Evidence(3, "derivative", 2, (1, 2))]]
        self.assertEqual(list(accumulate(log)), [(0, None), (0, 7), (0, 7), (0, 2)])
        self.assertRaises(ValueError, list, accumulate(log[1:]))

    def test_missing_hypotheses(self):
        # Repeat two phases. Each optimum recurs, but they never coincide.
        for a, b, phases in [(1, 0, [(1, 1), (0, 0)]), (1, 1, [(1, 2), (0, 1)])]:
            self.assertEqual((max(x for x, y in phases), min(y for x, y in phases)), (a, b))
            self.assertTrue(all(x <= y for x, y in phases))
            self.assertFalse(any(x == a and y == b for x, y in phases))
            if a == b:
                self.assertTrue(all(x < y for x, y in phases))
        self.assertIsNone(run([(0, 1)], 1, False)[2])


class Arithmetic(TestCase):
    def test_cubes(self):
        e, p = cubes(2, 1, 1)
        self.assertEqual(p, (12, 0))
        self.assertIsNone(e.add(p, p))
        self.assertFalse(e.excludes_torsion(p))
        self.assertFalse(e.excludes_torsion(None))
        e, p = cubes(9, 1, 2)
        r = e.add(p, p)
        self.assertEqual(p, (36, -108))
        self.assertEqual(r, (252, 3996))
        self.assertEqual(e.add(r, p), (73, -595))
        self.assertTrue(e.excludes_torsion((73, -595)))
        self.assertRaises(ValueError, cubes, 0, 1, -1)
        self.assertRaises(ValueError, cubes, 9, 1, 1)

    def test_dependence(self):
        e, p, q = Curve(-36, 0), (12, 36), (-3, 9)
        self.assertEqual(e.add(p, (0, 0)), q)
        self.assertEqual(e.add(p, p), (F(25, 4), F(-35, 8)))
        self.assertRaisesRegex(ValueError, "dependent", relation, e, p, q)
        self.assertRaisesRegex(ValueError, "invalid", relation, e, p, (-3, 10))
        self.assertRaises(ValueError, e.add, None, (-3, 10))
        self.assertRaises(ValueError, Curve, 0, 0)

    def test_foil(self):
        e = Curve(-1, 0)
        log, answer = observe(e)
        self.assertEqual([r.p for r in log], [3, 5, 7, 11])
        self.assertEqual(reader(log[:3]), 11)
        self.assertRaises(ValueError, reader, log[:3][::-1])
        self.assertRaises(ValueError, reader, log[:3]+(Reply(13, None),))
        self.assertEqual(reader((Reply(3, None),)+log[1:3]), 13)
        self.assertEqual(observe(foil(log)[1]), (log, answer))
        for transcript, expected in [((), 1), (log, 1155), (log+log, 1155)]:
            m, f = foil(transcript)
            self.assertEqual(m, expected)
            self.assertNotEqual(f.B, e.B)
            self.assertEqual(f.disc, 64-432*m**4)
            self.assertEqual(f.add((0, m), (0, m))[0], F(1, 4*m*m))
            for r in transcript:
                self.assertNotEqual(f.disc % r.p, 0)
                self.assertEqual(query(f, r.p), r)

    def test_boundary(self):
        e = Curve(-1, 0)
        for bad in (e, (e,), (Reply(3, (-1, 0)),), (Reply(3, (2, 9)),)):
            self.assertRaises(ValueError, reader, bad)
        self.assertRaises(TypeError, reader, (), e)
        for p in (2, 4, 9, 1):
            self.assertRaises(ValueError, query, e, p)

    def test_exact_controls(self):
        bad_tail()
        self.assertEqual(weights(3, 2), (F(1, 5), F(1, 9)))
        self.assertEqual(coverage({0, 2}), [1]*4)
        self.assertEqual(coverage({0, 1}), [1, 2, 1, 0])

    def test_pi(self):
        def partial(q, n):
            return sum(F((-1)**j, (2*j+1)*q**(2*j+1)) for j in range(n))
        # Alternating series for Machin's identity at 1/5 and 1/239.
        lower = 16*partial(5, 12) - 4*partial(239, 13)
        upper = 16*partial(5, 13) - 4*partial(239, 12)
        self.assertTrue(F(3141592653589793, 10**15) < lower < upper <
                        F(3141592653589794, 10**15))

    def test_analytic(self):
        for r, (n, a, b, _) in enumerate(MODELS):
            w, c = coefficients(n, a, b, 48)
            self.assertEqual(w, (-1)**r)
            self.assertGreater(enclosure(n, c, r)[0], 0)
            if r == 2:
                lo, hi = enclosure(n, c, 0)
                self.assertTrue(lo < 0 < hi)
