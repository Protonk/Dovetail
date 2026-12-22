"""A fresh witness at every delivery. All readings in the original units."""
from dataclasses import dataclass
from fractions import Fraction as F
from itertools import product

import depth
from string_cuts import cuts, width
from which_ten import sign, value


@dataclass(frozen=True)
class Slip:
    name: str
    reading: F
    excluded_by: tuple


def signs():
    # The product law gives necessity. The following three points realize
    # every surviving count at every stop, including the intermediate one.
    out = []
    for v in [(-5, 0, -10, 0), (0, -3, 1, 0), (3, -7, 1, -5)]:
        assert value(5, v) is None
        u, x, y = [sign(p, value(p, v)) for p in (11, 13, 17)]
        assert u*x*y == 1
        out.append(Slip(str(v), F((x < 0)+(y < 0)),
                        tuple(k for k, s in [('11', u), ('17', y)] if s < 0)))
    for a, b in product([False, True], repeat=2):
        seen = (['11'] if a else []) + (['17'] if b else [])
        allowed = {x+y for x, y in product([0, 1], repeat=2)
                   if (not a or x == y) and (not b or y == 0)}
        assert allowed == {s.reading for s in left(out, seen)}
    return out


def gauges():
    out = []
    for e in [F(0), F(1, 2), F(1)]:
        h = 7-e
        def site(t):
            return 1+h*t*t+e*t*t
        assert [2*(site(1+r)-site(1-r)) for r in (1, 2)] == [56, 112]
        exclude = tuple(k for k, fails in [('distance', e == F(1, 2)), ('side', e > F(1, 2))]
                        if fails)
        out.append(Slip('e='+str(e), 2*h, exclude))
    return out


def orders(exclude=(2, 7)):
    out = []
    for row in depth.candidates(13, 19, 8, exclude):
        m = row.odd << row.k
        out.append(Slip(f'I={row.index} m={m} date={row.first_loss()}', F(m*m),
                        tuple(str(p) for p in (2, 3, 5, 7) if row.index % p == 0)))
    return out


def cuttings(places=3):
    # Use both endpoints of every remaining interval. At least one
    # unrestricted bit beyond the two reported places is needed.
    if places < 3:
        raise ValueError("keep a free letter after the receipts")
    out = []
    for suffix in product((0, 1), repeat=places):
        word = (1, 0)+suffix
        exclude = tuple(k for k, fails in [('same', word[2] != word[3]), ('one', not word[2])]
                        if fails)
        for tail in (0, 1):
            name = ''.join(map(str, word))+f' then {tail} forever'
            out.append(Slip(name, cuts(word)+tail*width(len(word)), exclude))
    return out


def left(slips, receipts):
    return [s for s in slips if set(receipts).isdisjoint(s.excluded_by)]


@dataclass(frozen=True)
class Reading:
    low: F
    high: F
    centre: F
    witness: Slip
    cost: F


def best(slips):
    if not slips:
        raise ValueError("no compatible history")
    low, high = min(s.reading for s in slips), max(s.reading for s in slips)
    centre = F(low+high, 2)
    chosen = min(slips, key=lambda s: abs(s.reading-centre))
    cost = max(abs(s.reading-chosen.reading) for s in slips)
    assert cost == F(high-low, 2)+abs(chosen.reading-centre)
    return Reading(low, high, centre, chosen, cost)


def schedule(slips, receipts):
    """Return the least peak, an attaining permutation and its dated evidence.

    A state is a subset of the announced receipts. The possible slips
    depend only on that subset. An incompatible final file has no schedule.
    """
    receipts = tuple(receipts)
    if len(set(receipts)) != len(receipts):
        raise ValueError("give each receipt a distinct name")
    table = {}
    for mask in range(1 << len(receipts)):
        seen = tuple(k for i, k in enumerate(receipts) if mask & (1 << i))
        here = best(left(slips, seen))
        if not mask:
            table[mask] = here.cost, (), (here,)
            continue
        choices = []
        for i, k in enumerate(receipts):
            if mask & (1 << i):
                cost, order, path = table[mask ^ (1 << i)]
                choices.append((max(cost, here.cost), order+(k,), path+(here,)))
        table[mask] = min(choices, key=lambda candidate: candidate[:2])
    return table[len(table)-1]


def prices(slips, a, b):
    first = best(slips)
    span = first.high-first.low
    if not span:
        raise ValueError("normalization needs a positive initial range")
    return tuple(best(left(slips, s)).cost/span for s in [(), (a,), (b,), (a, b)])


def desks():
    return [('signs', signs(), '11', '17'), ('slope', gauges(), 'distance', 'side'),
            ('order', orders(), '3', '5'), ('string', cuttings(), 'same', 'one')]


def report():
    lower, upper = [], []
    for label, slips, a, b in desks():
        print(label, 'A', a, 'B', b)
        for slip in slips:
            print(' ', slip.name, 'reads', slip.reading, 'lost on', *slip.excluded_by)
        for seen in [(), (a,), (b,), (a, b)]:
            r = best(left(slips, seen))
            print(' ', seen, 'limits', r.low, r.high, 'midpoint', r.centre,
                  'price', r.cost, 'using', r.witness.name)
        x, y, z, t = prices(slips, a, b)
        lower.extend([x, z, t])
        upper.append(y)
        print('  original fractions', x, y, z, t)
        cost, order, path = schedule(slips, (a, b))
        print('  least peak', cost, 'via', *order, 'prices', *(r.cost for r in path))
    print('common half-open window', max(lower), min(upper))
    cost, order, path = schedule(orders(()), ('2', '3', '5', '7'))
    print('all four receipts. least peak', cost, 'via', *order)
    for i, row in enumerate(path):
        print(' ', i, 'cost', row.cost, 'witness', row.witness.name)


if __name__ == "__main__":
    report()
