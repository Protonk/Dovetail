"""Date accumulated reports. The command-line examples are synthetic."""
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


def dates(events, certificates):
    """Consume dated evidence once. Certificates[t] supplies stipulated a ≤ U, b ≥ L.

    None means no new bound on that side. The second date is when both values
    were first certified, which may be later than the change it certifies.
    """
    return date_pairs(accumulate(events), certificates)


def date_pairs(pairs, certificates, *, gap_bounds=None):
    """Compare reports to stipulated bounds. gap_bounds[t] bounds rank − order above."""
    upper, lower, gap = None, 0, None
    previous, since, known = None, None, None
    for t, (a, b) in enumerate(pairs):
        # A producer can reuse one buffer. Retain the values at this tick.
        pair = (a, b)
        if type(a) is not int or a < 0 or (b is not None and (type(b) is not int or b < 0)):
            raise ValueError("invalid report")
        if previous is not None:
            x, y = previous
            if a < x or (y is not None and (b is None or b > y)):
                raise ValueError("lost evidence")
        if previous != pair:
            previous, since = pair, t
        u, l = certificates.get(t, (None, None))
        if any(type(x) is not int or x < 0 for x in (u, l) if x is not None):
            raise ValueError("bounds must be natural numbers")
        if gap_bounds is not None and t in gap_bounds:
            g = gap_bounds[t]
            if type(g) is not int:
                raise ValueError("signed bound must be an integer")
            gap = g if gap is None else min(gap, g)
        if gap is not None:
            # A_t − gap ≤ order and, once Bob reports, rank ≤ B_t + gap.
            lower = max(lower, a - gap)
            if b is not None:
                upper = b + gap if upper is None else min(upper, b + gap)
        if u is not None:
            upper = u if upper is None else min(u, upper)
        if l is not None:
            lower = max(l, lower)
        if (upper is not None and a > upper) or (b is not None and b < lower):
            raise ValueError(f"contradictory evidence at date {t}")
        if known is None and a == upper and b == lower:
            known = t
        yield t, pair, (upper, lower), None if known is None else (since, known)


def continuations():
    """Keep the evidence prefix fixed and vary the later observations."""
    common = [(2,6),(4,4),(4,4)]
    return (
        ("wait", common+[(4,4)]*2, {}),
        ("Alice moves", common+[(5,4),(5,4)], {}),
        ("Bob moves", common+[(4,2),(4,2)], {}),
        ("cap only", common+[(4,4)]*2, {3:(4,None)}),
        ("both bounds", common+[(4,4)]*2, {3:(4,None),4:(None,4)}),
        ("unequal and final", common+[(4,2)]*2, {4:(4,2)}),
    )


def thursday():
    print("Synthetic. Each extra bound is stipulated at the indicated date.")
    days = ["Monday", "Tuesday", "Wednesday", "Thursday", "Friday"]
    for label, history, extra in continuations():
        print(label)
        for t, (a,b), (cap,floor), proven in dates(reports(history),extra):
            status = "pair open" if proven is None else (
                f"fixed since {days[proven[0]]}, certified {days[proven[1]]}")
            if a > b or (cap is not None and cap < floor):
                verdict = "unequal"
            else:
                verdict = "equal" if proven else "undecided"
            print(f"  {days[t]:9} ({a},{b})  gap ≥ {a-b:2}  rank cap {cap if cap is not None else '-'}"
                  f"  order floor {floor}  {verdict}, {status}")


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
    parser.add_argument("--thursday", action="store_true", help="compare the fixed classroom records")
    args = parser.parse_args()
    if args.thursday:
        if args.guard or args.log or args.delay or args.budget != 5:
            parser.error("--thursday uses fixed records and bounds")
        thursday()
        raise SystemExit
    if min(args.budget, args.delay) < 0:
        parser.error("negative ticks")
    for stop in (True, False):
        for name, stream in histories(args.delay, args.budget).items():
            rec, log, first, cross, verdict = run(stream, args.budget, stop, args.guard)
            print("synthetic", name, "first" if stop else "continue", rec,
                  "contact", first, "crossing", cross, "=>", verdict)
            if args.log:
                print(*log, sep="\n")
