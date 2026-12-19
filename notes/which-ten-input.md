# Before the second calculation

18 December 2026 · [First draft](https://github.com/Protonk/Dovetail/blob/dbb67a5/paper/which-ten.md) · [Returning reader's output](../reports/which-ten/visitor-run.txt)

Use $E:y^2+xy=x^3-x^2-79x+289$, points $(-10,7),(-9,19),(-8,23),(-7,25)$ and the [forty earlier inputs](euler-more-run.txt). The returning reader supplied the two multipliers $(-255,-64,-4),(-28535,960,484)$ in the power basis for $t^3-t^2-64t+170$, the first Python file, the expected signs and the choice of sites. The opening preceded new literature comparisons. The second check is informed by these predictions.

* Check both norms by integer resultants and the signs at real embeddings by rational isolation. Work on the original model at 5, 11, 13 and 17. Check both initial points suggested in review, each isolated move, all signs and the excluded half. Exchange the root at 17. Try leaving the factor $13^2$ in the Jacobi denominator.
* For the exploratory comparison use 5, 23, 167 and either 467 or 487. The last sites were selected **after** inspection of the binary columns. Use integer presentation matrices to verify the index of each projection. Keep the labels and traces visible.
* Recompute all forty signs via the original twist constructor and a separate reciprocity algorithm. Keep the root row and both infinity rows. Test also a small additional prime outside the seven-place run.

## A separate complex calculation

Retain the positive functional equation sign and the [previous normalization](area.md) for both $E$ and the positive control $y^2+xy=x^3-30x+41$ of conductor 53771. The earlier estimates and the much smaller bound in [submission 140030](https://github.com/lefttosolve2/open-math-agents/pull/140030) are known. Try a fresh symmetric trapezoidal sum for $x=\widetilde\Lambda''(1)/4$, mesh $1/80$, strip half-width $5/4$, log ordinates through 12, Fourier cutoff $\lceil650/(ce^v)\rceil$, $c=2\pi/\sqrt N$. Use at least 285 decimal digits in fixed point. Charge the full discretization, rounding, Fourier and omitted grid errors. Try to get below $10^{-250}$ on Stein. Failure to detect a nonzero value supplies no vanishing inference. Report which conclusions still follow if the rank cap or the entire complex calculation is withheld.
