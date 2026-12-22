"""Exact joint reviews. The two later openings are fixed before publication."""
from collections import defaultdict
from itertools import combinations, product

from reprint import books
from review_slope import signed_change, slope_signal
from seven_review import MOVES, decode, history

BITS = range(2)
BEATS = range(7)


def overlap(y, v, menu=MOVES):
    """Two moves giving the same next close, if one exists."""
    for k, j in product(menu, repeat=2):
        if (y+k-v-j) % 7 == 0:
            return k, j
    return None


def partitions(n):
    """All colourings up to renaming colours, in order of first occurrence."""
    if not n:
        yield ()
        return
    for old in partitions(n-1):
        for colour in range(max(old, default=-1)+2):
            yield old + (colour,)


def palette(menu):
    edges = [(y, v) for y, v in combinations(BEATS, 2) if overlap(y, v, menu)]
    choices = (names for names in partitions(7)
               if all(names[y] != names[v] for y, v in edges))
    return min(choices, key=lambda names: len(set(names)))


def print_review(s, r, x, y, e, k, curved):
    # P acts on the representative AFTER reducing modulo seven.
    return r, y, curved ^ s ^ e ^ ((x+k) % 7 % 2)


def second_reader(review, second_book, second_round):
    r, y, z = review
    opening, close = second_book
    u, v = second_round
    return close ^ r, decode(v-y), z ^ opening ^ (u % 2)


def pairs():
    """d can be fixed arbitrarily since the code ignores its value."""
    first = defaultdict(set)
    messages = set()
    for s, r, x, y, e, k, h in product(BITS, BITS, BEATS, BEATS, BITS, MOVES, BITS):
        review = print_review(s, r, x, y, e, k, h)
        messages.add(review)
        first[review, s, r, x, y].add((e, k, h))
        for f, j in product(BITS, MOVES):
            book, turn = (s ^ e, r ^ f), ((x+k) % 7, (y+j) % 7)
            assert second_reader(review, book, turn) == (f, j, h)
    return messages, first


def trial(preset, move):
    """Realize the preset with first openings and first moves all zero."""
    r, y, h = preset
    # Binary start 6 has opening zero and departure mark one. Play R first.
    first, later = books(6*r, "R" + "RT"[r])
    _, (old, new) = history(0, 0, y, (0, move))
    signal = slope_signal(0, h, h)
    assert (first, old, signed_change(signal, 0)) == ((0, r), (0, y), h)
    return (later, new, (-1, signed_change(signal, -1))), (r, move, h)


def separate(a, b):
    """The common seven-beat close may depend on both presets."""
    j, l = overlap(a[1], b[1])
    return trial(a, j), trial(b, l)


def collision_count():
    count = 0
    for a, b in combinations(product(BITS, BEATS, BITS), 2):
        (seen, need), (other, rival) = separate(a, b)
        assert seen == other and need != rival
        count += 1
    return count


if __name__ == "__main__":
    for menu in (*combinations(MOVES, 3), MOVES):
        colouring = palette(menu)
        print("moves", menu, "colours", len(set(colouring)), colouring)
    messages, first = pairs()
    print(len(messages), "reviews,", len(first), "first observations")
    print("possible triple counts", sorted({len(v) for v in first.values()}))
    print(collision_count(), "pairs of first histories need different reviews")
