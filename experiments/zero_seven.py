"""Seven optional intervals. Read the file numbers only in this host replay."""
from functools import lru_cache
from itertools import combinations

from zero_editor import Board, intervals, vectors
from zero_reader import SCALE
from zero_weights import witness

GIVEN = {13: -6, 17: -6, 19: -8}
MENU = tuple(range(38, 45))


def choices(items):
    return [s for n in range(len(items)+1) for s in combinations(items, n)]


def messages(answers, cut):
    # One row per first history. Every column is a permitted continuation.
    before = choices(tuple(i for i in MENU if i <= cut))
    after = choices(tuple(i for i in MENU if i > cut))
    classes = {}
    for history in before:
        row = tuple(answers[history+suffix] for suffix in after)
        classes.setdefault(row, []).append(history)
    return classes


@lru_cache(None)
def experiment():
    sites = intervals()
    b = Board()

    def read(starts):
        return tuple(sorted(vectors(b.groups(b.bounds(starts), GIVEN))))

    five = read(sites[:36])
    answers = {indices: read(sites[:37]+tuple(sites[i-1] for i in indices))
               for indices in choices(MENU)}
    a, z = answers[()]
    a0 = b.bounds(sites[:37])
    # Row order is minus 1..49, plus 1..49. The seven costs apply to either vector.
    def margins(v):
        lo, hi = b.marginals(v, a0)
        return lo+hi

    def costs(i):
        p, m = witness(sites[i-1], SCALE, 49)
        return m+p

    rows = tuple(zip(margins(a), margins(z), *(costs(i) for i in MENU)))
    first = []
    for v in five:
        # Keep the largest failure, or the smallest nonnegative margin.
        slack = margins(v)
        k = slack.index(min(slack))
        first.append((v, -(k+1) if k < 49 else k-48, slack[k]))
    return five, answers, rows, first


def price_source(rows):
    """Exact integer input of the Rocq client, cross-checked in the tests."""
    return "Definition slips : list slip := [\n" + ";\n".join(
        "  Slip "+" ".join(map(str, row)) for row in rows) + "\n]."


def passes(row, side, keep):
    return row[side] >= sum(row[i-36] for i in keep)


def run():
    five, answers, rows, first = experiment()
    a, z = answers[()]
    print("N 234446, keep 13=-6 17=-6 19=-8, units 10^-12")
    print("36, then tightest signed test and margin after 37")
    for v, j, slack in first:
        print(*v, f"{j:+d}", slack)
    print("37 A", *a)
    print("37 B", *z)
    print("full menu minimum slack for A", min(r[0]-sum(r[2:]) for r in rows))
    print("allowances +32 -26")
    for side in range(2):
        print("AB"[side], rows[80][side], rows[25][side])
    print("number, bin, charges +32 -26, B minimum slack, rejecting tests")
    for i in MENU:
        bad = [-(j+1) if j < 49 else j-48 for j,r in enumerate(rows)
               if not passes(r, 1, (i,))]
        print(i, intervals()[i-1], rows[80][i-36], rows[25][i-36],
              min(r[1]-r[i-36] for r in rows), *bad)
    print("cut, early histories, later continuations, distinct messages, class sizes")
    for cut in range(37,45):
        c = messages(answers, cut)
        print(cut, sum(map(len,c.values())), len(next(iter(c))), len(c),
              *sorted(map(len,c.values())))
    print("all selections in order 38..44, A or AB, residual B +32 -26")
    for keep, answer in answers.items():
        assert answer in ((a,), (a,z))
        print("".join(str(int(i in keep)) for i in MENU),
              "A" if answer == (a,) else "AB",
              *(r[1]-sum(r[i-36] for i in keep) for r in [rows[80], rows[25]]))


if __name__ == "__main__":
    run()
