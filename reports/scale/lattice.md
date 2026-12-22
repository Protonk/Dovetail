# Sol at the height lattice · 22 December 2026

[First account](first/lattice.md). Fix Stein's equation, conductor 234446, sign +1 and central zero, and x = L''(1)/4. Use the four points from [the original calculation](../../notes/four.md).

Six doublings give the following canonical height Gram enclosures in millionths, using the origin-divisor normalization (half limiting logarithmic x-height), including tails.

| | 1 | 2 | 3 | 4 |
|---|---|---|---|---|
|1|1192481..1194436|−64826..−61895|−45217..−42286|−310921..−307990|
|2| |1343763..1345717|−428028..−425097|−484978..−482047|
|3| | |1147227..1149181|−545346..−542415|
|4| | | |1295804..1297758|

Apply Gershgorin to the similar matrix diag(w)^(-1) G diag(w), with w=(10,12,14,15). The lower row margins, rounded down in millionths, are 585007,184155,163750,191552. Every eigenvalue exceeds 4/25. The ordinary unweighted test fails in the fourth row (−45440). Failure of that test does not establish dependence.

For all integer coefficient vectors u,v, the canonical height area A of their wedge is at least (4/25)||u∧v||. This follows from diagonalizing G and forming the exterior square, whose eigenvalues are the pairwise products of eigenvalues of G. A nonzero wedge has an integer minor of magnitude at least one. Hence every independent pair in this subgroup has area at least 4/25. Repeating a direction gives zero.

Suppose that on the nonzero complex branch a comparison establishes |x| ≥ A/D for some independent pair in that subgroup and specified positive integer D. This would imply 4h ≤ 25Dm, excluding the escape direction. Adding dm ≤ h with d=floor(25D/4)+1 gives a certificate by adding four copies of the precision row to the new comparison. At d=floor(25D/4), (m,h,j)=(4,25D,4) passes these two rows. Both signs are accounted for by the absolute value.

No comparison of this kind has been established. A synthetic complex reading ±A/n for arbitrary positive n leaves all the height data fixed and tends to zero. It meets the original Stein strip enclosure for sufficiently large n, with j=m. This control is about the supplied information. It gives no second elliptic L-function.

## Replay

The implementation uses the exact quartic duplication and Bézout tail certificate, outward rounding to 10^-12 before polarization, and the rational atanh log series with 18 terms and geometric tail. See [height protocol](../../teaching/third.md) and [implementation](../../experiments/gram_height.py). At six doublings the canonical height tail radius is K/(6·4^6)=1/1024, with K=24. The analytic enclosure, sign and normalization are those in [the machine arithmetic](../machine/arithmetic.md), including its Fourier and mesh tails. No new analytic truncation was used.

~~~sh
PYTHONDONTWRITEBYTECODE=1 PYTHONPATH=experiments python3 - <<'PY'
from gram_height import P, F, floor, height, chord_x, K
from itertools import combinations, product
ps = P[:4]
hs = [height(p[0], 6) for p in ps]
G = [[None]*4 for _ in ps]
for i in range(4):
    G[i][i] = hs[i]
for i,j in combinations(range(4), 2):
    G[i][j] = G[j][i] = (
        height(chord_x(ps[i], ps[j]), 6) - hs[i] - hs[j]
    ).scale(F(1,2))
for row in G:
    print([v.units(6) for v in row])
for w in [(1,1,1,1), (10,12,14,15)]:
    margins = [G[i][i].lo - sum(
        max(abs(v.lo),abs(v.hi))*F(w[j],w[i])
        for j,v in enumerate(G[i]) if j != i
    ) for i in range(4)]
    print(w, [floor(v*10**6) for v in margins])
assert min(margins) > F(4,25)
upper = max(sum(G[i][j].scale(F(s[i]*s[j],4)).hi
                for i in range(4) for j in range(4))
            for s in product((-1,1),repeat=4))
assert upper < 2 and K == 24
print(upper)
PY
~~~

The last printed number is 3318328726227/2000000000000. It bounds the height in the coefficient box [-1/2,1/2]^4 by convexity.

This gives a finite arithmetic lower bound for every independent integral pair in the generated subgroup. Complex separation is conditional on the missing comparison. The complex order remains unresolved between two and four.
