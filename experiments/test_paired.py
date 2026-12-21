"""Controls for the paired additive-reader exercise."""
import contextlib
import io
import unittest

from paired import choice, coordinates, label, run


class PairedTests(unittest.TestCase):
    def test_exact_replay(self):
        with contextlib.redirect_stdout(io.StringIO()):
            run()

    def test_lost_coordinate_on_rational_arrivals(self):
        origin = coordinates((0, 0, 0, 0))
        outside = coordinates((1, 1, 0, 5))
        self.assertEqual(origin, (0, 0, 0))
        self.assertEqual(outside, (0, 0, 1))
        self.assertEqual(label(*origin[:2]), label(*outside[:2]))
        self.assertTrue(choice(*origin)[0])
        self.assertTrue(choice(*outside)[0])

    def test_coarsening_fails(self):
        origin = coordinates((0, 0, 0, 0))
        neg_shift = coordinates((420, 0, 840, 0))
        self.assertEqual(label(*origin[:2]) % 4, label(*neg_shift[:2]) % 4)
        self.assertTrue(choice(*origin)[0])
        self.assertFalse(choice(*neg_shift)[0])
        self.assertEqual((neg_shift[0], (neg_shift[1]+4) % 16, neg_shift[2]), origin)

    def test_zero_flag_is_not_additive(self):
        plus = coordinates((1, 0, 0, 0))
        minus = coordinates((-1, 0, 0, 0))
        double = coordinates((2, 0, 0, 0))
        zero = coordinates((0, 0, 0, 0))
        self.assertFalse(choice(*plus)[0])
        self.assertFalse(choice(*minus)[0])
        self.assertFalse(choice(*double)[0])
        self.assertTrue(choice(*zero)[0])


if __name__ == "__main__":
    unittest.main()
