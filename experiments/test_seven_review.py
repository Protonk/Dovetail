"""Controls for what can be recovered after publication."""
from itertools import product
import unittest

from seven_review import history, decode, MOVES, witnesses


class SevenReview(unittest.TestCase):
    def test_intersecting_translates(self):
        for x, y in product(range(7), repeat=2):
            self.assertTrue({(x+k) % 7 for k in MOVES} &
                            {(y+k) % 7 for k in MOVES})

    def test_privacy(self):
        for x, y, k in product(range(7), range(7), MOVES):
            self.assertEqual(history(x, 0, y-x-k, (k,))[1], [(x, y)])

    def test_adjacent_and_offsets(self):
        for n, a, b in product(range(7), repeat=3):
            for moves in product(MOVES, repeat=3):
                _, (p, q, r) = history(n, a, b, moves)
                self.assertEqual(decode(q[1]-p[1]), moves[1])
                self.assertEqual(decode(r[1]-q[1]), moves[2])
                d = (p[1]-q[0]) % 7
                self.assertEqual(d, (b-a) % 7)
                self.assertEqual(decode(r[1]-r[0]-d), moves[2])

    def test_gap(self):
        for gap in range(3, 10):
            for keep in (False, True) if gap >= 4 else (False,):
                left, right = witnesses(gap, keep_close=keep)
                _, a = history(*left)
                _, b = history(*right)
                self.assertEqual(a[0], b[0])
                self.assertEqual(a[-1], b[-1])
                self.assertNotEqual(left[-1][-1], right[-1][-1])
                if keep:
                    self.assertEqual(a[1][1], b[1][1])
                    self.assertNotEqual(a[1][0], b[1][0])

    def test_impossible_reading(self):
        with self.assertRaises(ValueError):
            decode(2)

    def test_change_the_instruments_on_friday(self):
        states, (first, second, _, fourth) = history(0, 0, 1, (-1, 0, 0, -1))
        self.assertEqual(states, [0, 1063, 8504, 68032, 545319])
        self.assertEqual(fourth, (6, 6))
        d = (first[1]-second[0]) % 7
        _, (changed,) = history(states[-2], 1, 0, (-1,))
        self.assertEqual(changed, (0, 5))
        with self.assertRaises(ValueError):
            decode(changed[1]-changed[0]-d)

    def test_shared_offset_is_extra_promise(self):
        self.assertEqual(history(0, 0, 1, (-1,))[1], history(0, 0, 0, (0,))[1])
