"""Read walks through 16 on d=118081. Coordinates as in return_entry.

At 263 take the abscissa of 15 times a local representative. O is None.
The two choices for the reading at y are inputs, not identifications of
its local representative. The experiment works for either.
"""
import argparse
from collections import Counter, defaultdict
from itertools import combinations, product

import crossings
from return_entry import A, B, X4, candidates, entries, minus, plus, project
from twist_directions import dot, kernel, rows

FIRST, SECOND = [sorted(z for z in entries(4) if project(z) == label)
                 for label in (A, B)]
ETA = (0, 0, 2, 0)


def instruction(x, y):
    shift, total = minus(4, y, x), plus(4, y, x)

    def step(z, move):
        if move == "T":
            return plus(4, z, shift)
        if move == "R":
            return minus(4, total, z)
        raise ValueError(move)
    return step


def walk(x, y, z, word):
    # Comparing tuples of states counts journeys independently of words.
    return crossings.walk(z, word, instruction(x, y)).states


def label(k):
    """Inverse of inclusion from W on ker p, in the basis K,T,P2,L."""
    a, b, c, d = k
    assert a % 8 == b % 8 == c % 2 == d % 2 == 0
    return ((a//8)*8) ^ ((b//8)*9) ^ ((c//2)*2) ^ ((d//2)*13)


def read(y, path, at_y=0):
    ((_, mask),) = rows(263)
    def odd(w):
        bit = dot(mask, label(minus(4, w, y)))
        return 141 if bit ^ at_y else None
    return tuple(odd(w) if j % 2 else 145 for j, w in enumerate(path))


def reconstruct(x, y, record, visit, known):
    """Given any one visit and the odd readings, recover every visit."""
    if len(record) % 2 or len(record) < 2:
        raise ValueError("Need a first-row reading after the last return")
    odds = record[1::2]
    if not 0 <= visit < len(record):
        raise ValueError("The known visit must belong to this walk")
    here = minus(4, known, y if visit % 2 else x)
    other = plus(4, here, ETA)
    offsets = [here if value == odds[visit//2] else other for value in odds]
    return tuple(plus(4, base, k) for k in offsets for base in (x, y))


def groups(x, y, starts, extra, at_y=0):
    buckets = defaultdict(Counter)
    for z in starts:
        for word in product("TR", repeat=4):
            path = walk(x, y, z, word + tuple(extra))
            buckets[read(y, path, at_y)][path] += 1
    return buckets


def adjacent():
    """Use just the primes from the second scan with 2-part of order 16."""
    masks = [[], []]
    print("q  odd_part  root  bits  on_b  on_a")
    for q, n, root, mask, _ in candidates():
        if n % 32:
            print(q, n//16, root, format(mask, "04b")[::-1],
                  dot(mask, 13), dot(mask, 15))
            for j, w in enumerate((13, 15)):  # L and P2+L
                if not dot(mask, w):
                    masks[j].append((q, mask))
        if q == 1321:
            break
    for subset in masks + [masks[0]+masks[1]]:
        print([q for q, _ in subset], kernel([m for _, m in subset]))
        for t in combinations(subset, 4):
            if len(kernel([m for _, m in t])) == 1:
                print(t)
                break


def decode(u, v, w, t):
    """Marks different from the known x at 613,1193,1321 and y at 263."""
    b, c = w ^ u, t ^ w
    d = v ^ c
    a = u ^ d
    return a + 2*b + 4*c + 8*d


def recover_start(x, changed):
    """Use the four comparisons in the order on p.51, with known references."""
    w = decode(*changed)
    z, = (z for z in SECOND if label(minus(4, z, x)) == w)
    return z


def words():
    y = FIRST[0]
    print("starts extra words paths records paths_per_record words_per_path")
    for starts in ([X4], SECOND):
        for extra in ("", "T", "R"):
            buckets = groups(X4, y, starts, extra)
            counts = [n for bucket in buckets.values() for n in bucket.values()]
            print(len(starts), extra or "-", sum(counts), len(counts), len(buckets),
                  sorted({len(b) for b in buckets.values()}), sorted(set(counts)))
    print("at y = O, start x, last move T")
    for word in product("RT", repeat=4):
        path = walk(X4, y, X4, word + ("T",))
        print("".join(word), " ".join("O" if n is None else str(n) for n in read(y, path)))


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--adjacent", action="store_true", help="try adjacent visits")
    if parser.parse_args().adjacent:
        adjacent()
    else:
        words()
