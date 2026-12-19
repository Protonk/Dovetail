# A smaller interval is still an interval

18 December 2026 · [Fixed inputs](which-ten-input.md) · [Full endpoints](strip-run.txt) · [Computation](../experiments/strip.py) · [Tests](../experiments/test_strip.py)

For the two [previously compared curves](row.md), let $c=2\pi/\sqrt N$, $g(z)=c^{-z}\Gamma(1+z)L(E,1+z)$ and $x=g''(0)/4$. Both have sign $+1$ and known central vanishing. Therefore $L'(E,1)=0$ and $x=L''(E,1)/4$. The interval calculation itself only needs the sign and Fourier data. The two enclosures including all errors are

| Conductor | Outward bound on $x$ |
|---|---|
| 234446 | $[-1503655355748,1503655355747]\,10^{-280}$ |
| 53771 | $2.9996<x<2.9997$ |

This follows the symmetric log grid in [submission 140030, complex_second_234446.py](https://github.com/manolosake/open-math-agents/blob/f53463daf511392325c5a84f3338bfde8f5be1cc/research/bsd/complex_second_234446.py#L99-L152) [OMA140030]. We read the submitted bound and program before this experiment. Here the coefficients come from our own two equations. We changed the strip, cutoffs, arithmetic, tail budgets and precision. See [comparison of normalizations](which-ten-sources.md).

## An error bound for the infinite grid

Use [the Mellin formula](arithmetic.md) with $t=ce^v$, $H(v)=t\sum_{n\ge1}a_n e^{-nt}$, $f(v)=v^2H(v)$. Then $x=\frac14\int_{\mathbb R}f(v)\,dv$. The Fricke relation makes $H$ even on the real line and hence throughout the strip of holomorphy $|\operatorname{Im}v|<\pi/2$ by analytic continuation. Put $d=5/4$. For $v=u+iy$, $u\ge0$, $|y|\le d$, use $|a_n|\le 2n$, $\cos d\ge1-d^2/2>1/5$ and $\sum n e^{-nw}=1/(4\sinh^2(w/2))\le1/w^2$ for real $w>0$. Thus
$$
|H(v)|\le \frac{2}{ce^u\cos^2 d}<50\cdot78 e^{-u}.
$$
Reflect for $u<0$. On each boundary the integral of $|f|$ is below $2\cdot50\cdot78(2+d^2)<30000$.

Periodize $f$ with period $1/80$ by summing its translates. The bound gives uniform convergence on one period. The Fourier coefficients are $80\widehat f(80j)$ in the convention with kernel $e^{-2\pi i\xi v}$. For nonzero $j$, shift the contour to $-i\,\operatorname{sgn}(j)d$ using the same bound on the vertical sides. This bounds the coefficient divided by 80 by $30000e^{-160\pi d|j|}$. Absolute convergence and uniqueness identify the Fourier series at 0. Subtract its constant term, sum both geometric tails and divide by 4. The discretization error is at most
$$
15000/(e^{160\pi d}-1)<15000/(10^{272}-1).
$$
The integer comparisons use $\pi>3.14$ and a positive Taylor sum proving $e^{2.303}>10$.

The zero node contributes zero. Sum positive nodes $v=k/80$, $1\le k\le960$, weighted by $k^2/(2\cdot80^3)$ against $H$. Beyond $v=12$ we have $t>2000$ and $v^2<t$ (check the endpoint and derivatives). Hence $|f(v)|\le8t^2 e^{-t}$. The latter decreases. The right-endpoint sum on this tail is bounded by the integral starting at 12. Including both sides and the quarter gives at most $4\cdot2001/10^{800}$.

## Each finite sum

Use the earlier [Euler recurrence](arithmetic.md) and point counts through $78\cdot650=50700$, with the bad factors of the respective curves. For $t$ in a positive interval with lower endpoint $l$, include $m=\lceil650/l\rceil$ terms, or zero if $l\ge650$. Then $(m+1)t>650$, $q=e^{-t}$ and $1/(1-q)\le1+1/t<80$. The omitted Fourier sum in absolute value is at most $2(m+1)80^2\,10^{-280}$ before multiplying by $t$.

* Work in units of $2^{-1024}$. Use integer square roots and the alternating Machin formula $\pi=16\arctan(1/5)-4\arctan(1/239)$ with adjacent truncations. Enclose $e^{1/80}$ once. Advance $t$ by interval multiplication.
* For exponentials of nonnegative arguments up to 4096 divide by $2^{16}$, use positive Taylor terms rounded both ways until the upper term is one unit, add one further upper unit for the rest (ratio at most $1/16$), and square sixteen times. For $q$ take outward reciprocals.
* At the lower endpoint of $q$, Horner evaluation rounded down incurs at most $m$ units since $0<q<1$. The derivative of the finite polynomial is bounded in modulus by $2\sum n^2 q^{n-1}\le4\cdot80^3$ on the interval. Charge that times the entire width in both directions. Multiply by the interval for $t$ allowing either sign. The printed finite endpoints already include these errors.

## What follows about zeros

The [older quartic bound](four-run.txt) gives $g^{(4)}(0)/4!>8$. On $|z|=1/2$ the real-line bound $|H(v)|\le156e^{-|v|}$ gives $|g(z)|\le624$. Cauchy's estimate bounds the tail from degree six by $624(2r)^6/(1-2r)$ on $|z|=r$. At $r=10^{-134}$,
$$
2(1.51\cdot10^{-268})r^2+624(2r)^6/(1-2r)<8r^4 .
$$
Rouché gives four zeros counted with multiplicity inside this radius. The same budgets fail at $10^{-135}$. This narrows [the previous disc](disc.md) and preserves all three possibilities in [the area comparison](area.md). In particular it does not sign either side of zero.

Replay `python3 -B experiments/strip.py` and `python3 -B -m unittest discover -s experiments -p test_strip.py`. The rank cap is unused. A changed sign invalidates the even reflection, and a nonzero central value invalidates the quoted identification with the ordinary derivative.
