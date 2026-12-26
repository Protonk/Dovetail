from fractions import Fraction as F
from math import gcd,atan2,pi,sin,cos
from itertools import product
# Adjacency constraints: p matches edges (0,1), (2,3), ..., q matches (1,2),...,(11,0).
k=2
p,q=7,11
n=6*k
quads=[(False,False),(True,False),(True,True),(False,False),(False,True),(True,True)]*k
order=sorted(range(n),key=lambda i: [(True,True),(False,True),(False,False),(True,False)].index(quads[i]))
R={i:order.index(i) for i in order}
def cm(z,p):
    return z.numerator*pow(z.denominator,-1,p)%p
def angle(x,y):
    return atan2(y,x)%(2*pi)
def circle(t):
    return (1-t*t)/(1+t*t),2*t/(1+t*t)
def choose(i):
    pair_a,pair_b=i//2,((i-1)%n)//2
    hv=[z for z in order if quads[z]==quads[i]]
    s=[(True,True),(False,True),(False,False),(True,False)].index(quads[i])
    theta=(s+(hv.index(i)+0.5)/len(hv))*pi/2
    ts=[]
    for b in range(1,200):
        if gcd(b,p*q)>1:continue
        for a in range(-300,301):
            if gcd(a,b)>1 or (a-pair_a*b)%p or (a-pair_b*b)%q:continue
            t=F(a,b)
            x,y=circle(t)
            if (x>0,y>0)!=quads[i]:continue
            delta=abs(angle(x,y)-theta)
            if delta<0.105:ts.append((a*a+b*b,t))
    return min(ts)[1]
ts=[choose(i) for i in range(n)]
xy=[circle(t) for t in ts]
assert sorted(range(n),key=lambda i:angle(*xy[i]))==order
def edges(p):
    vals=[(cm(x,p),cm(y,p)) for x,y in xy]
    return [(i,j) for i in range(n) for j in range(i+1,n) if vals[i]==vals[j]]
a,b=edges(p),edges(q)
assert a==[(i,i+1) for i in range(0,n,2)]
assert b==[(0,n-1)]+[(i,i+1) for i in range(1,n-1,2)]
def valid(bits,edges):
    return all(bits[i]!=bits[j] for i,j in edges)
def price(bits):
    return sum(bits[i]!=bits[j] for i,j in zip(order,order[1:]+order[:1]))//2
assert valid([x>0 for x,y in xy],a) and valid([y>0 for x,y in xy],b)
for edges in [a,b,a+b]:
    v=[bits for bits in product([0,1],repeat=n) if valid(bits,edges)]
    print(len(v),'permitted bits, min degree',min(map(price,v)))
print(order,ts)
for i in order:
    x,y=xy[i]
    print(i,str(ts[i]),str(x),str(y),round(angle(x,y)*180/pi,2),cm(ts[i],p),cm(ts[i],q))
