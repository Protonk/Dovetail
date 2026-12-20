# How much of the signed cube do we use?

20 December 2026. [Rank manuscript](../../teaching/reading.md), commit `da599f2cecbc`, §4.7.2.2, pp.216–217 (PDF same). The question concerns the paragraph *Recovering equality by repeated shifts*. We follow one fixed node. The same calculation applies to an interpolant if it has the displacement and proximity bounds asserted there.

## Draw one of the quadrilaterals

Take the first comparison for four copies in [Can we keep just four rows?](../../teaching/sign-rows.md). Use $t$ for the list of log changes on one copy. A dot means zero change. Use the same live coordinates throughout.

| Parameter | Blocks of logarithms | Transported state |
|---|---|---|
| $0$ | $\cdot\ \cdot\ \cdot\ \cdot$ | $X_0$ |
| $u$ | $t\ t\ \cdot\ \cdot$ | $X_u$ |
| $u+v$ | $t\ t\ t\ t$ | $X_{u+v}$ |
| $v$ | $\cdot\ \cdot\ t\ t$ | $X_v$ |

Write $C(w)=d(X_0,X_w)^2$. The diagonal from $X_v$ to $X_u$ has relative logarithms $(t,t,-t,-t)$. What permits us to replace its squared length by $C(u-v)$? We need exactly that comparison to use a lower bound stated for a displacement from the original node.

* On [OAIRANK@198], Theorem 4.63(2) supplies a lift on a common list of indexed frames. Definition 4.66 [OAIRANK@205] specifies a permutation and integer matrices, with a root mean square error. Part (3) of the theorem has an additional exact column condition for certain requests. This diagonal comparison uses the transport in (2).
* On [OAIRANK@210]–211 the authors apply the size bounds and choose representatives jointly for the calculation. Their overlap argument lets an earlier value be used again. Example 4.76 explains why a long addition still has to pay for each error.
* On [OAIRANK@215]–216 the frame relation gives composition, and lifts of live rotations, including those in the kernel, fix the node at the required precision. Applying a common inverse transport reduces the pair to its relative logarithms. In the diagonal case these subtract coordinate by coordinate. This gives $d(X_v,X_u)^2=C(u-v)$ in the residue field of Definition 4.82. The same comparison on the four sides gives $C(u),C(v),C(u),C(v)$.

Thus the CAT(0) quadrilateral inequality on [OAIRANK@217] gives the hypothesis of [`SignRows.Checks`](../../Dovetail/SignRows.lean). We use agreement of the **costs** in the quotient. Independently chosen integer matrices need not multiply to the particular matrix chosen for their product.

## Write down the list before choosing lifts

Use $a=2^k$ disjoint copies. A plus denotes a whole copy of $t$, a minus a copy of $-t$. At each level partition the slots into consecutive blocks of length $2^j$. On each block enter all $2^j$ rows of its sign table, leaving every other slot zero. Each level asks for $a$ shifts. In addition to the origin this gives $a(k+1)$ labelled shifts. Each merger compares matching rows of its two halves, so there are $ak/2$ quadrilaterals. For four slots, the list is

~~~text
+...  .+..  ..+.  ...+
++..  +-..  ..++  ..+-
++++  ++--  +-+-  +--+
~~~

The [enumerator](../../experiments/sign_rows.py) keeps the two inputs and both outputs of every comparison. For example, the cost of $+-..$ enters as the second diagonal for the first pair and later as a side. The [test](../../experiments/test_sign_rows.py) checks that after removing the used inputs and adding the outputs the only remaining shifts are precisely the terminal rows.

There is a further reduction here. Copy permutations preserve the list of relative logarithms up to order. A permutation of determinant $-1$ can be corrected by a sign change on one live coordinate, preserving the diagonal parameter. Thus the live rotation invariance used on p.216 identifies the costs of all balanced rows of a given size. It also identifies all the one-copy costs.

For each doubling take just the all-plus word in each half. Starting with halves of length two, also take a balanced word in each half. The two [recurrences](../../teaching/sign-rows.md#what-if-the-copies-are-interchangeable) need $2k-1$ quadrilaterals for $k\ge1$. For each, request $u,v,u+v,u-v$ and keep the origin in common. The last request lets us compare the second diagonal to a transport from the origin. Repeated costs can be identified by the permutations above. The two terminal representatives can be the all-plus word and the word with one positive half and one negative half.

Take 16 copies. There are $2^{16}=65\,536$ possible sign words. The [recorded calculation](sign-first.txt) uses 16 terminal words, 80 nonzero block shifts in all and 32 quadrilaterals. With interchangeable copies we can do the four doublings in $1+2+2+2=7$ quadrilaterals.

## How many copies suffice?

Let $s$ be the node displacement of one copy, $D=D(t)$ the marker displacement, and $R$ a common bound on the sum of the distances from node to marker at both ends. Here $s$ denotes a length. In the manuscript the same letter also names a precision scale. The function giving the marker's squared length is additive on disjoint supports and even in each log change [OAIRANK@216]. Thus each terminal marker moves by $\sqrt a D$. The triangle inequality gives the common lower bound

$$
L=\max(0,\sqrt a D-R)^2
$$

on the squared node displacements. If the individual slot costs are at most $s^2$ and each comparison allows additive error $e\ge0$, the finite result gives

$$
L\le a s^2+\frac{a-1}{2}e,\qquad
D-s\le\frac{R}{\sqrt a}+\sqrt{\frac{a-1}{2a}e}.
$$

For the second inequality take square roots and use $\sqrt{x+y}\le\sqrt x+\sqrt y$. For instance, if each of the six squared distances in a quadrilateral differs from its designated reading by at most $\eta$, we may use $e=6\eta$. Any additional error replacing the single-copy costs must be allowed for in their upper bound too.

For a proposed positive gap $\gamma=D-s$ in the marker residue field, choose the least power of two at least $4(1+R/\gamma)^2$. Then $R/\sqrt a<\gamma/2$. Under the manuscript's hypotheses $R$ and $1/\gamma$ have subpower size. Rounding up to this power of two costs a factor less than two, so the number of slots and the total support are still subpower. The determinant-one condition survives because each signed block has log sum zero. The log entries stay bounded, and the disjoint supports fit among the live coordinates by the same size comparison as on p.217.

Apply the finite recurrences **to internal representatives** on the joint list. The displayed lists have subpower size, so they fit the index allowance for the signed construction. Definition 4.82 lets us discard uniform errors bounded by a negative standard power of $m_0$ even after multiplication by these counts. Such an error gives $\sqrt{e/2}<\gamma/2$ at the precision in question. This contradicts the proposed gap. The upper bound on p.216 supplies the other inequality.

This replaces the signed average in that paragraph, conditional on the manuscript's transport, uniformity and internal transfer assertions. The saving is in the list of requested shifts for this comparison. We keep the same live slots and the frame list of Theorem 4.63. Auxiliary inverses, rotations and common representatives are still needed. Whether one could acquire one lift at a time remains open here. The Lean proofs cover the finite inequalities. The argument about the marker residue field is a reading of the manuscript.
