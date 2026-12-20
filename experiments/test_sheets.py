import unittest
from collections import Counter
from itertools import product
from xml.etree import ElementTree as ET

from crossings import UNKNOWN, after, compare, cross, fork, forget, walk
from sheets import OUT, figures
from stein_walks import D, H, O, W, advance, ask, inventory, joint, read, readers, scale, two_walks, words
import which_ten as curve
import frobenius


def step(x, delta):
    return x + delta


class Sheets(unittest.TestCase):
    def test_three_directions(self):
        self.assertEqual(len(curve.points(3)), 7)
        for places, basis, expected in (((17, 5), (0, 1, 3), 8),
                                        ((17, 5), (0, 1, 2), 4),
                                        ((17, 5, 11), (0, 1, 2, 3), 16)):
            # Represent a coset by the entire subset of the local group.
            def measure(p, v):
                z = read(p)(v)
                return frozenset(curve.add(p, z, curve.add(p, t, t)) for t in curve.points(p))

            seen = set()
            for bits in product((0, 1), repeat=len(basis)):
                v = [0]*4
                for k, b in zip(basis, bits):
                    v[k] = b
                seen.add(tuple(measure(p, tuple(v)) for p in places))
            self.assertEqual(len(seen), expected)

    def test_two_graphs(self):
        self.assertEqual(frobenius.count(13), (20, 160, -6, 10))
        self.assertEqual(frobenius.count(19), (28, 336, -8, 26))

    def test_independent_clocks(self):
        a = walk(5, [1, -1], step)
        b = walk(0, [1], step)
        s = cross(a, b, lambda x: x-5, lambda y: y)
        self.assertEqual(list(s.indices()), [(0, 0), (1, 1), (2, 0)])
        self.assertEqual(s.pair(2, 0), (5, 0))
        self.assertEqual(list(a.edges()), [(5, 1, 6), (6, -1, 5)])
        for i in range(3):
            self.assertEqual(fork(a, i, [3], step), walk(5, a.moves[:i]+(3,), step))
        with self.assertRaises(IndexError):
            fork(a, 3, [], step)
        with self.assertRaises(ValueError):
            s & cross(a, fork(b, 0, [2], step), abs)
        self.assertEqual(compare(a, b, lambda x, y: x == y+5), s)

    def test_missing(self):
        a = walk(None, (UNKNOWN, 1), lambda x, y: y)
        s = cross(a, a, lambda v: v)
        self.assertIs(s[0, 0], True)
        self.assertIs(s[0, 2], False)
        self.assertIs(s[1, 1], UNKNOWN)
        self.assertEqual(s.count(UNKNOWN), 5)
        self.assertIs(forget(lambda x: UNKNOWN, len)(a), UNKNOWN)
        with self.assertRaises(TypeError):
            bool(s[1, 0])
        with self.assertRaises(TypeError):
            compare(a, a, lambda x, y: 1)
        for x in (True, False, UNKNOWN):
            for y in (True, False, UNKNOWN):
                u, v = (compare(a, a, lambda i, j: z) for z in (x, y))
                conjunction = False if False in (x, y) else True if x is y is True else UNKNOWN
                loss = False if x is False or y is True else True if x is True and y is False else UNKNOWN
                self.assertIs((u & v)[0, 0], conjunction)
                self.assertIs((u - v)[0, 0], loss)
        self.assertIn('#bc6613', s.svg(title='x < y & z'))
        ET.fromstring(s.svg(title='x < y & z'))

    def test_forgetting(self):
        a = walk(-2, [2, 2], step)
        exact = cross(a, a, lambda x: x)
        unsigned = cross(a, a, forget(lambda x: x, abs))
        self.assertEqual(list((unsigned - exact).indices()), [(0, 2), (2, 0)])
        f = after(iter([1]), step, abs)
        self.assertEqual((f(-2), f(2)), (1, 3))
        self.assertEqual(unsigned - cross(a, a, f), unsigned - exact)

    def test_two_clocks(self):
        self.assertEqual(joint(D), ((6, 8), (8, 7)))
        self.assertEqual(joint(H), (None, (8, 4)))
        for p, period in ((13, 10), (19, 14)):
            z = None
            for t in range(1, period+1):
                z = curve.add(p, z, read(p)(D))
                self.assertEqual(z is None, t == period)
        for k in range(3):
            x, y, both = two_walks(k)
            self.assertEqual((x.count(), y.count(), both.count()), (490, 350, (70, 0, 70)[k]))
            for i in range(70):
                for j in range(70):
                    self.assertEqual(x[i, j], (i-j) % 10 == 0)
                    self.assertEqual(y[i, j], (i-j+k) % 14 == 0)
                    self.assertEqual(both[i, j], k != 1 and (i-j-20*k) % 70 == 0)
        self.assertEqual(both.pair(40, 0), (scale(40, D), scale(2, H)))
        self.assertNotEqual(*both.pair(40, 0))

    def test_losing_the_ordinate(self):
        x, y, both = two_walks(1)
        abscissa = forget(read(19), lambda z: None if z is None else z[0])
        unsigned = cross(x.a, x.b, abscissa)
        self.assertGreater((unsigned - y).count(), 0)
        self.assertEqual(both, x & unsigned)

    def test_departs(self):
        a, b = words()
        self.assertEqual(a, walk(O, 'D'*70+'AB'+'D'*70, advance))
        self.assertEqual(b, walk(O, 'D'*70+'A'+'D'*70+'B', advance))
        self.assertEqual(Counter(a.moves), Counter(b.moves))
        self.assertEqual([a[-1], b[-1]], [scale(142, D)]*2)
        for p in (13, 19):
            self.assertEqual(inventory(a, read(p)), inventory(b, read(p)))
        self.assertNotEqual(inventory(a, joint), inventory(b, joint))
        self.assertEqual([len(set(map(joint, path))) for path in (a, b)], [71, 140])

    def test_continue(self):
        s, t = readers()
        self.assertEqual(s.a.states, (W, (0, 6, 11, 13), (0, 6), (0,)))
        self.assertEqual(s.b.states, (W, (0, 6, 11, 13), (0, 13), (0,)))
        self.assertEqual(list(s.indices()), [(i, i) for i in range(4)])
        self.assertEqual(list((s-t).indices()), [(2, 2)])
        x, y = s.pair(2, 2)
        self.assertEqual([ask(z, 5) for z in (x, y)], [(0, 6), (0,)])
        self.assertEqual([ask(z, 19) for z in (x, y)], [(0,), (0, 13)])
        # Confirm every reading independently by enumerating doubles in the group.
        for p in (5, 13, 17, 19):
            twice = {curve.add(p, z, z) for z in curve.points(p)} | {None}
            classes = tuple(c for c in W if read(p)(tuple(c >> j & 1 for j in range(4))) in twice)
            self.assertEqual(ask(W, p), classes)

    def test_public_figures(self):
        for name, content in figures().items():
            self.assertEqual((OUT / name).read_text(), content)
            if name.endswith('.svg'):
                ET.fromstring(content)
            else:
                self.assertEqual(content.count('<details class="visit">'), 4)
                self.assertEqual(content.count('<summary>Ask at '), 16)
                self.assertEqual(content.count('Different counts'), 2)
