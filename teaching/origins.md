# What did the bit at 59 decide?

On our curve there are 60 points modulo 59 and 102 modulo 101. Both traces vanish. Try the following.

~~~sh
python3 -B experiments/origins.py
~~~

These are examples of the local recurrence in [OAIRANK@15] Definition 2.3. We make no assumption that either prime survives the exceptional set chosen in Theorem 2.8. In [Example 2.11 and Lemma 2.13](https://github.com/openai/math/blob/da599f2cecbc41da346df8a6f7af76ef37f27771/preprints/On-the-Birch-and-Swinnerton-Dyer-Conjecture-for-elliptic-curves-over-Q-December-19-2026/paper.pdf#page=18) the authors draw one independent uniform bit per relevant trace-zero prime. The following asks how much of that choice is forced. The two arguments after the example are ours.

## What happens if we change the origin?

Write $\ell=\log p$. When $a_p=0$ the recurrence reads $U(t+2\ell)=-U(t)$. Follow one orbit. Its values are $A,D,-A,-D,\ldots$. They need not be independent. Applying the same odd function $f$ at each end of an adjacent pair gives

$$
f(A)f(D)+f(D)f(-A)=0.
$$

The same holds at every odd lag. The bit decides which of two opposite products we read. Counting them with equal multiplicity kills the term even if $D=A$. It also matters that the two functions match. Clip the first input to $[-1,1]$ and the second to $[-2,2]$. With $A=1,D=2$ the two products are $2,-1$. This is why we should inspect the cut average in Proposition 2.16 before borrowing the cancellation.

Keep two shifts $\ell_1,\ell_2$. List the origins $0,\ell_1,\ell_2,\ell_1+\ell_2$. For the first term pair horizontally. For the second term pair vertically. If we keep only $0$ and $\ell_1+\ell_2$, each bit occurs equally often in isolation. Neither of the required pairs is left. This is exactly the distinction the [two walks](first.md) ask us to see.

## If we insist on an exact finite rule

Fix $m$ distinct primes with zero trace. Seek a **single** nonempty finite weighted list of real origins, with positive weights, chosen before the velocity laws. Require that for each prime the weighted sum of the expected adjacent products vanish for almost every relative position, for **all** laws permitted by Definition 2.3 at those primes and bounded odd observables. The requirement includes lag one. We count distinct origins, combining repeated weights.

**Claim.** At least $2^m$ distinct origins are necessary. The manuscript's subset sums with equal weights attain the bound. On those subset sums the weights are forced up to scale.

Fix one prime $p$. Group the origins by their residue modulo $\ell_p\mathbb Z$. In any one group write them as $b+n\ell_p$. The total weight at even $n$ must equal the total weight at odd $n$.

Here is why the quantifier over laws matters. For a velocity law on a coset with representative $0\le t<\ell_p$, set $A=Z$, $D=\sigma(t)Z$ where $Z$ has the required centered normal law of variance 2 and $\sigma$ is a measurable sign function. Extend by the four-cycle. All marginals and the recurrence hold. With the odd sign observable (zero at zero), the expected adjacent product starting at $t+n\ell_p$ is exactly $(-1)^n\sigma(t)$.

There are only finitely many distinct residues. Choose a small open interval of relative positions so their translated intervals are disjoint modulo $\ell_p$ and none crosses the boundary of the representatives. Compare two choices of $\sigma$ differing only on the selected translated interval. Subtract the required cancellations. On a set of positive length just one group's alternating total remains, up to an overall sign and a factor of two. It must vanish. This avoids prescribing a value on a single exceptional point. Conversely the line balances suffice by the four-cycle, even for arbitrary couplings and odd lags.

Now group all origins by translates of the subgroup of **integer combinations** of the $\log p_i$. This subgroup need not be discrete in $\mathbb R$. Choose a base in one nonempty group. Every member has unique integer coordinates relative to it, by unique factorization after exponentiating. The preceding balance holds along every coordinate line. Collect weights by the parities of all coordinates. Holding the other parities fixed and summing the line balances proves equality across each edge of the binary cube. Every vertex is reachable by single flips, so all $2^m$ parity classes have the same positive mass. Each requires a representative. On the subset-sum cube each has just one, proving the weight assertion. Conversely the indicated pairings work for every prime there.

[Origin.uniform](../Dovetail/Origin.lean) proves the last step for words of any fixed length. [The client](../clients/Client/Origin.lean) loses the edges by keeping only two opposite vertices. [The tests](../experiments/test_origins.py) try every nonempty sublist of the three-dimensional cube. Outside the cube, equal parity totals alone need not balance the individual lines.

This is a cost of the **universal exact identity**. The specific velocity laws arising from a geometric construction might obey more identities. Nor does a method of proving the identity have to enumerate its support.

## Does the rank inequality need the exact identity?

There is a shorter requirement if we retain the uniform lower bound of Theorem 2.8. Fix the scale and all parameters other than origin and cuts. Use the same cut averages and estimate for shared cuts as in [OAIRANK@19] Proposition 2.16, pp.19–20. Write $M(b)$ for the resulting cut mean of the score at origin $b$. Before averaging origins it has the form

$$
M(b)=C+\sum_p h_p(b)+e(b),\qquad |e(b)|\le\epsilon .
$$

Here $C$ is the proposed mean with the shared-cut error left out, in units of the score. To see this decomposition, change variables to positions relative to $b$. Scalar terms lose the translation factors in pairs. The nonzero traces use Lemma 2.10 and even lags at zero trace use only the marginal law. These terms are constant in $b$. Collect the remaining odd lags at each zero-trace prime into $h_p$. Each is bounded and measurable by the clipped product bounds and finite ranges. The profiles in relative coordinates are fixed. Thus $h_p(b+\log p)=-h_p(b)$ by the adjacent-product calculation. A finite number of primes and lags enter at each fixed scale. The error estimate on pp.19–20 is uniform in the origin. These are inputs from the paper, with their measure and regularity assumptions retained.

For any bounded measurable $h$ with $h(b+\ell)=-h(b)$ almost everywhere,

$$
2\int_0^T h(b)\,db=\int_0^\ell h(b)\,db-\int_T^{T+\ell} h(b)\,db.
$$

In particular the absolute integral is bounded by $\ell\|h\|_\infty$ for **every** $T$. If $q$ bounds the score from below for every layout at this scale, then

$$
q \le C+\epsilon + T^{-1}\sum_p(\log p)\|h_p\|_\infty.
$$

Send $T$ to infinity **first**, holding the finite prime set fixed. This gives $q\le C+\epsilon$. Only then let the scale grow. No estimate uniform in the changing size of that finite sum is necessary. Definition 2.5 allows every real origin. A lower bound confined to one bounded set of origins would not justify this step.

This comparison can replace the independent origin bits for this particular inequality, conditional on the stated inputs. It explicitly uses length on an interval. It neither eliminates the cut average and velocity laws nor produces the paper's exact finite identity. It illustrates why an argument that is expensive for each prime separately can be unnecessary for [a single lower bound](vanishing.md).
