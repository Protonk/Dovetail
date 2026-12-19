"""First common negative anchor for the two first-witness tests."""
from itertools import combinations_with_replacement

from unsigned import CURVES, symbols


def first(tables):
    names = [n for n, _ in CURVES]
    units = [a for a in range(1, 13) if a % 5]
    for length in range(1, 6):
        for i, paths in enumerate(combinations_with_replacement(units, length), 1):
            rows = [[tables[n][25][a] for a in paths] for n in names]
            if all(sum(row) == 8 for row in rows):
                print("length", length, "hit at", i, "paths", *paths)
                for n, row in zip(names, rows):
                    print("N", n, "symbols", *row, "sum", sum(row))
                return paths
        print("length", length, "exhausted", i)
    return None


if __name__ == "__main__":
    first(symbols("quadratic-run.txt"))
