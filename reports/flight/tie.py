"""Replay the second sitting from its recorded cards, with empty answer files."""
import argparse
from pathlib import Path

import flight


def prepare(path):
    flight.prepare(path, replay="02")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("path", type=Path)
    prepare(parser.parse_args().path)
