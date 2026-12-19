"""A caller and a source of ideal relations for Which Ten?, with independent checks."""
from collections import defaultdict
from dataclasses import dataclass
from itertools import combinations
from math import isqrt

import which_ten as w


# The caller derives the whole schedule. Empty rows are part of its input.
def schedule():
    bound = isqrt(4 * 468892) // 9
    sieve = set(range(2, bound + 1))
    for n in range(2, isqrt(bound) + 1):
        sieve.difference_update(range(n*n, bound + 1, n))
    return {p: tuple(r for r in range(p)
                     if (r**3 - r*r - 64*r + 170) % p == 0)
            for p in sorted(sieve) if p > 5}


@dataclass(frozen=True)
class Slip:
    b: int
    a: int

    def value(self, r):
        return r*r + self.b*r + self.a

    def polynomial(self):
        return (1, self.b, self.a)

    def remainder(self):
        # f reduced modulo the slip is z*T + y.
        b, a = self.b, self.a
        return b*b + b - a - 64, a*(b+1) + 170

    def norm(self):
        z, y = self.remainder()
        return y*y - self.b*y*z + self.a*z*z


def strip(value, q):
    if value <= 0:
        raise ValueError("supply a positive integer")
    k = 0
    while value % q == 0:
        value //= q
        k += 1
    return value, k


def produce(width, height=80, allow_five=True):
    """Yield (p,root,slip) from norms alone, without consulting the schedule."""
    for b in range(-width, width+1):
        for a in range(-height, height+1):
            x = Slip(b, a)
            p, _ = strip(abs(x.norm()), 2)
            if allow_five:
                p, _ = strip(p, 5)
            if 5 < p <= 152 and w.prime(p):
                z, y = x.remainder()
                yield p, (-y * pow(z, -1, p)) % p, x


def five_bit(x):
    """Coefficient of mu modulo <lambda> for a checked monic slip."""
    _, j = strip(abs(x.norm()), 5)
    if not j or x.a % 5 == 0:
        return j % 2
    # The entire contribution comes from the degree-two prime.
    assert (x.b % 5, x.a % 5, j % 2) == (4, 1, 0)
    return (j // 2) % 2


@dataclass
class Account:
    direct: dict
    recovered: dict
    pending: set
    invalid: list

    @property
    def complete(self):
        return not (self.invalid or self.pending)


def examine(stream, allow_five=True):
    """Keep bad reports separate, keep going, and never infer rows from the stream."""
    due = schedule()
    good = defaultdict(list)
    invalid = []
    for p, r, x in stream:
        if p not in due or r not in due[p] or x.value(r) % p:
            invalid.append((p, r, x))
            continue
        n = abs(w.resultant(w.G, x.polynomial()))
        if n == 0:
            invalid.append((p, r, x))
            continue
        m, _ = strip(n, 2)
        if allow_five:
            m, _ = strip(m, 5)
        if m != p:
            invalid.append((p, r, x))
            continue
        good[p, r].append(x)
    recovered, pending = {}, set()
    for p, rr in due.items():
        missing = [(p, r) for r in rr if (p, r) not in good]
        if len(rr) == 3 and len(missing) == 1:
            # The other two ideals and (p) determine this one.
            recovered[missing[0]] = tuple((p, r) for r in rr if (p, r) in good)
        else:
            pending.update(missing)
    return Account(dict(good), recovered, pending, invalid)


def check_inventory(proposed):
    """Return every discrepancy, including absent and unexpected prime keys."""
    due = schedule()
    return {p: (due.get(p), proposed.get(p)) for p in sorted(due.keys() | proposed.keys())
            if p not in due or p not in proposed or due[p] != tuple(sorted(proposed[p]))}


def same_position(p, x, y):
    """On checked slips at a completely split odd prime, test BOTH norms."""
    for sign in (-1, 1):
        h = tuple(a + sign*b for a, b in zip(x.polynomial(), y.polynomial()))
        if w.resultant(w.G, h) % p:
            return False
    return True


def controls():
    columns = [(4, -27), (1, 3, -49), (1, -3), (2, -10)]
    assert [w.resultant(w.G, h) for h in columns] == [1, 1, 4, 400]
    for j, (p, r) in enumerate([(19, 4), (29, 19), (13, 11), (53, 45)]):
        assert r in schedule()[p]
        signs = [w.symbol(w.poly(h, r), p) for h in columns]
        assert signs == [-1 if i == j else 1 for i in range(4)]
        print("unit and ideal test", p, r, *signs)


def scan(width, allow_five=True):
    account = examine(produce(width, allow_five=allow_five), allow_five)
    assert not account.invalid
    print("width", width, "support", (2, 5) if allow_five else (2,),
          "slips", sum(map(len, account.direct.values())), "positions", len(account.direct),
          "from (p)", sorted(account.recovered), "pending", sorted(account.pending))
    return account


def run():
    due = schedule()
    print("f(T)=T^3-T^2-64T+170, 5<p<=152, t^2+b*t+a, |a|<=80")
    print("root counts", {k: sum(len(rr)==k for rr in due.values()) for k in (0,1,3)})
    controls()
    scan(5)
    full = scan(6)
    restricted = scan(6, False)
    assert full.complete
    print("p | r | b | a | signed norm | class modulo <lambda> | number of direct reports")
    for p, rr in due.items():
        if not rr:
            print(p, "| -")
        for r in rr:
            row = full.direct[p, r]
            x = min(row, key=lambda v: abs(v.norm()))
            bit = five_bit(x)
            assert all(five_bit(v) == bit for v in row)
            assert bit == int((p, r) in restricted.pending)
            print(p, r, x.b, x.a, x.norm(), bit, len(row), sep=" | ")
    for p, group in [(137, [Slip(-6,-10), Slip(-5,10), Slip(0,-65)]),
                     (53, [Slip(-15,56), Slip(-6,-6), Slip(1,-56)])]:
        print("p", p, "roots", due[p])
        for x in group:
            print(x.b, x.a, x.norm(), [x.value(r) % p for r in due[p]])
        for x, y in combinations(group, 2):
            delta = (x.b-y.b, x.a-y.a)
            print("difference", w.resultant(w.G, delta), "same prime", same_position(p,x,y))


if __name__ == "__main__":
    run()
