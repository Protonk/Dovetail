"""Which Ten? §5. Test one point per twist using CRT for any finite target list."""
from itertools import product
from math import gcd, prod

from euler_file import BASE, transformed
import which_ten as w


def combine(constraints, lower):
    residue, modulus = 0, 1
    for q, value in constraints:
        residue += modulus * ((value-residue) * pow(modulus,-1,q) % q)
        modulus *= q
    return lower + (residue-lower) % modulus


def root_lift(p, x, c):
    """Solve h(u) = c^2 mod p^3 in the prescribed simple root class."""
    derivative = 3*x*x - 6*x - 1264
    for power in (p,p*p):
        delta = c*c-w.poly(w.H,x)
        assert delta % power == 0
        x += power * (delta//power * pow(derivative,-1,p) % p)
    assert (w.poly(w.H,x)-c*c) % (p**3) == 0
    return x


def prescribe(request, inspected=()):
    required = BASE.union(inspected, request)
    if not all(map(w.prime,required)) or not set(w.SITES).issubset(request):
        raise ValueError("inspect primes and prescribe at least the four replies")
    if set(request).intersection((2,117223)):
        raise ValueError("targets require good odd primes")
    affine = {p:transformed(p,pt) for p,pt in request.items() if pt is not None}
    m = 8 * prod(required - {2} - set(affine))
    c = prod(p for p,(_,y) in affine.items() if y==0)
    kc, jc = [], []
    for p,(x,y) in affine.items():
        if y:
            q, r, unit = p,x,c*pow(y,-1,p)
        else:
            q, r, unit = p**3,root_lift(p,x,c),1
        kc.append((q,r-pow(m,-2,q)))
        jc.append((p,(unit*pow(m,-3,p)-c)*pow(m,-1,p)))
    k,j = combine(kc,40), combine(jc,0)
    a,s,b = k*m*m+1, m*m, c+j*m
    f = a**3 - 3*s*a*a - 1264*a*s*s + 18496*s**3
    J, rem = divmod(f,c*c)
    assert rem == 0 and J>0 and gcd(J,prod(required))==1
    D = b*b*J
    assert (D-1) % (m*prod(affine)) == 0
    # X = Xn/m^2, Y = Yn/m^3 on the twist. Check both the equation and the signs.
    Xn, Yn = D*a, D*b*c*J
    z = D*s
    assert Yn*Yn == Xn**3 - 3*z*Xn*Xn - 1264*z*z*Xn + 18496*z**3
    for p,pt in request.items():
        if pt is None:
            assert m%p==0 and Xn%p
            continue
        x,y = pt
        assert (Xn-4*x*s)%p == (Yn-(8*y+4*x)*m**3)%p == 0
    jac = w.symbol((5*a*a+113*a*s-5238*s*s)*((J+1)//2),J)
    assert jac == prod(w.sign(p,request[p]) for p in w.SITES)
    return m,k,j,D,c,J,jac


def run():
    counts = {-1:0,1:0}
    max_c = 0
    for row in product(*(w.points(p) for p in w.SITES)):
        request = dict(zip(w.SITES,row))
        _,_,_,_,c,_,sign = prescribe(request)
        counts[sign] += 1
        max_c = max(max_c,c)
    assert max_c==prod(w.SITES)
    assert counts=={-1:43200,1:43200}
    print("all four targets on individually constructed twists", counts)
    print("largest product of root primes",max_c)
    extra = dict.fromkeys(w.SITES)
    extra[3],extra[19] = w.value(3,(1,0,0,0)),w.value(19,(1,0,0,0))
    m,k,j,D,c,J,sign = prescribe(extra,(7,23))
    print("extra targets at 3,19 with 7,23 inspected", extra[3],extra[19],k,j,sign)


if __name__ == "__main__":
    run()
