"""Realize individual targets at 13 with each choice at 17 on separate twists."""
from math import isqrt

from euler_file import large_list, twist


def targets():
    yield None
    for x in range(13):
        for y in range(13):
            if (y*y+x*y-x**3+x*x+79*x-289) % 13 == 0:
                yield x, y


def run():
    places = large_list()
    print("places", len(places), "reductions at 5 and 11 both O")
    print("13 17 k j D-bits nonsquare")
    records = {}
    for q in ((7,7),(8,2)):
        for p in targets():
            m,k,j,d,row,u,v = twist(places, (p,q))
            # x = X/h^2, y = Y/h^3 on the integral model.
            h, X, Y = 2*m, u, v-u*m
            a2, a4, a6 = (-3*d-1)//4, -79*d*d, 289*d**3
            assert Y*Y+h*X*Y == X**3+a2*h*h*X*X+a4*h**4*X+a6*h**6
            print(p, q, k, j, d.bit_length(), isqrt(d)**2 != d)
            records[p,q] = d
    return records


if __name__ == "__main__":
    run()
