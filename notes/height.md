# Bring the paths to one height

18 December 2026 · [The common addition](balance.md#how-much-room-do-the-lift-identities-leave) · [Fixed test](height-input.md) · [First run](height-run.txt) · [Refinement](height-refine.txt)

Can we see the old second derivative using only **differences** at a common denominator? At one denominator a change common to all its paths disappears. There is an extra requirement on actual paths. At a common physical height they all sample the **same** Fourier series. Use that requirement across increasing denominators.

The result is a sequence of weighted differences with an effective error bound for Bob's number. It supplies a finite certificate of nonvanishing on 53771. On Stein a particular weighted difference is provably nonzero while the estimate for the desired derivative still includes zero. With the weight removed we can exhibit that failure even when the target is known to be zero.

## Which part of the path?

Use either [equation](row.md), sign $+1$, $c=2\pi/\sqrt N$ and the real coefficients of its normalized newform $f$. Define
$$
P(r)=\frac c2\int_1^\infty \operatorname{Re}f(r+iY/\sqrt N)\log^2 Y\,dY .
$$

At $r=0$, [Fricke reflection at the center](arithmetic.md#what-the-searches-check) gives $P(0)=\widetilde\Lambda''(1)/4=x$. For weight one use $P^{(0)}(r)=c\int_1^\infty\operatorname{Re} f(r+iY/\sqrt N)\,dY$, with $P^{(0)}(0)=L(E,1)/2$.

These are **upper** paths, all starting at height $1/\sqrt N$. In the centered coordinate of [the earlier exercise](unsigned.md#make-the-reports-out-of-weighted-paths), the cut at denominator $m$ is $u=\log m$ and the weight is $(u-\log m)^2$. We use Fricke on the base path only. The values of the full second derivatives on the other paths do not supply the pieces above this cut.

## A sum with zero total weight

Take $m=5^j$ for $j\ge2$, $M=m/5$, $R=(M-1)/2$. Use the $M$ numerators $a=1+5k$ for $0\le k<M$. Give them signed real algebraic weights
$$
w_a=\frac1M\sum_{0<|r|\le R}e^{-2\pi i r a/m}.
$$
The result is real by pairing opposite frequencies. Write $X_m=\sum_a w_a P(a/m)$. For the Fourier mode $n$, summing over $k$ gives zero unless $n-r$ is a multiple of $M$. That geometric sum contributes $M$ when it survives. In particular $\sum_a w_a=0$. Thus the expression can be written entirely in terms of differences $P(a/m)-P(1/m)$.

Write $n=lM+r$ with $-R\le r\le R$. The multiplier on the real Fourier term is
$$
b_n=\begin{cases}
0 & r=0,\\
\cos(2\pi l/5)&r\ne0.
\end{cases}
$$
The first $R$ positive frequencies are reproduced exactly. The very next one is changed. The factor $1/M$ is fixed by the requirement that the retained frequencies have coefficient one. We have used a signed linear combination of named paths.

## What can the reader certify?

For every $n$, $|b_n-1|\le2$ and $|a_n|\le2n$. Use $\log Y\le Y-1$ in the omitted part. Its $n$th absolute contribution to $X_m-x$ is at most
$$
2cn\int_1^\infty (Y-1)^2e^{-cnY}\,dY
=\frac{4e^{-cn}}{c^2 n^2}.
$$
So with $J=R+1$ we have
$$
\left|\,|X_m|-|x|\,\right|\le |X_m-x|\le
E_m=\frac{4e^{-cJ}}{c^2 J^2(1-e^{-c})}.
$$

Upper bounds for $E_m$ | Stein | 53771
---|---:|---:
3125 | $0.324$ | $0.000432$
15625 | $1.18\cdot10^{-9}$ | $3.38\cdot10^{-20}$
78125 | $2.81\cdot10^{-46}$ | $3.83\cdot10^{-95}$

Only the **error allowances** were computed at the last two levels. They say nothing about how large the new receipts there would be.

Give a reader $c$ and the magnitudes $|X_m|$ with refinable enclosures. For these actual modular forms,
$$
x=0\quad\Longleftrightarrow\quad |X_m|\le E_m\text{ for every }m=5^j,\ j\ge2 .
$$
One direction is the bound. For the other, even an unbounded subsequence satisfying it forces $|x|\le 2E_m\to0$. If $x\ne0$, eventually $2E_m<|x|$, giving a strict violation. Dovetail the levels and precisions to find it. The search for a violation runs forever on a zero. A finite list of passed comparisons has no such converse in the bare error model.

Thus two candidate systems of upper paths giving all these same magnitudes and satisfying the common-form estimate must have the same $|x|$. This excludes changing a zero into a nonzero by an addition invisible at every common height. The information used here exceeds the [formal lift identities](balance.md#how-much-room-do-the-lift-identities-leave). There is no procedure here for obtaining the needed upper-path receipts from three full-path numbers.

## Two trials at 3125

Use [the first protocol](height-input.md). With the weight removed, both targets are zero by the known central vanishings. Both measured contrasts exclude zero, one on either side.

Quantity | Stein | 53771
---|---:|---:
Unweighted contrast, in $10^{-12}$ | $[-6494247550,-6494247548]$ | $[4451464,4451466]$
Weighted $X_{3125}$, in $10^{-12}$ | $[-439949729,-74891960]$ | $[2875946897924,3126678648928]$

* On 53771 the direct weighted interval minus the comparison error stays positive. This yields another certificate for order two without taking its earlier nonzero second derivative as input.
* On Stein we computed $X_{3125}-x$ and used the old bound $|x|<3.4\cdot10^{-9}$ to report $X_{3125}$. The first interval crossed zero. Extending the endpoint alone still left zero inside. Refining the mesh then gave the negative interval above. Its magnitude is well below $E_{3125}$. This gives **no new enclosure of $x$**.

### Error accounting

[Code](../experiments/height.py) · [Controls](../experiments/test_height.py)

The arithmetic uses $4b_n=U_n+V_n\sqrt5$ with the four possible pairs $(0,0),(4,0),(-1,1),(-1,-1)$. For the difference use $U_n-4$ instead. Work separately with the two integer coefficient arrays, including factors $a_n$. Bound the root by integer square roots and combine interval products outwards at the end. The cost of replacing $P(0)$ by the contrast is separate from the following numerical errors.

* Keep 3200 frequencies. Enclose $c$ by [the rational bounds](companions.md) and integer square roots. Bound $e^{-c}$ by alternating degrees 9 and 8. Use the upper value $q$ in $2q^{3201}/(1-q)$, rounding the power up. This is valid for order zero by integrating the exponential and for order two by [the tail bound](arithmetic.md#what-the-searches-check) since $3201c>1$. Multiply this radius by the bound on each multiplier, respectively 4 (5 for the difference) and 1.
* For order two integrate each retained term by parts. Its factor after $a_n b_n/n$ is $\int_1^\infty e^{-cnY}\log Y\,dY/Y$. Use [the geometric cells](four.md#try-to-spend-it-again) with ratio $(d+1)/d$. On cell $k$ starting at zero use both endpoint exponential bounds with the sign of each coefficient. The integrated log weight is $((k+1)^2-k^2)\log^2(1+1/d)/2$. Bound the log between $1/(d+1)$ and $1/d$. Bound $e^{-cY/64}$ by alternating degrees 17 and 16 and power to 64, rounding products outwards at $10^{-16}$. At the last endpoint $Y_*$ charge $160q_* /(1-q_*)$ for $q_*$ an upper bound on $e^{-cY_*}$, since $1/c<80$ and $\log Y/Y\le1$. Apply the same two multiplier bounds.
* First take $d=64$ through at least 1024. The Stein follow-up takes $d=64,96$ through at least 2048. The recorded intervals include the tails. The last Stein line additionally charges the old enclosure radius. For $E_m$ use the lower bound on $c$ and the upper $q$ with exact rational powers.

Replay with `python3 -B experiments/height.py` and `python3 -B experiments/height.py --refine`. The [first record](height-run.txt) and [second record](height-refine.txt) remain separate.
