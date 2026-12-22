# Two large areas

22 December 2026 · [Path desk](periods.md) · [Host's prediction](area-before.md) · [First run](area.txt) · [Calculation](../../experiments/scale_area.py)

On Stein take $N=234446$, $c=2\pi/\sqrt N$, the full Euler factors, positive sign and exact central zero. Write $P(v)=\sum_{n\ge1}(a_n/n)\exp(-nce^v)$ for the primitive called $T$ in [the crossing calculation](../../notes/cuts.md#the-two-crossings). It has exactly one zero $r$ for $v>0$. With $x=L''(1)/4$ put
$$
 A=\int_r^\infty vP(v)\,dv,\qquad B=-\int_0^r vP(v)\,dv,\qquad x=A-B.
$$
The [first integral calculation](area.txt) gives the following outward interval for $A$. Subtracting the [old strip interval](../../notes/strip-run.txt) gives the same displayed interval for $B$.
$$
 [1.685016146742988,\ 1.685016146743047].
$$
Only the positive area has received an independent quadrature here. The precision of the difference was spent to transfer its enclosure to the negative area. Even reading both boxes, a change of $10^{-270}$ in either direction is still possible in the inequalities.

## Error account

At $3\le v\le9$ use $q=\exp(-ce^v)$. Compute the first 256 Fourier coefficients as in the [original run](../../experiments/four.py), including the multiplicative factor at 2. Enclose $c$, $e^v$ and $e^{ce^v}$ by the [strip routine](../../notes/strip.md#each-finite-sum) at scale $2^{1024}$, then take outward reciprocals in units $10^{-28}$. Check $q\le4/5$ at each node. Directed Horner evaluation of $\sum_{n=1}^{256}(a_n/n)q^n$ uses those units, allowing both signs. From $|a_n|\le2n$ charge $10(4/5)^{257}$ on each side for all later terms.

Bracket the sign change on $[3,4]$ and bisect 60 times. The code requires a strict sign at every midpoint. Write $l<r<u$ for the resulting bracket. Integrate on $[u,9]$ in 128 equal panels of length $b$, with 13 equally spaced nodes including endpoints on each. Exactly integrate their Lagrange polynomials. Verify each moment of degree 0 through 12. On the unit panel the sum of absolute weights is $39581159/5255250$. Negative weights matter in applying both the interval and the error bound.

For any complex $z$ within half a unit of a panel center,
$$
 \Re(ce^z)\ge e^{5/2}(7/8)/78>1/8.
$$
Here $c>1/78$ and $\cos(1/2)\ge7/8$. Absolute convergence on this neighborhood gives $|P(z)|\le2/(e^{1/8}-1)<16$, so $|zP(z)|<160$. On each panel the ratio of half-width to analytic radius is $b$. By Cauchy's estimate the Taylor remainder after degree 12 is at most $160 b^{13}/(1-b)$. The polynomial integrates exactly. Charge this remainder to both the integral and the weighted rule, for a total of at most
$$
 (9-u)\left(1+\frac{39581159}{5255250}\right)\frac{160b^{13}}{1-b}.
$$

The missed positive portion at the crossing costs at most $160(u-l)$ by the same bound. At $v=9+s$ with $s\ge0$, $ce^v>100+s$. Therefore $|P(v)|\le4e^{-100-s}$. The remaining integral costs at most $40e^{-100}<40/10^{40}$. Positive Taylor sums in the program verify the exponential comparisons. The two missed pieces together with the panel error cost at most $30\cdot10^{-15}$.

With the [improved strip estimate](rings.md), $|A-B|/(A+B)<1.09\cdot10^{-271}$. This is a bound on cancellation. It gives neither the sign of $A-B$ nor its exact vanishing. [A signed perturbation](periods.md#why-finite-samples-of-the-primitive-have-a-problem) explains a failure of finite sampling in a weaker model.

Replay with `python3 -B experiments/scale_area.py`.
