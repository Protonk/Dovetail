"""Stein's curve y^2+xy=x^3-x^2-79x+289, P1..4 as on page one.
Start with odd good primes 5..299. Keep cyclic group orders 3*m with
3 not dividing m and some original P of full order. Search by increasing
largest prime, then lexicographically, for a product where any four
coordinates are full but the missing part for all five is precisely C3.
"""
from itertools import combinations, product
from math import prod
from which_ten import prime, points, P, times, add, value

def rows(p):
    G=points(p)
    n=len(G)
    if n%3 or n%9==0: return
    factors=[q for q in range(2,n+1) if prime(q) and n%q==0]
    basis=[(x%p,y%p) for x,y in P]
    for x in basis:
        if all(times(p,n//q,x) for q in factors):
            row={}
            for q in factors:
                A=times(p,n//q,x)
                pts=[times(p,n//q,y) for y in basis]
                loc={times(p,i,A):i for i in range(q)}
                row[q]=tuple(loc[z] for z in pts)
            return p,n,row

def independent(rows,q):
    b={}
    for r in rows:
        for i,v in b.items():
            r=[(x-r[i]*y)%q for x,y in zip(r,v)]
        if not any(r): return False
        i=next(i for i,x in enumerate(r) if x)
        b[i]=[x*pow(r[i],-1,q)%q for x in r]
    return True

def find():
    candidates=[]
    for p in range(5,300):
        if not prime(p): continue
        test=rows(p)
        if not test: continue
        print('candidate',test)
        for earlier in combinations(candidates,4):
            five=earlier+(test,)
            if not all(independent([r[3] for _,_,r in four],3) for four in combinations(five,4)): continue
            if all(independent([r[q] for _,_,r in five if q in r],q)
                   for q in set.union(*(set(r) for _,_,r in five))-{3}): return five
        candidates.append(test)

if __name__=='__main__':
    five=find()
    if five:
        print('first',five)
        print('order',prod(x[1] for x in five))
        for a in product([1,2],repeat=4):
            if all(sum(z*r[3][i] for z,(_,_,r) in zip(a+(1,),five))%3==0 for i in range(4)):
                print('relation',a+(1,))
