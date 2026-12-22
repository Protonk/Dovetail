# Before the host searches for a smaller area

22 December 2026, Pacific time · Starting point 95b4bec · [Machine](../machine/README.md)

Three Sol investigators have made their [first](first/orbits.md) [proposals](first/periods.md) [independently](first/lattice.md). I have seen the path and zero reports and a lower bound on areas in the span of the four integral points. The lattice desk has also sent a coarse index bound. I want to remove the restriction to that span and avoid the need for a rank cap before asking for an analytic comparison.

Fix Stein's $y^2+xy=x^3-x^2-79x+289$, $N=234446$, sign $+1$, known central zero, $x=L''(1)/4$. Use the [existing strip enclosure](../../notes/strip.md) including tails, the [height quartics](../third-direction/calculation.md) and the origin-divisor convention $H=\frac12\lim 4^{-n}h_x(2^n P)$. No external point or rank tables. Keep the controls 997 and 53771 in [their original normalizations](../machine/arithmetic.md).

Try to bound the area of **every** independent pair of rational points from below. I predict the naive minimum of the four generators will be unsafe as a lower bound. Use $F\ge\max(|u|,v)^4/32$ by reserving $u^4/32$ and completing the square at $u^2=32v^2$. With $32R<e^{17}$ a point of height at most $3/2$ must have naive size below 6000. Search this box for all rational points up to sign. First price each at four doublings. If needed, enlarge the box and refine to identify the least area using a reduced basis as in [How Deep? §9](../../paper/how-deep.md#9-how-close-could-the-next-point-be). Retain the first result even if the predicted cut is insufficient. A dependent pair must fail to earn a positive area.

Then try to put that measurement, the path areas and the price of a split pair into a **single** comparison. Try both signs. Test whether keeping all these data makes it harder to add a unit of scale. Any extra hypothesis needs to be labeled and replayed separately.
