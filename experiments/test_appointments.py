"""Named instructions and dated records. No name is drawn or given a weight."""
from itertools import combinations, product
from math import lcm
import unittest

from walk import run


def alternating_nullities(n):
    """Count each alternating matrix once in a fixed basis over F_2."""
    counts = [0]*(n+1)
    pairs = list(combinations(range(n),2))
    for code in range(1 << len(pairs)):
        rows = [0]*n
        for k,(i,j) in enumerate(pairs):
            if (code >> k) & 1:
                rows[i] |= 1 << j
                rows[j] |= 1 << i
        pivots = {}
        for row in rows:
            while row:
                key = row.bit_length()
                if key not in pivots:
                    pivots[key] = row
                    break
                row ^= pivots[key]
        counts[n-len(pivots)] += 1
    return counts


def quotient_count(n, v, w):
    """Forms killing two specified vectors in F_2^n descend to the quotient."""
    dimension = n-len({v,w}-{0})  # distinct nonzero vectors are independent in a pair
    return 2**(dimension*(dimension-1)//2)


def play(tree, h):
    """Integer leaves are declarations. A triple stores depth, 2-child, 0-child."""
    record = []
    while isinstance(tree, tuple):
        j, two, zero = tree
        answer = 2 if h is None or j <= h else 0
        record.append((j, answer))
        tree = two if answer else zero
    return tree, record


def collapse(tree):
    decision, log = play(tree, None)
    if not decision or not log:
        return decision
    return (max(j for j, _ in log), 1, 0)


def charge(log):
    return sum(j for j, _ in log)


def centered(residues, n):
    """Signed representatives modulo 2n+1, using only the supplied reply."""
    return tuple((x+n) % (2*n+1)-n for x in residues)


class Appointments(unittest.TestCase):
    def test_same_instructions(self):
        for j, guess, hidden in product(range(1,9), (0,1), (None, *range(10))):
            old = (j, guess, 0)
            early = old if guess else 0
            before, paid = play(old, hidden)
            after, kept = play(early, hidden)
            self.assertEqual(before, after)
            self.assertEqual(charge(paid)-charge(kept), 0 if guess else j)
        # Two ways to write the same declaration change a vote by descriptions.
        descriptions = {"oak": 1, "ash": 0}
        duplicate = dict(descriptions, elm=descriptions["oak"])
        def more_yes(d):
            return list(d.values()).count(1) > list(d.values()).count(0)
        self.assertEqual(set(descriptions.values()),set(duplicate.values()))
        self.assertFalse(more_yes(descriptions))
        self.assertTrue(more_yes(duplicate))

    def test_single_query(self):
        # All full or pruned adaptive trees with up to two consecutive requests.
        layer = [0,1] + list(product(range(1,4),(0,1),(0,1)))
        for tree in [0,1] + list(product(range(1,4),layer,layer)):
            one = collapse(tree)
            a, log = play(tree,None)
            b, shorter = play(one,None)
            self.assertEqual(a,b)
            self.assertLessEqual(charge(shorter),charge(log))
            for h in range(4):  # all larger heights give exactly the h=3 transcript
                self.assertLessEqual(play(one,h)[0],play(tree,h)[0])
        # A cheap early negative on the rival can be lost by the replacement.
        tree = (1,(5,1,0),0)
        self.assertEqual(charge(play(tree,0)[1]),1)
        self.assertEqual(charge(play(collapse(tree),0)[1]),5)

    def test_obligations(self):
        # Each named instruction owes a yes on reference and a no on listed rivals.
        for heights in ((0,), (1,2), (2,1), (3,1,3), (0,2,5)):
            j = max(heights)+1
            rule = (j,1,0)
            self.assertEqual(play(rule,None)[0],1)
            self.assertTrue(all(play(rule,h)[0]==0 for h in heights))
            self.assertEqual(play(rule,j),play(rule,None))  # no further guarantee
            too_short = (j-1,1,0) if j>1 else 1
            self.assertEqual(play(too_short,j-1),play(too_short,None))
        # The price of the same new duty depends on who already owes it.
        plans = {"oak": (3,1,0), "ash": (2,1,0)}
        self.assertEqual(play(plans["oak"],1)[0],0)
        self.assertEqual(play(plans["ash"],2)[0],1)
        self.assertEqual(play(plans["ash"],1)[0],0)

    def test_unbounded_appointments(self):
        for k in range(1,15):
            reference = [play((i,1,0),None)[0] for i in range(1,k+2)]
            rival = [play((i,1,0),k)[0] for i in range(1,k+2)]
            self.assertEqual(rival[:-1],reference[:-1])
            self.assertNotEqual(rival[-1],reference[-1])
        # Separate sufficient singletons invalidate the overlap condition.
        def correct(h):
            return {name for name,tree in [("oak",1),("ash",0)]
                    if play(tree,h)[0] == (h is None)}
        self.assertEqual(correct(None),{"oak"})
        self.assertEqual(correct(8),{"ash"})
        self.assertFalse(correct(None).intersection(correct(8)))

    def test_free_information(self):
        # The hidden tag is fixed throughout each run. Reference tag is zero.
        for n in range(1,9):
            moduli = range(1,n+1)
            tag = lcm(*moduli)
            self.assertTrue(all(tag % m == 0 for m in moduli))
            self.assertNotEqual(tag % (tag+1),0)
            # With exact tag equality even increasing the bound cannot help.
            self.assertEqual(0 % (tag+1),0)
        # A mismatch can disappear on the next query. Retain it.
        self.assertEqual((6 % 5,6 % 6),(1,0))

    def test_signed_readback(self):
        def decode(x,n):
            return centered([c % (2*n+1) for c in x],n)
        for eq in ((0,1,1,-2,0), (0,5,1,-50,31), (-22,9,0,0,13)):
            m = max(map(abs,eq))
            for n in range(m,m+6):
                self.assertEqual(decode(eq,n),eq)
            self.assertNotEqual(decode(eq,m-1),eq)
        # A signed candidate stable for a long finite interval may still be wrong.
        m = lcm(*range(3,16,2))
        x = (0,1,1,-2,m)
        for n in range(2,8):
            self.assertEqual(decode(x,n),(0,1,1,-2,0))
        self.assertEqual(decode(x,m),x)

    def test_alternating_counts(self):
        invertible = 1
        self.assertEqual(alternating_nullities(0),[1])
        for n in (2,4,6):
            counts = alternating_nullities(n)
            self.assertEqual(sum(counts),2**(n*(n-1)//2))
            self.assertFalse(any(counts[1::2]))
            planes = ((2**n-1)*(2**n-2))//6
            self.assertEqual(counts[2],planes*invertible)
            invertible *= (2**(n-1)-1)*2**(n-2)
            self.assertEqual(counts[0],invertible)
            self.assertGreater(3*invertible,sum(counts))
            by_kernel = sum(total*2**(2*k) for k,total in enumerate(counts))
            by_pair = sum(quotient_count(n,v,w)
                          for v,w in product(range(2**n),repeat=2))
            self.assertEqual(by_pair,by_kernel)
            self.assertEqual(quotient_count(n,1,1),quotient_count(n,1,0))
            self.assertGreater(quotient_count(n,0,0),quotient_count(n,1,1))
        # Counting bases as distinct kernels overcounts every plane six times.
        self.assertEqual(alternating_nullities(2),[1,0,1])
        self.assertNotEqual((4-1)*(4-2),1)

    def test_two_revisions(self):
        for wait, extra in product(range(1,6),repeat=2):
            common = [(0,1)]*wait
            contact = common+[(1,1)]*extra
            def record(xs):
                log, evidence, first, crossing, _ = run(xs,len(xs),False)
                return [a==b for a,b in log],evidence,first,crossing
            no, e0, _, _ = record(common)
            yes, e1, _, _ = record(contact)
            last, e2, first, crossing = record(contact+[(2,1)])
            self.assertEqual((e2[:len(e0)],e2[:len(e1)]),(e0,e1))
            self.assertEqual((no[-1],yes[-1],last[-1]),(False,True,False))
            self.assertEqual((first,crossing),(wait,wait+extra))
            self.assertEqual(sum(x!=y for x,y in zip(last,last[1:])),2)
            self.assertIsNone(run(contact+[(2,1)],len(contact)+1,True)[3])


if __name__ == "__main__":
    unittest.main()
