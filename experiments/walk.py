"""Finite synthetic reports. No elliptic curve data."""
from argparse import ArgumentParser
from dataclasses import dataclass
from fractions import Fraction
from itertools import chain, islice, repeat


@dataclass(frozen=True)
class Evidence:
    date: int
    kind: str
    index: int
    interval: tuple  # stipulated Gram determinant or derivative enclosure


def validate(item):
    lo, hi = map(Fraction, item.interval)
    if type(item.index) is not int or item.index < 0 or lo > hi:
        raise ValueError("malformed evidence")
    if item.kind == "points" and lo > 0:
        return
    if item.kind == "derivative" and (hi < 0 or lo > 0):
        return
    raise ValueError("no certificate")


def accumulate(events):
    a, b = 0, None
    for t, batch in enumerate(events):
        for item in batch:
            if item.date != t:
                raise ValueError("wrong date")
            validate(item)
            if item.kind == "points":
                a = max(a, item.index)
            else:
                b = item.index if b is None else min(b, item.index)
        yield a, b


def reports(history):
    """Turn improvements in a supplied accumulated record into dated fixtures."""
    a, b = 0, None
    for t, (x, y) in enumerate(history):
        if x < a or (b is not None and (y is None or y > b)):
            raise ValueError("lost evidence")
        batch = []
        if x != a:
            batch.append(Evidence(t, "points", x, (1, 2)))
        if y != b:
            batch.append(Evidence(t, "derivative", y, (-2, -1)))
        a, b = x, y
        yield tuple(batch)


def histories(delay, budget):
    common = [(0, 3), (1, 2), (2, 2)]
    return {
        "meeting": chain(common, repeat((2, 2))),
        "later": chain(common, repeat((2, 2), delay), repeat((3, 2))),
        "jump": chain([(0, 3), (1, 3)], repeat((4, 3))),
        "separated": chain([(0, 3)], repeat((1, 2))),
        "postponed": chain([(0, 3)], repeat((1, 2), max(2, budget)), repeat((2, 2))),
    }


def run(history, budget, stop, guard=False):
    record, evidence = [], []
    first = cross = None
    def log():
        for batch in reports(islice(history, budget)):
            evidence.extend(batch)
            yield batch
    for t, (a, b) in enumerate(accumulate(log())):
        record.append((a, b))
        if b is not None and b <= a:
            if first is None:
                first = t
            if b < a and cross is None:
                cross = t
            if stop:
                break
    a, b = record[-1] if record else (0, None)
    upper = '∞' if b is None else b
    if cross is not None:
        result = f"b ≤ {b} < {a} ≤ a" + (" (guard contradicted)" if guard else "")
    elif first is not None:
        result = f"a = b = {a}" if guard else f"b ≤ {b} ≤ a"
    else:
        result = f"timeout, a ≥ {a}, b ≤ {upper}"
    return record, evidence, first, cross, result


if __name__ == "__main__":
    parser = ArgumentParser(description=__doc__)
    parser.add_argument("--budget", type=int, default=5, help="number of ticks, starting at 0")
    parser.add_argument("--delay", type=int, default=0)
    parser.add_argument("--guard", action="store_true", help="add a ≤ b")
    parser.add_argument("--log", action="store_true")
    args = parser.parse_args()
    if min(args.budget, args.delay) < 0:
        parser.error("negative ticks")
    for stop in (True, False):
        for name, stream in histories(args.delay, args.budget).items():
            rec, log, first, cross, verdict = run(stream, args.budget, stop, args.guard)
            print("synthetic", name, "first" if stop else "continue", rec,
                  "contact", first, "crossing", cross, "=>", verdict)
            if args.log:
                print(*log, sep="\n")
