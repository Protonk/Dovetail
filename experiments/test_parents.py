"""Damage the inventory, the witnesses and the reports independently."""
import re
from contextlib import redirect_stdout
from io import StringIO
from itertools import combinations, product
from pathlib import Path
from unittest import TestCase

import cover_primes as cover
import descent_audit as old
import parents as m
import which_descent as d
import which_ten as w
import withdraw as wd

HERE = Path(__file__).resolve().parents[1] / "reports/opus-sol-02"


class Parents(TestCase):
    def test_printed_witnesses(self):
        # Read the two halves of the actual table. Check each signed k
        # using a resultant, then recover the missing root of
        # each split prime from the independent schedule.
        paper = (HERE.parents[1] / "paper/which-ten.md").read_text()
        page = paper.split("## Thirty-one witnesses\n")[1].split("<!-- page -->")[0]
        roots = m.schedule()
        seen, bits = [], {}
        for row in page.splitlines():
            if not re.match(r"^\| \d", row):
                continue
            cells = row.split("|")[1:-1]
            self.assertEqual(len(cells), 6)
            for i, count in ((0,1), (3,2)):
                if not cells[i].strip():
                    self.assertFalse("".join(cells[i:]).strip())
                    continue
                p = int(cells[i])
                self.assertEqual(len(roots[p]), 2*count-1)
                uv = list(map(int, re.findall(r"-?\d+", cells[i+1])))
                ks = list(map(int, re.findall(r"-?\d+", cells[i+2])))
                self.assertEqual((len(uv),len(ks)), (2*count,count))
                for u,v,k in zip(uv[::2],uv[1::2],ks):
                    x = m.Slip(u,v)
                    self.assertEqual(w.resultant(w.G, x.polynomial()), p*k)
                    r, = [r for r in roots[p] if x.value(r)%p == 0]
                    self.assertNotIn((p,r), bits)
                    bits[p,r] = m.five_bit(x)
                    seen.append((u,v))
        self.assertCountEqual(seen, cover.CERTIFICATE)
        for p,rr in roots.items():
            if len(rr)==3:
                r, = [r for r in rr if (p,r) not in bits]
                bits[p,r] = sum(bits[p,s] for s in rr if s!=r)%2
        excluded = {key for key,bit in bits.items() if bit}
        self.assertEqual((len(bits),len(excluded)), (40,23))
        self.assertEqual(excluded, m.examine(m.produce(6,80,False),False).pending)
        self.assertEqual([r for r in roots[137] if bits[137,r]], [32,43])
        # Reading v_5 of the norm without allowing for degree two fails.
        for p,r,n in ((73,18,14600),(101,68,80800)):
            self.assertEqual((bits[p,r],m.strip(n,5)[1]), (1,2))

    def test_two_coordinates_at_137(self):
        q = 137
        _,a,s,_ = w.data(((5,10),(7,7)),w.BASE)
        u = a*pow(s,-1,q)%q
        rr = m.schedule()[q]
        self.assertEqual(rr, (32,43,63))
        self.assertEqual([w.poly(w.B,t)%q for t in rr], [u,131,83])
        self.assertEqual(u,63)
        self.assertEqual([w.poly(w.BETA,t)%q for t in rr], [40,9,113])
        # The two excluded classes give opposite multiplier signs.
        self.assertEqual([w.symbol(w.poly(w.BETA,t),q) for t in rr], [-1,1,-1])

    def test_quotient_on_points(self):
        # Compute the quotient character of the half-ideals independently
        # of the local signs. All primes over 2 lie in <lambda>.
        bits = {(p,r):m.five_bit(x) for p,r,x in m.produce(6)}
        signs = []
        for x,y in w.P:
            ideal = old.support((1,6,4*x-46), (8*y+4*x)**2)
            self.assertTrue(all(v%2 == 0 for v in ideal.values()))
            signs.append((-1)**sum(v//2 * bits[k] for k,v in ideal.items() if k[0]!=2))
        self.assertEqual(signs, [1,1,1,-1])
        for vector in product(range(2), repeat=4):
            eps = (-1)**sum(v for v,s in zip(vector,signs) if s==-1)
            a,b,c,d = [w.sign(p,w.value(p,vector)) for p in (5,11,13,17)]
            self.assertEqual((a*d,b*c), (eps,eps))
            if vector == (0,1,0,0):
                self.assertNotEqual(a, eps)

    def test_no_root_labels(self):
        rows = cover.CERTIFICATE
        rr = m.schedule()
        inert = [p for p in rr if not rr[p]]
        self.assertEqual(len(rows), 31)
        self.assertEqual(cover.check(rows), (inert, [], []))
        self.assertEqual(cover.check(reversed(rows)), (inert, [], []))
        self.assertEqual(cover.check([]), (inert, [p for p in rr if rr[p]], []))
        for i,(b,a) in enumerate(rows):
            n = abs(m.Slip(b,a).norm())
            p = m.strip(m.strip(n,2)[0],5)[0]
            damaged = rows[:i] + rows[i+1:]
            self.assertEqual(cover.check(damaged), (inert,[p],[]))
            self.assertEqual(cover.check(damaged+damaged), (inert,[p],[]))
        # Unknown format, a square factor and no target prime. Resume at turn 4.
        self.assertEqual(cover.check((None,(3,-57),(3,-49))+rows), (inert,[],[1,2,3]))
        a,b,c = (-6,-10),(-5,10),(0,-65)
        self.assertEqual(cover.check(tuple(c if x==b else x for x in rows)), (inert,[137],[]))
        self.assertEqual(cover.norm(*a[::-1],1),cover.norm(*c[::-1],1))
        self.assertEqual(cover.norm(*b[::-1],1),cover.norm(*c[::-1],1))
        self.assertTrue(cover.different(53,(-15,56),(-6,-6)))
        self.assertFalse(cover.different(53,(-6,-6),(1,-56)))

    def test_deletions_from_longer_list(self):
        rows = cover.CERTIFICATE + cover.SUPPLEMENT
        self.assertEqual((len(rows),len(set(rows))), (53,53))
        empty = [p for p,rr in m.schedule().items() if not rr]
        possible = {(x.b,x.a):p for p,r,x in m.produce(10)}
        names = [possible[x] for x in rows]
        self.assertEqual(len(set(names)), 22)
        for i in range(53):
            self.assertEqual(cover.check(rows[:i]+rows[i+1:]), (empty,[],[]))
        for p in set(names):
            damaged = [x for x in rows if possible[x]!=p]
            self.assertEqual(cover.check(damaged), (empty,[p],[]))
        failed = 0
        for i,j in combinations(range(53),2):
            damaged = rows[:i]+rows[i+1:j]+rows[j+1:]
            expected = [names[i]] if names[i]==names[j] else []
            self.assertEqual(cover.check(damaged), (empty,expected,[]))
            failed += bool(expected)
        self.assertEqual(failed, 40)

    def test_whole_group_obligation(self):
        # Read integer relations in a prospective quotient of Cl/H, with
        # coordinates for 40 primes. A row at a complete split sums to zero.
        rr = m.schedule()
        pairs = [(p,r) for p in rr for r in rr[p]]
        def row(keys):
            return [int(pair in keys) for pair in pairs]
        splits = [row([(p,r) for r in roots]) for p,roots in rr.items() if len(roots)==3]
        direct = [(p,r) for p,r,x in m.produce(6) if (x.b,x.a) in cover.CERTIFICATE]
        self.assertEqual((len(direct),len(splits)), (31,9))
        self.assertEqual(m.Slip(-6,26).norm(), 2**5*5**2*101)
        self.assertEqual(rr[101], (68,))

        def nullity(q, multiplicity):
            matrix = splits + [[(multiplicity if p==101 else 1)*v for v in row([(p,r)])]
                               for p,r in direct]
            pivots = {}
            for v in matrix:
                for i in range(len(v)):
                    if not v[i]%q:
                        continue
                    if i not in pivots:
                        pivots[i] = [(x*pow(v[i],-1,q))%q for x in v]
                        break
                    v = [(x-v[i]*y)%q for x,y in zip(v,pivots[i])]
            return len(pairs)-len(pivots)

        # Omit the 101 equation, use it once, or use only its triple.
        self.assertEqual([nullity(2,n) for n in (0,1,3)], [1,0,0])
        self.assertEqual([nullity(3,n) for n in (0,1,3)], [1,0,1])

    def test_replay(self):
        out = StringIO()
        with redirect_stdout(out):
            m.run()
        self.assertEqual(out.getvalue(), (HERE / "run.txt").read_text())
        seen = [x for _, _, x in m.produce(6)]
        self.assertEqual(len(seen), 139)
        for b in range(-6, 7):
            for a in range(-80, 81):
                x = m.Slip(b, a)
                # Determinant of multiplication in the power basis.
                expected = w.det([[a, -170, -170*(b+1)],
                                  [b, a+64, 64*b-106],
                                  [1, b+1, a+b+65]])
                self.assertEqual(x.norm(), expected)

    def test_inventory(self):
        saved, forms = d.linear_box()
        proposed = {p: row for p, row in saved.items() if p > 5}
        self.assertFalse(m.check_inventory(proposed))
        self.assertEqual(len(proposed), 33)
        self.assertEqual(sum(map(len, proposed.values())), 40)
        for p, rr in proposed.items():
            old.check_roots(p, rr)
            short = proposed.copy()
            del short[p]
            self.assertEqual(m.check_inventory(short), {p:(tuple(rr), None)})
            for r in rr:
                for bad in (rr+[r], [x for x in rr if x!=r]):
                    self.assertEqual(set(m.check_inventory({**proposed,p:bad})), {p})
        # A per-row checker never sees removed keys. Exercise that fault
        # model without requiring future versions of the old CLI to allow it.
        for p in (37, 73):
            short = proposed.copy()
            del short[p]
            for q,rr in short.items():
                old.check_roots(q, rr)
            self.assertEqual(sum(map(len,short.values())), 40-len(saved[p]))
            self.assertEqual(len(forms), 38)
            self.assertIn(p, m.check_inventory(short))
        with self.assertRaises(AssertionError):
            old.check_roots(73, [])

    def test_alternate_search_limits(self):
        def positions(w, h):
            return {(p,r) for p,r,_ in m.produce(w,h)}
        all_pairs = positions(6,80)
        self.assertEqual(len(all_pairs), 40)
        self.assertEqual(positions(18,31), all_pairs)
        self.assertEqual(all_pairs-positions(18,30), {(139,102)})
        short = m.examine(m.produce(5))
        self.assertEqual(len(short.direct), 38)
        self.assertEqual(short.pending, {(101,68)})
        self.assertEqual(short.recovered, {(139,102): ((139,58),(139,119))})
        self.assertFalse(short.complete)
        self.assertTrue(m.examine(m.produce(6)).complete)

    def test_losses(self):
        # One slip per position. Try each erasure, then all pairs of erasures
        # at the same completely split prime.
        rr = m.schedule()
        one = {(p,r):x for p,r,x in m.produce(6)}
        def without(*removed):
            return m.examine((p,r,x) for (p,r),x in one.items() if (p,r) not in removed)
        for key in one:
            result = without(key)
            if len(rr[key[0]]) == 3:
                self.assertTrue(result.complete)
                self.assertIn(key, result.recovered)
            else:
                self.assertEqual(result.pending, {key})
        for p, roots in rr.items():
            for a,b in combinations(roots, 2):
                self.assertEqual(without((p,a),(p,b)).pending, {(p,a),(p,b)})
        # With one direct label per singleton and two per split, 31 suffice.
        few = [(p,r,one[p,r]) for p, roots in rr.items() for r in roots[:2]]
        self.assertEqual(len(few), 31)
        self.assertTrue(m.examine(few).complete)
        for i in range(31):
            self.assertFalse(m.examine(few[:i]+few[i+1:]).complete)

    def test_substitutions(self):
        # Keep every receipt and total except the name of its target.
        stream = list(m.produce(6))
        for p,r,x in stream:
            bad = (p, (r+1)%p, x)
            result = m.examine([bad,(p,r,x)])
            self.assertEqual(result.invalid, [bad])
            self.assertIn((p,r), result.direct)
        # A repeat with an identical signed norm preserves all norm counts.
        a,b,c = m.Slip(-6,-10),m.Slip(-5,10),m.Slip(0,-65)
        self.assertEqual({x.norm() for x in (a,b,c)}, {10960})
        yes = m.examine([(137,32,a),(137,43,b)])
        no = m.examine([(137,32,a),(137,32,c)])
        self.assertIn((137,63), yes.recovered)
        self.assertEqual(no.pending-yes.pending, {(137,43),(137,63)})
        # Exactly one zero still permits p^2.
        g = m.Slip(3,-57)
        self.assertEqual(g.norm(), 53**2)
        self.assertEqual([r for r in m.schedule()[53] if g.value(r)%53==0], [1])
        self.assertEqual([h for h in range(53) if w.poly(w.G,1+53*h)%53**2==0], [32])
        self.assertEqual(g.value(1+53*32)%53**2,0)
        self.assertEqual(m.examine([(53,1,g)]).invalid, [(53,1,g)])

    def test_restricted_support(self):
        full = m.examine(m.produce(6))
        restricted = m.examine(m.produce(6, allow_five=False), False)
        self.assertFalse(restricted.invalid)
        self.assertEqual(len(restricted.direct), 17)
        self.assertEqual(len(restricted.pending), 23)
        self.assertIn((137,63), restricted.direct)
        for pair, slips in full.direct.items():
            for x in slips:
                self.assertEqual(m.five_bit(x), int(pair in restricted.pending))
        x,y = m.Slip(-1,-14),m.Slip(1,-50)
        self.assertEqual((x.norm(),y.norm()),(-14600,-1460))
        self.assertEqual([m.five_bit(z) for z in (x,y)], [1,1])
        self.assertEqual(m.strip(abs(x.norm()),5)[1]%2,0)
        self.assertTrue(m.examine([(73,18,x)], False).invalid)

    def test_norm_of_difference(self):
        def failures(width):
            stream = list(m.produce(width))
            hits = []
            for (p,r,x),(q,s,y) in combinations(stream, 2):
                if p != q:
                    continue
                self.assertEqual(m.same_position(p,x,y), r==s)
                if x.norm() == y.norm() and r!=s and d.norm(x.b-y.b,x.a-y.a)%p==0:
                    hits.append((p,x,y))
            return hits
        self.assertEqual(failures(6), [])
        self.assertEqual(failures(18), [(53,m.Slip(-15,56),m.Slip(-6,-6))])
        D,E,F = m.Slip(-15,56),m.Slip(-6,-6),m.Slip(1,-56)
        self.assertEqual({x.norm() for x in (D,E,F,m.Slip(-8,7))}, {1696})
        self.assertEqual([x.value(1)%53 for x in (D,E,F)], [42,42,52])
        self.assertEqual([m.same_position(53,D,x) for x in (D,E,F)],[True,False,False])
        self.assertTrue(m.same_position(53,E,F))

    def test_one_withdrawal(self):
        # Write D, E and X for the three positions. E and F in the visit both give E.
        self.assertFalse(wd.answer(wd.read("DEE"), 1))
        self.assertTrue(wd.answer(wd.read("DEE"), 2))
        self.assertEqual(wd.row("DEE"), wd.row("EDD"))
        self.assertNotEqual(wd.row("DEEE"), wd.row("EDDE"))
        self.assertEqual(wd.read("DEE"), wd.read("XEE"))
        self.assertEqual(wd.count(2), (2,9))
        saved = (HERE/"withdraw-run.txt").read_text().splitlines()[1:]
        self.assertEqual(len(saved),6)
        for i,line in enumerate(saved,3):
            n,h,r,s = map(int,line.split())
            self.assertEqual((n,h,r,s), (i,3**i,i+2,3*i+4))
            self.assertEqual(wd.count(n), (r,s))
        # A name must be remembered on a constant run, and the turn count
        # must be available when the first different name arrives.
        for i in (2,3,29,137):
            state = wd.advance(wd.read("D"*i),"E")
            self.assertFalse(wd.answer(state,i+1))
            self.assertTrue(wd.answer(state,i))
