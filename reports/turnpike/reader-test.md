# Audit of the branch certificate

Delete the fixed endpoints 0 and 17 from the notation in the following table. Each row is a placed set, and the next column is the largest residual distance after subtracting every pair of placed marks. Both possible positions are checked. A deficit indicates the exact positive difference between the newly required distance count and the remaining count, written as distance:copies. Already placed candidates cannot add a distinct mark. Reflection covers the omitted branch at the root.

| Placed interiors | Largest remainder | Candidate outcomes |
|---|---:|---|
| empty |16|1 ok; 16 ok, reflect|
|1|14|3 ok; 14 ok|
|1,3|14|3 placed; 14 ok|
|1,14|14|3 ok; 14 placed|
|1,3,14|13|4 ok; 13 ok|
|1,3,4,14|12|5 ok; 12 ok|
|1,3,4,5,14|12|5 placed; 12 ok|
|1,3,4,12,14|12|5 ok; 12 placed|
|1,3,4,5,12,14|10|7 deficit 3:1; 10 ok|
|1,3,4,5,10,12,14|empty|complete A|
|1,3,13,14|12|5 ok; 12 ok|
|1,3,5,13,14|11|6 deficit 8:1; 11 deficits 6:1, 8:1|
|1,3,12,13,14|10|7 deficit 6:1; 10 ok|
|1,3,10,12,13,14|9|8 ok; 9 deficits 1:1, 3:1, 8:1|
|1,3,8,10,12,13,14|empty|complete B|

First nontrivial danger: at 1,3,14, largest remainder 13 allows both 4 and 13. Choosing either greedily loses a different bill. The earlier two branches at largest remainder 14 reconverge, and the first choice at remainder 16 merely fixes orientation. Later, a locally permitted insertion of 5 after 13 dies at the next step.

Independent replay, using Python 3.8 or later. All quantities are integers and the only external input is the distance row from page.md.

```python
from collections import Counter
from itertools import combinations

counts = [3,4,3,3,3,1,3,1,3,2,2,2,2,2,0,1,1]
target = +Counter(dict(enumerate(counts, 1)))
seen = set()
leaves = set()

def visit(placed):
    placed = tuple(sorted(placed))
    if placed in seen:
        return
    seen.add(placed)
    used = Counter(b-a for a,b in combinations(placed, 2))
    assert not used-target
    residual = target-used
    if not residual:
        assert len(placed) == 9
        leaves.add(placed)
        print(placed, "complete")
        return
    m = max(residual)
    print(placed, m)
    for p in sorted({m,17-m}):
        if p in placed:
            print(p,"placed")
            continue
        extra = Counter(abs(p-a) for a in placed)
        deficit = extra-residual
        if deficit:
            print(p,"deficit",sorted(deficit.items()))
        elif placed == (0,17) and p == 16:
            print(p,"reflection")
        else:
            print(p,"ok")
            visit(placed+(p,))

visit((0,17))
assert len(leaves) == 2
all_rulers = leaves | {tuple(sorted(17-a for a in x)) for x in leaves}
assert len(all_rulers) == 4

def strips(x,j):
    bits = ''.join(str(int(i in x)) for i in range(18))
    windows = (bits[i:i+j] for i in range(19-j))
    return Counter(min(w,w[::-1]) for w in windows)

a,b = sorted(leaves)
assert all(strips(a,j)==strips(b,j) for j in range(1,5))
for x in sorted(all_rulers):
    bill = min(max(p,17-p) for p in x)
    count = strips(x,5)['00011']
    assert (bill,count) in {(9,0),(10,1)}
    print(x,bill,count)
```

The largest-residual argument proves coverage before pruning. Each rejection in the table follows entirely from subtracting placed pair distances, so it rules out all extensions of that state. Reflection preserves the bill and reversal-identified strip counts. The differing bills certify a negative control at allowance four, and the test at five separates the two classes.
