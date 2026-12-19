"""Floating search for two sign switches in the same order as on Stein."""
from math import exp, gcd, isqrt, pi, prod, sqrt

from area_screen import factors
from companions import count, fourier
from reader import prime


def search():
    for b in (-1, 0, 1):
        for d in (0, 1):
            h = 1+4*b
            for a in range(-250, 61):
                j = d+2*a
                for g in range(-1000, 1001):
                    k = d*d+4*g
                    delta = -h*h*((h*k-j*j)//4)-8*j**3-27*k*k+9*h*j*k
                    if not 50000 <= abs(delta) <= 3000000 or gcd(delta,10*(h*h-24*j)) != 1:
                        continue
                    cubic = (h, 8*j, 16*k)
                    if count(cubic,5) != 10:
                        continue
                    pts = []
                    for x in range(-36, 91):
                        disc = (x+d)**2+4*(x**3+b*x*x+a*x+g)
                        if disc > 0 and isqrt(disc)**2 == disc:
                            pts.append((x, (isqrt(disc)-x-d)//2))
                    if len(pts) < 2:
                        continue
                    ps = list(factors(abs(delta)))
                    conductor = prod(ps)
                    if conductor < 50000:
                        continue
                    a2 = 2-sum((y*y+x*y+d*y-x**3-b*x*x-a*x-g)%2 == 0
                               for x in range(2) for y in range(2))
                    def coeffs(size):
                        traces = {p:p+1-count(cubic,p) for p in range(3,size+1,2) if prime(p)}
                        return fourier(cubic,size,1,{p:traces[p] for p in ps if p<=size},
                                       traces={2:a2,**traces})
                    c = 2*pi/sqrt(conductor)
                    def tail(y):
                        return sum(v*exp(-c*y*i)/i for i,v in enumerate(cs[1:],1))
                    cs = coeffs(150)
                    if tail(10) >= 0:
                        continue
                    cs = coeffs(1200)
                    if abs(tail(1)) > 0.01 or tail(2) >= -0.005:
                        continue
                    center = sum(v*exp(-c*i) for i,v in enumerate(cs))
                    if center <= 0.25:
                        continue
                    lo,hi = 10,500
                    for _ in range(24):
                        mid = (lo+hi)/2
                        if tail(mid)>0:
                            hi = mid
                        else:
                            lo = mid
                    units = 4*(tail(hi/5)+3*tail(hi)+tail(5*hi))
                    yield (1,b,d,a,g), delta, ps, conductor, pts, round(hi,4), round(units,4)
                    if units < -0.05:
                        return


if __name__ == "__main__":
    for hit in search():
        print(*hit, flush=True)
