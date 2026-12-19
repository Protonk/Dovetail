"""Does the base tail switching first force the area sign?"""
from all_cuts import MARKS, cover, encloser
from area import coefficients, independence, local, profile, second
from height import bounds

MODEL = (1, -1, 0, -19, -66)
POINTS = ((6,0), (22,88))
SIZE = 8000


def run():
    print("signs and lower margins in trillionths, through", SIZE)
    cubic,n,bad,a2,sign = local(MODEL, (1712213,))
    odd, masks = independence(MODEL, POINTS, cubic, n)
    print("points", POINTS, "odd count at", odd, "masks", masks)
    assert odd and all(masks)
    cs = coefficients(cubic, bad, a2, SIZE)
    print("a5", cs[5])
    assert sign == 1 and cs[5] == -4 and 500*bounds(n)[0] > 2
    box = encloser(cs, n)
    profiles = []
    for units in (False, True):
        print("unit tail" if units else "base tail")
        profiles.append(profile(cover(box, units, base_end=500,
                                      marks=MARKS+(1250,2500))))
    return (*profiles, second(cs,n,bound=210,cutoff=4096))


if __name__ == "__main__":
    run()
