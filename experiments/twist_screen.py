"""Optional exploratory screen for reports/direction. Floats guide selection only."""
from math import exp, fsum, gcd, isqrt, pi, sqrt

from four import N
from twist_directions import cubic, factors
from twist_moments import LIMIT, base_coefficients
from which_ten import symbol


def seek(d,stop=12,bd=41):
    for e in range(1,stop+1):
        c = d*e*e
        bound = bd*abs(c)
        residues = [0]
        mod = 1
        for r in (64,9,5,7,11,13,17):
            squares = {x*x%r for x in range(r)}
            allowed = [x for x in range(r)
                       if gcd(gcd(x,r),e)==1 and cubic(x,c)%r in squares]
            inverse = pow(mod,-1,r)
            residues = [x+mod*((b-x)*inverse%r) for x in residues for b in allowed]
            mod *= r
            if mod>2*bound:
                break
        for t in residues:
            for x in range((bound+t)%mod-bound,bound+1,mod):
                if gcd(x,e)!=1:
                    continue
                h = cubic(x,c)
                if h>=0 and isqrt(h)**2==h:
                    yield x,isqrt(h),e


def run():
    base = base_coefficients()
    print(base[117223])
    for j in range(3,1001,2):
        if not factors(j) or gcd(j,85)>1 or symbol(-N,j)!=1:
            continue
        d = j if j%4==1 else -j
        split = int(all(symbol(d,p)==1 for p in (5,17)))
        size = min(LIMIT,900*j)
        s = [symbol(i,j) for i in range(j)]
        c = 2*pi/sqrt(N)/j
        approx = 2*fsum(s[n%j]*base[n]/n*exp(-c*n) for n in range(1,size+1))
        print(d,split,round(approx,8),sorted(seek(d)),flush=True)


if __name__=="__main__":
    run()
