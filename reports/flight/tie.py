"""Prepare the second sitting on the existing one-card desk."""
import argparse
from pathlib import Path

import flight

OPEN = ("tie", "strict")
CHANGE = ("stop", "price")


def packet(first, change):
    cards = flight.sections("tie", ("game", *OPEN, "lesson", *CHANGE, "receipt", "tags", "exit"))
    second, = (key for key in OPEN if key != first)
    other, = (key for key in CHANGE if key != change)
    cards[first] = cards["game"] + "\n\n" + cards[first]
    cards[second] = "Keep the machine and the requirement on each rival. Replace only the reference rule.\n\n" + cards[second]
    return {k: cards[k] for k in (first,second,"lesson",change,other,"receipt","tags","exit")}


def prepare(path, seed=20261219):
    flight.prepare(path, seed, seats=flight.roster(seed, OPEN, CHANGE), make_packet=packet)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("path", type=Path)
    parser.add_argument("--seed", type=int, default=20261219)
    args = parser.parse_args()
    prepare(args.path, args.seed)
