"""At 7, what can be forgotten after grouping the 49 ordinary weights?

Read the archived sign +1 computation for Stein's original equation.
test_charles.py reproduces these inputs from the modular symbols.
"""
from ast import literal_eval
from math import comb
from pathlib import Path
from crossings import cross, walk

RUN = Path(__file__).resolve().parents[1] / 'reports/fable-01/second-run.txt'


def weights():
    prefix = 'weights mod 49 '
    line, = [s for s in RUN.read_text().splitlines() if s.startswith(prefix)]
    row = tuple(literal_eval(line[len(prefix):]))
    assert len(row) == 49
    return row


def extend(state, block):
    return state + (block,)


def totals(state):
    return tuple(sum(block) % 49 for block in state)


def moments(state):
    return tuple(sum(t*v for t, v in enumerate(block)) % 7 for block in state)


def fourth(state):
    return sum(comb(r+7*t, 4)*v for r, block in enumerate(state)
               for t, v in enumerate(block)) % 49


def slope(r):
    return ((4*r**3 - 18*r**2 + 22*r - 6) * pow(24, -1, 7)) % 7


def corrected(state):
    return sum(comb(r, 4)*v + 7*slope(r)*u
               for r, (v, u) in enumerate(zip(totals(state), moments(state)))) % 49


def paths(row):
    # Block r holds the seven lifts of a single residue, in order.
    fine = walk((), (row[r::7] for r in range(7)), extend)
    coarse = walk((), ((v,) for v in totals(fine[-1])), extend)
    return cross(fine, coarse, totals), cross(fine, coarse, fourth)


if __name__ == '__main__':
    agree, query = paths(weights())
    a, b = agree.pair(7, 7)
    print('Totals modulo 49', totals(a))
    print('First moments modulo 7', moments(a))
    print('Lost agreements', list((agree - query).indices()))
    print('Fourth coefficient modulo 49, fine, collapsed, corrected',
          fourth(a), fourth(b), corrected(a))
