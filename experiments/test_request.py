"""Checks on the instant of learning, with the same starts as Which Ten? §13."""
from contextlib import redirect_stdout
from io import StringIO
from itertools import product
from pathlib import Path
import unittest

import anonymous
import old_reviews as old
import request
from anonymous import D, W, truth
from request import AB
from test_cancellation import add_mod, times_mod
from test_keep47 import reduction
from twist_directions import rows

FULL = (1 << 16) - 1
AGREE = truth(lambda w: AB[w][0] == AB[w][1])
PUBLIC = Path(__file__).resolve().parents[1] / "paper"


class Request(unittest.TestCase):
    def test_rational_move_before_inclusion(self):
        # Compare the cyclic enumeration with direct addition on the twist.
        for p, k, H in ((47, 14, (39, 0)), (233, 61, (48, 0))):
            u, v = reduction(D, 8, p), reduction(D, 9, p)
            step = times_mod(p, 2, add_mod(p, v, (u[0], -u[1] % p)))
            self.assertEqual(request.displacement(p), (step, H))
            self.assertEqual(times_mod(p, k, step), H)
            for X in anonymous.local(p, 4).points:
                other = add_mod(p, X, H)
                self.assertNotEqual(X, other)
                self.assertIn(other, anonymous.local(p, 4).points)
        answers = list(request.requests())
        self.assertEqual(len(answers), 2)
        for result in answers:
            self.assertEqual(truth(result.__getitem__), AGREE)
        for w, (a,b) in enumerate(AB):
            self.assertEqual(old.reviews(w, 0, a)[1], a ^ b)
            self.assertEqual((a if a == b else b), b)
            # Copying the temporary result instead would corrupt the old
            # entry precisely when the temporary reference changed.
            self.assertEqual((a ^ b) != b, bool(a))

    def test_all_private_and_public_calls(self):
        # The earlier experiment encoded the opposite choice as one.
        good = request.rules()
        self.assertEqual(good, {FULL ^ r for r in anonymous.policies()})
        self.assertEqual(len(good), 256)
        self.assertEqual({r for r in good if request.outcomes(r) != {"agree"}}, {0})
        for w, turn, s, r in request.PLAYS:
            record = request.public(w, turn, AGREE)
            self.assertEqual(record, request.public(w, turn, 0))
            self.assertEqual(record[0] ^ record[1] ^ s ^ r, turn == "T")
            for order in ("request", "review"):
                before = request.consistent(w, order)
                after = request.consistent(w, order, True)
                self.assertIn(w, after)
                self.assertEqual(len(after), 4)
                self.assertEqual(request.status(after),
                                 "agree" if AB[w][0] == AB[w][1] else "differ")
                self.assertEqual(len(before), 8 if order == "request" else 4)
                self.assertEqual(request.status(before),
                                 "either" if order == "request" else request.status(after))

    def test_rivals_at_the_same_opening(self):
        self.assertEqual({AB[w] for w in (0, 3, 5, 6)}, set(product((0,1), repeat=2)))
        for w in (0, 3, 5, 6):
            self.assertEqual(old.book(w, "R" if w < 4 else "T"), (0,0))
        self.assertIn(6, request.consistent(0, "request"))
        self.assertNotIn(6, request.consistent(0, "request", True))
        self.assertNotIn(6, request.consistent(0, "review"))
        # If the agreement bit is available directly at 13, requesting
        # 47 need not reveal A to the person making the request.
        self.assertEqual(old.bit(13, 0), old.bit(13, 3))
        self.assertNotEqual(AB[0][0], AB[3][0])
        self.assertTrue(anonymous.local(13, 4).full)
        self.assertFalse(anonymous.local(13, 4).unsigned)
        self.assertFalse(anonymous.local(233, 8).full)

    def test_one_message_before_the_request(self):
        exchanges = list(request.exchanges())
        self.assertEqual(len(exchanges), 6)
        self.assertEqual({m for m, _, _ in exchanges}, {1, 2})
        allowed = {r for r in request.rules() if r and request.visible(r, AB.__getitem__)}
        self.assertEqual({r for _, _, r in exchanges}, allowed)
        self.assertEqual(len(allowed), 3)
        for read in (lambda w: AB[w][0], lambda w: AB[w][1]):
            self.assertEqual({r for r in request.rules() if request.visible(r, read)}, {0})
        self.assertEqual({r for r in request.rules()
                          if request.visible(r, lambda w: old.bit(13, w))}, {0, AGREE})
        # A refusal need not certify disagreement under another correct rule.
        only_zero = truth(lambda w: AB[w] == (0,0))
        self.assertIn(only_zero, allowed)
        self.assertEqual({AB[w] for w in W if AB[w][0] == 1 and not (only_zero >> w & 1)},
                         {(1,0), (1,1)})

    def test_signing_is_an_extra_observation(self):
        # Send 47 if B=0. The identity now carries B.
        from_b = truth(lambda w: 1-AB[w][1])
        self.assertIn(from_b, request.rules(True))
        self.assertNotIn(from_b, request.rules())
        self.assertEqual(request.outcomes(from_b), {"agree", "differ"})
        self.assertEqual(request.public(5, "T", from_b), request.public(3, "R", from_b))
        self.assertNotEqual((from_b >> 5) & 1, (from_b >> 3) & 1)
        # For each (A,s), the starts sent to 47 must have constant C.
        # Enumerate choices of subsets separately from the call replay.
        candidates = {0}
        for a, s in product((0,1), repeat=2):
            options = {0}
            for c in (0,1):
                pair = [w for w in W if AB[w][0] == a and old.bit(13,w) == c
                        and old.book(w, "R")[0] == s]
                self.assertEqual(len(pair), 2)
                x, y = (1 << w for w in pair)
                options.update((x, y, x | y))
            self.assertEqual(len(options), 7)
            candidates = {r | u for r in candidates for u in options}
        self.assertEqual(candidates, request.rules(True))
        pair_rules = {r for r in candidates if request.visible(r, AB.__getitem__)}
        self.assertEqual(len(pair_rules), 9)
        self.assertFalse(any("either" in request.outcomes(r) for r in pair_rules))
        self.assertEqual(sum("either" in request.outcomes(r) for r in candidates), 1440)

    def test_signature_can_carry_the_departure_comparison(self):
        winning = {(m, v): t for m, v, t in request.linear_requests()}
        self.assertEqual(set(winning), set(product((4, 5, 10, 11), (0,1))))
        self.assertEqual({m for (m, v), t in winning.items() if "either" in t}, {10, 11})
        self.assertEqual(rows(29), ((4,11),(6,1),(22,10)))
        self.assertEqual(list(request.places(10, 1321)),
                         [(379,168,370),(431,309,422),(587,433,570),
                          (601,185,646),(809,665,840)])
        for p, k, marks in ((1321, 324, {None,(826,0)}), (809, 210, {(492,659),(492,150)})):
            group = anonymous.cycle(p)
            self.assertEqual(len(group), 4*k)
            self.assertEqual({z for z in group if times_mod(p,k,z) is None},
                             {times_mod(p,4,z) for z in group})
            # Compare every representative over L with every shift 2N.
            # There are just two possible multiples for each.
            reference = {times_mod(p,k,z) for z in group[old.bit(p,13)::2]}
            self.assertEqual(reference, marks)
            opposite = {(x, add_mod(p, x, times_mod(p,2*k,z)))
                        for z in group[1::2] for x in reference}
            self.assertEqual(opposite, {(x,y) for x,y in product(marks,repeat=2) if x != y})
            self.assertTrue(all(times_mod(p,2*k,z) is None for z in group[::2]))
            self.assertEqual(len({None if z is None else z[0] for z in marks}),
                             1 if p == 809 else 2)
            rule = truth(lambda w: 1 - old.bit(p, w))
            self.assertIn(rule, request.rules(True))
            self.assertNotIn(rule, request.rules())
            self.assertEqual(request.outcomes(rule), {"either"})
        for w, turn, s, r in request.PLAYS:
            self.assertEqual(old.bit(1321, w), s ^ old.bit(13, w))
            self.assertEqual(old.bit(1321, w) ^ r, turn == "T")
            self.assertEqual(old.bit(809,w) ^ AB[w][0], old.bit(1321,w))
            self.assertEqual(AB[w][0], AB[w ^ 6][0])
            self.assertEqual(AB[w][1] ^ AB[w ^ 6][1], 1)
            self.assertEqual(old.book(w ^ 6, turn)[0], s)
        for w in (0, 4):
            self.assertEqual((AB[w][0], old.bit(1321,w), old.bit(809,w)), (0, 0, 0))
        self.assertNotEqual(AB[0][1], AB[4][1])

    def test_first_record(self):
        for run, record in ((request.audit, "request-first.txt"),
                            (lambda: request.signed(0), "request-signed.txt")):
            out = StringIO()
            with redirect_stdout(out):
                run()
            self.assertEqual(out.getvalue(), (PUBLIC / record).read_text())


if __name__ == "__main__":
    unittest.main()
