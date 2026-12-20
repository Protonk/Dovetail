# Do the formal interfaces require maximality?

19 December 2026, Pacific time. This is a source reading at commit [da599f2cecbc41da346df8a6f7af76ef37f27771](https://github.com/openai/math/tree/da599f2cecbc41da346df8a6f7af76ef37f27771/lean/OAI/NumberTheory). We did not build this release. The [reading room](../../teaching/reading.md) describes the checkout. File links below are relative to the pinned `lean/OAI/NumberTheory/RankCircuits/` except for `EllipticRank/Down/Test.lean`.

The answer for the input family is **no**. There is a distinction between constructing with given witnesses and retaining their names in the statement one returns.

## Start at the points

1. [`EC.Existence`](https://github.com/openai/math/blob/da599f2cecbc41da346df8a6f7af76ef37f27771/lean/OAI/NumberTheory/RankCircuits/EC/Atlas.lean#L215-L231) takes a nonsingular short integral equation, a natural number $r$ and an integer-linearly independent family indexed by `Fin r` on the rational curve. There is no spanning or saturation hypothesis. For $r>0$ the output matches the dimension, is untwisted and matches the trace off a finite set. It promises no identities of generators.
2. For this curve use $X=4x-1,\ Y=8y+4x$ as in the [height calculation](calculation.md). The invertible change takes the point at infinity to itself and preserves independence. [`Existence.positive`](https://github.com/openai/math/blob/da599f2cecbc41da346df8a6f7af76ef37f27771/lean/OAI/NumberTheory/RankCircuits/EC/Existence.lean#L22-L43) takes the additive combination map, proves injectivity and rationality, then uses [`Model.env`](https://github.com/openai/math/blob/da599f2cecbc41da346df8a6f7af76ef37f27771/lean/OAI/NumberTheory/RankCircuits/EC/BuildEnv.lean#L115-L129). The dependent $T$ cannot supply that injectivity. Each fixed $T_n$ can, by the [arithmetic argument](../../teaching/third.md). We have not instantiated this elliptic-curve type in our Lean project.
3. [`Model.prepare`](https://github.com/openai/math/blob/da599f2cecbc41da346df8a6f7af76ef37f27771/lean/OAI/NumberTheory/RankCircuits/EC/Prepare.lean#L39-L71) forms a positive common multiple $m$ and proves that the new point map is $x\mapsto a(mx)$ for the original injection $a$. It arranges the required lift and finite-place properties. This can shrink the subgroup while retaining all $r$ real directions. [`Geo.build_env`](https://github.com/openai/math/blob/da599f2cecbc41da346df8a6f7af76ef37f27771/lean/OAI/NumberTheory/RankCircuits/EC/BuildEnv.lean#L65-L108) uses the range as its seed and proves absence of seed torsion by injectivity. There is no assertion about being able to divide an arbitrary rational point inside the seed.
4. [`Planted.vector`](https://github.com/openai/math/blob/da599f2cecbc41da346df8a6f7af76ef37f27771/lean/OAI/NumberTheory/RankCircuits/EC/SeedHeight.lean#L186-L191) applies a Euclidean representation to the quadratic form on **these coordinates** using Northcott finiteness and injectivity. In [`Base.dense`](https://github.com/openai/math/blob/da599f2cecbc41da346df8a6f7af76ef37f27771/lean/OAI/NumberTheory/RankCircuits/EC/Atlas.lean#L61-L94) the quantifier is $\forall v\in\mathbb R^r,\ \exists P$ in the seed with $\|\mathrm{vec}(P)-v\|\le C$. One constant belongs to this environment. This is a covering bound in the chosen dimension. It says neither that the subgroup is topologically dense nor that one constant works for every input tuple. The [gap between parallel planes](../../teaching/three-labels.md#a-precise-cost-of-keeping-these-generators) explains the second distinction.

## Where the labels have to work together

[`Freeze.exists_lift` and `seedLabel`](https://github.com/openai/math/blob/da599f2cecbc41da346df8a6f7af76ef37f27771/lean/OAI/NumberTheory/RankCircuits/Freeze/Label.lean#L34-L61) approximate each scaled coordinate vector by a seed point and divide at the common level. There is a choice of lift. The contract is a distance bound. No nearest-integer rule or tie convention is required.

For a scaling parameter $R$, level $d$ and integer vector $v$, write $y(v)$ for the corresponding combination of labels. [`seedLabel_dist` and `seedLabel_height`](https://github.com/openai/math/blob/da599f2cecbc41da346df8a6f7af76ef37f27771/lean/OAI/NumberTheory/RankCircuits/Freeze/Label.lean#L70-L110) give, in the source's own height normalization,

$$
\|\mathrm{vec}(d\,y(v))-Rv\|\le rC\|v\|,\qquad
\left|h(d\,y(v))-R^2\|v\|^2\right|\le 3rCR\|v\|^2
\quad(R\ge rC).
$$

For the second inequality multiply the bound for the difference of the two lengths by their sum, at most $3R\|v\|$. The labels have already been chosen when $v$ is supplied. The estimate is relative and uniform over nonzero $v$. [`labels_height`](https://github.com/openai/math/blob/da599f2cecbc41da346df8a6f7af76ef37f27771/lean/OAI/NumberTheory/RankCircuits/Freeze/Label.lean#L128-L142) changes resolution and normalizes. Our [finite control](../../teaching/rounding.md) keeps the same order of quantifiers and uses a directly computed error matrix. It neither reproduces the internal scales nor requires equality of numerical height conventions.

## One direction or all combinations?

Start at [`labels_height` and `labels_height_single`](https://github.com/openai/math/blob/da599f2cecbc41da346df8a6f7af76ef37f27771/lean/OAI/NumberTheory/RankCircuits/Freeze/Label.lean#L128-L152). The first estimate is on a combination with internal integer coefficients. The second sets all but one coefficient to zero. [`watch_mark_ticket`](https://github.com/openai/math/blob/da599f2cecbc41da346df8a6f7af76ef37f27771/lean/OAI/NumberTheory/RankCircuits/Freeze/Watch.lean#L105-L111) takes just the upper bound in that second estimate for each index. No mixed entry is read at this call.

Now follow the first estimate instead. [`Kiwi.gram`](https://github.com/openai/math/blob/da599f2cecbc41da346df8a6f7af76ef37f27771/lean/OAI/NumberTheory/RankCircuits/MW/Breeze/Kiwi.lean#L74-L97) applies it to a standard integer vector $a$. The resulting [`Palette.gram` field](https://github.com/openai/math/blob/da599f2cecbc41da346df8a6f7af76ef37f27771/lean/OAI/NumberTheory/RankCircuits/MW/Palette/Basic.lean#L23-L30) promises, for **every** such vector,

$$
\operatorname{st} q\left(\sum_i a_i y_i\right)=\rho\sum_i a_i^2.
$$

Here $q$ is the scaled quadratic form of this construction. The displayed equality only records a standard part. It could not by itself give back the relative estimate for arbitrary internal coefficients. [`Palette.scale` and `charge`](https://github.com/openai/math/blob/da599f2cecbc41da346df8a6f7af76ef37f27771/lean/OAI/NumberTheory/RankCircuits/MW/Palette/Ink.lean#L105-L134) clear an allowed denominator and apply the field to the resulting integer vector.

[`Order.r_st` and `t_st`](https://github.com/openai/math/blob/da599f2cecbc41da346df8a6f7af76ef37f27771/lean/OAI/NumberTheory/RankCircuits/MW/Palette/Orders.lean#L105-L111) place the two uses side by side. For a list of allowed vectors $z_i$ the first asks for the charge at $z_i$, the second at $z_i-z_j$. The list itself may already contain combinations. Take signed axes to see what extra information a difference can require.

### When is a row total enough?

[`Order.center`](https://github.com/openai/math/blob/da599f2cecbc41da346df8a6f7af76ef37f27771/lean/OAI/NumberTheory/RankCircuits/MW/Palette/Orders.lean#L146-L170) pairs each index with its mirror of equal weight. The parallelogram identity eliminates the mixed term in the sum over that pair. But [`Order.Paired`](https://github.com/openai/math/blob/da599f2cecbc41da346df8a6f7af76ef37f27771/lean/OAI/NumberTheory/RankCircuits/MW/Palette/Orders.lean#L56-L63) also uses the individual entries multiplied by squared distances between flags. [`pair_st`](https://github.com/openai/math/blob/da599f2cecbc41da346df8a6f7af76ef37f27771/lean/OAI/NumberTheory/RankCircuits/MW/Palette/Orders.lean#L124-L127) is used [inside the double sum](https://github.com/openai/math/blob/da599f2cecbc41da346df8a6f7af76ef37f27771/lean/OAI/NumberTheory/RankCircuits/MW/Palette/Fill.lean#L38-L60) before taking the standard part of the total. In `Actual` the term is subtracted.

Try the four directions $u,-u,v,-v$ in that order, all weights one. Give $u,v$ unit length and inner product $t$. The following finite test varies the Gram matrix in the price formula. At $t=0$ it uses the prescribed Euclidean masses. For $t\ne0$ we are asking what would be lost by checking only the totals. We make no assertion that the perturbed data satisfy the hypotheses for an `Order`.

$$
D(t)=
\begin{pmatrix}
0&4&2-2t&2+2t\\
4&0&2+2t&2-2t\\
2-2t&2+2t&0&4\\
2+2t&2-2t&4&0
\end{pmatrix}.
$$

Every row sums to eight. Write $p_{ij}$ for the squared distances between the four positions used to price the entries. In the ordered sum $S(t)=\sum_{ij}D_{ij}(t)p_{ij}/4$ each unordered pair occurs twice. Hence

$$
S(t)-S(0)=t(p_{14}+p_{23}-p_{13}-p_{24}).
$$

For a nonzero $t$, we may forget this angle **exactly when the two indicated sums of squared distances agree**. With positions $x,y,z,w$ on a line the difference factors as $2t(x-y)(z-w)$. In particular at $1,-1,1,-1$ the price is 24 for perpendicular directions and $97/4$ for $t=1/32$. Put the first two positions at the same place and the price becomes independent of $t$.

For positions in Euclidean space the multiplier of $t$ is twice the dot product of the two directed edges. In [the manuscript's four-point comparison](../../teaching/rectangles.md#what-the-midpoint-buys-on-page-192) the same expression saturates its upper bound. The multiplier can be determined even though the cost of a single diagonal remains unknown.

[`GramTests.contrast`](../../Dovetail/GramTests.lean) and [`onLine`](../../clients/Client/GramTests.lean) clear the factor of two in the unordered sum. [`paired`](../../experiments/shared_heights.py) evaluates all sixteen entries directly. Run `python3 -B experiments/shared_heights.py --compare`. This is a second way to ask [who needs the angle](../../teaching/orthogonality.md). We have not identified the formal double sum with a particular trace in §7.6.2.

## Start at the zero

If the order at one is $a$, locally $L(1+x)=x^a g(1+x)$ with $g(1)\ne0$. Then

$$
x\,\Re\frac{L'(1+x)}{L(1+x)}
=a+x\,\Re\frac{g'(1+x)}{g(1+x)}\longrightarrow a
\qquad(x\downarrow0).
$$

So an eventual strict lower bound of $5/2$ suffices. [`HW.Radial`](https://github.com/openai/math/blob/da599f2cecbc41da346df8a6f7af76ef37f27771/lean/OAI/NumberTheory/RankCircuits/Arithmetic.lean#L58-L65) requests the estimate for every natural $r$ at most the point rank and every real $c<r$. [`estimate_iff`](https://github.com/openai/math/blob/da599f2cecbc41da346df8a6f7af76ef37f27771/lean/OAI/NumberTheory/RankCircuits/Analytic/HW/Radial.lean#L64-L97) identifies the relation to order. [`radial_iff_separate` and `Radial.rankBound`](https://github.com/openai/math/blob/da599f2cecbc41da346df8a6f7af76ef37f27771/lean/OAI/NumberTheory/RankCircuits/Analytic/HW/Radial.lean#L99-L131) allow separate continuations for different $r$, transfer the estimates and, in a contradiction argument, use $a+1$. We can ask for $r=3$ solely from a lower bound of three.

Follow [`arithmetic_of_window`](https://github.com/openai/math/blob/da599f2cecbc41da346df8a6f7af76ef37f27771/lean/OAI/NumberTheory/RankCircuits/Analytic/HW.lean#L16-L49). For $r$ and the lower bound, [`exists_env`](https://github.com/openai/math/blob/da599f2cecbc41da346df8a6f7af76ef37f27771/lean/OAI/NumberTheory/RankCircuits/Analytic/HW/Model.lean#L83-L100) passes to a short equation and uses `Module.le_rank_iff` to obtain **some** independent family. This is where the route from an abstract rank inequality may change our witnesses. To work with the particular triple start at the earlier `Existence.positive` instead.

The analytic step needs tests on a cofinite set of primes within a prescribed cofinite set. [`CellLong`](https://github.com/openai/math/blob/da599f2cecbc41da346df8a6f7af76ef37f27771/lean/OAI/NumberTheory/RankCircuits/Window/Cell/Tests.lean#L113-L144) asks for each $c<r$ for a bound $c'\ge c$ and exponent before the large scale and the allowed palettes. The tracks in `LayoutBound` precede all finite lists of positions, masses and signs. [`CellTests.radial`](https://github.com/openai/math/blob/da599f2cecbc41da346df8a6f7af76ef37f27771/lean/OAI/NumberTheory/RankCircuits/Window/End/Large.lean#L91-L106) and [`continued_scores`](https://github.com/openai/math/blob/da599f2cecbc41da346df8a6f7af76ef37f27771/lean/OAI/NumberTheory/RankCircuits/Analytic/HW/Continue.lean#L110-L126) make the last transfer. [`Down.arithmetic`](https://github.com/openai/math/blob/da599f2cecbc41da346df8a6f7af76ef37f27771/lean/OAI/NumberTheory/EllipticRank/Down/Test.lean#L23-L43) plugs the environment theorem and the test construction into this argument with further inputs.

This locates a route from any specified dimension to the radial inequality. The statements of [Proposition 3.1 and Theorem 2.8](../../teaching/three-labels.md#one-value-of-the-penalty-suffices) are about a different score. We have not identified a declaration proving those exact printed statements for a prescribed subgroup. In particular the choice $\lambda=50$ belongs to our calculation with the printed inequalities.
