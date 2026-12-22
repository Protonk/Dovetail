"""Between-site certificate for occupation and multiplicity of the first two bins."""
from fractions import Fraction as F
from select_pair import select
from signs import signal,complete,sgn,display

# From |H(u)| <= 24 e^{-|u|}, |(d/dt)^2 g(it)| <= 96.
CURVATURE = 96
MESH = 128
H = F(1,MESH)
ERROR = CURVATURE*H*H/8


def interval_status(l,r):
    # Linear interpolation plus the curvature error.
    if min(l[0],r[0])>ERROR or max(l[1],r[1])<-ERROR:
        return 'empty'
    # At every point the derivative differs from the secant by <= M*h/2.
    if sgn(l)!=sgn(r) and r[0]-l[1]>CURVATURE*H*H/2:
        return 'simple increasing'
    if sgn(l)!=sgn(r) and l[0]-r[1]>CURVATURE*H*H/2:
        return 'simple decreasing'
    # For a monotone cell and same endpoint signs, there are no zeros either.
    if sgn(l)==sgn(r) and (r[0]-l[1]>CURVATURE*H*H/2 or l[0]-r[1]>CURVATURE*H*H/2):
        return 'empty'
    return 'unresolved'


def run():
    n,*models = select()
    for a,b,a2,*_ in models:
        grid = signal(a,b,n)
        boxes = [complete(F(k,MESH),grid) for k in range(2*MESH+1)]
        print('a,b',a,b,'a2',a2,'h',H,'interpolation radius',ERROR)
        for k in (0,1):
            count = 0
            remaining = []
            for j in range(k*MESH,(k+1)*MESH):
                l,r = boxes[j:j+2]
                status = interval_status(l,r)
                if status!='empty':
                    print('cell',str(F(j,MESH)),str(F(j+1,MESH)),status,display(l),display(r))
                if status.startswith('simple'):
                    count+=1
                elif status=='unresolved':
                    remaining.append(j)
            print('bin',k,k+1,'simple roots verified',count,'unresolved subcells',len(remaining))
            assert not remaining


if __name__=='__main__':
    run()
