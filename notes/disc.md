# Four zeros in one complex disc

18 December 2026 · [Two equations](row.md) · [The comparison](component.md) · [Run](disc-run.txt) · [Ledger](../CLAIMS.md)

Write $g(z)=\widetilde\Lambda(1+z)$ in the [original normalization](arithmetic.md). For both equations the open disc $|z|<7/5$ contains **exactly four zeros counted with multiplicity**, with none on the circle. Delete two copies of the known central zero. The others are $\zeta,-\zeta$, where $\zeta^2$ is real.

* On the curve of conductor 53771 they are $\pm it$ for $1.23<t<1.24$.
* On Stein all four lie in $|z|<1/30000$. The residual pair could be real, imaginary or coincident at zero. Its product $D_\infty=-\zeta^2$ lies in $(-1,1)/(9\cdot10^8)$.

The big radius was chosen to compare the two curves. We have no general reason that a disc of this size should pick out four zeros.

## Reduce the count to one

Put $R=7/5$, $w=(z/R)^2$, $Q(w)=g(z)/w$. Even sign and the exact central zero make $Q$ entire. The [calculation](../experiments/disc.py) produces a real polynomial $P$ of degree at most 31 with $|P-Q|\le\delta$ on $|w|=1$ and therefore throughout the closed disc. Let $b_j$ be the coefficients of $P(w)P(-w)$. The product error is at most $\eta=\delta(2\|P\|_1+\delta)$, using the sum of absolute coefficients.

$N$ | Upper bound for $\delta$ | Lower bound for $\lvert b_2\rvert-\sum_{j\ne2}\lvert b_j\rvert-\eta$
---:|---:|---:
234446 | $267\cdot10^{-9}$ | $246.770$
53771 | $237\cdot10^{-9}$ | $43.024$

Rouché's theorem against $b_2 w^2$ gives exactly two zeros for $Q(w)Q(-w)$. Each factor contributes equally, so $Q$ has one simple real zero in the disc by conjugation. Lifting through the square and restoring the deleted factor gives the count for $g$. On 53771 the intervals for $Q(-(t/R)^2)$ at $t=1.23,1.24$ are respectively $[13728,13729]10^{-6}$ and $[-24237,-24235]10^{-6}$. These isolate the residual pair away from zero.

## Error of the polynomial

Use the exact values $g(0)=0$ and $g(z)=g(-z)$ on both curves. Set
$$
c=2\pi/\sqrt N>1/80,\quad
H(u)=c e^u\sum_{n\ge1}a_n e^{-nc e^u},\qquad
g(z)=\int_{\mathbb R}H(u)e^{zu}\,du .
$$
By Fricke $H$ is even and holomorphic in $|\operatorname{Im}u|<\pi/2$. Take mesh $h=1/10$. Subtract the mesh sum at zero from the sum at $z$. The node at zero cancels, and pairing opposite nodes leaves $\cosh(zk/10)-1$. For signed approximations $s_k$ of $H(k/10)$ use
$$
P(w)=\frac15\sum_{k=1}^{80}s_k
   \sum_{j=1}^{32}\frac{(Rk/10)^{2j}}{(2j)!}w^{j-1}.
$$
On the circle dividing by $w$ costs nothing. Bound the errors as follows.

1. For $u=t+is$, $t\ge0$, $|s|\le1$, put $b=ce^t$. By $|a_n|\le2n$, $\cos s>1/2$ and $\sum n e^{-nb/4}\le16/b^2$,
   $$|H(u)|\le32 e^{-b/4}/b,\qquad |e^{zu}|\le5e^{2t}.$$
   The same bounds with $|t|$ hold on the other half. Substituting $dt=db/b$ gives a line integral of the absolute value at most $1280/c^2\le8192000$. By [periodization and contour shift](contrast.md#why-a-finite-mesh-works) the infinite mesh error is at most $2\cdot8192000/(e^{20\pi}-1)<10^{-17}$.
2. At $t\ge8$ we have $b>37$. The real-axis majorant $4b e^{-b}e^{2t}\le4\cdot6400 b^3e^{-b}$ decreases on this range. Both omitted ends cost at most $8\cdot6400\int_{37}^\infty b^2e^{-b}\,db<10^{-7}$. Charge **twice** each of the first two errors for subtracting the mesh at zero.
3. For each positive node use [the same enclosure routine](../experiments/contrast.py) with all Fourier weights 1. With $b\in[l,u_1]$, keep $m=\min(3200,\lceil35/l\rceil)$ terms. The retained interval uses directed rounding at $10^{-16}$. Charge the routine's loose tail $40u_1 q^{m+1}(m+1+q/(1-q))/(1-q)$ with $q=e^{-b}$ and $q^m$ rounded up separately. Take the midpoint rounded down at the same scale for $s_k$. Add the larger endpoint distance plus tail, times $e^{2k/10}/5$ since $|\cosh(zk/10)-1|\le e^{2k/10}$. The exponential bound uses the lower endpoint for $e^{-k/10}$.
4. As $R\cdot8<12$, the Taylor tail after degree 64 costs at most $2\cdot12^{65}/65!$ times $\sum |s_k|/5$. This completes $\delta$. The code uses the unrounded error before reporting bounds.

## Inside the smaller circle on Stein

Put $r=1/30000$ and $g(z)=2xz^2+Bz^4+\cdots$. The [weighted sum](contrast.md#what-can-be-signed) gives $|2x|<6.8\cdot10^{-9}$, and the [first fourth derivative](four-run.txt) gives $B\ge8.153676$. For $|z|\le1$ and $y\ge1$ the terms of $\cosh(z\log y)$ from degree six on are bounded by $|z|^6 y$. In the [split Mellin integral](arithmetic.md), using $|a_n|\le2n$ bounds the corresponding tail by
$$
4 |z|^6\sum_{n\ge1}e^{-cn}(1+1/(cn))
 \le 4 |z|^6 (1+1/c)/c < 25920 |z|^6
$$
for $z\ne0$. On the small circle $B-|2x|/r^2-25920r^2>2.033$. Apply Rouché to $Bz^4$. This locates the same four zeros without deciding their multiplicities.

Replay with `python3 -B experiments/disc.py`. The [tests](../experiments/test_component.py) check the transcript and reject the dominance test for an enlarged error or a root outside the disc.
