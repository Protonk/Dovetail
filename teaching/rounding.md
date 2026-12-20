# Must we decide between 31 and 32?

Keep the [third point](third.md) $Q_1=P_1+P_2+2P_4$. We want three integer combinations $A_1,A_2,A_3$ of $P_1,P_2,Q_1$. At scale $R$ the aim is

$$
\left|\frac{h_\Theta(xA_1+yA_2+zA_3)}{R^2}-(x^2+y^2+z^2)\right|
\le\delta(x^2+y^2+z^2)
$$

for **all** integers $x,y,z$, with $\delta<1$. Here $h_\Theta$ is the [canonical height](../reports/third-direction/calculation.md) used as squared length. In particular no nonzero combination has height zero. Measuring the three lengths individually would let us put $A_3=A_1$ whenever the first length was good. Try $(1,0,-1)$.

By homogeneity this also tests rational vectors, and by continuity all real vectors. Casazza, Fickus, Tremain and Weber call the normalized family an [$\varepsilon$-Riesz basic sequence](https://arxiv.org/pdf/math/0510024v2#page=16) [CFTW@16] with $\varepsilon=\delta$. The tolerance applies to **squared lengths**. Only their definition is needed.

## A choice we can leave open

At scale 64 the first two rows of coefficients round to $(59,0,0)$ and $(3,55,0)$. The last row is $(-14,-8,\,?)$. After six doublings the [first calculation](../reports/third-direction/labels.txt) left both 31 and 32 in the interval test for the nearest integer. Here are the bounds we got by actually using each one.

| Third row in $P_1,P_2,Q_1$ | Upper bound on $\delta$ |
|---|---:|
| $(-14,-8,31)$ | 0.047361 |
| $(-14,-8,32)$ | 0.042687 |

These are upper bounds on the error, so the table alone does not rank the true errors. If we owe a relative error below 5%, we can supply either triple right now. If we owe the nearest integer, the table leaves us owing an answer.

This is the freedom in the [formal label construction](../reports/third-direction/source.md#where-the-labels-have-to-work-together). It chooses points within a bound and then uses them in all combinations. One does not need a prescription for resolving every rounding choice.

## Six numbers suffice to check a proposed answer

Form the symmetric matrix $B=G(A_1,A_2,A_3)/R^2-I$. For an off-diagonal entry use

$$
|2 B_{ij}x_ix_j|\le |B_{ij}|(x_i^2+x_j^2).
$$

Add the terms. Each $x_i^2$ is charged at most the sum of the absolute values in row $i$. Thus the largest absolute row sum is a permissible $\delta$. This works for the two signs of the quadratic form and for every real vector too.

At $R=8$ the rows are $(7,0,0),(0,7,0),(-2,-1,4)$. In particular the third point is $2P_1+3P_2+8P_4$. Here are outward upper bounds for the absolute entries of $B$ in millionths.

$$
\begin{pmatrix}
87007&49632&32471\\
49632&30315&6232\\
32471&6232&34515
\end{pmatrix}.
$$

The first row costs 169110. No other row costs as much. [`GramError.upper`](../Dovetail/GramError.lean) proves the integer inequality. [`Client.GramError.eight`](../clients/Client/GramError.lean) spends these bounds. For each fixed vector one may first bound the quadratic form by choosing the integer endpoints in the adverse direction term by term. Repeat for its negative. The Python program keeps rational endpoints until after adding a row and saves one millionth.

## Where did the rows come from?

Let $u=P_1,v=P_2,w=P_4$ have Gram matrix with rows $(a,b,c),(b,d,e),(c,e,f)$. The projection of $w$ onto the first plane is $\alpha u+\beta v$, where

$$
\alpha=\frac{dc-be}{ad-b^2},\qquad
\beta=\frac{ae-bc}{ad-b^2}.
$$

Write $s=\|w-\alpha u-\beta v\|$. In the basis $(u,v,u+v+tw)$ for $t>0$, the three unit vectors from Gram–Schmidt have rows

$$
\frac{(1,0,0)}{\sqrt a},\qquad
\frac{(-b/a,1,0)}{\sqrt{d-b^2/a}},\qquad
\frac{(-\alpha-1/t,-\beta-1/t,1/t)}{s}.
$$

Here $t=2$. Enclose each square root by integer square tests in units of $10^{-12}$. Multiply each row by $R$. First accept an integer only when the entire interval lies strictly within a half of it. Then, wherever this fails, keep every integer whose closed half-unit interval intersects the enclosure. The Cartesian product can contain choices that cannot all arise together. Proving a bound for each member covers the actual rounding. No probabilities are attached to them.

| $R$ | Matrices retained | Largest of the error bounds |
|---:|---:|---:|
| 1 | 1 | 1 |
| 2 | 1 | 0.570405 |
| 4 | 2 | 0.424255 |
| 8 | 1 | 0.169109 |
| 16 | 2 | 0.108440 |
| 32 | 2 | 0.051618 |
| 64 | 2 | 0.047361 |

At scale one the third row is actually zero. The failure to certify $\delta<1$ there is genuine. All other rows of the table certify it. This finite statement on rational points is independent of the proposed rank result. It supplies no estimate on the heights of translated flags.

## Can we answer without another doubling?

The last entry at scale 64 is $32/s$. The original bound on $s^2$ went up to $1.037449$, beyond $(64/63)^2$. But $s^2$ is a **minimum**. Any one point of the plane can give us an upper bound.

Try the third row we have already seen at scale 32. It gives $9u+12v+32w$. Divide the vector by 32 in the real height space. We get

$$
1<s^2=\min_{x,y}h_\Theta(xu+yv+w)
\le \frac{h_\Theta(9u+12v+32w)}{32^2}
\le \frac{1056699089479563}{1024000000000000}
<\left(\frac{64}{63}\right)^2 .
$$

The old lower bound $1.022981$ already gives the first inequality. The new upper bound gives $31.5<32/s<32$. **The nearest integer is 32.** The experiment below rechecks both ends from the archived inputs. We leave the rounding questions at scales 4, 16 and 32 open here.

### Why the same six heights give more

Write $U,V,W,U_{12},U_{13},U_{23}$ for the heights of $u,v,w,u+v,u+w,v+w$. Polarization gives

$$
\begin{aligned}
h_\Theta(iu+jv+kw)={}&U i(i-j-k)+V j(j-i-k)+W k(k-i-j)\\
&+U_{12}ij+U_{13}ik+U_{23}jk .
\end{aligned}
$$

At $(9,12,32)$ the coefficient of $U$ is $81-108-288=-315$. We must choose one value for $U$ in all three terms. Maximizing them separately would use its upper endpoint once and its lower endpoint twice. This is the shared uncertainty in [Stolfi and de Figueiredo](https://tema.sbmac.org.br/tema/article/download/352/291/787#page=4) [STOLFI@4]. Here the dependence is exactly linear.

The [archived line](../reports/third-direction/first.txt) prints $a,b,c,d,e,f$ in units of $10^{-12}$. How can we get the sum heights back? [The calculation](../experiments/gram_height.py) rounded the individual heights outward first. It then formed $b_-$ by rounding $(U_{12,-}-U_+-V_+)/2$ down for printing. So $2b_-+U_++V_+$ is a lower bound on $U_{12}$. Use $2b_++U_-+V_-$ for the upper bound. Do the same for the other two pairs. This inversion depends on how those endpoints were made. Arbitrary valid bounds on a pairing would give us no such permission.

Each recovered interval contains its input. Their product therefore contains the six actual heights. For a fixed choice of rows, both matrices

$$
\tfrac{3}{80}I+B,\qquad \tfrac{3}{80}I-B
$$

are affine in those six inputs. Check the three leading principal minors of each matrix at all $2^6$ corners. They are positive. Every matrix in the box is a convex combination of corner matrices, hence positive definite too. This is [Hladík's vertex test](https://arxiv.org/pdf/1704.05782v2#page=6) [HLADIK@6], Theorem 7. There is no measure on the corners. The same test on the form $h_\Theta(iu+jv+kw)-k^2$ gives the strict lower bound on $s^2$ at its minimizer with $k=1$.

We chose $3/80$ after seeing the first bounds. **All four triples at scales 32 and 64 pass.** For each of the four, all three mixed entries have certified nonzero signs. Every pair misses exact orthogonality. The estimates cover every combination.

### What would have gone wrong?

Allow the six entries of $B$ to range separately within the [old entry bounds](../experiments/three_labels.py), keeping symmetry. [Rohn's criterion](https://epubs.siam.org/doi/10.1137/S0895479891219216) [ROHN], in the form given in [Hladík, Theorems 1–2](https://arxiv.org/pdf/1704.05782v2#page=2) [HLADIK@2], tests this larger set. For each of the two matrix inequalities, fix the signs of the test vector. Choose the lower endpoint of a matrix entry if the corresponding coordinates have the same sign, the upper if opposite. This minimizes the quadratic form for those signs. Reversing all three signs changes nothing. Four matrices per inequality suffice.

For 31, take the plus inequality, all lower entries and $(1,1,5)$. With the printed intervals the value is

$$
-\frac{8810208657169}{4096000000000000}.
$$

It stays negative even before rounding the pairings for print. Rohn's test has found a real failure in the larger set. Those entries cannot all come from one choice of the six heights. For 32 even the larger set passes. We used Rohn’s abstract for the attribution and Hladík’s text for the theorem.

In [Kahan and Coonen's discussion of diagnostics](https://www.arithmazium.org/classroom/lib/Kahan_Coonen_The_Near_Orthogonality_of_Syntax_Semantics_and_Dignostics.pdf#page=2) [KCOONEN@2] the question is who takes responsibility for what. We can now return three answers separately. Choose either triple for the tolerance. Choose 32 for nearest rounding. Report that neither triple is orthogonal. [Which of these answers will the manuscript use?](orthogonality.md)

~~~sh
python3 -B experiments/three_labels.py
python3 -B experiments/shared_heights.py
python3 -B experiments/shared_heights.py --compare
lake build Client.GramError Client.GramTests
~~~

[First inputs](../reports/third-direction/second-inputs.md) · [every matrix](../reports/third-direction/candidates.txt) · [follow-up inputs](../reports/third-direction/joint-inputs.md) · [all signs](../reports/third-direction/joint-first.txt) · [exact calculation](../experiments/shared_heights.py) · [six evaluations in Lean](../Dovetail/GramTests.lean)
