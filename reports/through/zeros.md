# A witness outside the interval finishes the count inside

22 December 2026 · [First suggestion](first/analytic.md) · [Reader](../../experiments/through_zeros.py) · [All prices for 37](zeros.txt)

The first 36 [positive intervals](../zero-editor/positive.txt) already place 24 witnesses between 3.5 and 15.2. The next interval is $(19.029197,19.029198)$. On adding that interval we can prove that **the closed band $[3.5,15.2]$ contains exactly 24 positive ordinates, all simple**. We need neither the central multiplicity nor a single Euler factor in the reader's copy.

## What the reader must trust

Use conductor 234446, arithmetic centre 1, modularity and GRH for the input curve, including zeros with multiplicities. Each distinct integer $k$ promises at least one ordinate in the open interval $(k,k+1)/10^6$. The [producer](../zero-editor/README.md#try-the-exchange) used Stein's equation, sign $+1$ and its coefficients. The reader never assumes the list is complete, that all ordinates up to some height are known, or that the editor chose at random.

From the [explicit formula and enclosure proof](../zero-editor/arithmetic.md) [BOBER@4–5], take
$$
W(t)=(t/9)^2\left(\frac{\sin(t/9)}{t/9}\right)^6,\qquad W(0)=0.
$$
The half-width of its Fourier support is $2/3<\log 2$ in the $e^{itx}$ convention. Thus the prime sum vanishes. The [existing outward bounds](../../experiments/zero_weights.py) give
$$
10^{12}\sum_\gamma W(\gamma)\le 14637698435414.
$$
The sum includes both signs. The archimedean integral includes the part beyond support as in the cited calculation. GRH makes every omitted term nonnegative. There is no truncation of the zero sum or model for the missing tail.

For a bin $[k/s,(k+1)/s]$ use the earlier directed lower bounds $P_j,M_j$ for $10^{12}\,2W(t)(1\pm\cos(jt/20))$, $1\le j\le49$. Each pair of lower bounds holds throughout the closed bin. Hence
$$
b(k,s)=\max_j \left\lfloor(P_j+M_j)/2\right\rfloor
\le 10^{12}\,2W(t).
$$
Taking the maximum costs no independence assumption. The factors of two here charge a positive zero together with its reflection. The use of cosines is just a way to reuse interval bounds on the unshifted weight.

## Pay once per occurrence

Choose one occurrence in each promised interval. They are distinct because the intervals are disjoint. Subtract their lower prices from the upper total. If each closed tenth covering the band costs **more** than the remainder, there is no other occurrence anywhere in it. This includes a repeated zero at a chosen site and a zero lying exactly on a grid boundary. An extra occurrence would be charged once in any covering tenth containing it. We never add the prices of overlapping tenths. [Rocq checks the last integer inequality](../../Dovetail/Receipts.v#L257).

| Visible prefix | Remainder | Closed band | Cheapest tenth costs | Known inside | Exact by this cover |
|---:|---:|---|---:|---:|---|
| 36 | 264294989379 | $[3.5,15.2]$ | 228240995982 | 24 | open |
| 37 | 224960338856 | $[3.5,15.2]$ | 228240995982 | 24 | yes |
| 100 | 35730274132 | $[1.5,19.1]$ | 36863327910 | 37 | yes |
| 168 | 12493749754 | $[0.9,20.6]$ | 12944987591 | 40 | yes |
| 195 | 6267906912 | $[0.7,21.4]$ | 6742704283 | 42 | yes |

The bands were chosen after scanning lower prices. For the first band the cheapest of the 117 tenths is $[15.1,15.2]$. The extra witness pays 39334650523 units elsewhere. All band endpoints lie on the fine grid, so no open input interval straddles one. The empty closed subinterval $[7.6,7.7]$ costs 640356361555 for even one pair. Its emptiness follows from the inequality, not from an editorial gap.

Two cautions concern exactly what the reader can discard. At 37 the first witness costs just 71494922426, so its own lower price would permit another copy in the budget. At 36 the same tenth cover fails. Neither failure exhibits a second spectrum. The proof warrants a later reader using 24 as an exact count. It does not warrant subtracting those 24 occurrences again from the remainder. And $W(0)=0$ makes the entire test blind to the central multiplicity.

Replay `python3 -B experiments/through_zeros.py`. The script rejects repeated open bins and a negative residual. The [tests](../../experiments/test_through.py) remove the outside witness and check both boundaries of the cover through the full list of prices.
