"""Replay Hazel's calls, competing histories and the oral exercise offline."""
from collections import defaultdict
from datetime import datetime
from itertools import product
from pathlib import Path
import sys
import unittest

import hints
import which_square as sq
from return_entry import A, B, project
from twist_directions import dot, rows

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))
from onboarding.detective import desk
from reports.hints import play, reader
sys.path.pop(0)

RUN = ROOT / "reports/sol-18/desk"


def pages(start, word):
    rows = list(map(reader.marks, reader.visits(start, word)))
    return tuple((m[3], n[2]) for m, n in zip(rows, rows[1:]))


class Hazel(unittest.TestCase):
    def test_deal(self):
        plan, start, word = play.sealed(RUN / "books")
        self.assertEqual((plan, start, word), (hints.Schedule("none", 1), 0, "RT"))
        for i, (opening, _, actual, trials) in enumerate(hints.history(plan, start, word), 1):
            self.assertEqual((opening, actual.last), pages(start, word)[i-1])
            for phase, last in (("early", None), ("last", actual.last)):
                reply = desk.load(desk.entry(RUN, f"{i}-{phase}"))
                options = hints.possibilities(trials, last)
                self.assertEqual(reply["call"], "?" if len(options) == 2 else actual.answer)
        entries = list(desk.load(RUN / "pages.json")["pages"])
        files = [desk.entry(RUN, key) for key in entries]
        files.insert(entries.index("2-early"), RUN / "books/after-0001.json")
        stamps = [datetime.fromisoformat(desk.load(p)["utc"]) for p in files]
        self.assertTrue(all(a < b for a, b in zip(stamps, stamps[1:])))

    def test_the_unprinted_opening(self):
        # Determine the next opening before and after the first reveal.
        for s, r in product(range(2), repeat=2):
            possible = set()
            for w, e in product(range(16), "RT"):
                if pages(w, e) == ((s, r),):
                    opening = pages(w, e + "R")[1][0]
                    possible.add((e, opening, (w >> 2) & 1))
            self.assertEqual(possible, {("R", s, s ^ r), ("T", 1 ^ s, 1 ^ s ^ r)})

    def test_rivals(self):
        self.assertEqual(pages(0, "R"), pages(6, "T"))
        # Restore the solution, omit the first closing mark.
        self.assertEqual(pages(0, "RT"), ((0, 0), (0, 1)))
        self.assertEqual(pages(6, "RR"), ((0, 1), (0, 1)))
        # Skip a book and withhold both previous solutions.
        first, second = pages(0, "RRT"), pages(6, "TTR")
        self.assertEqual(first[::2], second[::2])
        self.assertEqual(first[::2], ((0, 0), (0, 1)))
        self.assertNotEqual(first[1][0], second[1][0])

    def test_change_of_rival(self):
        ends = []
        for w, letter in ((0, "R"), (6, "T"), (15, "T")):
            start = hints.START[w]
            middle, end = hints.crossing(start, letter)
            self.assertEqual(tuple(map(project, (start, middle, end))), (B, A, B))
            self.assertEqual((sq.mark(middle, 263), sq.mark(end, 1321)), (0, 0))
            ends.append(end)
        self.assertEqual(ends, [sq.X, hints.START[4], sq.neg(sq.X)])
        self.assertEqual([sq.mark(z, 1193) for z in ends], [0, 1, 0])

    def test_departure_publications(self):
        # Replay the oral with the class operations. Do not pass the
        # intervening marks or the author's letters to the later reader.
        for n in (2, 3, 4):
            full = [defaultdict(set) for _ in range(16)]
            missing = [defaultdict(set) for _ in range(16)]
            for w, word in product(hints.START, product("RT", repeat=n)):
                z = hints.START[w]
                book = []
                for letter in word:
                    middle, z = hints.crossing(z, letter)
                    book.append((sq.mark(middle, 263), sq.mark(z, 1321)))
                for m in range(16):
                    bit = dot(w, m)
                    full[m][bit, book[0], book[-1]].add(word[-1])
                    missing[m][bit, book[0][1], book[-1]].add(word[-1])

            def works(tables):
                return {m for m, table in enumerate(tables)
                        if all(len(options) == 1 for options in table.values())}

            self.assertEqual(works(full), set(range(16)) if n == 2 else {4, 11})
            self.assertEqual(works(missing), set(range(16)) if n == 2 else {4})

    def test_opposite_departures(self):
        self.assertEqual(rows(47)[0][1] ^ rows(233)[0][1], 4)
        self.assertEqual(rows(1321)[0][1], 11)
        # Hazel's example for the 1321 bit, then all departure abscissae.
        for w, word, other in ((4, "RRR", "RTT"), (13, "RRT", "RTR")):
            left, right = pages(0, word), pages(w, other)
            self.assertNotEqual(left[0][0], right[0][0])
            self.assertEqual((left[0][1], left[2]), (right[0][1], right[2]))
            self.assertNotEqual(word[2], other[2])
            self.assertEqual(dot(11, w), dot(11, 0))
            self.assertNotEqual(dot(4, w), dot(4, 0))
        for w, z in hints.START.items():
            self.assertEqual(hints.START[w ^ 13], sq.neg(z))
            self.assertNotEqual(dot(4, w), dot(4, w ^ 13))
            self.assertEqual(dot(11, w), dot(11, w ^ 13))
