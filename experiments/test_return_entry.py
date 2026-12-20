"""Which Ten? pp.47–49. Use the descent and signs of §§10–13 as inputs."""
from contextlib import redirect_stdout
from io import StringIO
from itertools import product
from pathlib import Path
from unittest import TestCase

import return_entry as re
from test_back_to_13 import D, L, local_group, row
from test_cancellation import add_mod, times_mod
from twist_directions import cubic, dot, rows

P2 = 2
H = (141, 0)
ETA = (0, 0, 2, 0)
ZERO = (0, 0, 0, 0)


class Returns(TestCase):
    def test_archive(self):
        records = Path(__file__).resolve().parents[1] / "reports/return"
        for run, name in [(re.first, "first"), (re.detections, "next")]:
            out = StringIO()
            with redirect_stdout(out):
                run()
            self.assertEqual(out.getvalue(), (records / (name + ".txt")).read_text())

    def test_matching_in_a_lifted_basis(self):
        # Try every change of basis of the two Sha coordinates reducing
        # to the prescribed matrix mod 2. A chosen lift can cost a sign.
        bits = [dot(row(p), label) for p in (19, 13) for label in (P2, L)]
        self.assertEqual(bits, [1, 0, 0, 1])
        for n in (3, 4):
            matching = {(u, v) for _, _, u, v in re.entries(n)}
            for hi in product((0, 2), repeat=4):
                a, b, c, d = [x+y for x, y in zip(bits, hi)]
                scale = 2**(n-2)
                self.assertEqual(matching, {
                    (u, v) for u, v in product(range(4), repeat=2)
                    if scale*(a*u+b*v) % 4 == 0 and scale*(c*u+d*v) % 8 == 4})

    def test_carry(self):
        early, late = set(re.entries(3)), set(re.entries(4))
        self.assertEqual((len(early), len(late)), (128, 2048))
        recover = {re.include(e): e for e in early}
        self.assertEqual(len(recover), 128)
        for e in early:
            z = re.carry(e)
            self.assertIn(z, late)
            self.assertEqual(recover[re.minus(4, re.X4, z)], e)
            self.assertEqual(re.project(re.include(e)), re.plus(3, e, e))
            self.assertEqual(re.project(z) == e, e == re.B)
        for z in late:
            self.assertEqual(re.include(re.project(z)), re.plus(4, z, z))
            for e in early:
                offset = re.plus(4, z, re.include(e))
                self.assertIn(offset, late)
                self.assertEqual(re.carry(e, offset), z)
        for size in (16, 4, 1):
            early = {re.project(re.carry(e)) for e in early}
            self.assertEqual(len(early), size)
        self.assertEqual(early, {re.B})

    def test_choices_of_lifts_and_starts(self):
        first, second = [{z for z in re.entries(4) if re.project(z) == b}
                         for b in (re.A, re.B)]
        self.assertEqual((len(first), len(second)), (16, 16))
        self.assertEqual(re.include(re.minus(3, re.A, re.B)), ETA)
        self.assertNotEqual(ETA, ZERO)
        self.assertEqual(re.project(ETA), ZERO)
        for x, y, z in product(second, first, second):
            t, r = re.exchange(x, y, z)
            self.assertEqual(t[1], r[1])
            self.assertEqual(t[2], re.plus(4, z, ETA))
            self.assertEqual(t[3], re.plus(4, r[1], ETA))
            self.assertEqual(t[4], z)
            self.assertEqual(r, [z, r[1], z, r[1], z])
            for trace in (t, r):
                self.assertTrue(set(trace[1::2]) <= first)
                self.assertTrue(set(trace[::2]) <= second)
            # Same final class, different start. Only its projection was kept.
            alt = re.exchange(x, y, t[2])[0]
            self.assertEqual(alt[2], r[2])
            self.assertEqual(list(map(re.project, alt)), list(map(re.project, r)))

    def test_search_controls(self):
        # Room without a bit, then a bit without room.
        self.assertEqual((len(local_group(179)), dot(row(179), P2)), (160, 0))
        group = local_group(113)
        self.assertEqual((len(group), dot(row(113), P2)), (120, 1))
        self.assertEqual({times_mod(113, 120, n) for n in group}, {None})
        # The split example can also be checked by transporting P_2.
        q, root = 1321, 466
        self.assertEqual((root*root-D) % q, 0)
        point = (-36*D % q, D*root*(8*19-36) % q)
        self.assertEqual(point, (62, 401))
        self.assertEqual((point[1]**2-cubic(point[0], D)) % q, 0)
        self.assertEqual(times_mod(q, 81*8, point), (826, 0))
        self.assertIsNone(times_mod(q, 81*16, point))

    def test_263(self):
        p = 263
        self.assertEqual(D % p, p-6)
        self.assertEqual(pow(D, 131, p), p-1)
        self.assertEqual((rows(113), rows(p)), (((39, 15),), ((108, 15),)))
        self.assertEqual([pow(x-108, 131, p) for x in (-36, 4)], [p-1, p-1])
        group = local_group(p)
        self.assertEqual(len(group), 240)
        self.assertEqual({n for n in group if n and n[1] == 0}, {H})
        N = (1, 30)
        self.assertIn(N, group)
        self.assertEqual([times_mod(p, k, N) for k in (15, 30, 60, 120)],
                         [(41, 112), (190, 127), (145, 168), H])
        doubles = {times_mod(p, 2, n) for n in group}
        m = {n: times_mod(p, 15, n) for n in group}
        self.assertEqual({n for n in group if m[n] is None},
                         {times_mod(p, 16, n) for n in group})
        for n in group:
            self.assertEqual(times_mod(p, 8, m[n]), None if n in doubles else H)
        first, second = [{u for u in m.values() if times_mod(p, 2, u) == h}
                         for h in (None, H)]
        self.assertEqual(first, {None, H})
        self.assertEqual(second, {(145, 95), (145, 168)})

        def negate(u):
            return None if u is None else (u[0], -u[1] % p)

        def unsigned(u):
            return None if u is None else u[0]

        for x, y, z in product(second, first, second):
            def translate(u):
                return add_mod(p, u, add_mod(p, y, negate(x)))

            def reflect(u):
                return add_mod(p, add_mod(p, x, y), negate(u))

            t, r = [z], [z]
            for _ in range(3):
                t.append(translate(t[-1]))
                r.append(reflect(r[-1]))
            self.assertEqual(t[1], r[1])
            self.assertEqual((t[2], r[2]), (negate(z), z))
            self.assertNotEqual(t[2], r[2])
            self.assertEqual(list(map(unsigned, t[:3])), list(map(unsigned, r[:3])))
            self.assertEqual({t[1], t[3]}, first)
            self.assertEqual(r[1], r[3])
            # A switch on the last step has no effect on the actual point.
            self.assertEqual(reflect(t[2]), t[3])
            self.assertEqual(translate(r[2]), r[3])


class Words(TestCase):
    def test_archive(self):
        import exchange_walk as ex

        base = Path(__file__).resolve().parents[1]
        out = StringIO()
        with redirect_stdout(out):
            ex.words()
        self.assertEqual(out.getvalue(), (base / "reports/return/words.txt").read_text())

    def test_paths(self):
        import exchange_walk as ex

        self.assertEqual({ex.label(re.minus(4, z, re.X4)) for z in ex.SECOND},
                         set(range(16)))
        self.assertEqual(ex.label(ex.ETA), P2)
        for x, y in product(ex.SECOND, ex.FIRST):
            # Keep x,y fixed even when the start is hidden.
            prefixes = ex.groups(x, y, ex.SECOND, "")
            paths = ex.groups(x, y, ex.SECOND, "T")
            self.assertEqual(paths, ex.groups(x, y, ex.SECOND, "R"))
            self.assertEqual((len(prefixes), len(paths)), (4, 8))
            for record, bucket in paths.items():
                self.assertEqual(len(bucket), 8)
                self.assertEqual(set(bucket.values()), {4})
                self.assertEqual(len({path[0] for path in bucket}), 8)
                for path in bucket:
                    self.assertIn(path[:-1], prefixes[record[:-1]])
                    # Both calibrations of the first row decode the same visits.
                    other = ex.read(y, path, 1)
                    self.assertNotEqual(record, other)
                    for j, known in enumerate(path):
                        self.assertEqual(ex.reconstruct(x, y, record, j, known), path)
                        self.assertEqual(ex.reconstruct(x, y, other, j, known), path)
            for bucket in prefixes.values():
                self.assertEqual(len(bucket), 16)
                self.assertEqual(len({path[0] for path in bucket}), 8)

    def test_one_start(self):
        import exchange_walk as ex

        x, y = re.X4, ex.FIRST[0]
        for extra, counts in (("", [2, 2]), ("T", [1]*4)):
            buckets = ex.groups(x, y, [x], extra)
            self.assertEqual(sorted(len(b) for b in buckets.values()), counts)
        # Two hidden starts, same record, distinct visits even after extra steps.
        other = next(z for z in ex.SECOND if ex.label(re.minus(4, z, x)) == 3)
        a, b = [ex.walk(x, y, z, "TTRTR") for z in (x, other)]
        self.assertTrue(all(u != v for u, v in zip(a, b)))
        self.assertEqual(ex.read(y, a), ex.read(y, b))
        with self.assertRaises(ValueError):
            ex.reconstruct(x, y, ex.read(y, a[:-1]), 0, x)


class Adjacent(TestCase):
    def test_search(self):
        import exchange_walk as ex
        base = Path(__file__).resolve().parents[1]
        out = StringIO()
        with redirect_stdout(out):
            ex.adjacent()
        self.assertEqual(out.getvalue(), (base / "reports/return/adjacent.txt").read_text())

    def test_two_visits(self):
        import exchange_walk as ex
        from twist_directions import kernel

        primes = (613, 1193, 1321, 263)
        masks = [row(q) for q in primes]
        self.assertEqual(masks, [9, 12, 11, 15])
        # Projection to b, then a. An abscissa sees the bit exactly when
        # the doubled local value is O. The one-visit ambiguity is negation.
        for origin in (L, L ^ P2):
            visible = [m for m in masks if not dot(m, origin)]
            self.assertEqual(kernel(visible), (0, origin))
        for w in range(16):
            self.assertEqual(ex.decode(*(dot(m, w) for m in masks)), w)
        for x, y in product(ex.SECOND, ex.FIRST):
            for z in ex.SECOND:
                w = ex.label(re.minus(4, z, x))
                path = ex.walk(x, y, z, "T")
                u = ex.label(re.minus(4, path[1], y))
                changes = [dot(m, w) for m in masks[:3]] + [dot(masks[3], u)]
                self.assertEqual(ex.recover_start(x, changes), z)
        # Moving from y independently can change the last bit.
        self.assertNotEqual(ex.decode(0, 0, 0, 1), 0)

    def test_hidden_references(self):
        import exchange_walk as ex

        def neg(z):
            return re.minus(4, ZERO, z)

        for x, y, z in product(ex.SECOND, ex.FIRST, ex.SECOND):
            path = ex.walk(x, y, z, "RTTTR")
            alt = ex.walk(neg(x), neg(y), neg(z), "RTTTR")
            self.assertEqual(alt, tuple(map(neg, path)))
            self.assertTrue(all(u != v for u, v in zip(path, alt)))
            self.assertEqual(ex.read(y, path), ex.read(neg(y), alt))
            self.assertEqual([re.project(u) for u in path], [re.project(v) for v in alt])

    def test_unsigned_action(self):
        for p, odd, root in [(613, 39, 122), (1193, 77, 371),
                             (1321, 81, 884), (263, 15, 108)]:
            # Enumerate every point using a table of square roots, independently
            # of the character sum. Test all possible anchor readings.
            roots = {}
            for y in range(p):
                roots.setdefault(y*y % p, []).append(y)
            group = {None} | {(x, y) for x in range(p)
                              for y in roots.get(cubic(x, D) % p, [])}
            self.assertEqual(len(group), 16*odd)
            h = (D*root % p, 0)
            self.assertEqual({v for v in group if v and v[1] == 0}, {h})
            doubles = {times_mod(p, 2, v) for v in group}
            mult = {v: times_mod(p, odd, v) for v in group}
            self.assertEqual({v for v in group if mult[v] is None},
                             {times_mod(p, 16, v) for v in group})
            for v in group:
                self.assertEqual(times_mod(p, 8, mult[v]), None if v in doubles else h)
            for origin in (L, L ^ P2):
                bit = dot(row(p), origin)
                possible = {v for v in mult.values()
                            if times_mod(p, 2, v) == (h if bit else None)}
                self.assertEqual(len(possible), 2)
                for v in possible:
                    u = add_mod(p, v, h)
                    self.assertIn(u, possible)
                    self.assertNotEqual(v, u)
                    self.assertEqual((u and u[0]) == (v and v[0]), bool(bit))
