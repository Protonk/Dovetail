# Choose the signs before learning the triple

20 December 2026. The four words and preliminary bounds were tried in conversation. This is the specification for a replay on the same archive, before checking the new tables.

Use $y^2+xy=x^3-x^2-79x+289$, $u=P_1=(-10,7)$, $v=P_2=(-9,19)$, $w=P_4=(-7,25)$ and $Q_1=u+v+2w$. Use the [height of the origin divisor, stage six and its two tail bounds](calculation.md). Read the [archived Gram line](first.txt) in units of $10^{-12}$, with the recorded outward rounding. No new doublings. Use the two [scale-64 triples](candidates.txt) with rows $(59,0,0),(3,55,0),(-14,-8,j)$ in $(u,v,Q_1)$ for $j=31,32$.

For each triple $A$ and signs $\sigma=(+,+,+),(+,+,-),(+,-,+),(+,-,-)$ compute

$$
\Delta_A(\sigma)=\frac{h_\Theta(\sum_i \sigma_i A_i)-\sum_i h_\Theta(A_i)}{64^2}.
$$

The budget includes equality. Test whether a single instruction works for both triples. Compare the extrema on the box of six height inputs with bounds obtained by letting the three mixed entries of the normalized Gram matrix range separately. Round the final bounds outward to millionths. Keep inconclusive comparisons visible.

## Disjoint copies

Start with one plus. Double a row $w$ to $(w,w)$ and $(w,-w)$, in that order. Test lengths $1,2,4,8,16$. At four columns put zero in the last slot to recover the three-point instructions. Also try a squared Euclidean length on four independent axes with cross terms, and test what happens if one row is removed. For an omitted row $h$ use $5\sum x_i^2-(h\cdot x)^2$. Compare with [the repeated shifts](../../teaching/rectangles.md#what-about-one-cheaper-branch) in [OAIRANK@217]. Count the comparisons as well as the terminal words. A row of signs is a list of instructions. The ability to carry them out on a common set of transports must be checked separately.

## One input at a time

After the [first replay](sign-first.txt) at `ab27840`, inspect the three signed mixed terms for $+-+$ at 32. Keep the same six intervals. For each height allow its occurrences in the three terms to take separate values from that interval. Keep every other height shared. Compare the maximum with the shared maximum and with zero. The coefficients suggested even the smallest nonzero change could lose the strict sign. This tests the particular interval calculation.
