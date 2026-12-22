"""Opus's mixed game. Compare the ball argument with direct rival readings."""
from itertools import product
from math import inf
from unittest import TestCase

from three_fours import v


def forces_two(slips):
    """Each slip gives (site, valuation minus 3v(site), exact). Assume attainability."""
    if not slips:
        return False
    centre, depth, _ = max(slips, key=lambda slip: slip[1])
    if depth == inf:  # A prescribed zero fixes the rival root.
        return any((v(t-centre) != r if exact else v(t-centre) < r)
                   for t, r, exact in slips)
    holes = set()
    for t, r, exact in slips:
        if v(t-centre) < r:
            return True
        if exact:
            if r <= 0 or (r < depth and v(t-centre) > r):
                return True
            if r == depth:
                holes.add(t % 5**(depth+1))
    return len(holes) == 5


class MixedReadings(TestCase):
    def test_five_are_necessary(self):
        sites = (5, 10, 15, 20, 25)
        levels = [v(t**4 - 125*t**2) for t in sites]
        self.assertEqual(levels, [4, 4, 4, 4, 7])
        slips = [(t, level-3*v(t), True) for t, level in zip(sites, levels)]
        self.assertTrue(forces_two(slips))
        for i, c in enumerate(sites):
            row = [v(t**3*(t-c)) for t in sites]
            self.assertEqual([j for j in range(5) if levels[j] != row[j]], [i])
            # Keeping this reading as a floor also admits the rival.
            self.assertFalse(forces_two(slips[:i]+[(c, 1, False)]+slips[i+1:]))

    def test_mixed(self):
        sites = (5, 10, 15, 20, 25, 50, 175, -50)
        count = 0
        for a, b in product((0, 5, -25, 125), (0, 25, -125, 625, -2500)):
            levels = [v(t**4 + a*t**3 + b*t**2) for t in sites]
            radii = [level-3*v(t) for t, level in zip(sites, levels)]
            # One more digit decides every finite equality. Add each site
            # itself in case a retained observation fixes the root exactly.
            digits = 1+max([1]+[r for r in radii if r != inf])
            roots = set(range(0, 5**digits, 5)) | set(sites)
            full = (1 << len(roots)) - 1
            masks = []
            for t, level in zip(sites, levels):
                vals = [v(t**3*(t-c)) for c in roots]
                masks.append((full, sum(1 << j for j, x in enumerate(vals) if x >= level),
                              sum(1 << j for j, x in enumerate(vals) if x == level)))
            for choices in product(range(3), repeat=len(sites)):
                fit = full
                slips = []
                for i, choice in enumerate(choices):  # omit, give a floor, give equality
                    fit &= masks[i][choice]
                    if choice:
                        slips.append((sites[i], radii[i], choice == 2))
                self.assertEqual(forces_two(slips), fit == 0, slips)
                count += 1
        self.assertEqual(count, 131220)
