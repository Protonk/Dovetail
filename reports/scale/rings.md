# Five more empty annuli from the same samples

22 December 2026 · [Sol's proposal](orbits-next.md) · [Host's prediction](rings-before.md) · [First run](rings.txt) · [Calculation](../../experiments/scale_rings.py)

Start at radius $7/5$ on Stein, with the [four-zero count](../../notes/disc.md). Take $g(z)=c^{-z}\Gamma(1+z)L(E,1+z)$, $c=2\pi/\sqrt{234446}$, with positive sign and central zero. The following calculation reuses the [saved grid](../../notes/strip-run.txt) including its lower and upper endpoints. It uses the existing arithmetic enclosure of the second coefficient, in addition to the zero desk's boundary data.

## Move the contour, keep all 960 nodes

In [the proof of the mesh bound](../../notes/strip.md#an-error-bound-for-the-infinite-grid), change the imaginary displacement from $5/4$ to $d=7/5<\pi/2$. The same absolute convergence estimate applies. Use the coarse lower bound $\cos d\ge1-d^2/2=1/50$. For $f(v)=v^2H(v)$, the absolute integral on either displaced line is bounded by
$$
 2\cdot2\cdot78\cdot50^2(2+d^2)<3200000.
$$
The constant is larger. The geometric decay is faster. After both Fourier tails and division by four, the mesh error is at most
$$
 \frac{1600000}{e^{160\pi d}-1}<\frac{1600000}{10^{305}-1}.
$$
The program checks $160(3.14)d>305(2.303)$ and $e^{2.303}>10$ by a positive Taylor sum. Include the original omitted-node cost $4\cdot2001/10^{800}$. Together these take **less than one** unit at $10^{-280}$. Keep the spacing $1/80$, 3,982,599 retained Fourier terms over the nodes, cutoff rule $nt>650$ for the omitted terms and all earlier Fourier and $2^{-1024}$ rounding charges. This changes just the exterior error account.

| Stage | Outward interval for $x=g''(0)/4=L''(1)/4$ in units $10^{-280}$ |
|---|---|
| Original result | $[-1503655355748,1503655355747]$ |
| Saved finite grid alone | $[-3655355747,3655355746]$ |
| With new mesh and omitted-node costs | $[-3655355748,3655355747]$ |

The old record is untouched. This improvement changes the radius one can certify, while leaving the two possible central orders in place.

## Which hole is still open?

Write $g(z)=2xz^2+Bz^4+T(z)$. From the [old fourth coefficient](../../notes/four-run.txt) and [disc tail](../../notes/disc.md#inside-the-smaller-circle-on-stein), $B\ge8.153676$ and $|T(z)|\le25920|z|^6$ for $|z|\le1$. At a test radius $s$ in this range require
$$
 2\max |x| +25920 s^4 < 8.153676 s^2.
$$
Then Rouché gives four zeros inside and none on the circle. Since the original outer circle has exactly four inside, **every** intervening annulus is empty. This uses two certified counts. No numerical windings were sampled on intermediate circles.

Try $s_j=(7/5)2^{-j}$ and allow $3s_j/2$ as a second endpoint. The old comparison works at $s_{446}$ and fails at both choices for 447. The new one works at $s_{450}$ and $3s_{451}/2$, fails at $s_{451}$ and fails at both choices for 452. Thus all four lie inside
$$
 \frac{21}{10\cdot2^{451}}<3.62\cdot10^{-136}.
$$
This leaves one residual pair after deleting two known central zeros. In [Sol's annular reading](orbits-next.md) the first 451 charges are zero. A subsequent charge of two would settle order two. The earlier and later zero reports give no date for the last change of Bob's entry.

## Controls

For each sign use the polynomial $(17/2)z^2(z^2\pm t^2)$. It has the requisite quartic coefficient, zero omitted tail and $x=\pm17t^2/4$. With $t=5.9\cdot10^{-135}$ it fits the old interval and can put the pair in annulus 447. With $t=2.6\cdot10^{-136}$ it fits the new one and puts the pair inside the last certified circle but outside either choice for the next one. Taking $t=0$ gives four coincident zeros. These are countermodels to the use of just the local inequalities and counts. They need not have modular Fourier data. On the genuine comparison curve 53771 the [isolated pair](../../notes/disc.md) makes the **first** charge two, between $7/5$ and $7/10$.

Replay with `python3 -B experiments/scale_rings.py`. To reproduce the input grid as well, run `python3 -B experiments/strip.py`.
