"""The third printing, an independent check for Dovetail 4a2e5b3e.

Close at 1321 from book one with no hints. The descent and local rows
on 118081 are inputs."""
from collections import Counter, defaultdict
from itertools import product
from pathlib import Path
import sys

from hints import START, crossing
from which_square import mark

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from reports.hints.reader import marks, visits
sys.path.pop(0)


def books(w, word):
    z = START[w]
    pages = []
    for letter in word:
        y, z = crossing(z, letter)
        pages.append((mark(y, 263), mark(z, 1321)))
    rows = list(map(marks, visits(w, word)))
    assert pages == [(u[3], v[2]) for u, v in zip(rows, rows[1:])]
    return pages


def histories():
    # A history here counts the original label and the letters through book 2.
    observed = {name: set() for name in ("Cedar", "Birch", "Alder", "No review")}
    future = defaultdict(set)
    for w, e, f, g in product(range(16), "RT", "RT", "RT"):
        first, second, third = books(w, e + f + g)
        s, r = first
        future[s, r, e].add((second, f, third, g))
        if second == (0, 1):
            observed["No review"].add((w, e + f))
            if e == "R":
                observed["Birch"].add((w, e + f))
                if first == (0, 0):
                    observed["Cedar"].add((w, e + f))
            if first == books(6, "T")[0]:
                observed["Alder"].add((w, e + f))

        # Reprint, and a correction calculated from the next opening.
        if e == f == g:
            assert first == third
        c = r ^ second[0]
        assert c == (w >> 2) & 1
        for (opening, closing), answer in zip((first, second, third), (e, f, g)):
            assert "RT"[c ^ opening ^ closing] == answer

    return observed, future


def audit(future):
    # Fix ONE public review written before choosing book 2. Its possible first
    # histories project to a nonempty subset of eight (opening, closing, letter)
    # triples. The projection is exact for these tests. For each triple the
    # four future words give four distinct rows, independent of the hidden start.
    keys = sorted(future)
    assert len(keys) == 8 and all(len(rows) == 4 for rows in future.values())
    counts = Counter()
    for mask in range(1, 1 << len(keys)):
        support = [k for i, k in enumerate(keys) if mask & (1 << i)]
        one, two, three = (defaultdict(set) for _ in range(3))
        for s, r, e in support:
            one[s, r].add(e)
            for second, f, third, g in future[s, r, e]:
                two[second].add(f)
                three[third].add(g)
        closings = {r for s, r, e in support}
        bits = {s ^ r ^ int(e == "T") for s, r, e in support}
        open_first = all(len(v) == 2 for v in one.values())
        solve_two = all(len(v) == 1 for v in two.values())
        solve_three = all(len(v) == 1 for v in three.values())
        assert solve_three == (len(bits) == 1)
        if open_first:
            counts["keeps first open"] += 1
            counts["also solves second"] += solve_two
            counts["also solves third"] += solve_three
            assert solve_two == (len(closings) == 1)
            assert closings == {int(f == "T") for f in two[0, 0]}
            assert not solve_three
        # Control. Publishing c=0 solves both later books without fixing the
        # first close, but gives away the first answer to its original reader.
        if support == [k for k in keys if k[0] ^ k[1] == int(k[2] == "T")]:
            assert solve_two and solve_three and len(closings) == 2 and not open_first
    return dict(counts)


if __name__ == "__main__":
    observed, future = histories()
    for name, records in observed.items():
        print(name, len(records), dict(sorted(Counter(word for _, word in records).items())))
    print("255 nonempty sets of first-book triples", audit(future))
