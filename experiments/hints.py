"""Public hints on the two rows of Which Ten? §13. Run for the finite audit.

A reader keeps a map from possible original classes to their present classes.
Each branch below carries that entire map forward after the solution. No
extra copies for the two names of the common outward move.
"""
from collections import Counter, defaultdict
from dataclasses import dataclass
from functools import lru_cache

import which_square as sq
from exchange_walk import instruction, label
from return_entry import minus

STEP = instruction(sq.X, sq.Y)
START = {label(minus(4, z, sq.X)): z for z in sq.B}
RULES = ("none", "departure", "return", "both", "three", "once")


@dataclass(frozen=True)
class Schedule:
    rule: str
    # First book to end at the return. Zero keeps the extra step forever.
    switch: int = 0

    def __post_init__(self):
        if self.rule not in RULES or self.switch < 0:
            raise ValueError("Unknown schedule or negative switch")
        if self.switch and self.rule in ("return", "both"):
            raise ValueError("The last mark cannot also be its own hint")

    def hints(self, i):
        departure = (("departure", 1321),)
        arrival = (("return", 1321),)
        if self.rule == "three":
            places = (613, 1193, 1321)
            return (("departure", places[i-1]),) if i <= len(places) else ()
        if self.rule == "once":
            return departure if i == 1 else ()
        return {"none": (), "departure": departure, "return": arrival,
                "both": departure + arrival}[self.rule]

    def last_prime(self, i):
        return 1321 if self.switch and i >= self.switch else 263


@dataclass(frozen=True)
class Trial:
    root: int
    departure: tuple
    middle: tuple
    end: tuple
    answer: str
    last: int


@lru_cache(None)
def crossing(z, letter):
    middle = STEP(z, "R")  # R and T agree here
    return middle, STEP(middle, letter)


def deals(starts, plan, i):
    """Group first by the opening, then by the entire published hint.

    starts is the surviving map after the previous solutions. The outer
    dictionary still permits a test of freshness BEFORE learning the hint.
    """
    groups = defaultdict(lambda: defaultdict(list))
    for root, z in starts.items():
        for letter in "RT":
            middle, end = crossing(z, letter)
            hint = tuple(sq.mark(z if when == "departure" else end, p)
                         for when, p in plan.hints(i))
            prime = plan.last_prime(i)
            last = sq.mark(STEP(end, "R") if prime == 263 else end, prime)
            groups[sq.mark(middle, 263)][hint].append(
                Trial(root, z, middle, end, letter, last))
    return groups


def possibilities(trials, last=None):
    """A singleton justifies a deduction. Empty means inconsistent evidence."""
    return frozenset(t.answer for t in trials if last is None or t.last == last)


def continuations(trials):
    """Only after the last mark and the author's explicit solution."""
    groups = defaultdict(dict)
    for t in trials:
        groups[t.last, t.answer][t.root] = t.end
    return groups


def history(plan, root, word):
    """Replay one sealed series. Rival histories never see the sealed input."""
    if root not in START or not word or set(word) - set("RT"):
        raise ValueError("Give an offset from 0 to 15 and a nonempty word in R,T")
    starts = START
    for i, letter in enumerate(word, 1):
        (opening, hint, actual, trials), = (
            (opening, hint, t, trials)
            for opening, hints in deals(starts, plan, i).items()
            for hint, trials in hints.items() for t in trials
            if (t.root, t.answer) == (root, letter))
        yield opening, hint, actual, trials
        starts = continuations(trials)[actual.last, letter]


def counts(plan, length):
    # Equal current states in distinct past records stay in separate branches.
    frontier = [START]
    for i in range(1, length + 1):
        after = []
        n = Counter()
        for starts in frontier:
            for hints in deals(starts, plan, i).values():
                n["open"] += 1
                n["fresh"] += len(hints) > 1
                for trials in hints.values():
                    n["published"] += 1
                    n["early"] += len(possibilities(trials)) == 1
                    for last in {t.last for t in trials}:
                        n["unresolved"] += len(possibilities(trials, last)) > 1
                    after.extend(continuations(trials).values())
        yield n
        frontier = after


def audit():
    print("Counts of public records. Fresh at opening, early after hint,")
    print("unresolved after last mark but before explicit solution.")
    print("rule       switch book  open fresh published early unresolved")
    plans = [Schedule(rule) for rule in RULES]
    plans += [Schedule(rule, switch) for switch in (1, 4) for rule in ("none", "once")]
    for plan in plans:
        for i, row in enumerate(counts(plan, 5), 1):
            print(f"{plan.rule:10} {plan.switch:6} {i:4} {row['open']:5} {row['fresh']:5}"
                  f" {row['published']:9} {row['early']:5} {row['unresolved']:10}")
    print("Switch at book 4. No preparation. First pair surviving the last mark.")
    for opening, hint, actual, trials in history(Schedule("none", 4), 0, "TRTR"):
        print("opening", opening, "hint", hint, "last", actual.last)
    for letter in "RT":
        print(next(t for t in trials if t.last == actual.last and t.answer == letter))


if __name__ == "__main__":
    audit()
