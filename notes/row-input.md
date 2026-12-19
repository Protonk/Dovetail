# Before opening the next layer

18 December 2026. A selected control for [the five groups](join.md). The first equation is still Stein (1.4.1). Fix the second at

$$
y^2+xy=x^3-30x+41,\qquad (a_1,a_2,a_3,a_4,a_6)=(1,0,0,-30,41).
$$

I screened equations with $a_1,a_3\in\{0,1\}$, $-1\le a_2\le1$, $-60\le a_4\le2$ and $-235\le a_6\le239$. I looked for positive discriminant coprime to $c_4$, conductor at most 120000, good reduction with $a_5=-4$, even sign and the same reflection on the five groups. Floating point screening favoured central vanishing and the entire row $(4,4,4,-16,4)$. It suggested conductor 53771. This is selection for a match. No inference from the size of the search or the floating point values.

The following choices precede the rigorous intervals. No table input.

1. Check the model, the two points $(-5,11),(1,3)$, the trace and the reflection. Use the Fricke fixed point and the central, second and fourth completed coefficients with 1200 terms, mesh ratio $65/64$ and cutoff 1024. Use [the original normalization](four.md). Retain any unresolved intervals.
2. Use 25000 terms for cusps at 5 and 25, with [Charles's normalization](charles.md). Save the individual symbols before grouping. Check the first congruence including degree four.
3. Only then compare the quadratic coefficients modulo 25. Use the [next layer method](charles.md#from-integers-to-coefficients) at 125 on both equations. The match at 25 would tell us nothing by itself about agreement at 125.
