"""Read walks through 16 on d=118081. Coordinates as in return_entry.

At 263 take the abscissa of 15 times a local representative. O is None.
The two choices for the reading at y are inputs, not identifications of
its local representative. The experiment works for either.
"""
from collections import Counter, defaultdict
from itertools import product

from return_entry import A, B, X4, entries, minus, plus, project
from twist_directions import dot, rows

FIRST, SECOND = [sorted(z for z in entries(4) if project(z) == label)
                 for label in (A, B)]
ETA = (0, 0, 2, 0)


def walk(x, y, z, word):
    step, total = minus(4, y, x), plus(4, y, x)
    path = [z]
    for move in word:
        if move == "T":
            z = plus(4, z, step)
        elif move == "R":
            z = minus(4, total, z)
        else:
            raise ValueError(move)
        path.append(z)
    return tuple(path)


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


if __name__ == "__main__":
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
