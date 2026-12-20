"""Finite paths and comparisons. Indices are visits, including visit zero.

Supply immutable states and moves and a deterministic step. None may denote a
real state (e.g. the group identity). Only UNKNOWN denotes a missing reading.
"""
from dataclasses import dataclass
from enum import Enum


class Missing(Enum):
    UNKNOWN = "unknown"

    def __bool__(self):
        raise TypeError("test for UNKNOWN explicitly")


UNKNOWN = Missing.UNKNOWN


@dataclass(frozen=True)
class Path:
    states: tuple
    moves: tuple

    def __post_init__(self):
        if len(self.states) != len(self.moves) + 1:
            raise ValueError("one initial state and one arrival per move")

    def __len__(self):
        return len(self.states)

    def __getitem__(self, i):
        return self.states[i]

    def edges(self):
        return zip(self.states, self.moves, self.states[1:])


def walk(start, moves, step):
    moves = tuple(moves)
    states = [start]
    for move in moves:
        states.append(step(states[-1], move))
    return Path(tuple(states), moves)


def fork(path, i, moves, step):
    """Preserve the prefix through visit i and replace all subsequent moves."""
    if not 0 <= i < len(path):
        raise IndexError(i)
    tail = walk(path[i], moves, step)
    return Path(path.states[:i] + tail.states, path.moves[:i] + tail.moves)


def after(moves, step, read):
    """Turn an experiment into a new observation, reusable even with a generator."""
    moves = tuple(moves)
    return lambda state: read(walk(state, moves, step)[-1])


def forget(read, keep):
    """Transform known answers only. For example, keep the length of a list."""
    def observed(state):
        result = read(state)
        return UNKNOWN if result is UNKNOWN else keep(result)
    return observed


def _and(x, y):
    if x is False or y is False:
        return False
    return UNKNOWN if x is UNKNOWN or y is UNKNOWN else True


@dataclass(frozen=True)
class Sheet:
    a: Path
    b: Path
    rows: tuple

    def __post_init__(self):
        if len(self.rows) != len(self.a) or any(len(r) != len(self.b) for r in self.rows):
            raise ValueError("each visit pair needs one answer")
        if any(v is not True and v is not False and v is not UNKNOWN for r in self.rows for v in r):
            raise TypeError("answers must be True, False or UNKNOWN")

    def __getitem__(self, ij):
        i, j = ij
        return self.rows[i][j]

    def pair(self, i, j):
        return self.a[i], self.b[j]

    def indices(self, answer=True):
        for i, row in enumerate(self.rows):
            for j, value in enumerate(row):
                if value is answer:
                    yield i, j

    def count(self, answer=True):
        return sum(1 for _ in self.indices(answer))

    def _combine(self, other, op):
        if self.a is not other.a or self.b is not other.b:
            raise ValueError("combine observations of the same two paths in the same order")
        return Sheet(self.a, self.b, tuple(tuple(op(x,y) for x,y in zip(r,s))
                                          for r,s in zip(self.rows, other.rows)))

    def __and__(self, other):
        return self._combine(other, _and)

    def __sub__(self, other):
        return self._combine(other, lambda x,y: _and(x, UNKNOWN if y is UNKNOWN else not y))

    def svg(self, **kwargs):
        from .svg import svg
        return svg(self, **kwargs)


def compare(a, b, test):
    return Sheet(a, b, tuple(tuple(test(x,y) for y in b) for x in a))


def cross(a, b, read, read_y=None):
    """Read each visit once. Use compare for custom or partially known equality."""
    other = read if read_y is None else read_y
    xs, ys = tuple(map(read, a)), tuple(map(other, b))
    return Sheet(a, b, tuple(tuple(UNKNOWN if x is UNKNOWN or y is UNKNOWN else x == y
                                 for y in ys) for x in xs))
