"""Try a proposed history using only the four rows on the reader's card."""
import argparse


def marks(w):
    a, b, c, d = ((w >> i) & 1 for i in range(4))
    return a ^ d, c ^ d, a ^ b ^ d, a ^ b ^ c ^ d


def visits(w, word):
    yield w
    for letter in word:
        if letter not in "RT":
            raise ValueError("Use R or T for each return")
        if letter == "T":
            w ^= 2
        yield w


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("offset", type=int, choices=range(16))
    parser.add_argument("word", nargs="?", default="", help="a sequence such as RTTR")
    args = parser.parse_args()
    print("Visit   Offset    613   1193   1321   Next 263")
    for i, w in enumerate(visits(args.offset, args.word)):
        print(f"{2*i:5}   {w:6}   " + "  ".join(f"{b:5}" for b in marks(w)))
