"""Exhaust the abstract quotient of paired replies, in exact finite arithmetic."""
from collections import Counter
from itertools import combinations, combinations_with_replacement, product

G = frozenset(product(range(8), range(4)))
ZERO = (0, 0)
T = (4, 0)


def add(x, y):
    return (x[0]+y[0]) % 8, (x[1]+y[1]) % 4


def generated(points):
    subgroup = {ZERO}
    for generator in points:
        multiples = {ZERO}
        value = generator
        while value != ZERO:
            multiples.add(value)
            value = add(value, generator)
        subgroup = {add(x, y) for x in subgroup for y in multiples}
    return frozenset(subgroup)


def subgroups():
    found = {frozenset({ZERO})}
    pending = list(found)
    while pending:
        subgroup = pending.pop()
        for point in G-subgroup:
            larger = generated((*subgroup, point))
            if larger not in found:
                found.add(larger)
                pending.append(larger)
    return found


def labels(subgroup):
    return frozenset(k for k in range(4)
                     if all((l-2*k*w) % 8 == 0 for l,w in subgroup))


def conflicting_point(subgroups):
    bad = set().union(*subgroups)
    return next((x for x in sorted(bad) if add(x, T) in bad), None)


def succeeds(subgroup, k):
    for x in G:
        move = (x[0]-2*k*x[1]) % 8 == 0
        if (add(x, T) if move else x) in subgroup:
            return False
    return True


def is_chain(family):
    return all(a <= b or b <= a for a, b in combinations(family, 2))


def nonempty_families(groups):
    groups = list(groups)
    for size in range(1, len(groups)+1):
        yield from combinations(groups, size)


def replies(subgroup, point):
    """All allowed answers to this query for a successful choice on G."""
    if point in subgroup:
        return (True,)
    if add(point, T) in subgroup:
        return (False,)
    return (False, True)


def adaptive_labels(subgroup):
    """Labels selected by the two-query procedure over every allowed reply."""
    choices = set()
    for first in replies(subgroup, (0, 2)):
        point = (0, 1) if first else (2, 1)
        base = 0 if first else 1
        for second in replies(subgroup, point):
            choices.add(base if second else base+2)
    return choices


def distinguishes(models, sites):
    """Can fixed queried representatives identify the model for any rule?"""
    observed = set()
    for subgroup in models:
        possible = set(product(*(replies(subgroup, site) for site in sites)))
        if observed.intersection(possible):
            return False
        observed.update(possible)
    return True


def replay():
    all_groups = subgroups()
    count = Counter(len(labels(h)) for h in all_groups)
    assert count == {0: 15, 1: 4, 2: 2, 4: 1}
    feasible = [h for h in all_groups if T not in h]
    assert all((T not in h) == bool(labels(h)) for h in all_groups)
    assert all(succeeds(h, k) == (k in labels(h))
               for h in all_groups for k in range(4))
    print("subgroups", len(all_groups), "feasible", len(feasible))
    print("number of sufficient labels -> number of subgroups", sorted(count.items()))
    chains = 0
    for family in nonempty_families(feasible):
        common = set.intersection(*(set(labels(h)) for h in family))
        chain = is_chain(family)
        assert (conflicting_point(family) is None) == bool(common) == chain
        chains += chain
    assert chains == 21
    print("nonempty feasible families 127; compatible chains", chains)
    maximal = sorted((h for h in feasible if len(h) == 4),
                     key=lambda h: min(labels(h)))
    assert all(adaptive_labels(h) <= labels(h) for h in feasible)
    assert not any(distinguishes(maximal, sites)
                   for size in (1, 2) for sites in combinations_with_replacement(G, size))
    fixed = ((0, 2), (0, 1), (2, 1))
    assert distinguishes(maximal, fixed)
    print("two adaptive queries suffice; three fixed queries are necessary and sufficient")
    for a, b in combinations(maximal, 2):
        point = conflicting_point((a, b))
        assert point is not None
        print("choices", sorted(labels(a)), sorted(labels(b)),
              "opposing requirements at", point, "and", add(point, T))


if __name__ == "__main__":
    replay()
