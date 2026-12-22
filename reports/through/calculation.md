# Two further digits on 53771

22 December 2026 · [What was fixed first](before.md) · [Complete output](digits.txt) · [Valuation argument](digits.md)

## Three attempts

Times are the saved file times in Pacific standard time. The [prediction](before.md) was saved at 10:07:14. The old row and the two simple residue classes were known. No external table was consulted.

| Time | First record | What happened |
|---|---|---|
| 10:07:19 | [Lift sums](first/first.txt) | At denominator 78125 the fibre over 699 has two missing paths, 16324 and 31949. One linear equation leaves a freedom. |
| 10:07:50 | [Five auxiliary primes](first/second.txt) | All 16 paths at 78125 close. At 390625 two remain open. |
| 10:08:25 | [Two checks per failure](first/third.txt) | The larger prime list suffices. This is the first reading of 75 at precision 11. |

[Original probes](first/probes.txt) in order, with the experiment directory on the Python search path. Only the path prefixes in the tracebacks were shortened. The [maintained calculation](../../experiments/through_digits.py) records every repair and removes unused choices. The question about 550 and 75 followed the first list of 20 units. The formal substitution and the match of named classes came after the numerical lifts.

## Symbol inputs

Keep $N=53771$, $y^2+xy=x^3-30x+41$, sign $+1$, $a_5=-4$, $z_m(a)=2\operatorname{Re}\lambda(a/m)/\Omega^+$ with the least real period, and $z(0)=0$. The [old construction](../../notes/segments.md#using-short-paths-to-go-further) supplies the external integrality, symmetry and Hecke inputs [NUMSYM@13] [NUMSYM@14]. Recompute its seeds for $2\le m\le115$ coprime to $N$, using $520m$ Fourier terms per half, outward rounding at $10^{-16}$ and tail per half at most $2q^{520m+1}/(1-q)$, $q=\exp(-2\pi/(m\sqrt N))$ rounded up with its power. Each box must isolate an integer. The [seed record](../../notes/segments-run.txt) gives the radii. The same mediant and $T_2$ relations give 50592 oriented ratios.

For a failed direct path to $a/m$, apply the good-prime relation at $pa/m$ and isolate the term $j=0$,
$$
 z(a/m)=a_p z(pa/m)-z(p^2a/m)-
 \sum_{j=1}^{p-1}z((pa+jm)/(pm)).
$$
Here $p$ runs over $2,3,7,11,13,19,23,29$. Every argument on the right has a direct path. Require agreement for two different primes. The two checks share the edge table. Check inversion by $Na$, conjugation, zero total and **every** lift sum from the preceding level. This repairs 8, 16 and 360 paths respectively. No floating point decisions enter the repairs.

## From symbols to readings

For $m=5^n$, $h=m/5$ and unit root $\alpha$ of $x^2+4x+5$, recompute
$$
 w_j=\sum_{a=1}^4\frac{\alpha z_m(x)-z_h(x)}{4\alpha^{n+1}},
 \quad x=a^h6^j\bmod m,\quad 0\le j<h.
$$
Reduce $x$ modulo $h$ in the lower term. Use [the ordinary normalization](../../notes/segments.md#what-the-precision-means) [IWASAWA@6] [IWASAWA@7]. All masses are integral and refine by addition. Check every fold back through $n=5$. For $c_k=\sum_j w_j\binom jk$ at the displayed precision, finer exponents make no difference for $k<5$ modulo $h$. For $k=5$ only work modulo 5. Translation by a multiple of 25 preserves the numerator of the binomial polynomial modulo 25 and $v(5!)=1$.

| $n$ | $\alpha\bmod h$ | $(c_2,c_3,c_4)\bmod h$ | $c_5\bmod5$ |
|---:|---:|---|---:|
| 6 | 1066 | 625, 1250, 2401 | 1 |
| 7 | 1066 | 10000, 10625, 11776 | 1 |
| 8 | 32316 | 41250, 10625, 11776 | 1 |

At $t=25u$ for unit $u$, take $c_0=c_1=0$ from the prior arithmetic. Precision in $F$ is $\min(n-1+4,10+1,12)$ from the first four degrees, degree five, and the entire integral tail. A zero residue yields **only** a lower bound. Dropping $c_5$ at 75 in the last row would give a false exact 10. Results at $u=3,97\bmod125$ remain open above the floor 11.

For [the stand-in](digits.md#return-every-old-mass-to-the-reader), recompute the $n=6$ masses to precision $5^7$ using the **same** cusp integers. Extra precision of an old weight is different from splitting it into children. With $P_k=[T^k]P$, the correction uses $P_1/h$. For $1\le k\le4$, $\binom hk$ is divisible by $h$, so the lost precision is restored. At degree five $v(\binom h5)=4$ suffices. In the reflection the coefficient from degree $j\ge2$ at $k$ has factor $(-1)^j\binom{\beta-j}{k-j}$. Through degree four the only terms needing $\beta$ use $j=2,3$ with coefficient divisible by $5^4$, so $\beta\bmod3125$ suffices. Degree five only needs the residue modulo 5. The printed parameter table comes from $R(u)=4-F_4(25u)/K(25u)$ modulo 25. It precedes the higher denominators in the replay.

Run `python3 -B experiments/through_digits.py`. The tests compare the full output, the three permutations with their reductions, the two parameter tables and all site constraints. The [old reader](../../experiments/three_fours.py) still reports precisely what it knew then.
