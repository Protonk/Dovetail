"""Replay the Sol calls and check both proposed readings of the old bit."""
from collections import defaultdict
from contextlib import redirect_stdout
from datetime import datetime
from io import StringIO
from itertools import product
import json
from pathlib import Path
import unittest

import hints
import old_reviews as old
from return_entry import project, B, A
from test_back_to_13 import local_group
from test_cancellation import add_mod, times_mod
from twist_directions import rows

SITTING = Path(__file__).resolve().parents[1] / 'reports/sol-17'


class OldReviews(unittest.TestCase):
    def test_calls_at_the_printed_cut(self):
        for seat, deal in product(('ash', 'elm'), (1, 2)):
            log = json.loads((SITTING/'raw'/f'{seat}-{deal}.json').read_text())
            author = log['author']
            plan = hints.Schedule(author['rule'], author['switch'])
            stamp = datetime.fromisoformat(author['utc'])
            calls = iter(log['calls'])
            for i, (_, _, t, trials) in enumerate(hints.history(
                    plan, author['root'], author['word']), 1):
                for stage, given in (('early', None), ('last', t.last)):
                    call = next(calls)
                    self.assertLess(stamp, datetime.fromisoformat(call['utc']))
                    stamp = datetime.fromisoformat(call['utc'])
                    answers = hints.possibilities(trials, given)
                    verdict = '?' if len(answers) == 2 else t.answer
                    self.assertEqual((call['book'], call['stage'], call['call']),
                                     (i, stage, verdict))
            self.assertEqual(list(calls), [])

    def test_complete_first_records(self):
        # The two readers' proposed starts differ from the author's.
        for word, root, other in (('RTTR', 12, 6), ('TRTT', 7, 4)):
            for rule in ('departure', 'return'):
                def printed(k):
                    return [(s, h, t.last) for s,h,t,_ in
                            hints.history(hints.Schedule(rule), k, word)]
                self.assertEqual(printed(root), printed(other))

    def test_first_switch(self):
        for w, c in product(hints.START, 'RT'):
            self.assertEqual(project(hints.START[w]), B)
            self.assertEqual(project(hints.crossing(hints.START[w],c)[0]), A)
            s, r = old.book(w, c)
            self.assertEqual(s ^ r ^ old.bit(13, w), int(c == 'T'))
            for p, diff in ((47, 6), (233, 5)):
                self.assertEqual(old.bit(p, w), old.bit(p, w ^ diff))
                self.assertEqual((s,r), old.book(w ^ diff, 'T' if c == 'R' else 'R'))
                self.assertEqual(old.bit(p, w), old.bit(p, w ^ 2))

    def test_reviewer_shifts(self):
        self.assertEqual(old.book(0,'R'), old.book(5,'T'))
        self.assertEqual(old.reviews(0), old.reviews(5,5,5))
        unseen = defaultdict(set)
        for u,v in product(hints.START, repeat=2):
            shift = old.bit(47, u) ^ old.bit(233, v)
            if u == v:
                self.assertEqual(shift, old.bit(13, u))
            for w, c in product(hints.START, 'RT'):
                s, r = old.book(w,c)
                a, b = old.reviews(w,u,v)
                unseen[s,r,a,b].add(c)
                self.assertEqual(s ^ r ^ a ^ b ^ shift, int(c == 'T'))
        self.assertEqual(len(unseen), 16)
        self.assertTrue(all(answers == set('RT') for answers in unseen.values()))

    def test_common_reference_up_to_sign(self):
        # L = 13. Negation of the old reference is a shift by j(L).
        for w, c in product(hints.START, 'RT'):
            other = w ^ 15
            self.assertEqual(old.reviews(w), old.reviews(other, 13, 13))
            self.assertEqual(old.book(w,c), old.book(other,'T' if c == 'R' else 'R'))
            for u in range(16):
                a, b = old.reviews(w, u, u)
                self.assertEqual((a ^ b) == old.bit(13,w), u & 4 == 0)

    def test_pairing_row(self):
        # Use the form from §11. The radical is <P1,P4>.
        def form(x,y):
            return ((x >> 1 & 1) & (y >> 2 & 1)) ^ ((x >> 2 & 1) & (y >> 1 & 1))
        for w in hints.START:
            self.assertEqual(form(2,w), old.bit(13,w))
            self.assertEqual(form(2,w), old.bit(47,w) ^ old.bit(233,w))
            self.assertEqual(form(2,w), form(2,w ^ 2))

    def test_two_primary_factors(self):
        # In C4 x C8 the first odd coordinate alone disappears one level
        # before the second. Check the kernel formula on the full group.
        group = set(product(range(4), range(8)))
        def mul(n,x):
            return (n*x[0] % 4, n*x[1] % 8)
        for n in (2,3,4):
            zero = {mul(2**n,x) for x in group}
            lost = {x for x in group if mul(2**(n-1),x) in zero}
            killed = {x for x in group if mul(2**(n-1),x) == (0,0)}
            self.assertEqual(lost, {((2*x+a)%4, (2*y+b)%8)
                                    for (x,y), (a,b) in product(group,killed)})
            self.assertEqual((1,0) in lost, n >= 3)
            self.assertEqual((0,1) in lost, n >= 4)

    def test_full_local_comparison(self):
        self.assertEqual(rows(13), ((2,4),))
        group = local_group(13)
        self.assertEqual(len(group), 8)
        self.assertEqual(times_mod(13, 2, (10,3)), (3,11))
        doubles = {times_mod(13, 2, z) for z in group}
        for z, n in product(group - doubles, group):
            other = add_mod(13, z, times_mod(13, 2, n))
            left, right = (times_mod(13, 2, t) for t in (z,other))
            self.assertIn(left, {(3,2), (3,11)})
            self.assertEqual(left[0], right[0])
            self.assertEqual(left != right, n not in doubles)
            for t in (z,other):
                self.assertEqual(times_mod(13, 4, t), (4,0))
                self.assertIsNone(times_mod(13, 8, t))

    def test_recorded_counts(self):
        with redirect_stdout(StringIO()) as output:
            old.run()
        self.assertEqual(output.getvalue(), (SITTING/'first-run.txt').read_text())
