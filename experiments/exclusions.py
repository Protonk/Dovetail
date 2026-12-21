"""Two reported actions and their exact exclusion certificate in the finite quotient."""
from argparse import ArgumentParser
from collections import Counter
from itertools import combinations_with_replacement, product
from four_marks import G, T, ZERO, add, generated, labels, replies, subgroups

MAXIMAL = tuple(generated([(2*k, 1)]) for k in range(4))
ACTION = {"move": True, "stay": False}


def scaled(point, n):
    return ((n*point[0]) % 8, (n*point[1]) % 4)


def transcript(first, second):
    """Return k and classes claimed safe by the adaptive answers."""
    second_site = (0, 1) if first else (2, 1)
    a = add((0, 2), T) if first else (0, 2)
    b = add(second_site, T) if second else second_site
    k = (0 if first else 1)+(0 if second else 2)
    return k, a, b


def certificate(subgroup, first, second):
    k, a, b = transcript(first, second)
    return k, (T not in subgroup, a not in subgroup, b not in subgroup)


def reversed_answers(subgroup, sites):
    """Possible transcripts when one fixed unknown bit reverses every word.

    Each site denotes a queried full representative. Repeated quotient
    classes permit independent free replies at distinct representatives.
    Repeating an identical record adds no information; remove such repeats.
    """
    return {tuple(answer ^ flip for answer in answers)
            for answers in product(*(replies(subgroup, site) for site in sites))
            for flip in (False, True)}


def reversed_distinguishes(sites):
    seen = set()
    for subgroup in MAXIMAL:
        current = reversed_answers(subgroup, sites)
        if seen.intersection(current):
            return False
        seen.update(current)
    return True


def calibrated_labels(subgroup):
    """Outputs after observing the origin and decoding both later words."""
    possible = set()
    for flip in (False, True):
        origin_answer = True ^ flip
        for first in replies(subgroup, (0, 2)):
            decoded_first = (first ^ flip) ^ (not origin_answer)
            second_site = (0, 1) if decoded_first else (2, 1)
            for second in replies(subgroup, second_site):
                decoded_second = (second ^ flip) ^ (not origin_answer)
                k, _, _ = transcript(decoded_first, decoded_second)
                possible.add(k)
    return possible


def complementary(k, point):
    return (point[0]-2*k*point[1]) % 8 < 4


def replay():
    groups = subgroups()
    count = Counter()
    for subgroup in groups:
        for first, second in product((False, True), repeat=2):
            k, a, b = transcript(first, second)
            assert a == add(scaled(b, 2), T)
            assert b == ((2*k+4) % 8, 1)
            _, exclusions = certificate(subgroup, first, second)
            assert all(exclusions) == (k in labels(subgroup))
            if T not in subgroup:
                assert a not in subgroup or b not in subgroup
                count[(a in subgroup, b in subgroup)] += 1
    assert count == {(False, False): 12, (True, False): 12, (False, True): 4}
    print("28 feasible subgroup/transcript pairs")
    print("false first, false second and count", sorted(count.items()))
    bad = generated([T])
    assert all(certificate(bad, first, second)[1] == (False, True, True)
               for first, second in product((False, True), repeat=2))
    print("horizontal shift model: both reported exclusions hold, no label works")
    for size in (1, 2, 3):
        total = 0
        for sites in combinations_with_replacement(sorted(G), size):
            assert not reversed_distinguishes(sites)
            total += 1
        print("globally reversed, unsuccessful fixed queries", size, total)
    assert reversed_distinguishes((ZERO, (0, 2), (0, 1), (2, 1)))
    assert all(calibrated_labels(h) <= labels(h) for h in groups if T not in h)
    print("origin calibration: three adaptive or four fixed queries suffice")


def show(first, second, subgroup=None):
    k, a, b = transcript(first, second)
    print("selected k =", k)
    print("classes claimed safe", a, b)
    print("a = 2b+s =", add(scaled(b, 2), T))
    print("certificate requires all three outside the subgroup", T, a, b)
    if subgroup is not None:
        _, exclusions = certificate(subgroup, first, second)
        for point, outside in zip((T, a, b), exclusions):
            print(point, "outside" if outside else "inside (failed exclusion)")
        print("label succeeds" if all(exclusions) else "label fails")


def main():
    parser = ArgumentParser(description=__doc__)
    parser.add_argument("answers", nargs="*", help="two adaptive answers, move or stay")
    parser.add_argument("--model", choices=("0", "1", "2", "3", "zero", "shift"),
                        help="check a chosen abstract subgroup")
    args = parser.parse_args()
    if not args.answers and args.model is None:
        replay()
        return
    if len(args.answers) != 2 or any(word not in ACTION for word in args.answers):
        parser.error("supply two answers, move or stay")
    subgroup = None
    if args.model == "zero":
        subgroup = generated([])
    elif args.model == "shift":
        subgroup = generated([T])
    elif args.model is not None:
        subgroup = MAXIMAL[int(args.model)]
    show(*(ACTION[word] for word in args.answers), subgroup)


if __name__ == "__main__":
    main()
