"""Reproduce the three long enclosures in reports/one. Requires cc and GMP."""
import os
from pathlib import Path
import subprocess
from tempfile import TemporaryDirectory
from math import isqrt, gcd

from companions import ceil, pi_hi, pi_lo, sqrt_box, fourier
from four import C, N
from strip import S, exp_box, multiply, up
from twist_directions import factors
from twist_moments import Q, qpower
from which_ten import symbol


LIMIT = 12582912
BLOCK = 32768
INV = 11000000
F = 1 << 18
G = 1 << 64
UNITS = 10**6
CASES = (23689,118081,132697)


def build(folder,source):
    path = Path(__file__).with_name(source+".c")
    exe = Path(folder)/source
    flags = []
    if source=="one_traces":
        for prefix in ("/opt/homebrew","/usr/local"):
            if (Path(prefix)/"include/gmp.h").exists():
                flags = ["-I"+prefix+"/include","-L"+prefix+"/lib"]
                break
        flags.append("-lgmp")
    subprocess.run([os.environ.get("CC","cc"),"-std=c99","-O3",str(path),*flags,
                    "-lm","-o",str(exe)],check=True)
    return exe


def nodes(d,limit):
    assert gcd(d,N)==1 and d%8==1 and factors(d) and symbol(-N,d)==1
    a,b = sqrt_box(N,N)
    t = int(2*pi_lo*S/(d*b)),ceil(2*pi_hi*S/(d*a))
    assert S < INV*t[0]
    step = exp_box(S//8,S//8)
    result = []
    for k in range(1,21*8+1):
        t = multiply(t,step)
        l,r = t
        lo,hi = exp_box(l,r)
        q,qhi = G*S//hi,up(G*S,lo)
        assert 0<=q<=qhi<G and (G-qhi)*(INV+1)>=G
        cut = up(52*S,l)
        m = cut if cut<limit else 2*limit
        result.append((m,q,qhi,l,r))
    assert t[0]>100*S
    return result


def tail(h,r,q):
    """Upper bound from h onwards (exclusive), in units 1/Q."""
    R = isqrt(4*h-1)+1
    assert R<18000
    z = qpower(q,h)
    return up(2*R*(R*r+11*S)*z,S)+2*(4*h+1+INV)*qpower(z,4)


def compute(exe,traces,d,grid,limit=LIMIT):
    assert limit%BLOCK==0
    chi = [symbol(i,d) for i in range(d)]
    body = (" ".join(map(str,chi))+"\n"+"".join(
        f"{m} {q}\n" for m,q,*_ in grid)).encode()
    lines = subprocess.check_output([exe],input=f"{limit} {d} {len(grid)}\n".encode()+traces+body)
    data = list(map(int,lines.split()))
    assert len(data)==5*limit//BLOCK+len(grid)
    return data[:-len(grid)],data[-len(grid):]


def exact_head(traces):
    values = {}
    for line in traces.splitlines():
        p,x = map(int,line.split())
        if p>100000:
            break
        values[p] = x
    return fourier(C,100000,1,{2:-1},traces=values)


def enclose(exe,traces,d,limit=LIMIT,head=None):
    grid = nodes(d,limit)
    masses,values = compute(exe,traces,d,grid,limit)
    assert all(a>=0 for a in masses)
    left = right = charge = terms = 0
    for k,((m,q,qhi,l,r),v) in enumerate(zip(grid,values),1):
        # Truncation towards zero at each step. Charge in either direction.
        err = min(m,up(G,G-q))*(Q//F)
        err += up(4*Q*G**2*(qhi-q),(G-qhi)**3)
        mid = v*(Q//F)
        if head is not None and m<=100000:
            # A step on the short tail of the grid can cost much more
            # than the entire sample when charged in units of 2^-18.
            mid = 0
            for n in range(m,0,-1):
                mid = (q*(mid+Q*head[n]*symbol(n,d)))//G
            err = m+up(4*Q*G**2*(qhi-q),(G-qhi)**3)
        lo,hi = multiply((mid-err,mid+err),(l,r))
        upper = qhi*(Q//G)
        if m==2*limit:
            z,step = qpower(upper,limit+1),qpower(upper,BLOCK)
            cost = 0
            for mass in masses:
                cost += mass*z
                z = up(z*step,Q)
            cost = up(cost*r,S)+tail(6*limit,r,upper)
        else:
            cost = tail(m,r,upper)
        left += k*k*lo
        right += k*k*hi
        charge += k*k*cost
        terms += m
    scale = Q*8**3
    other = up(scale,10**9)
    finite = left*UNITS//scale,up(right*UNITS,scale)
    bounds = (left-charge-other)*UNITS//scale,up((right+charge+other)*UNITS,scale)
    return terms,finite,up(charge*UNITS,scale),bounds


def run(exe,traces):
    print("E twists, sign +1, g(z)=c^(-z) Gamma(1+z) L(1+z), c=2*pi/(d*sqrt(234446))")
    print("v=k/8 through 21, trace limit",LIMIT,"q bits 64, Horner bits 18")
    print("d terms finite_interval Fourier_tail full_interval, units 1e-6 for g''(0)/2")
    for d in CASES:
        print(d,*enclose(exe,traces,d),flush=True)
    print("23689 again, 128-bit Horner on nodes through 100000 terms")
    print(23689,*enclose(exe,traces,23689,head=exact_head(traces)),flush=True)


if __name__=="__main__":
    with TemporaryDirectory() as tmp:
        traces = subprocess.check_output([build(tmp,"one_traces"),str(LIMIT)])
        run(build(tmp,"long_grid"),traces)
