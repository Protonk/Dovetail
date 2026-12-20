"""The two old reviews of the original departure on 118081.

Run from the checkout with python3 -B experiments/old_reviews.py.
Use the common W and the inclusion maps from Which Ten? §§10–13.
Characters come from the cubic. The current book uses the class operations.
"""
from collections import defaultdict
from itertools import product

import hints
from twist_directions import dot, rows
from which_square import mark


def bit(p, w):
    ((_, mask),) = rows(p)
    return dot(mask, w)


def reviews(w, left=0, right=0):
    """Both shifts measured from the reference for this deal."""
    return bit(47, w ^ left), bit(233, w ^ right)


def book(w, decision):
    middle, end = hints.crossing(hints.START[w], decision)
    return mark(middle, 263), mark(end, 1321)


def possibilities(keep):
    # An intervening T changes only P2. Neither old row sees it.
    records = defaultdict(set)
    for w, decision in product(hints.START, "RT"):
        opening, last = book(w, decision)
        records[opening, keep(w), last].add(decision)
    return records


def run():
    print("Opening 263 and final 1321. Number of distinct public records.")
    print("reviews          total  forced  both")
    for name, read in (("none", lambda w: ()),
                       ("47", lambda w: bit(47, w)),
                       ("233", lambda w: bit(233, w)),
                       ("47 and 233", reviews),
                       ("agree?", lambda w: bit(47, w) == bit(233, w)),
                       ("13", lambda w: bit(13, w))):
        records = possibilities(read)
        forced = sum(len(s) == 1 for s in records.values())
        print(f"{name:15} {len(records):6} {forced:7} {len(records)-forced:5}")
    print("Change review references. Pairs with zero and nonzero correction.")
    for name, shifts in (("same", ((u,u) for u in range(16))),
                         ("any", product(range(16), repeat=2))):
        counts = [0, 0]
        for u, v in shifts:
            a, b = reviews(0, u, v)
            counts[a ^ b] += 1
        print(name, *counts)


if __name__ == "__main__":
    run()
