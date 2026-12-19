# Between the sampled cuts

18 December 2026 · [First protocol](first-cut-input.md) · [Sampled values](first-cut-run.txt) · [Sol III's question](../reports/sol-unsigned-02/return/01-last.md)

For the same two curves, sign, $a_5$ and normalization as the sample, try to count the zeros for **all** $k>1$ of the base and unit tails at $v=\log k$. A zero at one is given by reflection and the central vanishing. Look for one crossing from negative to positive on Stein, and positivity throughout on 53771. The data at the sampled cuts suggested this question. Neither outcome by itself decides the first witness.

On $[1,125]$ for the base and $[1,625]$ for units enclose values on whole intervals and logarithmic derivatives (derivatives with respect to $\log k$) where needed. Use the old coefficients through 3200, reflection for scales below one, at most 32 in the exponent before truncating the Fourier sum up to rounding, Taylor degree eight about each cell center and outward rounding. Beyond these ranges try domination by the first base term. Record inconclusive regions, preserve the first pass and keep any refinement separate.
