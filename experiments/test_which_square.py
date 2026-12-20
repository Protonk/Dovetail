"""Finite controls for Fable's sixth visit. Descent inputs as in §13."""
from collections import defaultdict
from contextlib import redirect_stdout
from io import StringIO
from itertools import product
from pathlib import Path
from unittest import TestCase

import exchange_walk as ex
import return_entry as entry
import which_square as sq
from test_cancellation import D, times_mod
from twist_directions import cubic, kernel, rows


class Squares(TestCase):
    def test_trials(self):
        buf = StringIO()
        with redirect_stdout(buf):
            sq.trials()
        archive = Path(__file__).resolve().parents[1] / 'reports/fable-06/first-run.txt'
        self.assertEqual(buf.getvalue(), archive.read_text())

    def test_from_four(self):
        # At level 4 the ordered basis projects to K,T,P2,L in W.
        lifted = defaultdict(set)
        for k, t, u, v in product(range(4), repeat=4):
            label = (8*(k % 2)) ^ (9*(t % 2)) ^ (2*(u % 2)) ^ (13*(v % 2))
            lifted[label].add((4*k, 4*t, u, v))
        self.assertEqual(lifted[13], set(sq.B))
        self.assertEqual(lifted[15], set(sq.A))
        self.assertEqual(len(lifted[4]), 16)
        self.assertTrue(lifted[4] <= set(entry.entries(4)))
        self.assertEqual({entry.project(z) for z in lifted[4]}, {(0, 4, 0, 2)})
        self.assertTrue(lifted[4].isdisjoint(sq.A + sq.B))
        self.assertEqual(entry.carry(entry.B), sq.neg(sq.X))
        self.assertEqual(entry.carry(entry.A), entry.plus(4, sq.neg(sq.X), ex.ETA))

    def test_751(self):
        q = 751
        self.assertEqual(rows(q), ((156, 13),))
        self.assertEqual(D * 156 % q, 108)
        roots = defaultdict(list)
        for v in range(q):
            roots[v*v % q].append(v)
        group = {None} | {(u, v) for u in range(q) for v in roots[cubic(u,D) % q]}
        self.assertEqual(len(group), 16*45)
        H = (108, 0)
        self.assertEqual({z for z in group if z and z[1] == 0}, {H})
        halves = {z for z in group if times_mod(q, 2, z) == H}
        self.assertEqual(halves, {(411, 183), (411, 568)})
        doubles = {times_mod(q, 2, z) for z in group}
        for z in group:
            self.assertEqual(times_mod(q, 8*45, z), None if z in doubles else H)
        self.assertEqual(kernel([rows(p)[0][1] for p in (613, 1193, q)]), (0, 2))

    def test_every_square(self):
        labels = defaultdict(set)
        for z in sq.B:
            labels[sq.before(z)].add(z)
        self.assertEqual(len(labels), 8)
        for x, y in product(sq.B, sq.A):
            step = ex.instruction(x, y)
            squares = set()
            for z in sq.B:
                points = sq.square(x, y, z)
                self.assertEqual(len(points), 4)
                self.assertEqual(points.intersection(sq.B), labels[sq.before(z)])
                squares.add(points)
                for letter in "TR":
                    self.assertEqual({step(v, letter) for v in points}, points)
            self.assertEqual(len(squares), 8)
            self.assertEqual(frozenset.union(*squares), set(sq.A + sq.B))

    def test_one_per_square(self):
        # x=X, y variable represents all possible pairs of instructions.
        for y in sq.A:
            records = defaultdict(lambda: defaultdict(set))
            for z, letters in product(sq.B, product("TR", repeat=5)):
                path = ex.walk(sq.X, y, z, letters)
                marks = ex.read(y, path)
                records[marks][sq.square(sq.X, y, z)].add(path)
            self.assertEqual(len(records), 8)
            for possible in records.values():
                self.assertEqual(len(possible), 8)
                self.assertEqual({len(v) for v in possible.values()}, {1})

    def test_recover_with_departure_covered(self):
        for x, y in product(sq.B, sq.A):
            with_mark, without = defaultdict(set), defaultdict(set)
            for z, word in product(sq.B, ("TT", "TR", "RT", "RR")):
                _, v, w = ex.walk(x, y, z, word)
                given = sq.mark(v, 263)
                predicted = ex.instruction(x, y)(w, "R")
                self.assertEqual(given == sq.mark(predicted, 263), w == z)
                with_mark[given, w].add(z)
                without[w].add(z)
            self.assertEqual({len(v) for v in with_mark.values()}, {1})
            self.assertEqual({len(v) for v in without.values()}, {2})

    def test_independent_signs(self):
        def marks(z):
            return tuple(sq.mark(z, q) for q in sq.PLACES)
        for row in (sq.A, sq.B):
            for z in row:
                self.assertEqual({v for v in row if marks(v) == marks(z)}, {z, sq.neg(z)})
                self.assertNotEqual(marks(z), marks(entry.plus(4, z, ex.ETA)))
        # Check each edge, so the same changes of references work for any word.
        for x, y in product(sq.B, sq.A):
            step = ex.instruction(x, y)
            for a, b in product((False, True), repeat=2):
                def change(z):
                    turn = a if z in sq.A else b
                    return sq.neg(z) if turn else z
                other = ex.instruction(change(x), change(y))
                for z, letter in product(sq.A + sq.B, "TR"):
                    self.assertEqual(change(step(z, letter)), other(change(z), letter))

    def test_read_the_parent(self):
        from test_back_to_13 import local_group
        from test_cancellation import add_mod

        places = (47, 233, 31, 19)
        rows_before = [rows(q)[0][1] for q in places]
        self.assertEqual(rows_before, [1, 5, 12, 2])
        self.assertEqual(kernel(rows_before[:3]), (0, 2))
        self.assertEqual(kernel(rows_before), (0,))
        for q, m, lift_bit in zip(places, (14, 61, 9, 3), (1, 0, 0, 0)):
            group = local_group(q)
            self.assertEqual(len(group), 4*m)
            doubles = {times_mod(q, 2, v) for v in group}
            allowed = group - doubles if lift_bit else doubles
            before = {times_mod(q, m, v) for v in allowed}
            self.assertEqual(len(before), 2)
            self.assertEqual(None in before, not lift_bit)
            directions = {times_mod(q, 16, v) for v in group}
            after = {frozenset(add_mod(q, times_mod(q, 4, v), u) for u in directions)
                     for v in allowed}
            self.assertEqual(len(after), 1)
