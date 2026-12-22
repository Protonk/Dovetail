"""Exact signs of completed L-functions using Dovetail's strip machinery.
Run from a plain copy with python3 -B reports/zero-editor/which/signs.py.
"""
from fractions import Fraction as F
from math import factorial, isqrt
from pathlib import Path
import sys
from select_pair import select, trace

sys.path.insert(0, str(Path(__file__).resolve().parents[3]/'experiments'))
from strip import S, multiply, exp_box, sample, up

STEP, LAST = 32, 7*32
N = 307


def terms(a,b,n):
    size = 3*650
    c = [0]*(size+1)
    c[1] = 1
    for p in range(2, size+1):
        if any(p % j == 0 for j in range(2,isqrt(p)+1)):
            continue
        ap = trace(a,b,p)
        assert ap*ap <= 4*p
        for j in range(1,size//p+1):
            c[p*j] = ap*c[j]-(p*c[j//p] if p != n and j%p == 0 else 0)
    assert all(abs(a_n)<=2*i for i,a_n in enumerate(c))
    return c


def initial(n):
    def atan(d,m):
        return sum(F((-1)**j,(2*j+1)*d**(2*j+1)) for j in range(m))
    pi_low = 16*atan(5,240)-4*atan(239,71)
    pi_high = 16*atan(5,241)-4*atan(239,70)
    root = isqrt(n*S*S)
    lo,hi = 2*S*S*pi_low/(root+1),2*S*S*pi_high/root
    c = lo.numerator//lo.denominator,up(hi.numerator,hi.denominator)
    assert 3*c[0]>S
    assert F(314,100)<pi_low<pi_high<F(22,7)
    return c


def signal(a,b,n):
    c = terms(a,b,n)
    t = initial(n)
    step = exp_box(S//STEP,S//STEP)
    grid = []
    for k in range(LAST+1):
        if k:
            t = multiply(t,step)
        grid.append(sample(t,c)[0])
    assert t[0]>300*S and t[1]<4096*S
    return grid


def box_product(a,b):
    products = [x*y for x in a for y in b]
    return min(products)//S,up(max(products),S)


def cosines(omega):
    assert 0<=omega<=16
    x = F(omega,STEP)
    hi = sum((-x*x)**j/factorial(2*j) for j in range(91))
    lo = hi-x**182/factorial(182)
    c = lo*S//1,up((hi*S).numerator,(hi*S).denominator)
    prev,now = (S,S),c
    for _ in range(LAST):
        yield now
        a,b = box_product(now,c)
        prev,now = now,(2*a-prev[1],2*b-prev[0])


def complete(omega,grid):
    left,right = grid[0]
    for c,h in zip(cosines(omega),grid[1:]):
        p,q = box_product(c,h)
        left += 2*p
        right += 2*q
    # |H(u+iy)| <= 24 exp(-|u|) for |y|<=1.
    # Whole strip gives 96 exp(16)/(exp(64*pi)-1).
    # Beyond u=7, v>300 and the real tail <=16 exp(-300).
    assert sum(F(2303,1000)**j/factorial(j) for j in range(22))>10
    assert 79*2303 < (64*314-16*100)*10
    assert 130*2303<300000
    tail = F(96,10**79-1)+F(16,10**130)
    return F(left,S*STEP)-tail,F(right,S*STEP)+tail


def sgn(p):
    a,b = p
    assert a>0 or b<0, p
    return 1 if a>0 else -1


def display(box,places=22):
    u=10**places
    lo,hi = (box[0]*u)//1, -((-box[1]*u)//1)
    return f'[{lo},{hi}]e-{places}'


def run():
    n,*models = select()
    assert n==N
    transcripts = []
    for a,b,a2,bad,ap,delta in models:
        assert bad==[n] and ap==(1,)
        grid = signal(a,b,n)
        signs = []
        print('equation',a,b,'N',n,'a2',a2,'Delta',delta)
        for t in range(17):
            p = complete(t,grid)
            signs.append(sgn(p))
            print('t',t,'g(it)',display(p),'sign',signs[-1])
        parity = tuple(int(a!=b) for a,b in zip(signs,signs[1:]))
        print('parity',parity)
        transcripts.append(parity)
    for k,(a,b) in enumerate(zip(*transcripts)):
        if a!=b:
            print('first distinguishing cell',k,k+1)
            break
    else:
        print('all 16 cells match')


if __name__=='__main__':
    if not __debug__:
        raise RuntimeError('Run without -O')
    run()
