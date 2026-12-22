"""How long is the part of the string kept by the traveller?"""
from fractions import Fraction as F
from itertools import groupby, product
from pathlib import Path

from string_dates import visit

ROOT = Path(__file__).resolve().parents[1]


def width(n):
    return F(1,16**n)


def string(n):
    return 8+width(n)


def cuts(b):
    return sum(((string(i)-string(i+1))*x for i,x in enumerate(b)), F(0))


def runs(b):
    total, i = 0, 0
    for x, group in groupby(b):
        end = i+len(list(group))
        if x:
            total += string(i)-string(end)
        i = end
    return total


def check_visit(i, size):
    yes, s = visit(i, True)
    no, t = visit(i, False)
    r = width(i)
    assert s == t == string(i)
    u, v = yes.length2()
    a, b = no.length2()
    assert a-64 == 4*(u-64) and b-64 == 4*(v-64)
    assert 3*(u-64) == 27*r and 3*(v-64) == F(100,3)*r
    assert yes.rolled(s-F(11,36)*r) == 'yes'
    assert no.rolled(s+F(11,36)*r) == 'no'
    assert yes.rolled(s-r/2) == 'no'
    assert yes.rolled(string(i+1)) == 'no'
    assert no.rolled(string(i-1)) == 'yes'
    assert F(100,3)*width(i+1) < 27*r
    for x, mesh in enumerate([no,yes]):
        for j in range(1,size+1):
            reply = mesh.rolled(string(j))
            assert reply == ('yes' if j<i or (i==j and x) else 'no')


def check(b):
    n = len(b)
    x = cuts(b)
    w = width(n)
    assert x == runs(b)
    assert cuts([1-y for y in b]) + x + w == 1
    assert cuts(b+(0,)) == x
    assert cuts(b+(1,)) + width(n+1) == x+w
    assert cuts(b+(1,)) - (cuts(b+(0,))+width(n+1)) == 14*width(n+1)
    # Both possible endpoints of each child come from identical tails of zeros or ones.
    for z in [x, x+w]:
        assert abs(x+w/2-z) == w/2
    for z in [x+w/16, x+15*w/16]:
        assert max(z-x,x+w-z) == 15*w/16
    anti = tuple(1-y for y in b)
    comp = cuts(anti)
    for i in range(1,n+1):
        row = tuple(int(j<i or (i==j and b[i-1])) for j in range(1,n+1))
        col = tuple(int(j>i or (i==j and b[i-1])) for j in range(1,n+1))
        assert sum(row)==i-1+b[i-1] and n-sum(col)==i-b[i-1]
        for line in [row,col]:
            assert abs(cuts(line)-comp)-w >= 14*width(i)
    return x


def report():
    if not __debug__:
        raise RuntimeError("run with Python assertions enabled")
    for i in range(1,101):
        check_visit(i, 100)
    print('Both mesh options x visits 1..100 x strings 1..100, signed margins and wrong ruler control OK')

    words, pairs = 0, 0
    for n in range(1,10):
        level = [(b,check(b)) for b in product((0,1),repeat=n)]
        words += len(level)
        for j,(a,x) in enumerate(level):
            for b,y in level[j+1:]:
                i = next(k for k in range(n) if a[k]!=b[k])+1
                assert 14*width(i) <= y-x-width(n)
                assert y-x+width(n) <= 16*width(i)
                pairs += 1
    print(words, 'words and',pairs,'same-length pairs through length 9 OK, arbitrary tails included')

    data = (ROOT/'reports/lantern/second.txt').read_text().splitlines()
    b = tuple(int(row.split()[-1]=='yes') for row in data[1:12])
    x = check(b)
    print('word', ''.join(map(str,b)), 'runs', tuple(len(list(g)) for _,g in groupby(b)))
    print('reach',x,'short',1-x-width(len(b)),'still to cut',width(len(b)))
    print('endpoints',x,x+width(len(b)),'midpoint error',width(len(b))/2)
    print('hex endpoints',*(f'0.{int(z*16**len(b)):0{len(b)}X}' for z in (x,x+width(len(b)))))
    for j in [13,100]:
        y = (1,)+(0,)*(j-1)
        z = y[:-1]+(1,)
        assert cuts(z)-cuts(y)==15*width(j)
        print('last dates 1 and',j,'difference',15*width(j),'with permanent zeros after',j)
    assert F(1,2)==sum(F(1,2**j) for j in range(2,21))+F(1,2**20)
    print('binary carry control 0.1000... = 0.0111..., normalized cut weights in base 16 avoid it')


if __name__ == "__main__":
    report()
