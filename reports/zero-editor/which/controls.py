"""Local factor and inference controls, independent of the printed signs."""
from fractions import Fraction as F
from select_pair import select, trace
from occupancy import interval_status, ERROR


def invariants(a,b):
    c4 = 16*(a*a-3*b)
    delta = 16*b*b*(a*a-4*b)
    return delta,F(c4**3,delta)


def run():
    n,e,f = select()
    assert n==307 and e[:3]==(-8,-9,0) and f[:3]==(1,-1,2)
    for a,b,*_ in (e,f):
        assert trace(a,b,3)==0 and trace(a,b,307)==1
    assert invariants(1,1)==(-48,F(2048,3))
    assert invariants(-2,-3)==(2304,F(35152,9))
    # The whole cell may contain zeros even with same-signed endpoint values.
    # f(x)=(x-h/4)(x-3h/4), 0<=x<=h=1/128; curvature 2 <=96.
    h=F(1,128)
    endpoint=3*h*h/16
    assert 0 < endpoint < ERROR
    assert interval_status((endpoint,endpoint),(endpoint,endpoint))=='unresolved'
    # Likewise opposite endpoint signs do not alone settle simplicity/count.
    # f(x)=(x-h/4)(x-h/2)(x-3h/4) has curvature <=3h<96.
    endpoint=3*h**3/32
    assert interval_status((-endpoint,-endpoint),(endpoint,endpoint))=='unresolved'
    print('Shared factors, different a2, isogenous distinct j, two sign controls verified.')


if __name__=='__main__':
    run()
