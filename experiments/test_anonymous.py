"""Controls for the missing name in Which Ten? §13."""
from collections import defaultdict
from contextlib import redirect_stdout
from io import StringIO
from itertools import product
from pathlib import Path
import unittest

import anonymous as game
import hints
import old_reviews as old
import which_ten as base
from test_back_to_13 import local_group
from test_cancellation import times_mod
from which_square import mark

PAPER = Path(__file__).resolve().parents[1] / "paper"
ALL = (1 << 16) - 1
A, B, C = (game.truth(lambda w: old.bit(p, w)) for p in game.SITES)
S = game.truth(lambda w: old.book(w, "R")[0])
DEALS = game.plays()


class Anonymous(unittest.TestCase):
    def test_local_groups_and_characters(self):
        for p in game.SITES:
            # On Stein's original model determine the bit by doubling all
            # points, independently of evaluation at the cubic root.
            doubles = {base.times(p, 2, z) for z in base.points(p)}
            for w in game.W:
                value = base.value(p, [(w >> i) & 1 for i in range(4)])
                self.assertEqual(int(value not in doubles), old.bit(p, w))
            group = local_group(p)
            cycle = game.cycle(p)
            self.assertEqual(set(cycle), group)
            for j, z in enumerate(cycle):
                self.assertEqual(times_mod(p, j, cycle[1]), z)
            for level in game.LEVELS:
                t = game.local(p, level)
                subgroup = {times_mod(p, level, z) for z in group}
                # The comparison multiplier kills exactly this subgroup.
                self.assertEqual(subgroup, {z for z in group
                                             if times_mod(p, t.multiplier, z) is None})
                self.assertEqual(t.full, level <= (4 if p == 233 else 8))
                self.assertEqual(t.unsigned, p == 233 and level == 4)
        self.assertEqual(game.local(47, 8).points, {(42,15), (42,32)})
        self.assertEqual(game.local(233, 4).points, {None, (48,0)})
        self.assertEqual(game.local(13, 8).points, {(3,2), (3,11)})
        self.assertEqual([game.local(p, 16).points for p in game.SITES],
                         [{(39,0)}, {None}, {(4,0)}])

    def test_one_public_request_and_two_private_choices(self):
        # A central caller can choose after seeing m. A reviewer knows
        # just their own role. The public never sees the second name.
        for m in (0, 1):
            either = [t for t in DEALS if t.entry == m]
            for level in game.LEVELS:
                self.assertFalse(game.winning(either, level))
                self.assertEqual(game.winning(either, level, game.SITES),
                                 (13,) if level <= 8 else ())
                self.assertFalse(game.winning(either, level, game.SITES, True))
                for p in game.WRITERS:
                    named = [t for t in either if t.writer == p]
                    other = 233 if p == 47 else 47
                    live = level == 4 or (level == 8 and p == 233)
                    self.assertEqual(game.winning(named, level), (other,) if live else ())
            volunteer = defaultdict(list)
            for t in either:
                answer = old.bit(233 if t.writer == 47 else 47, t.offset)
                volunteer[answer, t.opening, t.returned].append(t)
            for records in volunteer.values():
                self.assertTrue(game.fixed(records, "turn"))
                self.assertFalse(game.fixed(records, "writer"))

    def test_public_card_and_disclosure(self):
        groups = game.cards(DEALS, 8, 47)
        self.assertEqual(len(groups), 16)
        for (m,a,s,r), cases in groups.items():
            self.assertEqual(game.fixed(cases, "writer"), m != a)
            self.assertEqual(game.fixed(cases, "turn"), m != a)
            self.assertIn(233, {t.writer for t in cases})
            for turn in "RT":
                c = s ^ r ^ (turn == "T")
                names = {t.writer for t in cases if t.turn == turn}
                expect = ({47} if m == a else set()) | ({233} if m == a ^ c else set())
                self.assertEqual(names, expect)
            for t in cases:
                # No extra observation of the class can recover the name
                # on agreement. Both plays have the very same start.
                if old.bit(13, t.offset) == 0:
                    self.assertEqual({u.writer for u in cases if u.offset == t.offset},
                                     set(game.WRITERS))

    def test_restoring_13(self):
        for rows in game.cards(DEALS, 8, 13).values():
            self.assertTrue(game.fixed(rows, "turn"))
            self.assertFalse(game.fixed(rows, "writer"))
            for t in rows:
                v = t.offset ^ (3 if old.bit(13, t.offset) else 0)
                self.assertTrue(any(u.writer != t.writer and u.offset == v for u in rows))
        for t in DEALS:
            a, b = old.reviews(t.offset)
            c = old.bit(13, t.offset)
            self.assertEqual(a ^ c, b)
            name = game.origin(t.entry, a, c)
            self.assertEqual(name, "both" if a == b else str(t.writer))
            self.assertEqual(t.opening ^ t.returned ^ (name != "both"), t.turn == "T")
        for _, counts, reports in game.messages():
            self.assertEqual(counts, ((2, 0), (6, 6)))
            self.assertEqual(set(reports), {"47", "233", "both"})
            self.assertEqual(reports["47"], reports["233"])
            self.assertNotEqual(reports["47"], reports["both"])

    def test_which_value_is_owed(self):
        for past in (False, True):
            # Inclusion through 8 leaves 47. Writer 233 mandatory exactly
            # on disagreements, if the selector may see the entire offset.
            self.assertEqual(game.policies(True, past),
                             {rule for rule in range(ALL+1) if rule & C == C})
            self.assertFalse(game.policies(False, past))
        for read in (A, B):
            self.assertEqual(game.policies() & {0, ALL, read, ALL ^ read}, {ALL})
        for w in game.W:
            a, b = old.reviews(w)
            if a != b:
                self.assertEqual(old.reviews(w ^ 6), (a,a))
                for turn, other in (("R","T"), ("T","R")):
                    self.assertEqual(old.book(w, turn), old.book(w ^ 6, other))

    def test_all_one_bit_preparations(self):
        for keep, past in product((False, True), repeat=2):
            # For each available pair of conditioning bits, flip C or keep it.
            buckets = defaultdict(int)
            for w in game.W:
                buckets[(keep and (A >> w) & 1, not past and (S >> w) & 1)] |= 1 << w
            expected = {C}
            for mask in buckets.values():
                expected |= {f ^ mask for f in expected}
            self.assertEqual(game.archives(keep, past), expected)
        # The public 1321 departure permits a different timing of the question.
        departure = game.truth(lambda w: mark(hints.START[w], 1321))
        self.assertEqual(departure, S ^ C)
        self.assertIn(departure, game.archives(False, False))
        self.assertNotIn(departure, game.archives(False, True))

    def test_change_of_rules(self):
        # Restricting the start, passing A and changing both references.
        for t in DEALS:
            w = t.offset
            a, b = old.reviews(w)
            c = old.bit(13, w)
            self.assertEqual(t.opening ^ t.returned ^ c, t.turn == "T")
            self.assertEqual(old.reviews(w, 0, a)[1], c)
            for shift in (0, 1):
                x, y = old.reviews(w, shift, shift)
                self.assertEqual(x ^ y, c)
            # If the archived comparison and the surviving one use
            # unrelated shifts the same two inputs can give the wrong call.
            self.assertNotEqual(a ^ old.reviews(w, 0, 1)[1], c)
        for p in game.WRITERS:
            for m in (0, 1):
                self.assertEqual({old.bit(13,w) for w in game.W if old.bit(p,w) == m},
                                 {0, 1})

    def test_later_visits(self):
        for w in game.W:
            for turn in "RT":
                _, z = hints.crossing(hints.START[w], turn)
                self.assertEqual(z, hints.START[w ^ (2 if turn == "T" else 0)])
            v = w ^ 2
            self.assertEqual(old.reviews(w), old.reviews(v))
            self.assertEqual(old.bit(13, w), old.bit(13, v))
            self.assertNotEqual(old.book(w, "R")[0], old.book(v, "R")[0])

    def test_history_of_a_lost_opportunity(self):
        # Even at the same start with the same actual answer, the two
        # named branches can have different prospects at level 8.
        records = game.cards(DEALS, 8, 47)[0, 0, 0, 0]
        self.assertEqual({t.writer for t in records if t.offset == 0}, {47, 233})
        self.assertEqual({t.writer for t in records if t.turn == "T"}, {47})
        # An announced rule may restrict which writer is possible at w.
        # Always use 233, or use 47 on agreement. Equal entries everywhere.
        for t in DEALS:
            a, b = old.reviews(t.offset)
            self.assertEqual(b if a != b else a, b)
            self.assertEqual(t.opening ^ t.returned ^ a ^ b, t.turn == "T")
            self.assertEqual(t.returned ^ mark(hints.START[t.offset], 1321),
                             t.turn == "T")

    def test_preserved_runs(self):
        for run, name in ((game.audit,"first"), (game.show_messages,"messages")):
            stream = StringIO()
            with redirect_stdout(stream):
                run()
            self.assertEqual(stream.getvalue(), (PAPER/f"anonymous-{name}.txt").read_text())


if __name__ == "__main__":
    unittest.main()
