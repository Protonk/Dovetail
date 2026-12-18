# A control for the join

18 December 2026. Fix the equation and checks before computing the analytic intervals or the five sums. No table input.

$$y^2+y=x^3-4x^2,\qquad (a_1,a_2,a_3,a_4,a_6)=(0,-4,1,0,0).$$

I wanted $a_5=-4$ as on Stein's curve. I screened $y^2+y=x^3+a x^2+b x$ with $|a|\le20$, $|b|\le50$ by the trace, positive prime discriminant above 5, split multiplicative reduction there and $(0,0)$ outside the doubles at some odd good prime below 25. I took the least discriminant surviving, 997. These filters deliberately favour a central zero with even sign.

* Verify the local data again on this input. Check the sign independently at the Fricke fixed point. Use 160 coefficients for $L(1)/2$ and $\widetilde\Lambda''(1)/4$ with the [companion integration](companions.md), mesh ratio $65/64$ and cutoff 64. Retain the tails and any unresolved intervals.
* Keep the [five groups](paths.md) at denominator 25, with 3200 coefficients for the unweighted integrals. Compare before and after summing the five entries. The trace alone controls the sum of all the paths as a function of log height relative to the base path.
* This is a test of what those operations forget. No assumption of matching ranks or conductors.
