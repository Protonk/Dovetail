"""Print the five source recordings for Seven Beats, before adding a count.

Use the two rational departures O and 2R on 234446.a1. The first performance
precedes both moves. Search by adjacent comparisons with no predicted turn.
"""
import json

from tuning import ACTIONS, compare, find_turn, play


def clip(code, copies):
    eps, eta = ACTIONS[code]
    bottom = find_turn(lambda j: compare(2, eps, eta, copies, j, j+1))
    return play(2, eps, eta, copies, bottom-2, bottom+2)


def recordings():
    return {"reference": clip(0, 1),
            "takes": {str(k): clip(k, 8) for k in sorted(ACTIONS)}}


def slot(strip, origin, delay=0):
    """The bass plays at zero of the shifted count. Return one-based slot."""
    return 1 + (-int(strip["start"])-origin+delay) % 7


def movements(a, b, delay=0):
    """Only the two audible slots and the promise about the second count."""
    return ACTIONS.get((a-b+delay+2) % 7-2)


if __name__ == "__main__":
    print("export const score = " + json.dumps(recordings(), indent=2) + ";")
