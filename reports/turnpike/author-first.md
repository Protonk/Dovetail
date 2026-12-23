My proposed pair of rulers is A = (0,1,3,4,5,10,12,14,17) and B = (0,1,3,8,10,12,13,14,17). Each has exactly the supplied distance counts (subtract each earlier entry from each later entry). The bill at x is max(x,17-x), so A costs 10 (at 10) and B costs 9 (at 8).

Write each strip with the lexicographically smaller of its two orientations. Both rulers give these counts through length four:

- 1: 0(9),1(9)
- 2: 00(4),01(10),11(3)
- 3: 000(2),001(4),010(3),011(3),101(3),111(1)
- 4: 0000(1),0001(2),0010(2),0011(1),0101(4),0111(2),1001(1),1011(2)

At length five the strip 00011 occurs once for A and zero times for B. Reflections preserve every report and the bill. Exhaustion of the seven internal marks among 1 through 16 gives exactly A, B and their reflections; the following checker verifies this assertion and the differing reports.

```py
from itertools import combinations
from collections import Counter
counts = [3,4,3,3,3,1,3,1,3,2,2,2,2,2,0,1,1]
target = Counter({i:n for i,n in enumerate(counts,1) if n})
A = (0,1,3,4,5,10,12,14,17)
B = (0,1,3,8,10,12,13,14,17)
def reflect(a):
    return tuple(17-x for x in reversed(a))
def report(a,k):
    s = ''.join('1' if i in a else '0' for i in range(18))
    strips = [s[i:i+k] for i in range(19-k)]
    return Counter(min(t,t[::-1]) for t in strips)
fits = set()
for middle in combinations(range(1,17),7):
    a = (0,*middle,17)
    if Counter(y-x for x,y in combinations(a,2)) == target:
        fits.add(a)
assert fits == {A,B,reflect(A),reflect(B)}
assert all(report(A,k)==report(B,k) for k in range(1,5))
assert report(A,5)['00011']==1
assert report(B,5)['00011']==0
```

Thus five is the smallest uniform allowance for this supplied distance file and two rulers still fit even when the bill is known. My test question: in the length-five report, does the strip 00011 (in either orientation) occur?
