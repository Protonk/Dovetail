"""Finite comparison packets. Arithmetic justifications live in reports/machine."""
from pathlib import Path
import re

NOTES = Path(__file__).resolve().parents[1]/"notes"


def packet(names, rows):
    return {"columns": ["magnitude", *names], "rows": rows}


def leg(n, i, j, d, p, a):
    """Rows for |d*x_i - p*x_j| <= a*x_0 with x_0 > 0."""
    if min(i, j, p, a) < 0 or max(i, j) >= n or d <= 0:
        raise ValueError("invalid comparison")
    for sign in (1, -1):
        row = [0]*n
        row[i] += sign*d
        row[j] -= sign*p
        row[0] -= a
        yield row


def loop(d, p, q, a, b, c):
    return packet(["outward", "return"], [
        *leg(3, 0, 1, d, p, a), *leg(3, 1, 2, d, d, b), *leg(3, 2, 0, d, q, c)])


def bounds(name, prefix):
    line, = (s for s in (NOTES/name).read_text().splitlines() if s.startswith(prefix))
    return tuple(map(int, line[len(prefix):].split()[:2]))


def constant389(period):
    pair, = re.findall(r"u_0 in \[(-?\d+),(-?\d+)\] / 10\^6, tails included",
                       (NOTES/"389-run.txt").read_text())
    lo, hi = map(int, pair)
    # L(1) = 2 u_0. With the period theorem a nonzero L(1) costs > 1/144.
    rows = [[10**6, -2*max(-lo, hi)]]
    if period:
        rows.append([-144, 1])
    return packet(["scale"], rows)


def joined(lo, hi, scale):
    # x_0 = |x|, x_1 = scale of the representative, x_2 = signed
    # R_4/(192 log(5)^2), oriented by the same sign as x.
    return packet(["scale", "joined"], [
        [scale, -max(-lo, hi), 0],
        [-scale, max(0, lo, -hi), 0],
        [0, -1, 0],
        *leg(3, 0, 2, 1, 1, 0)])


def rooms(cap, floor):
    # A hypothetical later improvement is the sum of two nonnegative amounts.
    # Once proved, a rank cap or order floor removes the corresponding amount.
    rows = [[1, -1, -1], [-1, 1, 1], [0, -1, 0], [0, 0, -1]]
    if cap:
        rows.append([0, 1, 0])
    if floor:
        rows.append([0, 0, 1])
    return packet(["rank_room", "order_room"], rows)


def strip(conductor):
    record = (NOTES/"strip-run.txt").read_text().split("conductor ")
    block, = (t for t in record if t.startswith(conductor+" "))
    interval, = (s for s in block.splitlines() if s.startswith("x in units 1e-280 "))
    return joined(*map(int, interval.split()[-2:]), 10**280)


EXAMPLES = {
    "389-early": lambda: constant389(False),
    "389-period": lambda: constant389(True),
    "389-cap": lambda: rooms(True, False),
    "389-pair": lambda: rooms(True, True),
    "stein": lambda: strip("234446"),
    "997": lambda: joined(*bounds("join-run.txt", "completed second / 4 in millionths "), 10**6),
    "53771": lambda: strip("53771"),
    "loop": lambda: loop(10, 5, 10, 1, 2, 1),
    "boundary": lambda: loop(10, 10, 0, 0, 10, 0),
}


def period_gap():
    comparison = constant389(True)
    return packet(["scale"], comparison["rows"][1:])


SCALE_EXAMPLES = {name: EXAMPLES[name] for name in ("389-early", "389-period", "stein", "997", "53771")}
SCALE_EXAMPLES["389-gap"] = period_gap
