"""Finite common-height contrasts. Full derivation and radii in notes/height.md."""
import argparse
from fractions import Fraction as F

import four
import row
from companions import (S, add_terms, ceil, exp_poly, fourier, moments,
                        pi_hi, pi_lo, sqrt_box)

SIZE = 3200
MESH = 64
DENOM = 3125
ROOT5 = sqrt_box(5, 5)


def multiplier(n, m):
    """Integers u,v for (u+v sqrt(5))/4 after summing the cosine weights."""
    a = m//5
    assert m == 5*a and a % 2 and a >= 3
    j, r = divmod(n+a//2, a)
    if r == a//2:
        return 0, 0
    if j % 5 == 0:
        return 4, 0
    return -1, 1 if j % 5 in (1, 4) else -1


def merge(real, radical):
    lo, hi = real
    mixed = [x*y for x in radical for y in ROOT5]
    return (lo+min(mixed))/4, (hi+max(mixed))/4


def bounds(n):
    low, high = sqrt_box(n, n)
    cl, ch = 2*pi_lo/high, 2*pi_hi/low
    l, h = exp_poly(ch, 9)//1, ceil(exp_poly(cl, 8))
    return cl, ch, l, h


def allowance(n, m):
    cl, _, _, h = bounds(n)
    start = (m//5+1)//2
    q = F(h, S)
    return 4*q**start/(cl**2*start**2*(1-q))


def enclose(c, n, *, order, subtract=False, mesh=MESH, cutoff=1024):
    assert order in (0, 2)
    cl, ch, l, h = bounds(n)
    q = F(h, S)
    assert 0 < q < 1 and len(c)*cl > 1
    tail = 2*F(ceil(q**len(c)*S), S)/(1-q)
    parts = [multiplier(j, DENOM) for j in range(len(c))]
    boxes, radii = [], []
    for index, factor in enumerate((5 if subtract else 4, 1)):
        offset = 4 if index == 0 and subtract else 0
        coeff = [(pair[index]-offset)*a for a, pair in zip(c, parts)]
        assert all(abs(a) <= factor*2*j for j,a in enumerate(coeff))
        if order == 0:
            lo, hi = add_terms(coeff, l, h)
            radius = tail
        else:
            ((_, lo, hi, radius),) = moments(coeff, cl, ch, h, tail, 80, cutoff, mesh, [2])
        radii.append(radius*factor)
        boxes.append((lo-radii[-1], hi+radii[-1]))
    return merge(*boxes), (radii[0]+ROOT5[1]*radii[1])/4


def report(label, box, radius):
    scale = 10**12
    print(label, "in trillionths", box[0]*scale//1, ceil(box[1]*scale),
          "included tail radius <=", ceil(radius*scale))


def run():
    print("sign +1, m", DENOM, "series through", SIZE, "mesh denominator", MESH)
    data = {}
    for n in (four.N, row.N):
        if n == four.N:
            c = fourier(four.C, SIZE, 1, {2: four.curve()})
        else:
            c = row.coefficients(SIZE, row.local())
        print("N", n, "q times", S, *bounds(n)[2:])
        for m in (DENOM, 15625, 78125):
            e = allowance(n, m)
            k = 0
            numerator = e.numerator
            while numerator < e.denominator:
                k += 1
                numerator *= 10
            print("m", m, "weighted comparison error <=", -(-100*numerator//e.denominator), "/ 10^", k+2)
        plain, radius = enclose(c, n, order=0)
        report("constant weight", plain, radius)
        delta = n == four.N
        box, radius = enclose(c, n, order=2, subtract=delta)
        report("weighted minus x" if delta else "weighted directly", box, radius)
        if delta:
            old = F(34, 10**10)
            box = box[0]-old, box[1]+old
            report("weighted using the old enclosure", box, radius+old)
        data[n] = plain, box
    return data


def refine():
    print("Stein, sign +1, m", DENOM, "series through", SIZE, "cutoff 2048")
    c = fourier(four.C, SIZE, 1, {2: four.curve()})
    for mesh in (64, 96):
        box, r = enclose(c, four.N, order=2, subtract=True, mesh=mesh, cutoff=2048)
        report("weighted minus x, mesh "+str(mesh), box, r)
    old = F(34, 10**10)
    result = box[0]-old, box[1]+old
    report("weighted using the old enclosure", result, r+old)
    return result


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--refine", action="store_true")
    if parser.parse_args().refine:
        refine()
    else:
        run()
