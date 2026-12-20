# Must we decide between 31 and 32?

Keep the [third point](third.md) $Q_1=P_1+P_2+2P_4$. We want three integer combinations $A_1,A_2,A_3$ of $P_1,P_2,Q_1$. At scale $R$ the aim is

$$
\left|\frac{h_\Theta(xA_1+yA_2+zA_3)}{R^2}-(x^2+y^2+z^2)\right|
\le\delta(x^2+y^2+z^2)
$$

for **all** integers $x,y,z$, with $\delta<1$. Here $h_\Theta$ is the [canonical height](../reports/third-direction/calculation.md) used as squared length. In particular no nonzero combination has height zero. Measuring the three lengths individually would let us put $A_3=A_1$ whenever the first length was good. Try $(1,0,-1)$.

## A choice we can leave open

At scale 64 the first two rows of coefficients round to $(59,0,0)$ and $(3,55,0)$. The last row is $(-14,-8,\,?)$. Six doublings in the [height calculation](../reports/third-direction/calculation.md) leave both 31 and 32 possible as the nearest integer. Here are the bounds we can prove by actually using each one.

| Third row in $P_1,P_2,Q_1$ | Upper bound on $\delta$ |
|---|---:|
| $(-14,-8,31)$ | 0.047361 |
| $(-14,-8,32)$ | 0.042687 |

These are upper bounds on the error, so the table alone does not rank the true errors. If we owe a relative error below 5%, we can supply either triple right now. If we owe the nearest integer, we still owe an answer.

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

~~~sh
python3 -B experiments/three_labels.py
lake build Client.GramError
~~~

[Experiment](../experiments/three_labels.py) · [inputs](../reports/third-direction/second-inputs.md) · [first undecided entries](../reports/third-direction/labels.txt) · [every matrix](../reports/third-direction/candidates.txt) · [why the proof needs this](three-labels.md)
