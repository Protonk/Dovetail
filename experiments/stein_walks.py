"""The four coordinates remember an integer combination of the points on p.1."""
from collections import Counter
from functools import lru_cache
import which_ten as w
from twist_directions import dot, rows
from crossings import walk, fork, cross, after, forget

O = (0, 0, 0, 0)
D = (0, -6, 2, 0)
H = (18, 54, 0, 18)
W = tuple(range(16))


def add(v, u):
    return tuple(x+y for x,y in zip(v,u))


def scale(n, v):
    return tuple(n*x for x in v)


MOVES = {'D': D, 'A': add(D,H), 'B': add(D,scale(-1,H))}


def advance(v, letter):
    return add(v, MOVES[letter])


@lru_cache(None)
def reduce_at(p, v):
    return w.value(p, v)  # None means the point at infinity.


def read(p):
    return lambda v: reduce_at(p, v)


def joint(v):
    return reduce_at(13, v), reduce_at(19, v)


def measurements(a, b):
    x, y = cross(a,b,read(13)), cross(a,b,read(19))
    return x, y, x & y


def two_walks(k):
    a = walk(O, 'D'*69, advance)
    b = walk(scale(k,H), 'D'*69, advance)
    return measurements(a,b)


def words():
    lap = 'D'*70
    a = walk(O, lap+'AB'+lap, advance)
    b = fork(a, 71, lap+'B', advance)
    return a, b


def inventory(path, observe):
    return Counter((observe(v), label, observe(u)) for v,label,u in path.edges())


def ask(classes, p):
    # All local bits vanish. At 17 the three root readings have rank two.
    return tuple(c for c in classes if not any(dot(c, mask) for _,mask in rows(p)))


def readers():
    a = walk(W, (17,5,13), ask)
    b = fork(a, 1, (19,13), ask)
    size = forget(lambda classes: classes, len)
    same = cross(a,b,size)
    next_five = cross(a,b,after([5], ask, size))
    return same, next_five
