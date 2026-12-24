"""Exact Fourier–Motzkin search. All results must pass comparison_check."""
from fractions import Fraction
from math import gcd, lcm

from comparison_check import direction_table, table


class Unfinished(Exception):
    """Count only the exhausted stage. A finished base search retains its proof."""

    def __init__(self, pairs, base=None):
        super().__init__(pairs)
        self.pairs = pairs
        self.base = base
        self.stage = "base" if base is None else "direction"


def _primitive(xs):
    g = gcd(*xs) or 1
    return [x//g for x in xs]


def _merge(a, b, p, q):
    return tuple(p*x+q*y for x, y in zip(a, b))


def _extend(history, n):
    """Start with magnitude one. Each saved system gives one interval."""
    x = [Fraction(1)]+[Fraction(0)]*(n-1)
    for j, rows in reversed(history):
        lower, upper = [], []
        for row in rows:
            if row[j]:
                bound = -sum(c*t for c, t in zip(row, x))/row[j]
                (upper if row[j] > 0 else lower).append(bound)
        # All lower bounds lie below all upper bounds by construction.
        x[j] = max(lower) if lower else min(upper, default=Fraction(0))
    scale = lcm(*(t.denominator for t in x))
    return _primitive([int(t*scale) for t in x])


def search(problem, budget=None, order="sparse"):
    """Return nonnegative row weights or an integer vector, never an unchecked guess.

    One unit of budget buys one pair of opposite signs. The order changes
    which coordinate is eliminated next and has no effect on validation.
    """
    n, rows = table(problem)
    if order not in ("sparse", "first", "last"):
        raise ValueError("unknown order")
    if budget is not None and (type(budget) is not int or budget < 0):
        raise ValueError("budget must be a nonnegative integer")
    current = {}
    for i, row in enumerate(rows):
        if any(row):
            weights = [0]*len(rows)
            weights[i] = 1
            current[tuple(row)] = tuple(weights)
    todo = list(range(1, n))
    history = []
    used = 0
    while True:
        for row, w in current.items():
            if row[0] > 0 and not any(row[1:]):
                return {"weights": _primitive(w)}
        if not todo:
            return {"vector": _extend(history, n)}

        def price(j):
            return sum(r[j] > 0 for r in current)*sum(r[j] < 0 for r in current)
        if order == "sparse":
            j = min(todo, key=price)
        else:
            j = todo[0] if order == "first" else todo[-1]
        todo.remove(j)
        history.append((j, tuple(current)))
        nxt = {r: w for r, w in current.items() if r[j] == 0}
        pos = [(r, w) for r, w in current.items() if r[j] > 0]
        neg = [(r, w) for r, w in current.items() if r[j] < 0]
        for u, a in pos:
            for v, b in neg:
                if budget is not None and used >= budget:
                    raise Unfinished(used)
                used += 1
                g = gcd(u[j], v[j])
                p, q = -v[j]//g, u[j]//g
                r = _merge(u, v, p, q)
                if any(r) and r not in nxt:
                    w = _merge(a, b, p, q)
                    if r[0] > 0 and not any(r[1:]):
                        return {"weights": _primitive(w)}
                    nxt[r] = w
        current = nxt


def search_scale(problem, budget=None, order="sparse"):
    """Two ordinary searches. Each gets the same limit on opposite-sign pairs."""
    directions = direction_table(problem)
    base = search(problem, budget, order)
    if "weights" in base:
        return {"base": base}
    try:
        return {"base": base, "direction": search(directions, budget, order)}
    except Unfinished as stop:
        raise Unfinished(stop.pairs, base) from stop
