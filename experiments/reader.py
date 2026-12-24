"""Pure reader on a transcript of odd-prime reductions."""
from dataclasses import dataclass
from math import isqrt, prod
from curves import Curve, show


def prime(p):
    return type(p) is int and p >= 3 and all(p % k for k in range(2, isqrt(p)+1))


@dataclass(frozen=True)
class Reply:
    p: int
    reduced: object  # None means bad


def query(e, p):
    if not prime(p):
        raise ValueError("need odd prime")
    return Reply(p, (e.A % p, e.B % p) if e.disc % p else None)


def reader(record):
    if type(record) is not tuple:
        raise ValueError("transcript only")
    for r in record:
        if type(r) is not Reply or not prime(r.p) or (r.reduced is not None and
            (type(r.reduced) is not tuple or len(r.reduced) != 2 or
             any(type(x) is not int or not 0 <= x < r.p for x in r.reduced))):
            raise ValueError("unreduced input")
    # Chronological prefixes, as in Reader.Ends.
    order = (3, 5, 7)
    if len(record) >= 3:
        order += (11 if record[0].reduced == (2, 0) else 13,)
    if tuple(r.p for r in record) != order[:len(record)]:
        raise ValueError("transcript does not follow this reader's questions")
    if len(record) < len(order):
        return order[len(record)]
    return "no"  # candidate decision, deliberately fallible


def run(e):
    record = ()
    while True:
        action = reader(record)
        if isinstance(action, str):
            return record, action
        record += (query(e, action),)


def foil(record):
    m = prod({r.p for r in record})
    return m, Curve(-1, m*m)


def demo():
    e = Curve(-1, 0)
    log, answer = run(e)
    m, f = foil(log)
    assert run(f) == (log, answer)
    print("same queries, replies and stop", log, answer)
    for r in log:
        print(r.p, "Δ mod p", e.disc % r.p, f.disc % r.p)
    q = f.add((0, m), (0, m))
    assert f.excludes_torsion(q)
    print(f"M={m}, Δ={f.disc}, P=(0,{m}), 2P={show(q)}, a ≥ 1 vs a=0 (Wiles p.3)")
    print("equation visible at tick 0, B =", e.B, "vs", f.B)


if __name__ == "__main__":
    demo()
