"""Cut the packet down. Bounds are on what this fixed reader can distinguish."""
from zero_editor import HERE, intervals
from zero_reader import Board, vectors
from zero_weights import witness


def budget(board, full, rival):
    """Maximum total deletable contribution in each currently rejecting row.

    Labels -j and +j denote the minus and plus tests. A rival is excluded
    precisely when at least one of its listed deletion limits holds.
    """
    left, right = board.marginals(rival, full)
    return {sign*j: -x-1 for sign, row in ((-1, left), (1, right))
            for j, x in enumerate(row, 1) if x < 0}


def weights(start):
    plus, minus = witness(start, 10**6, 49)
    return {-49: minus[48], **{j: plus[j-1] for j in range(46, 50)}}


def certify(sites):
    board = Board()
    full = board.bounds(sites)
    target, = vectors(board.groups(full))
    rivals = [target[:-2]+tail for tail in ((-6, -7), (-7, -3), (-7, -4))]
    a, b, c = [budget(board, full, r) for r in rivals]
    assert set(a) == {-49} and set(b) == {-49, 46, 47, 48}
    assert set(c) == {46, 47, 48, 49}
    costs = {k: weights(k) for k in sites}
    # Excluding all three requires one of these seven pairs of inequalities.
    pairs = [(a[-49], j, b[j], 7 if j == 48 else 1) for j in (46, 47, 48)]
    pairs += [(b[-49], j, c[j], 1) for j in (46, 47, 48, 49)]
    proofs = []
    for u, j, v, multiplier in pairs:
        combined = [row[-49]+multiplier*row[j] for row in costs.values()]
        cap = sorted(combined)[93]
        deficit = sum(max(0, cap-x) for x in combined)
        excess = 94*cap-deficit-u-multiplier*v
        assert excess > 0
        proofs.append((u, j, v, multiplier, cap, deficit, excess))

    # A feasible choice of 93 deletions uses equal weights (including for +48).
    erased = sorted(sites, key=lambda k: costs[k][-49]+costs[k][48])[:93]
    keep = tuple(k for k in sites if k not in erased)
    assert len(keep) == 102 and list(vectors(board.groups(board.bounds(keep)))) == [target]
    return target, (a, b, c), proofs, keep


def losses(sites, target, limits):
    """Classify every single deletion. Short-circuit by exhibiting a rival."""
    board = Board()
    lo, hi = board.bounds(sites)
    failures = []
    for k in sites:
        cost = weights(k)
        if any(all(cost[j] > u for j, u in test.items()) for test in limits):
            failures.append(k)
            continue
        plus, minus = witness(k, 10**6, 49)
        bounds = tuple(x-y for x,y in zip(lo, minus)), tuple(x+y for x,y in zip(hi, plus))
        if any(v != target for v in vectors(board.groups(bounds))):
            failures.append(k)
    return failures


def run():
    sites = intervals()
    target, limits, proofs, keep = certify(sites)
    print("target", *target)
    for lim in limits:
        print("limits", lim)
    print("minus49 budget, plus row, plus budget, multiplier, cap, deficit, excess")
    for row in proofs:
        print(*row)
    print("retained", len(keep), "dropped", len(sites)-len(keep))
    print("keep (one-based)", *(sites.index(k)+1 for k in keep))
    bad = losses(sites, target, limits)
    print("single deletions preventing full recovery", len(bad))
    print("one-based", *(sites.index(k)+1 for k in bad))


if __name__ == "__main__":
    run()
