"""§§10–11. Check the chords, including the exceptional root in §1."""
from pathlib import Path
from unittest import TestCase

from chords import chord, svg, value
from twist_directions import rows
from which_ten import symbol


class Chords(TestCase):
    def test_gap_and_translation(self):
        self.assertEqual(value(1,-15), 0)
        self.assertEqual(chord(6), [(4,3), (38,207)])
        self.assertEqual(chord(-5), [(-7,25), (27,-145)])
        self.assertEqual(chord(3), [(5,-3), (7,3)])
        self.assertEqual([x+11 for x,_ in chord(-5)], [x for x,_ in chord(6)])
        (root, mask), = rows(19)
        self.assertEqual((root,mask), (6,2))
        for t,sign in [(6,-1),(-5,1),(3,-1)]:
            (a,_),(b,_) = chord(t)
            self.assertEqual((b-a)**2, t**4+2*t**3-3*t*t-120*t+256)
            self.assertEqual([symbol(4*x-root,19) for x in (a,b)], [sign]*2)
        with self.assertRaises(ValueError):
            chord(1)

    def test_horizontal(self):
        self.assertEqual(chord(0), [(-8,-15), (8,-15)])
        self.assertEqual((4*(-8)-6)%19, 0)
        self.assertEqual((3*6**2-6*6-1264)%19,5)
        self.assertEqual(symbol(5,19),symbol(4*8-6,19))
        self.assertEqual(symbol(5,19),1)

    def test_drawing(self):
        # Keep the exact labels in sync. Rounding the sampled real locus
        # can depend on the host math library, so do not compare its pixels.
        drawing = (Path(__file__).resolve().parents[1]/"paper/chords.svg").read_text()
        def labels(s):
            return [v for v in s.splitlines() if v.startswith(("<text", "<circle"))]
        self.assertEqual(labels(drawing), labels(svg()))
