"""Host audit of adversarial deletion on the frozen 29-bracket packet.

Replay with python3 -B reports/zero-editor/depth/erase.py.
A live reader receives reader.py and only their retained bracket indices.
"""
from reader import observations, coefficient_bounds, decimal_box

starts = [173, 233, 304, 358, 425, 471, 516, 582, 644, 673, 722, 750, 813,
          864, 926, 987, 1035, 1058, 1089, 1155, 1204, 1224, 1273, 1309,
          1333, 1457, 1516, 1541, 1580]


def replay():
    c0, cw, k, center_mass, masses = observations(starts)
    central_count = 4
    central_plus = central_count * center_mass
    # +1 is impossible for every exact value of the constants in their boxes
    # above high; +1 satisfies the plus constraint below low.
    low = c0[0] + cw[0] - k[1] - central_plus
    high = c0[1] + cw[1] - k[0] - central_plus
    print('C(f), C(G), kappa:')
    for constant in (c0, cw, k):
        print(*decimal_box(constant, 9))
    print('threshold enclosure', *decimal_box((low, high), 9))

    def plus(indices):
        return sum(masses[i][0] for i in indices)

    def minus(indices):
        return sum(masses[i][1] for i in indices)

    def bounds(indices, count=central_count):
        p = count * center_mass + plus(indices)
        m = minus(indices)
        return coefficient_bounds(c0, cw, k, p, m)

    def show(label, indices, count=central_count):
        lo, hi = bounds(indices, count)
        possible = [a for a in (-1, 1) if lo <= a <= hi]
        print(label, *decimal_box((lo, hi), 9), possible)
        return possible

    # Even the most stringent constants in the boxes leave −1 feasible on
    # the full packet. Both inequalities relax on erasing any bracket.
    assert central_plus + plus(starts) <= c0[0] + cw[0] + k[0]
    assert minus(starts) <= c0[0] - cw[1] - k[1]

    by_mass = sorted(starts, key=lambda i: masses[i][0], reverse=True)
    best = next(j for j in range(len(starts) + 1) if plus(by_mass[:j]) > high)
    worst = next(j for j in range(len(starts) + 1) if plus(by_mass[::-1][:j]) > high)
    assert (best, worst) == (17, 29)
    # These failures persist even if the gamma constants and kappa are
    # evaluated exactly. They are not due to outward rounding of constants.
    assert plus(by_mass[:best - 1]) < low
    assert plus(by_mass[::-1][:worst - 1]) < low
    print('best retained count', best, 'worst retained count', worst)
    print('best retained starts', sorted(by_mass[:best]))
    print('best16 surplus', *decimal_box((plus(by_mass[:16]) - high,
                                         plus(by_mass[:16]) - low), 9))
    print('best17 surplus', *decimal_box((plus(by_mass[:17]) - high,
                                         plus(by_mass[:17]) - low), 9))
    print('deletion allowance', *decimal_box((plus(starts) - high,
                                             plus(starts) - low), 9))
    assert show('full', starts) == [-1]
    assert show('best16', by_mass[:16]) == [-1, 1]
    assert show('best17', by_mass[:17]) == [-1]
    assert show('worst28 (delete 173)', by_mass[1:]) == [-1, 1]
    assert plus(starts[:20]) <= low
    assert plus(starts[:21]) > high
    assert show('prefix20', starts[:20]) == [-1, 1]
    assert show('prefix21', starts[:21]) == [-1]

    fatal = []
    for i in starts:
        retained = [j for j in starts if j != i]
        if plus(retained) > high:
            assert bounds(retained)[1] < 1
        else:
            assert plus(retained) <= low
            assert bounds(retained)[0] <= -1 < 1 <= bounds(retained)[1]
            fatal.append(i)
    assert fatal == [173, 233, 304, 358, 425, 471, 516]
    print('fatal single deletions', fatal)
    print('safe single deletions', [i for i in starts if i not in fatal])

    # Central multiplicity is a different input. Do not count it in the
    # 29 bracket deletions. Removing the whole central reading is a control.
    assert show('no central reading', starts, count=0) == [-1, 1]

    print('plus and minus lower mass per bracket (outward display)')
    for i in by_mass:
        p, m = masses[i]
        print(i, *decimal_box((p, p), 9), *decimal_box((m, m), 9))

    # Two-test control: the separately minimal deletions need not coincide.
    from itertools import combinations

    toy = [(2, 0), (0, 2)]
    for axis in range(2):
        assert any(sum(row[axis] for row in deletion) >= 1
                   for deletion in combinations(toy, 1))
    assert not any(all(sum(row[axis] for row in deletion) >= 1 for axis in range(2))
                   for deletion in combinations(toy, 1))
    assert all(sum(row[axis] for row in toy) >= 1 for axis in range(2))


if __name__ == '__main__':
    replay()
