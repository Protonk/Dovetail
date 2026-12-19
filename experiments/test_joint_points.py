"""Read the same subset of Stein's four points at four good primes."""
from collections import Counter
from itertools import product
from pathlib import Path
from unittest import TestCase

from four import BASIS, C, N, plus, rhs

MASKS = tuple(product(range(2), repeat=4))  # P1 written first
PRIMES = (5, 11, 13, 17)
RUN = Path(__file__).resolve().parents[1] / "notes" / "joint-points-run.txt"


def classes(p):
    """Label the entire quotient by doubles. At 17 use P1 and P2 as A and B."""
    assert N % p
    group = {None} | {(x,y) for x in range(p) for y in range(p)
                      if (y*y-rhs(C, x)) % p == 0}
    points = [(4*x % p, 4*(2*y+x) % p) for x,y in BASIS]
    assert set(points) <= group
    doubles = {plus(z,z,p,C) for z in group}
    assert (len(group), len(doubles)) == {5:(10,5), 11:(18,9), 13:(20,10), 17:(24,6)}[p]
    labels = {z:0 for z in doubles}
    if p == 17:
        a,b = points[:2]
        for label, rep in enumerate((a,b,plus(a,b,p,C)), 1):
            block = {plus(rep,z,p,C) for z in doubles}
            assert labels.keys().isdisjoint(block)
            labels.update(dict.fromkeys(block, label))
    else:
        assert len(group) == 2*len(doubles)
        labels.update(dict.fromkeys(group-doubles, 1))
    assert labels.keys() == group

    result = {}
    for mask in MASKS:
        z = None
        for take, point in zip(mask, points):
            if take:
                z = plus(z,point,p,C)
        result[mask] = labels[z]
    return result


def records():
    columns = [classes(p) for p in PRIMES]
    return {m: tuple(col[m] for col in columns) for m in MASKS}


def combine(*rows):
    return tuple(map(sum, zip(*rows)))


def read_sum(table, coeffs):
    return table[tuple(c % 2 for c in coeffs)]


def subset_records(rows, table):
    for mask in MASKS:
        if any(mask):
            total = combine(*(r for r,take in zip(rows,mask) if take))
            yield read_sum(table, total)


class JointPoints(TestCase):
    def test_classes(self):
        data = records()
        saved = {}
        for line in RUN.read_text().splitlines()[1:]:
            fields = line.split()
            saved[tuple(map(int, fields[:4]))] = (*map(int, fields[4:7]), "0ABC".index(fields[7]))
        self.assertEqual(data, saved)
        for (i,j,k,last), row in data.items():
            self.assertEqual(row, (j^k, k^last, k, (i^last)+2*(j^k^last)))
        self.assertEqual(len(set(data.values())), 16)
        self.assertEqual({row[:3] for m,row in data.items() if not m[0]},
                         set(product(range(2), repeat=3)))
        bits = [(a,b,c,d//2) for a,b,c,d in data.values()]
        self.assertTrue(all(sum(row)%2 == 0 for row in bits))
        for i in range(4):
            triples = Counter(row[:i]+row[i+1:] for row in bits)
            self.assertEqual(triples, dict.fromkeys(product(range(2), repeat=3), 2))

    def test_missing_prime(self):
        table = records()
        raw = {tuple(int(z != 0) for z in row) for row in table.values()}
        missing = {(a,b,c,0) for a,b,c in product(range(2), repeat=3) if a^b^c}
        self.assertEqual(set(MASKS)-raw, missing)
        target = (1,1,1,0)
        u,v,w,t = (0,1,-1,0), (1,0,1,1), (1,1,0,-1), (0,0,1,0)
        for i, point in enumerate((u,v,w,t)):
            row = read_sum(table, point)
            self.assertEqual(tuple(int(x != 0) for x in row),
                             tuple(b ^ (j == i) for j,b in enumerate(target)))
        # The first list recovers 2P4, P3, P2 and hence 2P1. The other
        # has an exact relation. Even the full classes agree on every subset.
        other = combine(u,v)
        self.assertEqual(other, (1,1,0,1))
        self.assertEqual(combine(w,(0,0,0,2)), other)
        self.assertEqual(list(subset_records((u,v,w,t),table)),
                         list(subset_records((u,v,other,t),table)))


if __name__ == "__main__":
    print("P1 P2 P3 P4   5 11 13 17  (C = A+B)")
    for subset, (a,b,c,d) in records().items():
        print(*(f"{i:2}" for i in subset), " ", a, " ", b, " ", c, " ", "0ABC"[d])
