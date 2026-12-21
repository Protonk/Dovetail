"""Independent finite calculations for Which Ten? §15. Run sage -python experiments/another_sage.py."""
import argparse
from itertools import product

from sage.all import QQ, Qp, GF, EllipticCurve

d = 118081
E = EllipticCurve(QQ, [0, -3*d, 0, -1264*d**2, 18496*d**3])
K = E(QQ(3073803620)/247**2, QQ(81934764268439308)/247**3)
T = E(QQ(726084106992)/481**2, QQ(178143960147476552)/481**3)


def local(p):
    curve = E.change_ring(GF(p))
    return curve, curve(K), curve(T)


def exchanges(p):
    """Coefficient pairs modulo eight passing the test at p, before clearing odd parts."""
    curve, k, t = local(p)
    n = curve.cardinality()
    assert n % 16 == 8
    h = n // 8
    assert (h*t).order() == 8
    return {(i,j) for i in (1,3,5,7) for j in (0,2,4,6) if not h*(i*k+j*t)}


def replay():
    old = [(991,12413), (47,5333), (2467,4253), (4931,14699)]
    new = [15139,23081,16001,15013]
    later = [exchanges(p) for p in new]
    print("Coefficient pairs left after adding each of", new)
    for a,b in old:
        earlier = exchanges(a) & exchanges(b)
        print(a, b, [len(earlier & request) for request in later])

    curve, k, t = local(2833)
    assert curve.cardinality() == 2880
    assert len({45*(i*k+j*t) for i,j in product(range(8),repeat=2)}) == 64
    print("Entry and abscissae at 2833")
    for b in range(4):
        print(b, sorted({int((45*i*(k-2*b*t))[0]) for i in (1,3,5,7)}))

    print("Prime, order, odd part, residues, modulus, old and replacement reductions")
    for p in (2467,4253,883,1877):
        curve, k, t = local(p)
        n = curve.cardinality()
        h = n.odd_part()
        m = (2*h*t).order()
        hits = [a for a in range(m) if h*k == 2*a*h*t]
        print(p, n, h, hits, m, 2883045*(k-4*t), 3092721*(k-12*t))

    print("Pole orders at 13,19,47 for K, 13K and 21(K-2T)")
    for q in (K,13*K,21*(K-2*T)):
        print([q[0].denominator().valuation(p) for p in (13,19,47)])


def before():
    """Reduce before taking large multiples. Keep the first coefficient at 13."""
    print("p, group order, order of K, order of T")
    print("  z, P = K-2zT, 13P, 273P")
    for p in (19,47,127):
        curve, k, t = local(p)
        print(p,curve.cardinality(),k.order(),t.order())
        if p == 127:
            assert k == 55*t
        for z in (1,33,-11,297,-2475):
            q = k-2*z*t
            print(" ",z,q,13*q,273*q)
    curve = E.change_ring(Qp(13,prec=32))
    k,t = curve(K),curve(T)
    print("z, multiplier, valuation of t, t/13 mod 13, absolute precision")
    for z in (297,-2475):
        for h in (1,13):
            q = h*(k-2*z*t)
            parameter = -q[0]/q[1]
            assert 1 <= parameter.valuation() < parameter.precision_absolute()
            print(z,h,parameter.valuation(),(parameter/13).residue(),parameter.precision_absolute())


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--before", action="store_true", help="check pp.76–77")
    if parser.parse_args().before:
        before()
    else:
        replay()
