"""Replay the games against the Selmer class operations and the reader's rows."""
from collections import defaultdict
from contextlib import redirect_stdout
from io import StringIO
from itertools import product
import json
from pathlib import Path
import sys
from tempfile import TemporaryDirectory
import unittest
from unittest.mock import patch

import hints as game
import which_square as sq

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))
from reports.hints import play, reader
sys.path.pop(0)


class PublicHints(unittest.TestCase):
    def test_readers_instrument(self):
        self.assertEqual(set(game.START), set(range(16)))
        for offset, z in game.START.items():
            self.assertEqual(game.STEP(z, 'R'), game.STEP(z, 'T'))
            for c in 'RT':
                middle, end = game.crossing(z, c)
                self.assertEqual(reader.marks(offset),
                                 tuple(sq.mark(z, q) for q in (613, 1193, 1321)) +
                                 (sq.mark(middle, 263),))
                _, after = reader.visits(offset, c)
                self.assertEqual(game.START[after], end)

    def test_same_hint_budget(self):
        for rule in ('none', 'departure', 'return', 'both', 'once'):
            for i, n in enumerate(game.counts(game.Schedule(rule), 5), 1):
                self.assertEqual(n['unresolved'], 0)
                fresh = rule in ('return', 'both') or (i == 1 and rule != 'none')
                self.assertEqual(n['fresh'], n['open'] if fresh else 0)
                solves = rule == 'both' or (rule == 'return' and i > 1)
                self.assertEqual(n['early'], n['published'] if solves else 0)

    def test_archive_against_independent_words(self):
        # Match the complete transcript, including the earlier solutions.
        # A candidate is a start AND a decision, not just a decision.
        for rule in game.RULES:
            plan = game.Schedule(rule)
            direct = defaultdict(set)
            predicted = {}
            for start, word in product(game.START, product('RT', repeat=4)):
                record = []
                points = list(reader.visits(start, word))
                for i, (op, hint, t, trials) in enumerate(game.history(plan, start, word), 1):
                    before, after = map(reader.marks, points[i-1:i+1])
                    given = tuple((before if side == 'departure' else after)[(613,1193,1321).index(q)]
                                  for side, q in plan.hints(i))
                    self.assertEqual((op, hint, t.last), (before[3], given, after[3]))
                    key = (*record, (op, hint))
                    direct[key].add((start, word[i-1]))
                    predicted[key] = {(u.root, u.answer) for u in trials}
                    record.append((op, hint, t.last, t.answer))
            self.assertEqual(direct, predicted)

    def test_three_fresh_hints_every_branch(self):
        plan = game.Schedule('three')
        for start, word in product(game.START, product('RT', repeat=3)):
            archive = game.START
            for i, (op, hint, t, trials) in enumerate(game.history(plan, start, word), 1):
                offers = game.deals(archive, plan, i)[op]
                self.assertEqual(set(offers), {(0,), (1,)})
                for branch in offers.values():
                    self.assertEqual(game.possibilities(branch), set('RT'))
                archive = game.continuations(trials)[t.last, t.answer]
                self.assertEqual(len(archive), 2**(3-i))

    def test_long_single_path(self):
        # Single out one more start each time. On the large branch seven
        # distinct tests work, but a singleton cannot give a second split.
        pool = {k for k in game.START if reader.marks(k)[3] == 0}
        for n in range(7):
            self.assertEqual(len(pool), 8-n)
            singled = min(pool)
            branches = {bit: {k for k in pool if (k == singled) == bit}
                        for bit in (False, True)}
            self.assertTrue(all(branches.values()))
            self.assertEqual(len(branches[True]), 1)
            pool = branches[False]
        self.assertEqual(len(pool), 1)

    def test_first_short_ending(self):
        for switch in range(1, 6):
            for rule in ('none', 'once'):
                for i, n in enumerate(game.counts(game.Schedule(rule, switch), 6), 1):
                    self.assertEqual(n['early'], 0)
                    # The first inadequate ending still has an explicit
                    # solution. Its mark can be kept for the next book.
                    bad = rule == 'none' and i == switch
                    self.assertEqual(n['unresolved'], 2*n['published'] if bad else 0)
        with self.assertRaises(ValueError):
            game.Schedule('return', 2)

    def test_two_histories_before_the_first_switch(self):
        def public(plan, offset, word):
            return [(op, hint, t.last) for op, hint, t, _ in game.history(plan, offset, word)]
        for plan, same in ((game.Schedule('none', 4), True),
                           (game.Schedule('once', 4), False),
                           (game.Schedule('none'), False)):
            self.assertEqual(public(plan, 0, 'TRTR') == public(plan, 15, 'TRTT'), same)

    def test_opposite_endings(self):
        # Carry the same difference through each completed book. On the
        # disputed return change the instruction in just one history.
        delta = sq.entry.include(sq.entry.A)
        self.assertEqual(sq.ex.label(delta), 15)
        for z in sq.B:
            other = sq.entry.plus(4, z, delta)
            self.assertEqual(sq.mark(z, 1321), 1 - sq.mark(other, 1321))
            for p in (613, 1193, 263):
                self.assertEqual(sq.mark(z, p), sq.mark(other, p))
            for x, y in product(sq.B, sq.A):
                step = sq.ex.instruction(x, y)
                a, b = step(z, 'R'), step(other, 'R')
                self.assertEqual(b, sq.neg(a))
                for c, opposite in (('R','T'), ('T','R')):
                    end = step(a, c)
                    self.assertEqual(step(b, c), sq.entry.plus(4, end, delta))
                    self.assertEqual(step(b, opposite), sq.neg(end))
                    self.assertNotEqual(sq.neg(end), end)

    def test_replay(self):
        with redirect_stdout(StringIO()) as log:
            game.audit()
        self.assertEqual(log.getvalue(), (ROOT/'reports/hints/first-run.txt').read_text())


class Desk(unittest.TestCase):
    def test_resume_and_extend(self):
        with TemporaryDirectory() as directory:
            desk = Path(directory)/'run'
            play.deal(desk, game.Schedule('return'), 3, 'T')
            with patch('builtins.input', side_effect=['pass', 'pause']), redirect_stdout(StringIO()):
                play.sit(desk)
            self.assertNotIn('Solution', play.show(desk))
            with self.assertRaises(ValueError):
                play.extend(desk, 'RT')
            with patch('builtins.input', return_value='T'), redirect_stdout(StringIO()):
                play.sit(desk)
            original = (desk/'author.json').read_bytes()
            play.extend(desk, 'R')
            self.assertEqual(original, (desk/'author.json').read_bytes())
            self.assertEqual(play.sealed(desk)[2], 'TR')
            with patch('builtins.input', return_value='R'), redirect_stdout(StringIO()):
                play.sit(desk)
            self.assertIn('Reader (early) R\n  forced', play.show(desk, audit=True))

    def test_public_cut_and_audit(self):
        with TemporaryDirectory() as directory:
            desk = Path(directory)/'first'
            rival = Path(directory)/'second'
            play.deal(desk, game.Schedule('departure'), 0, 'RT')
            play.deal(rival, game.Schedule('departure'), 0, 'TR')
            self.assertEqual(play.show(desk), play.show(rival))
            self.assertNotIn('Solution', play.show(desk))
            self.assertNotIn('Last mark', play.show(desk))
            with self.assertRaises(ValueError):
                play.show(desk, audit=True)
            with self.assertRaises(FileExistsError):
                play.deal(desk, game.Schedule('none'), 0, 'R')
            with self.assertRaises(ValueError):
                play.show(desk, (1, 'last', '?', ''))
            reply = (1, 'early', 'R', 'first account')
            view = play.show(desk, reply)
            self.assertNotIn('Solution', view)
            self.assertNotIn('first account', view)
            self.assertIn('Last mark', view)
            with self.assertRaises(ValueError):
                play.show(desk, reply)
            view = play.show(desk, (1, 'last', 'R', ''))
            self.assertIn('Solution R', view)
            self.assertIn('Book 2', view)
            play.show(desk, (2, 'early', 'guess-T', ''))
            play.show(desk, (2, 'last', '?', ''))
            audit = play.show(desk, audit=True)
            for verdict in ('right but unforced', 'forced', 'correct guess', 'missed deduction'):
                self.assertIn('  '+verdict+'\n', audit)
            first = json.loads((desk/'0001-early.json').read_text())
            self.assertEqual(first['note'], 'first account')
            self.assertIn('utc', first)
            with self.assertRaises(ValueError):
                play.show(desk, (3, 'early', '?', ''))
