"""Controls for the two reviewers in Which Ten? §13."""
from contextlib import redirect_stdout
from io import StringIO
from itertools import product
from pathlib import Path
import unittest
from xml.etree import ElementTree

import joint_figures
import joint_moves as game
from old_reviews import bit, book

PAPER = Path(__file__).resolve().parents[1] / "paper"
ZERO = (0, 0, 0, 0)


class JointMoves(unittest.TestCase):
    def test_reconstruct_every_account(self):
        # Choose the publication, then the moves. Solve backwards with
        # either fourth coordinate. Compare to the actual forward walks.
        for u, v in game.PAIRS:
            records = game.publications([(u, v)])
            self.assertEqual(len(records), 16)
            q = (u ^ v ^ (v >> 2)) & 1
            for card in product((0, 1), repeat=4):
                a, b, s, r = card
                i = a ^ (u & 1)
                k = a ^ b ^ q
                e = s ^ r ^ k
                expected = {game.Account(i + 2*(s ^ i ^ k ^ d) + 4*k + 8*d,
                                         (u, v), "RT"[e]) for d in (0, 1)}
                self.assertEqual(set(records[(), card]), expected)

    def test_publish_between_moves(self):
        stay, first, second, both = (0, 0), (1, 0), (0, 1), (1, 1)
        for split in (first, second, (13, 13)):
            records = game.publications([stay, split])
            self.assertEqual(set(game.verdicts(records).values()), {"RT"})
        self.assertIn(game.Account(5, first, "T"),
                      game.publications([stay, first])[(), ZERO])
        self.assertIn(game.Account(15, (13, 13), "T"),
                      game.publications([stay, (13, 13)])[(), ZERO])
        aligned = game.verdicts(game.publications([stay]))
        self.assertEqual(aligned, game.verdicts(game.publications([stay, both])))
        self.assertTrue(all(v in ("R", "T") for v in aligned.values()))
        # A known reversal is harmless. Neither pair is the unmoved pair.
        reversed_cards = game.verdicts(game.publications([first, second]))
        for key, v in reversed_cards.items():
            self.assertEqual({v, aligned[key]}, set("RT"))

    def test_each_response_list_and_the_four_rectangles(self):
        whole = game.verdicts(game.publications([(0, 0)]))
        for u in game.W:
            replies = [(u, v) for v in game.W if bit(233, v) == bit(47, u)]
            self.assertEqual(len(replies), 8)
            self.assertEqual(game.verdicts(game.publications(replies)), whole)
        for a, b in product((0, 1), repeat=2):
            left = [u for u in game.W if bit(47, u) == a]
            right = [v for v in game.W if bit(233, v) == b]
            block = set(product(left, right))
            self.assertEqual(len(block), 64)
            answers = game.verdicts(game.publications(block))
            self.assertTrue(all(len(v) == 1 for v in answers.values()))
            # Enlarge either list by any entry of the other parity.
            for u, v in game.PAIRS:
                if (u in left) != (v in right):
                    self.assertEqual(game.verdicts(game.publications([(u, v)])),
                                     {k: "R" if c == "T" else "T" for k,c in answers.items()})

    def test_every_earlier_opening(self):
        for past in ("R", "T", "RTTR", "TRTT", "T"*17):
            for allowed in [[(0,0), (1,1)], [(0,0), (1,0)]]:
                records = game.publications(allowed, past)
                self.assertEqual(len(records), 16)
                for (history, card), accounts in records.items():
                    s = card[2]
                    for i in reversed(range(len(past))):
                        s ^= int(past[i] == "T")
                        self.assertEqual(s, history[i])
                    self.assertEqual(len({a.decision for a in accounts}),
                                     1 if allowed[-1] == (1,1) else 2)

    def test_reachability(self):
        groups = list(game.components())
        self.assertEqual(groups, [(0, 1, 8, 9), (4, 5, 12, 13)])
        for w in game.W:
            self.assertIn(w & ~2, groups[bit(13, w)])
            # The quotient by <e1> forgets just coordinate zero.
            self.assertEqual(game.alternating(1, w), game.alternating(1, w ^ 4))
            marks = tuple(game.alternating(t, w) for t in (1, 4, 8))
            self.assertEqual(2*marks[0] + 8*marks[1] + 4*marks[2], w & ~1)

    def test_keeping_47_removes_every_horizontal_link(self):
        directions = [w for w in (1, 8) if not bit(47, w)]
        vertical = list(game.components(directions))
        self.assertEqual(vertical, [(0, 8), (1, 9), (4, 12), (5, 13)])
        self.assertEqual(len({(bit(47, w), bit(13, w)) for w, _ in vertical}), 4)
        for g in vertical:
            self.assertEqual(len({(bit(47, w), bit(13, w)) for w in g}), 1)
        for shifts in [[(0,0), (1,0)], [(0,0), (0,4)], [(0,0), (1,4)]]:
            answers = game.verdicts(game.publications(shifts))
            expected = 1 if shifts[-1] == (1,4) else 2
            self.assertEqual({len(v) for v in answers.values()}, {expected})

    def test_published_solution_and_reuse(self):
        # After disclosure, try both possible next returns. All 128
        # pairs on that side remain possible in each case.
        for accounts in game.publications(game.PAIRS).values():
            for letter in "RT":
                candidates = [a for a in accounts if a.decision == letter]
                self.assertEqual(len({a.shifts for a in candidates}), 128)
                self.assertEqual(len(candidates), 256)
                change = 2 if letter == "T" else 0
                for next_turn in "RT":
                    marks = {book(a.start ^ change, next_turn) for a in candidates}
                    self.assertEqual(len(marks), 1)

    def test_erase_the_message(self):
        for past in ("", "RTT", "TR"):
            free = game.publications([(0,0), (0,1)], past)
            self.assertEqual(set(game.verdicts(free).values()), {"RT"})
            handed = game.passed(past)
            self.assertEqual(len(handed), 8)
            for (_, (b,s,r)), accounts in handed.items():
                self.assertEqual(len(accounts), 4)
                self.assertEqual({a.decision for a in accounts}, {"RT"[b ^ s ^ r]})
                self.assertEqual({a.shifts for a in accounts}, {(0,0), (0,1)})
                for a in accounts:
                    self.assertEqual(a.shifts[1], bit(47, a.start))
                    self.assertEqual(b, bit(13, a.start))

    def test_paper(self):
        output = StringIO()
        with redirect_stdout(output):
            game.audit()
        self.assertEqual(output.getvalue(), (PAPER/"movements-first.txt").read_text())
        for figure in (joint_figures.board, joint_figures.squares):
            svg = figure()
            ElementTree.fromstring(svg)
            self.assertEqual(svg, (PAPER/f"{figure.__name__}.svg").read_text())

    def test_no_empty_menu_or_unknown_instruction(self):
        for invalid in ([], [(0,16)], [(-1,0)]):
            with self.assertRaises(ValueError):
                game.publications(invalid)
        with self.assertRaises(ValueError):
            game.publications([(0,0)], "RM")


if __name__ == "__main__":
    unittest.main()
