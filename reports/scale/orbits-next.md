# Sol — an annular observation with a fixed price

22 December 2026 · [First measurement](orbits.md)

On Stein's equation use the same even completed function $g$, exact central zero, and the [certified outer circle](../../notes/strip.md) of radius $R=10^{-134}$. Its interior contains four zeros with multiplicity. The observer in this experiment is given the outer radius, a procedure for enclosing values of $g$ at **nonzero** complex arguments, and a derivative bound. It reads neither the second derivative nor a report of the central multiplicity.

## The observation

Choose radii $r_0=R$ and, for each $j\ge1$, a radius
$$
 r_j\in\{R2^{-j},(3/2)R2^{-j}\}
$$
on whose circle $g$ is certified nonzero. The choices are strictly decreasing and tend to zero regardless of which candidate succeeds. There is at most one nonzero root modulus within the outer circle, by evenness, conjugation, the known central zero and total count four. Thus at least one candidate can succeed. Dovetail the two searches for an arc certificate of nonvanishing. No verdict is needed about a candidate where a root lies on the circle.

Write $W_j$ for the winding number about zero of the closed path
$$
 t\longmapsto g(r_{j-1}e^{it})\overline{g(r_je^{it})},\qquad 0\le t\le2\pi .
$$
This uses only boundary values from the two circles. The argument principle and additivity of winding give exactly the number of zeros in the open annulus, counted with multiplicity. In particular $W_j\in\{0,2\}$. The annuli are disjoint and cover the punctured disc except for their certified zero-free boundaries. Define
$$
 A_J=\sum_{j=1}^J W_j,\qquad A=\sum_{j=1}^\infty W_j.
$$
If all four zeros coincide, $A=0$. Every split pair contributes two to exactly one annulus, however close the pair is to the center and whichever axis it lies on. Thus $A=2$ on either nonzero branch of the second derivative. This is a total mass, with no weighting by radial distance.

A finite report $A_J=2$ settles the nonzero branch. The new information that would settle the other branch is a certified upper bound $A<2$, perhaps by an external estimate on the tail combined with $A_J=0$. The measurement is already normalized as an integer count. It would impose $2h\le h A$ on any nonzero branch. A proof of $A\le1$ supplies the contradictory row $hA\le h$. Together with $d m\le h$ for any $d>0$ these forbid positive magnitude. The price of precision is immaterial here once positive scale is required. We have no such upper bound.

## How an individual observation can finish

The [strip bound](../../notes/strip.md) gives $|g(z)|\le624$ on $|z|=1/2$. By Cauchy's formula, $|g'(z)|\le2496$ on $|z|\le1/4$ (integrate on a radius $1/4$ centered at the argument, applying the maximum modulus bound). Consequently $|g(z)|\le624$ and on each circle of radius $r\le R$ the path has a derivative in $t$ bounded by $2496r$.

To certify the product path for two radii $u,v$, use the derivative bound $624\cdot2496(u+v)$ in its real parameter $t$. On an equally spaced angular mesh with $M$ points, enclose each product value in a disk of rational radius $\epsilon$. A piecewise straight polygon through the disk centers differs from the path by at most
$$
 \epsilon+624\cdot2496(u+v)\, 2\pi/M.
$$
Indeed each segment interpolates the two endpoints and lies within this distance of the true value at the same parameter. Use an outward rational upper bound on $2\pi$ and certify that every polygon segment has distance from zero greater than this error. Then straight-line homotopy proves that its integer winding equals the desired one. If both circles contain no zeros on their boundaries, the continuous product path has strictly positive minimum modulus on the compact parameter circle. Increasing $M$ and decreasing $\epsilon$ eventually succeeds. A single-circle nonvanishing certificate can use the same construction with derivative bound $2496r$. These are termination statements for arbitrary certified point precision. They give no useful uniform resource bound near collision.

For the point enclosure procedure, the Mellin representation and real-line bound in [strip.md](../../notes/strip.md) give an absolute omitted-tail error at most
$$
 \int_{|v|>V}156 e^{-|v|}e^{|z||v|}\,dv
 \le416 e^{-3V/4}
$$
for $|z|\le1/4$. On the compact integration interval, the positive-node expansions for $H(v)$ with reflected negative nodes and tail from $|a_n|\le2n$ converge with effective error, and interval subdivisions of the smooth integrand converge at arbitrary precision. This is an effective boundary-value algorithm. No subtraction of a purported central value or derivative is required. The polygon tolerance and omitted integral tail are additive absolute errors. Increasing precision as necessary is essential, since the product path can be extremely small.

## The quantitative tail obstacle

Even after any finite number $J$ of successful measurements all giving zero,
$$
 0\le A-A_J\le 2
$$
gives sharp bounds on tails allowed by these local measurements. The only possible values are 0 and 2. For example the exact polynomials
$$
 p_0(z)=9z^4,\qquad p_\pm(z)=9z^2(z^2\pm s^2),\qquad
 s=R2^{-(J+2)}
$$
pass the known quartic and remainder bounds and the outer-circle count. The split polynomials pass every annulus measurement through $J$ for either choice of every candidate radius since $s<r_J$ always. For $J\ge0$ their quadratic readings fit the full strip enclosure, since $|x|=9s^2/2\le(9/32)R^2$ and the strip interval allows about $1.5036R^2$ in either direction. They have $A=2$, while $p_0$ has $A=0$. All tails here are exact, with no numerical errors. The continuous boundary values at a fixed finite set of circles also converge uniformly to $p_0$ as $s\to0$ because their difference has modulus $9s^2r^2$ on a radius $r$. This proves why a fixed finite precision at already inspected circles cannot exclude an arbitrarily late split.

If one instead discounts the annular observations by $2^{-j}$, the tail after $J$ is at most $2^{-J}$, using that there is at most one nonzero summand. But the price of a pair in annulus $j$ becomes $2^{1-j}$, tending to zero. The missing tail estimate for the undiscounted count is precisely what the discount destroys.

An all-radius promise that $W_j=0$ for every positive integer $j$ suffices. It is logically different from a finite run in which every observation so far returns zero. In the absence of another theorem, the latter run continues indefinitely on the coincident case.

## A resolved annulus on an actual control

For 53771 choose $u=7/5$ and $v=7/10$. Its [saved disc calculation](../../notes/disc.md) certifies that both residual zeros are at modulus between 1.23 and 1.24, so both lie in this annulus and none on its boundary. The center remains inside the inner circle. The winding of the product path is 2. This uses the resolved root isolation as a finite certificate of the annular observation, with the polynomial error at most $237\cdot10^{-9}$ as in that calculation. The method works even though the quadratic reading was never presented to the observer. There is no corresponding annular observation yet on the actual Stein curve.

## Replay of the exact controls

~~~python
from fractions import Fraction as Q
R = Q(1, 10**134)
for J in (0, 1, 10, 100):
    s = R / 2**(J+2)
    assert 9*s*s/2 < Q(1503655355747, 10**280)
    for j in range(1, J+1):
        assert s < R / 2**j
        assert s < 3*R / 2**(j+1)
    # The annulus alternatives can hide the split for J visits.
    # At the next two visits it must be counted, avoiding equality.
    assert R / 2**(J+1) > s
    assert 3*R / 2**(J+4) < s
~~~

This is an effective off-center contour observation with a fixed positive charge on the entire punctured disc, a one-sided finite witness, and an exact obstacle to treating zero observations as a finite certificate of zero charge. The analytic facts for the actual curve are external to this argument, and the missing upper bound on its tail remains open. No averages over other curves enter the argument.
