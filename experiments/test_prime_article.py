"""Read the actual circle article and the parameter list shipped in the game."""
from fractions import Fraction
from itertools import combinations
import json
from pathlib import Path
import re
import unittest

import prime_figures
import which_prime as game

ROOT = Path(__file__).resolve().parents[1]
PAPER = ROOT / "paper"
ARTICLE = (PAPER / "which-prime.md").read_text()
PAGES = ARTICLE.split("<!-- page -->")


def pin_table(page):
    rows = [line.strip("|").split("|") for line in page.splitlines()
            if line.startswith("| ")]
    return [[cell.strip().strip("$") for cell in row] for row in rows[1:]]


class PrimeArticle(unittest.TestCase):
    def test_printed_points(self):
        self.assertEqual(len(PAGES), 8)
        rows = pin_table(PAGES[1])
        self.assertEqual([int(row[0]) for row in rows],game.cyclic_order(game.TWELVE))
        for pin,parameter,x,y,at7,at11 in rows:
            t = Fraction(parameter)
            self.assertEqual(t,game.TWELVE[int(pin)])
            a,b,c = game.point(t)
            self.assertEqual((Fraction(x),Fraction(y)),(Fraction(a,c),Fraction(b,c)))
            for p,cell in [(7,at7),(11,at11)]:
                u,v = game.reduce_at(t,p)
                self.assertEqual(cell,f"({u},{v})")

    def test_published_instruments(self):
        page = (ROOT/"docs/which-prime.html").read_text()
        data = re.search(r"const ts=(\[.*\]);",page)[1]
        self.assertEqual(tuple(Fraction(a,b) for a,b in json.loads(data)),game.TWELVE)
        self.assertIn("(x-2y)(x-y)(3x-y)(x+y-1)>0.",PAGES[2])
        self.assertIn("x-2*y,x-y,3*x-y,x+y-z",page)
        for name,draw in [("pairs",prime_figures.pair_sheet),
                          ("orders",prime_figures.order_sheet),
                          ("cuts",prime_figures.cut_sheet),
                          ("eight",prime_figures.eight_sheet)]:
            with self.subTest(name=name):
                self.assertIn(f"(prime-{name}.svg)",ARTICLE)
                self.assertEqual((PAPER/f"prime-{name}.svg").read_text(),draw())

    def test_three_primes(self):
        self.assertIn("$t=0,7,18$",PAGES[4])
        ts = tuple(map(Fraction,[0,7,18]))
        primes = [7,11,3]
        for p,edge in zip(primes,[(0,1),(1,2),(0,2)]):
            self.assertEqual(game.collisions(ts,[p]),{edge})
        for pair in combinations(primes,2):
            self.assertEqual(len(game.working_masks(3,game.collisions(ts,pair))),2)
        self.assertEqual(game.working_masks(3,game.collisions(ts,primes)),[])

    def test_offsets(self):
        for page,order in [(PAGES[6],game.SIX),(PAGES[7],game.EIGHT)]:
            signs = pin_table(page)[0][1:]
            self.assertEqual(len(signs),sum(map(len,order)))
            for quadrant,offsets in zip(["++","-+","--","+-"],order):
                self.assertEqual([signs[i] for i in offsets],[quadrant]*len(offsets))
        self.assertEqual(pin_table(PAGES[7])[-1][1:],
                         [f"{a},{b}" for a,b in game.EIGHT])
        # Swapping the southwest pins preserves both named tests and
        # the forced marking, but loses two changes in a single block.
        swapped = [0,3,2,5,1,6,4,7]
        self.assertEqual(game.price(game.marking(85,8),swapped),3)
