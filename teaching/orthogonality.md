# Who needs the angle?

Suppose I give you three arrows of length one. You will pay the sum of their squared lengths. How much would you spend to find out whether the second and third are perpendicular?

Try three possible bills. Write $G_{ij}$ for the inner product of arrows $i$ and $j$. The first bill is $\operatorname{tr}G=3$. The other two are

$$
3+G_{23},\qquad 3-G_{23}.
$$

Now even the **order** of the bills can tell you something. The plus bill is cheaper than the minus bill precisely when that inner product is negative.

Suppose you know only that $-1/32\le G_{23}\le1/32$. You can promise that the bills differ by at most $1/16$. You cannot say which costs less or even whether there is a difference. All three outcomes are possible with unit arrows. Fix the second arrow at $(1,0)$ and take the third to be $(t,\sqrt{1-t^2})$ anywhere in the permitted range of $t$.

Try this on our [two choices of the last coefficient](rounding.md). Take the three arrows to be the three points in the real height space divided by 64. Their lengths need only be close to one, so replace 3 in each bill by their actual trace. Subtract the minus bill from the plus bill.

| Last coefficient | Enclosure of $10^6 G_{23}$ | Enclosure of $10^6$ times the difference |
|---:|---:|---:|
| 31 | $[-3282,-619]$ | $[-6564,-1238]$ |
| 32 | $[1265,4025]$ | $[2530,8050]$ |

~~~sh
python3 -B experiments/shared_heights.py --compare
~~~

Both choices pass the same error test on **every** combination. Changing the last coefficient reverses which bill is cheaper. Even after we know that 32 is nearest, 31 remains a useful witness.

[Björck and Paige](https://epubs.siam.org/doi/10.1137/0613015) [BJPAIGE] study loss of orthogonality in modified Gram–Schmidt. Here the integer rows have been fixed and all subsequent bounds use exact arithmetic. More precision in evaluating a fixed pair cannot turn either interval into a zero. [Horst Simon](https://www.sciencedirect.com/science/article/pii/0024379584900259) [SIMON] justifies a weaker requirement, semiorthogonality, for symmetric Lanczos. We borrow his question. **What is the weakest promise the next computation can use?** We consulted the abstracts for these two comparisons. Neither algorithm supplies our tolerance.

## Give the instruction first

I will take one of the two triples. You must tell me how to add and subtract its points **before** I tell you which triple I took. Can you keep the height of the result within the sum of the three heights?

On Stein's curve put $u=P_1,v=P_2,w=P_4$. The [two triples](rounding.md#a-choice-we-can-leave-open) are

$$
A_1=59u,\qquad A_2=3u+55v,\qquad
A_3=-14u-8v+j(u+v+2w),\quad j=31,32.
$$

Reversing every sign preserves the height. Start with a plus. For each row subtract the budget, keeping the same scale as in the two bills.

$$
\Delta(\sigma)=
\frac{h_\Theta(\sigma_1 A_1+\sigma_2 A_2+\sigma_3 A_3)-
      \sum_i h_\Theta(A_i)}{64^2}.
$$

| Signs | $10^6\Delta$ at 31 | $10^6\Delta$ at 32 |
|:---:|---:|---:|
| $+++$ | $[-19377,-3360]$ | $[4346,20753]$ |
| $++-$ | $[12914,20832]$ | $[-11141,-2948]$ |
| $+-+$ | $[-12548,-5595]$ | $[-7065,-7]$ |
| $+--$ | $[-743,7876]$ | $[-6332,2394]$ |

Cover the last two rows. You can promise me there is an affordable instruction whichever triple I take. You cannot give it to me yet.

Uncover the third row. **Subtract the second point.** I get $73u-32v+62w$ or $74u-31v+64w$. One instruction works for both. The fourth row remains undecided in both columns.

### Where did the seven come from?

At 32 the third row has excess $2(-G_{12}+G_{13}-G_{23})$. If we bound each mixed entry separately and add, rounding outward just once at the end, the upper bound in millionths is **positive 4668**. Where did we spend the difference?

Try just one of the [six heights](rounding.md#why-the-same-six-heights-give-more), $U_{13}=h_\Theta(u+w)$. In the three terms, before dividing by $64^2$, its coefficients are

$$
0,\qquad 59\cdot64=3776,\qquad -3\cdot64=-192.
$$

So we want the upper endpoint for $3584\,U_{13}$. Taking the upper endpoint for 3776 copies and the lower for the 192 we subtract would add 192 times the width of its interval.

Collect all six coefficients in the same way.

| $j$ | $U$ | $V$ | $W$ | $U_{12}$ | $U_{13}$ | $U_{23}$ |
|---:|---:|---:|---:|---:|---:|---:|
| 31 | 970 | 3772 | $-62$ | $-2892$ | 3472 | $-3410$ |
| 32 | 969 | 3771 | $-64$ | $-2891$ | 3584 | $-3520$ |

Both rows ask for the **same six endpoints**. Take the high ends for $U,V,U_{13}$, the low ends for the other three. Work in units of $10^{-12}$ before dividing by $64^2$. At 32 the largest numerator is $-30\,789\,620\,120$. Divide by $64^2\cdot10^6$ to get $-7.516997\ldots$ millionths. Let just those 192 copies use the other endpoint. The upper numerator becomes

$$
-30\,789\,620\,120+192\cdot1\,953\,125\,002
=344\,210\,380\,264.
$$

Try [one height at a time](../reports/third-direction/sign-split.txt). Splitting **any one** of the five heights that occur with opposing signs loses this certificate. The sixth occurs only once. Each split enlarges the set we test. It gives us no new point on the curve.

~~~sh
python3 -B experiments/sign_rows.py
python3 -B experiments/sign_rows.py --split
lake build Client.SignRows
~~~

[Inputs](../reports/third-direction/sign-inputs.md) · [First calculation](../reports/third-direction/sign-first.txt) · [Exact endpoint proof](../clients/Client/SignRows.lean)

Now add down one column of the four **exact** excesses. Every mixed term occurs twice with each sign. The total is zero. So even before doing the arithmetic we knew some row would work in each column. [Give the table a fourth point. How many rows do we need then?](sign-rows.md)

## What can we leave out on page 128?

Use the [December rank manuscript](reading.md). The printed and PDF page numbers agree. We follow the argument from points towards vanishing. The statements about heights of flags below are conditional on that manuscript.

On [OAIRANK@7] the introductory calculation adds $r$ squared lengths $t^2$ to get $rt^2$. Giving it the same arrow $r$ times would yield the same number. The independence must have been obtained somewhere else.

On [OAIRANK@36] equation (3.5) already supplies much more. For each fixed standard $a>0$, the height Gram matrix of the chosen labels divided by $h_*$ differs from $I$ entrywise by $o(n^{-a})$. [Rounding in a fixed lattice](three-labels.md#a-precise-cost-of-keeping-these-generators) explains how this can happen without any finite set of labels being exactly orthogonal.

In §4.1 [OAIRANK@118] the shifts $z_i=(M/c)y_i$ inherit that estimate. Each step separately satisfies

$$
\frac{\eta}{n}\widehat h(jz_i)=(j/B)^2(1+o(1)).
$$

In §4.4 [OAIRANK@128] multiply the factors. The proof adds the individual upper bounds on their heights and clears a common denominator. This gives the numerator bound $r(j/B)^2/\eta$ in the manuscript's residue calculation. **Erase the mixed entries from this addition and the bound survives.** The denominator and Fourier estimates are still needed. In Definition 5.19 [OAIRANK@337] the column form can already be arbitrary. Look at the shift chosen for one marker. The height estimate there explicitly calls for a diagonal entry of the labels’ Gram matrix.

## Whose mixed entries are they?

A flag here is a nested family of spaces of sections. Chapter 7 asks how its height changes when points are inserted in several columns. There are two different quadratic forms to keep track of.

First take one insertion direction and distribute it among the columns with weights $l_i$. In the proof of Corollary 7.32 [OAIRANK@476] the resulting energy $J(l)$ is quadratic. The proof knows its values on the axes. They agree with $v l^\top C l$, where $v>0$ and $C$ is a positive definite symmetric matrix of column weights.

Suppose the excess in the $(i,j)$ entry is $d$. The proof has **upper bounds** on the energy for $e_i+e_j$ and $e_i-e_j$. After subtracting the known diagonals these read

$$
2d\le 0,\qquad -2d\le 0.
$$

An upper bound on the sum alone would let any negative $d$ through. [Both bounds](../clients/Client/GramTests.lean) force $d=0$. This identifies the energy on single-direction insertions. The argument on that page still has to combine directions. It uses convexity to control the additional mixed terms.

Now insert our several actual shifts. Put their Euclidean coordinates in the columns of $P$ and write $G=P^\top P$. Corollary 7.32 [OAIRANK@452] gives the quadratic cost under its calibration hypotheses,

$$
v\operatorname{tr}(PCP^\top)=v\operatorname{tr}(CG).
$$

The manuscript eliminates the linear term separately using boundedness in $v$. The energy argument identified how $C$ weights the columns. It has said nothing yet about the angles **between the columns of $P$**.

At the end of §7.6.2 [OAIRANK@481] take a constant insertion index $k$ with $k/B_s$ bounded. Write $z$ for the standard part of that ratio, its value after discarding infinitesimals. The manuscript uses

$$
G_{ij}=\operatorname{st}\!\left(\frac{\eta_v}{n}
  \langle kz_i,kz_j\rangle_{\widehat h}\right)=z^2\delta_{ij}
$$

to replace the bill by $vz^2\operatorname{tr}C$. **This is the first calculation I found on this route where erasing the mixed entries of the chosen shifts would leave a gap.**

There is an earlier problem of the same shape. [The rectangle on page 192](rectangles.md) compares changes in log variances. The two diagonal squares there can add to the right total while the marked diagonal still has the wrong cost. The directions in that calculation and the chosen point shifts here are different mathematical inputs.

For a single specified $C$ the exact condition for this replacement is just

$$
\operatorname{tr}\big(C(G-z^2I)\big)=0.
$$

For $C=cI$ this asks only for $\operatorname{tr}G=rz^2$. Requiring the equality **simultaneously for every** positive definite $C$ forces $G=z^2I$. To see why, vary a single diagonal weight from 1 to 2. Subtract the answer at $I$ to recover that diagonal entry. Then use

$$
C_\pm=I\pm(e_i e_j^\top+e_j e_i^\top)/2 .
$$

These weights are allowed. Their two affected eigenvalues are $1/2$ and $3/2$. Subtract the two answers to recover $2G_{ij}$ after dividing by $v$. These are exactly the bills we tried at the start. When $z=0$, zero trace already forces every column to vanish.

There is also a useful **approximate** answer. Suppose the squared length in every direction differs from its target by at most a fraction $\delta$. Diagonalize $C$ and use the bound on each unit eigenvector. Weighting by the positive eigenvalues gives

$$
\left|v\operatorname{tr}(CG)-vz^2\operatorname{tr}C\right|
\le\delta\,vz^2\operatorname{tr}C.
$$

This holds for every $C$ chosen **after** we have handed over the points. That is what the [Riesz bound](rounding.md) buys us. Our two triples, normalized to $z^2=1$, both give this guarantee with $\delta=3/80$ even though they disagree about which bill is cheaper.

## Can we just keep the trace at a scalar center?

Turn the page. Definition 7.47 [OAIRANK@482] starts at $C=cI$. It looks as if we could have put the angles aside. But a competitor can change the matrix.

Here is a test of that step. The envelope is the least cost after including a penalty for moving away from the center. On the low frequency interval the manuscript reduces it to a finite-dimensional minimization when the unshifted height vanishes. On the thin interval the identification is at the boundary as the unshifted height tends to zero. We are going to change the Gram matrix in that minimization. No claim that such a change comes from another family of flags is needed.

Take $z\ne0$. Fix $v,c,\lambda>0$ and put $A=G/z^2$, $b=vc z^2$. Change $v$ to $ve^x$ and $C$ to $c e^H$, where $H$ is any real symmetric matrix. The distance penalty in Corollary 7.32 gives the objective

$$
F_A(x,H)=b e^x\operatorname{tr}(A e^H)
            +\frac{\lambda}{2}x^2+\frac{\lambda}{4}\operatorname{tr}(H^2).
$$

The penalty grows without bound at infinity and the first term is nonnegative, so there is a minimum. For $A=I$, replacing all eigenvalues of $H$ by their mean lowers or preserves both the exponential sum and the sum of squares. This leaves two scalar variables, $x$ and the common eigenvalue $t$. The minimum is the manuscript's

$$
L(rb)=\min_{x,t}\left(rb e^{x+t}+\frac{\lambda}{2}x^2+\frac{\lambda r}{4}t^2\right).
$$

For any $A$ with the relative error guarantee above, $\delta<1$, bounding the first term for every competitor and then taking minima gives

$$
L((1-\delta)rb)\le \min F_A\le L((1+\delta)rb).
$$

This applies even when the trace is slightly wrong. To isolate the effect of the angles, give the competitor an **exact** trace from here on.

Keep a minimizing $x_*, H_*=t_*I$ for that case. Write $q=b e^{x_*+t_*}$. Differentiation in the two scalar variables gives

$$
\lambda x_*=-r q,\qquad \lambda t_*=-2q.
$$

Now take $A=I+T$ with $\operatorname{tr}T=0$. We have kept the trace exactly right. At the old minimizer we still pay $L(rb)$. Try one motion away from it.

$$
\left.\frac{d}{du}F_A(x_*,t_*I-uT)\right|_{u=0}
=-q\operatorname{tr}(T^2).
$$

The penalty has zero derivative along this motion because $T$ has trace zero. The bill goes down for **every** nonzero symmetric $T$. At fixed trace the scalar answer is exact if and only if $A=I$.

For a hand example put $T_{23}=T_{32}=1/32$ and zero elsewhere. Every individual length is exactly right. The squared-length error on a vector $(x,y,z')$ is $2yz'/32$, bounded in magnitude by $(y^2+z'^2)/32$. This passes even the $3/80$ test. The derivative is $-q/512$. The [integer calculation](../clients/Client/GramTests.lean) also shows which single sum detects the error.

## What is the price of being nearly right?

For the same trace and $A$ positive semidefinite, we have the following bound, derived here. Write $\|T\|_F^2=\operatorname{tr}(T^2)$ for the sum of squares of the entries.

$$
0\le L(rb)-\min F_A\le \frac{q^2}{\lambda}\|T\|_F^2 .
$$

To prove it, write a competitor as $(x_*+u,t_* I+D)$. Diagonalizing $D$ gives $e^{uI+D}\succeq I+uI+D$ by the scalar exponential inequality. The difference is positive semidefinite, so taking the trace against $A$ preserves the inequality. On expanding the penalty, the two derivative identities cancel all linear terms except $q\operatorname{tr}(TD)$. Thus

$$
F_A-L(rb)\ \ge\
\frac{\lambda}{2}u^2+
\frac{\lambda}{4}\left\|D+\frac{2q}{\lambda}T\right\|_F^2
-\frac{q^2}{\lambda}\|T\|_F^2 .
$$

The old minimizer gives the other side. This proves the bound without requiring $A$ and $D$ to commute. For our rounded triples we have only bounded the trace error. The two-sided bound using $\delta$ applies to them directly.

Read it at two places in the manuscript.

* **Small shifts.** The derivative identities imply $q\le b$. The eigenvalues of $A$ are nonnegative and sum to $r$, so $\|T\|_F^2=\operatorname{tr}(A^2)-r\le r^2-r$. The loss is at most $(r^2-r)(vc)^2 z^4/\lambda$. For the scalar minimum itself, setting $x=t=0$ gives the upper bound $rb$. Using $e^{x+t}\ge1+x+t$ and completing the squares gives the lower bound $rb-(r^2/2+r)b^2/\lambda$ as on [OAIRANK@488]. Thus at fixed $r,\lambda$ and bounded $vc$ the quadratic term $rvc z^2$ is unchanged, uniformly even over singular $A$ of trace $r$. Three copies of a single unit arrow give eigenvalues $3,0,0$. They pass this particular test. Our bound concerns the minimization for a constant insertion. Transferring a table of insertions to a mean is a separate step on that page.
* **The boundary on the thin interval.** On [OAIRANK@484] the manuscript takes $z=\theta=a/b'$ and $v=(b')^2/a$ for a prescribed first column $(a,b')$, $a>0$ and $b'\ne0$. Hence $vz^2=a$. Even making $z$ small this way leaves $vc z^2=ca$ fixed. The small-shift argument buys us nothing here. The [next calculation](three-labels.md#how-does-three-become-a-lower-bound) uses the actual scalar minimum.

The distinction matters for the third point. Even a repeated arrow can give us the right first term. The competitor can see that we repeated it.

## What should we ask the person supplying three points?

For a fixed triple, ask for the three squared lengths and the squared lengths of the three pairwise sums. They must all refer to the **same** triple. Suppose each of the six differs from its target for $z^2 I$ by at most $\eta$ in absolute value. The targets are $z^2$ on the axes and $2z^2$ on the sums. Polarization bounds each mixed entry by $3\eta/2$. The largest absolute row sum of the error is at most $4\eta$. Consequently

$$
\left|a^\top(G-z^2I)a\right|\le 4\eta\|a\|^2
\quad\text{for every real }a .
$$

[`GramTests.recover` and `GramTests.six`](../Dovetail/GramTests.lean) prove the reconstruction and the bound for integers after clearing denominators. The [row-sum proof](rounding.md#six-numbers-suffice-to-check-a-proposed-answer) works over the reals. With exact readings, deleting the last sum hides our $1/32$ example. In fact five fixed squared-length readings can never identify an arbitrary positive definite ternary form. They give at most five linear equations on six entries. A small multiple of any nonzero symmetric matrix in their common kernel can be added to $I$ while preserving positive definiteness.

Thus six readings with errors tending to zero suffice for the limiting Gram identity here. To recover the rates of (3.5) ask for those rates on the six readings. A fixed tolerance of $3/80$ proves neither limiting assertion.

The [external Lean declarations](../reports/third-direction/source.md#one-direction-or-all-combinations) lead to a different test of the same question. Take the four signed directions $u,-u,v,-v$ with both lengths one. Make a table of squared distances. Every row adds to eight, whatever angle we choose. In [the calculation using individual pairs](../reports/third-direction/source.md#when-is-a-row-total-enough) the very same $1/32$ changes a weighted sum from $24$ to $97/4$. What permits us to forget the angle there is an equality between **two sums of distances squared**.

~~~sh
lake build Client.GramTests
python3 -B -m unittest discover -s experiments -p test_shared_heights.py
./scripts/read OAIRANK 481
./scripts/read OAIRANK 484
~~~

The claims about the minimum are real-variable arguments in this chapter. The Lean and Python checks cover the stated algebra and finite examples. The identification with flag heights and the passage to the derivative remain [external obligations](three-labels.md#one-value-of-the-penalty-suffices).
