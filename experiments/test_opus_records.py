"""Transport the opening question to 118081. Global inputs in reports/opus-01/records.md."""
from itertools import combinations, product
from unittest import TestCase
from test_back_to_13 import D, dot, local_group, multiple, plus, record, rows, times_mod
from which_ten import symbol
import which_ten as curve

S = (5, 11, 13, 17)
R1 = ((3, 2), (5, 3), (3, 2), (2, 5))
R2 = (None, None, (3, 2), None)


def bit(p, point, r):
    if point is None:
        return 0
    a = D*r % p
    x, _ = point
    value = x-a if x != a else 3*a*a-6*D*a-1264*D*D
    sign = symbol(value, p)
    assert sign in (-1, 1)
    return int(sign == -1)


def bits(points):
    return tuple(bit(p, pt, r) for p, pt in zip(S, points) for r, _ in rows(p))


def reading(c):
    return tuple(dot(c, mask) for p in S for _, mask in rows(p))


class OpusRecords(TestCase):
    def test_five_binary(self):
        # The visitor's second example is on the original equation.
        masks = []
        for p in (47, 19, 13, 227, 113):
            group = curve.points(p)
            doubles = {curve.add(p, z, z) for z in group}
            self.assertEqual(2*len(doubles), len(group))
            masks.append(sum(1 << i for i, (x, y) in enumerate(curve.P)
                             if (x % p, y % p) not in doubles))
            if p == 47:
                z = (44, 34)
                self.assertIn(z, group - doubles)
                self.assertIsNone(curve.times(47, 8, z))
                self.assertIsNotNone(curve.times(47, 4, z))
        self.assertEqual(masks, [1, 2, 4, 8, 15])
        for four in combinations(masks, 4):
            self.assertEqual(len({tuple(dot(c, m) for m in four) for c in range(16)}), 16)
        self.assertFalse(any(tuple(dot(c, m) for m in masks) == (1, 0, 0, 0, 0)
                             for c in range(16)))

    def test_transport(self):
        groups = [local_group(p) for p in S]
        self.assertEqual(list(map(len, groups)), [10, 6, 8, 24])
        self.assertEqual([len({times_mod(p, 4, pt) for pt in g})
                          for p, g in zip(S, groups)], [5, 3, 2, 3])
        self.assertEqual([len({times_mod(p, 2, pt) for pt in g})
                          for p, g in zip(S, groups)], [5, 3, 4, 6])
        # For 4-descent the extra bits at 13 and 17 are independently correctable.
        self.assertEqual(len({reading(c)[2:] for c in range(16)}), 8)
        table = {reading(c): c for c in range(16)}
        self.assertEqual(len(table), 16)
        traces = {r: bits(r) for r in product(*groups)}
        passes = {r: table[b] for r, b in traces.items() if b in table}
        self.assertEqual(set(passes), {r for r, b in traces.items()
                                       if (sum(b[:3])+b[-1]) % 2 == 0})
        self.assertEqual(len(passes), 5760)
        self.assertEqual((passes[R1], passes[R2]), (2, 0))
        # K and T give all records permitted by their rational classes and O at 13.
        K, T = (record(S, i) for i in (8, 9))
        self.assertEqual(K, ((0, 1), (10, 7), None, (10, 4)))
        self.assertEqual(T, ((2, 2), (10, 7), None, (15, 13)))
        self.assertEqual((passes[K], passes[T]), (8, 9))
        rational = {plus(S, multiple(S, i, K), multiple(S, j, T))
                    for i in range(30) for j in range(60)}
        bound = {r for r, c in passes.items() if c in (0, 1, 8, 9)}
        self.assertEqual(len(bound), 1440)
        for level, expected in ((3, 1440), (4, 720), (5, 360)):
            image = {times_mod(13, 2**(level-2), pt) for pt in groups[2]}
            live = {r for r in bound if r[2] in image}
            self.assertEqual(len(live), expected)
            self.assertNotIn(R1, live)
            self.assertEqual(R2 in live, level == 3)
        self.assertEqual(live, rational)
        self.assertNotIn(R2, rational)

    def test_drop_5(self):
        # A quadratic twist at 5 either has the original order or its complement.
        from twist_directions import cubic
        self.assertEqual({1 + sum((y*y - cubic(x, d)) % 5 == 0
                                  for x, y in product(range(5), repeat=2))
                          for d in range(1, 5)}, {2, 10})
        self.assertEqual(len({reading(c)[1:] for c in range(16)}), 16)
