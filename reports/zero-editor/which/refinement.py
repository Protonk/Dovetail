"""Adaptive zero count in (2,3), with all unresolved leaves reported."""
from fractions import Fraction as F
from select_pair import select
from signs import complete, signal, sgn, display
from occupancy import CURVATURE


def certify(a,b,l,r,grid,depth):
    h = b-a
    error = CURVATURE*h*h/8
    if min(l[0],r[0])>error or max(l[1],r[1])<-error:
        return 0,[]
    if r[0]-l[1]>CURVATURE*h*h/2 or l[0]-r[1]>CURVATURE*h*h/2:
        count = int(sgn(l)!=sgn(r))
        if count:
            print('simple root',a,b,display(l),display(r))
        return count,[]
    if depth==10:
        return 0,[(a,b,l,r)]
    midpoint = (a+b)/2
    m = complete(midpoint,grid)
    x,xerr = certify(a,midpoint,l,m,grid,depth+1)
    y,yerr = certify(midpoint,b,m,r,grid,depth+1)
    return x+y,xerr+yerr


def run():
    n,*models = select()
    for a,b,a2,*_ in models:
        print('equation',a,b,'a2',a2)
        grid = signal(a,b,n)
        count,remaining = certify(F(2),F(3),complete(F(2),grid),complete(F(3),grid),grid,0)
        print('bin 2 3: simple roots',count,'unresolved leaves',len(remaining))
        for leaf in remaining:
            print('unresolved',leaf[0],leaf[1],display(leaf[2]),display(leaf[3]))
        assert not remaining


if __name__=='__main__':
    run()
