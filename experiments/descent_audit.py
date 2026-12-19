"""Check the omissions in the linear box and read the four half-ideals."""
import which_descent as d
import which_ten as w


def root_resultant(p):
    # In F_p[T]/(f), multiply by T using T^3 = T^2+64T-170.
    a,b,c = 1,0,0
    for _ in range(p):
        a,b,c = -170*c % p, (a+64*c) % p, (b+c) % p
    return w.resultant(w.G,(c,b-1,a)) % p


def check_roots(p, rr):
    # Every listed root is genuine. Rule out an omitted root separately.
    assert len(set(rr))==len(rr)
    assert all(0<=r<p and w.poly(w.G,r)%p==0 for r in rr)
    if p==2:
        assert rr==[0,1]
        return "double 0, simple 1"
    assert w.disc(w.G)%p
    if not rr:
        result = root_resultant(p)
        assert result
        return "resultant "+str(result)
    assert root_resultant(p)==0
    sign = w.symbol(117223,p)
    assert (len(rr),sign) in ((1,-1),(3,1))
    return "discriminant "+str(sign)


def inventory():
    roots, forms = d.linear_box()
    print("p | roots | separate check | (a,c) in order, * uses (p)")
    for p,rr in roots.items():
        check = check_roots(p,rr)
        pairs = [forms.get((p,x)) for x in rr] if p>5 else []
        print(p,','.join(map(str,rr)) or '-',check,
              ' '.join(str(pair).replace(' ','') if pair else '*' for pair in pairs),sep=' | ',end='.\n')
        for x,pair in zip(rr,pairs):
            if pair is None:
                assert len(rr)==3 and pairs.count(None)==1
                continue
            a,c = pair
            n = abs(d.norm(a,c))
            assert (a*x+c)%p==0 and n%p==0
            # Recheck the cofactor using only strictly smaller primes.
            n //= p
            for q in range(2,p):
                while n%q==0:
                    n //= q
            assert n==1
    print("rootless", *(p for p,rr in roots.items() if not rr))
    print("roots",sum(map(len,roots.values())),"witnesses above 5",len(forms))
    assert d.norm(4,9)==-137*139 and (4*32+9)%137==(4*102+9)%139==0


def support(f, n):
    """When just one linear prime divides at each p, read its exact exponent."""
    left = abs(n)
    assert left and (len(f)==2 or len(f)==3)
    result = {}
    for p in d.PRIMES:
        if left%p:
            continue
        r, = [x for x in range(p) if w.poly(w.G,x)%p==w.poly(f,x)%p==0]
        if len(f)==3:
            # A quadratic with a root has no irreducible quadratic factor.
            assert any(a%p for a in f)
        k = 0
        while left%p==0:
            left //= p
            k += 1
        result[p,r] = k
    assert left==1
    return result


def ideals():
    A,D,B = (2,0),(2,1),(5,0)
    M,N,H = (29,28),(19,4),(43,10)
    for z,expected in [(3,{D:2}),(5,{D:1,B:2}),(-1,{D:3,M:1}),
                       (4,{A:1,N:1}),(10,{A:1,B:1,H:1})]:
        n = d.norm(1,-z)
        assert support((1,-z), n)==expected
        print("t minus",z,"norm",n,expected)
    for (x,y),ideal in zip(w.P,({A:4},{A:2,M:1},{A:3,N:1},{A:2,H:1})):
        X,Y = 4*x,8*y+4*x
        f = (1,6,X-46)
        assert w.resultant(w.G,f)==Y**2
        assert support(f,Y**2)=={p:2*v for p,v in ideal.items()}
        print("X, Y, half of principal ideal exponents",X,Y,ideal)
    # Independent check of the possible order four via two units.
    elements = ((4,-27),(1,3,-49),(1,-3))
    assert [w.resultant(w.G,g) for g in elements]==[1,1,4]
    for (p,r),want in zip((B,(17,12),(13,11)),[(-1,1,-1),(1,-1,1),(1,1,-1)]):
        assert w.poly(w.G,r)%p==0
        got = tuple(w.symbol(w.poly(g,r),p) for g in elements)
        assert got==want
        print("unit test",p,r,got)


def run():
    inventory()
    ideals()


if __name__=="__main__":
    run()
