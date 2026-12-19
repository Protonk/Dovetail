# Checking the quadratic coefficients

19 December 2026 · [Three questions](README.md) · [Original error calculation](../direction/bounds.md) · [Program](../../experiments/twist_moments.py) · [Selection](plan.md)

Use the full $L$-series of the indicated positive twist of Stein's curve. All the twists are fundamental discriminants $d\equiv1\bmod8$ prime to $N=234446$. The [twist formula](https://www.math.mcgill.ca/radziwill/QuadraticTwists.pdf#page=2) [TWISTS@2] gives conductor $Nd^2$, coefficients $a_n\chi_d(n)$ and sign $\chi_d(-N)=+1$ in each case. Put
$$
c=\frac{2\pi}{d\sqrt N},\qquad
g(z)=c^{-z}\Gamma(1+z)L(E^d,1+z),\qquad b_2=g''(0)/2.
$$
The [two point certificates per twist](classes.txt) give rank at least two. The cubic stays irreducible, so rational 2-torsion contributes nothing. By the [low-order theorem](https://www.claymath.org/wp-content/uploads/2022/05/birchswin.pdf#page=4) [WILES@4] both lower coefficients vanish. Consequently $b_2=L''(E^d,1)/2$. No rank **upper** bound is used.

| $d$ | Lower endpoint | Upper endpoint | Output |
|---:|---:|---:|---|
| 177 | 73.663547 | 73.663548 | [Shorter grid](moments.txt) |
| 201 | 54.479032 | 54.479033 | [Shorter grid](moments.txt) |
| 249 | 52.755996 | 52.755997 | [Earlier run](../direction/moments.txt) |
| 409 | 53.468435 | 53.468626 | [Earlier run](../direction/moments.txt) |
| 577 | 78.461047 | 78.476919 | [Shorter grid](moments.txt) |
| 849 | 42.268734 | 42.914848 | [Shorter grid](moments.txt) |
| 921 | 45.997443 | 47.236513 | [Earlier run](../direction/moments.txt) |
| 1281 | 42.892207 | 43.422948 | [Longer grid](larger.txt) |
| 1561 | 42.898394 | 44.557297 | [Longer grid](larger.txt) |
| 3049 | 12.940593 | 44.971118 | [Longer grid](larger.txt) |
| 4201, first | −13.761669 | 79.434031 | [Unresolved](larger.txt) |
| 4201, second | 23.227641 | 42.628948 | [Composite terms included](refined.txt) |

The endpoints are rounded outward. All eleven orders are exactly two. The [exploratory central sums](explore.txt) contain no error budget and do not establish those vanishings.

## The longer grid

The inputs through 921 use the [previous proof](../direction/bounds.md) verbatim. For the four larger inputs keep mesh $1/8$ and extend the positive half through log height 18. With $t=ce^v$ and $H(v)=t\sum_{n\ge1}a_n\chi_d(n)e^{-nt}$, evenness gives $b_2=\int_0^\infty v^2 H(v)\,dv$. The sample at $k/8$ has weight $k^2/8^3$. The origin has weight zero.

* Use $c>1/330000$ and the [same strip of width one](../../notes/strip.md#an-error-bound-for-the-infinite-grid). The discretization charge is at most $96\cdot330000/(e^{16\pi}-1)$.
* At $v=18$ the lower bound on $t$ exceeds 100. Thereafter $v^2\le4t$ by logarithmic derivatives. The positive tail of the weighted sum is bounded by the integral of the decreasing majorant $32t^2e^{-t}$ with respect to $v$ from 18 onwards. This costs at most $32\cdot101e^{-100}$. The combined grid charge is below $10^{-10}$.
* Keep the 1024-bit outward intervals for $t$ and exponentials and 128 fractional bits for $q=e^{-t}$ and Horner evaluation. If the finite polynomial uses indices through $m$, allow $m$ downward rounding units and a perturbation on both sides of at most $4(q_{\rm hi}-q_{\rm lo})/(1-q_{\rm hi})^3$. This follows from $|a_n|\le 2n$ and holds for any subset of the terms. Multiply allowing either sign.

## Bounding unknown coefficients without more point counts

Let $L=380000$, $M=6L$. First cut at $m=\min(L,\lceil52/t_{\rm lo}\rceil)$. For a cutoff $h=m$ or $M$ use the [divisor and geometric estimate](../direction/bounds.md#the-fourier-tail-at-a-node)
$$
t\sum_{n>h}|a_n|e^{-nt}
\ \le\ 2R(Rt+J)q^h+2(4h+1+330000)q^{4h},\qquad R=\lceil\sqrt{4h}\rceil .
$$
Here $J=9$ through $R=1233$ and $J=10$ up to $R=3020$, bounding the corresponding harmonic sums.

When $m=L$ we have a second bound. For $L<n\le M$ compute an absolute upper bound $B_n$ by the Euler recurrence for the **untwisted** coefficients. Use each known $a_p$ through $L$. At primes above $L$ substitute $\lfloor2\sqrt p\rfloor$ and take absolute values after the recurrence. This works because $M<(L+1)^2$. Each affected $n$ has precisely one unknown prime factor $p$, to exponent one, so the result there is $|a_{n/p}|\lfloor2\sqrt p\rfloor$. For other indices it is $|a_n|$. Replacing a trace by a bound inside the prime-power recurrence without this check could lose cancellation or produce a false zero.

Group these bounds into consecutive blocks $I$ of 5000. Charge
$$
t\sum_I q^{\min I}\sum_{n\in I}B_n
$$
plus the bound starting at $M$. Powers and products are rounded up. Either estimate alone suffices, so take the smaller. The output column for the Fourier tail includes the grid weights and is rounded up to millionths.

**4201.** The first interval still contains zero. At nodes reaching $L$, every composite $L<n\le2L$ has all its prime factors in the known list. Restore these signed terms to the polynomial and remove exactly their masses from the blocks. Leave zeros at the missing prime indices in the polynomial and retain their full charge in the blocks. Nodes with $m<L$ are unchanged. The weighted Fourier charge drops from at most 46.597850 to at most 9.700654. The unmodified bound from $L$ remains valid for any subset of its absolute tail.

Run `python3 -B experiments/twist_moments.py --three` for the new rows and omit the option for the earlier rows. The [controls](../../experiments/test_twist_directions.py) also hide known primes above 117223 and test the bounds against every computed coefficient through $3\cdot117223$. The enclosures are integer calculations using external facts about the $L$-series.
