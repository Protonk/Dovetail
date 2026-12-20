# How many copies does it take to straighten a parallelogram?

Go back to the [four-unit walk followed by a turn](forget-an-angle.md). Keep the four vertices of its parallelogram. Name them in pairs, left edge first.

![The parallelogram at a 60 degree turn has left edge from X1 to X2, right edge from X3 to X4, and diagonals from X1 to X4 and X2 to X3.](turns.svg)

Ask for the two diagonal squares, in order. Here are two replies.

| Turn | $d_{14}^2$ | $d_{23}^2$ | Sum | Difference |
|---|---:|---:|---:|---:|
| 60° | 37 | 13 | 50 | 24 |
| 90° | 25 | 25 | 50 | 0 |

In §4.6.2.7 of the [rank manuscript](reading.md) the authors vary two sets of log variances on a grid [OAIRANK@190]–[OAIRANK@191]. The **inputs** form a rectangle. The four **outputs** are points of a metric space. We can subtract squared distances. The metric gives us no subtraction of points. How much of the rectangle survives?

## Which angle did we measure?

Put $d_{ij}=d(X_i,X_j)$. In the drawing $X_1=0,\ X_2=v,\ X_3=u,\ X_4=u+v$. Subtract the diagonal squares.

$$
d_{14}^2-d_{23}^2=\|u+v\|^2-\|u-v\|^2=4\langle u,v\rangle .
$$

The difference drops from 24 to zero as the slant disappears.

Now keep the sum of the diagonal squares and subtract the two horizontal squares. In **both** rows we get

$$
Q=d_{14}^2+d_{23}^2-d_{13}^2-d_{24}^2=50-16-16=18.
$$

Which two edges did we just compare? For any four points in Euclidean space, expanding the squares gives

$$
Q=2\langle X_2-X_1,X_4-X_3\rangle .
$$

When both edges have positive length, $Q=0$ says they are perpendicular. A collapsed edge gives zero without an angle. In the drawing both edges are $v$. Their inner product stays at nine even when $u$ and $v$ become perpendicular.

## What the midpoint buys on page 192

Now use just the distances, taken to be exact for this calculation.

* Let $V_1=d_{12}$ and $V_2=d_{34}$ be the vertical lengths. Both horizontal distances $d_{13}$ and $d_{24}$ are $L$.
* Let $M,N$ be the midpoints of the vertical sides. The substantial extra input is $d(M,N)=L$. The manuscript derives this on the mesh using the same horizontal comparison after the midpoint update.
* Use the CAT(0) midpoint inequality. For the midpoint $m$ of $x,y$ and any $p$ it says
  $$
  d(p,m)^2\le \tfrac12\big(d(p,x)^2+d(p,y)^2\big)-\tfrac14d(x,y)^2.
  $$

First bound $d(M,N)^2$ using $N$ as midpoint. Bound the two resulting distances to $M$ using $M$ as midpoint. After multiplication by four,

$$
4L^2\le 2L^2+d_{14}^2+d_{23}^2-V_1^2-V_2^2.
$$

So $V_1^2+V_2^2\le Q$. Four-point Cauchy–Schwarz gives the last inequality in

$$
V_1^2+V_2^2\le Q\le 2V_1V_2.
$$

Subtract to get $(V_1-V_2)^2\le0$. The lengths agree and $Q=2V_1^2$. **Try the 60° row.** Its midpoints are $v/2$ and $u+v/2$, four units apart. It passes the same test as the 90° row.

Remove the midpoint condition. In the plane take $X_1=(0,0)$, $X_2=(0,3)$, $X_3=(4,0)$ and $X_4=(0,7)$. Both horizontal distances are four. The vertical lengths are $3$ and $\sqrt{65}$. The midpoints are only $\sqrt8$ apart. No contradiction.

In the [four signed directions](../reports/third-direction/source.md#when-is-a-row-total-enough), changing the inner product of the two unit directions from zero to $t$ changes the weighted sum by $tQ$. At $t=1/32$ the change is $18/32$ in either drawing. [`Client.Diagonals.rectangle`](../clients/Client/Diagonals.lean) uses [`Diagonals.vertical`](../Dovetail/Diagonals.lean) to check the formula after clearing denominators.

### Where four-point Cauchy–Schwarz comes from

[Berg and Nikolaev](https://experts.illinois.edu/en/publications/quasilinearization-and-curvature-of-aleksandrov-spaces/) [BERGN] study how to compare directions at different base points by distances. We consulted their abstract. Here is a derivation of the estimate needed on [OAIRANK@192].

In a geodesic CAT(0) space the sum of the squared diagonals is at most the sum of the four squared sides. One quick proof applies the midpoint inequality to the midpoint of one diagonal from both ends of the other. Then use $(a+b)^2\le2(a^2+b^2)$ and the triangle inequality on that other diagonal. In our ordering this gives $Q\le V_1^2+V_2^2$.

Write $Q$ as a function of two ordered edges. Splitting either edge into successive pieces makes the intermediate squared distances cancel in the sum. Split the first edge into $m$ equal lengths and the second into $n$, along geodesics. Apply the last bound to each of the $mn$ pairs of pieces. We obtain

$$
Q\le (n/m)V_1^2+(m/n)V_2^2.
$$

For nonzero lengths let $m/n$ approach $V_1/V_2$. Reversing one edge changes the sign of $Q$. This proves $|Q|\le2V_1V_2$. If one length is zero the formula gives $Q=0$ directly. This ordinary metric proof has no assertion about the cost of subdivisions in the manuscript's internal scales.

## The job still outstanding

The same page uses the agreement of vertical lengths to help remove a dependence on the starting position. The authors permute fresh readings while fixing the auxiliary input they call the spectator. They extend the comparison from the grid, then adjust a translation using a spare coordinate. We take those steps as external. Only then do we write $F(x)$ for the squared displacement associated with a parameter difference $x$.

For disjoint blocks of coordinates define

$$
\begin{aligned}
g(x,y)&=F(x)+F(y)-\tfrac12(F(x+y)+F(x-y)),\\
B(x,y)&=F(x+y)-F(x)-F(y).
\end{aligned}
$$

Read the two rows again. Put $F(x)=16$, $F(y)=9$ and take $F(x+y),F(x-y)$ from the two diagonal columns in order. Then

$$
g=25-\tfrac12(d_{14}^2+d_{23}^2)=9-Q/2=0,\qquad B=d_{14}^2-25.
$$

So $B=37-25=12$ in the first row and $B=25-25=0$ in the second.

A block's support consists of its nonzero coordinates. For disjoint supports the manuscript first obtains $g=0$ for a single horizontal coordinate and extends it by splitting supports [OAIRANK@192]. What more would force $B$ to be small?

### Four comparisons replace a sign calculation

The proof expands a function of three signs, using evenness and the mean over each sign [OAIRANK@192]–[OAIRANK@193]. The following is an alternative local calculation. It lets us see how much precision one addition costs.

For an even $F$ and three mutually disjoint blocks, put

$$
E=B(x+y,z)-B(x,z)-B(y,z).
$$

We want $E=0$. First price $x+y$ and $x-y$ against the same $z$. Adding and expanding gives

$$
B(x+y,z)+B(x-y,z)
=2B(x,z)+2g(x,y)-2g(x+z,y).
$$

Swap $x,y$ and add the equations. By evenness $B(x-y,z)+B(y-x,z)=-2g(x-y,z)$. Dividing by two gives

$$
E=2g(x,y)+g(x-y,z)-g(x+z,y)-g(y+z,x).
$$

That is all we need from the signs at this step. When the four gaps vanish, the mixed term adds over disjoint blocks. Symmetry of $B$ gives additivity in the other argument. If all four gaps are between zero and $\epsilon$, we have $-2\epsilon\le E\le3\epsilon$. With only absolute errors at most $\epsilon$, use $5\epsilon$ instead. [`Diagonals.balance` and `additiveError`](../Dovetail/Diagonals.lean) give the identity and the one-sided calculation using twice the gaps.

This calculation requires values at the indicated **combined** blocks, including their differences. We used no distribution over the signs. The argument leaves intact the manuscript's use of product laws to realize the comparisons. The [origin experiment](origins.md) concerns a different use of signs.

### When does a mixed term have to be small?

Make $n$ disjoint copies $x_i$ of $x$ and $n$ copies $y_j$ of $y$, all $2n$ supports disjoint. Set $U=\sum x_i$, $V=\sum y_j$. Here are the three separate promises behind the count.

1. We can add the mixed terms over every partial sum we need.
2. Permutations preserve the costs, so **every** $B(x_i,y_j)$ equals the original $B(x,y)$.
3. On the needed vectors $0\le F(w)\le K|\operatorname{supp} w|$ with the **same** $K$.

The first two give $B(U,V)=n^2 B(x,y)$. The third bounds each of $F(U+V)$ and $F(U)+F(V)$ between zero and $Kn s$, where $s$ is the combined size of the original supports. Hence

$$
|B(x,y)|\le Ks/n.
$$

With the one-sided approximate gaps above and exact permutation symmetry, first join the $n$ copies on one side, then the $n$ copies in each of the $n$ resulting terms. This uses $(n-1)+n(n-1)=n^2-1$ joins. If every join has the four required bounds, [telescoping](../Dovetail/Diagonals.lean) gives

$$
|B(x,y)|\le Ks/n+3(1-1/n^2)\epsilon .
$$

Increasing $n$ does not cure a fixed error floor. A fresh error bound valid only for the initial pairs does not even allow the telescoping.

Can we dispense with the permutation argument? Before using symmetry the same proof bounds only

$$
\left|\frac{1}{n^2}\sum_{i,j}B(x_i,y_j)\right|.
$$

To bound the original pair it would suffice to bound its distance from this particular mean. If that distance is at most $\delta$, add $\delta$ to the preceding bound. Equality of all entries is one way to pay nothing. The next example shows why we owe some comparison. The mean here counts the $n^2$ actual entries once each.

The manuscript takes $n=\lceil H\rceil$ and uses a polynomial in $W$ for the growth factor [OAIRANK@193]. Its scale separation makes the result negligible at $m_0$ for $m_0$-moderate supports. This requires the common internal representatives, available coordinates and uniform errors there. It does not assert exact orthogonality for a finite collection of shifts on our curve.

## A failure at 33

Here $n$ counts copies of each block. We chose the budget three to test the same inner product $1/32$ used in the four-point example. The threshold below belongs to this finite experiment.

Make $2n$ slots with $|x_i|\le1$. Try to keep the cost at most three times the number of occupied slots. Take

$$
F_\rho(x)=(1-\rho)\sum_i x_i^2+\rho\left(\sum_i x_i\right)^2,
\qquad 0\le\rho\le1 .
$$

Every axis costs one. Every pair of distinct axes has $B=2\rho$. For $k$ occupied slots the cost is at most $k(1+(k-1)\rho)$, attained by filling them with ones. All parallelogram gaps vanish.

* **Keep the angle.** With $\rho=1/32$, the worst cost per slot is $1+(2n-1)/32$. At $n=32$ it is $95/32$. At $n=33$ it is $97/32$. The budget breaks. We needed the actual worst vector to date that failure. The general estimate $|B|\le 6/n$ alone would still permit $1/16$ at 33.
* **Keep the budget.** Set $\rho=1/n$. Now the worst cost per slot is $3-1/n$. The mixed term of one pair, $2/n$, is never zero. The dependence on $1/n$ in the general estimate is genuine. Here the form changes with $n$.
* **Let each copy recognize its partner.** Replace the cost by $\sum_i x_i^2+2\rho\sum_{i=1}^n x_i x_{n+i}$, keeping $\rho=1/32$. The inequality $2|ab|\le a^2+b^2$ gives a cost per slot at most $33/32$. Each matched pair keeps $B=1/16$ forever. There are only $n$ such pairs among the $n^2$. The unrestricted permutation symmetry has gone.

At $n=1$ the first and last forms agree everywhere. **Try $n=2$.** Put $x_1,x_2,y_1,y_2$ on the four unit axes in that order. Keep $x_1$ and replace $y_1$ by $y_2$. Does $B$ change?

In the first form all four pairs contribute $1/16$. In the last only two do. We can still add the entries, but the sum is $1/8$ instead of $1/4$. In general the last form gives a mean of $1/(16n)$ while the first matched pair keeps the full $1/16$.

~~~sh
python3 -B experiments/angle_blocks.py
~~~

The first two families coincide at 32. [Compare their next rows](../reports/third-direction/copies-first.txt). These are finite quadratic forms, with no claim that they are realized by the manuscript's flags.

## What about one cheaper branch?

[Page 217](https://github.com/openai/math/blob/da599f2cecbc41da346df8a6f7af76ef37f27771/preprints/On-the-Birch-and-Swinnerton-Dyer-Conjecture-for-elliptic-curves-over-Q-December-19-2026/paper.pdf#page=217) [OAIRANK@217] uses another repeated shift. One more sign gives two possible diagonals. If $C(h)$ is the squared displacement after a history $h$ and $d$ is the cost of one copy, the quadrilateral comparison gives

$$
C(h,+)+C(h,-)\le 2(C(h)+d).
$$

The manuscript takes a mean. Its opposing lower bound holds for **every** terminal sign word. In a fixed finite tree this lets us proceed as follows.

Keep a cheaper child at each step, as in the [last step towards the origin](forget-an-angle.md#use-the-angle-then-lose-it). It costs at most $C(h)+d$. After $a$ steps some word costs at most $C(\varnothing)+ad$. Consequently any common terminal lower bound is at most this large. [`Diagonals.path`](../Dovetail/Diagonals.lean) uses [`Signs.run`](../Dovetail/Signs.lean) to exhibit the word for integer costs. [`terminal`](../clients/Client/Diagonals.lean) applies the lower bound. Over the reals existence follows by the same comparison. Exact comparisons on reals given by enclosures can remain unresolved.

For instance take initial cost zero and $d=s^2$, with $s\ge0$. Suppose every endpoint has displacement at least $\sqrt a D-R$ with $R\ge0$ independent of the word. The chosen endpoint has displacement at most $\sqrt a\,s$. Thus $D-s\le R/\sqrt a$ for $a>0$. This shows why one common bound on all endpoints matters.

Try two lists of prices, $(0,2)$ and $(2,0)$. Each has a child within a budget of one. Neither sign works for both lists. We still need the comparisons along the path we actually take.

If we want only a bound, we can [work back from the leaves](../reports/sol-16/README.md#can-we-finish-the-comparison-without-choosing). We can also change which comparisons we request. For four copies, [try just four rows](sign-rows.md). The [list of transports](../reports/third-direction/shift-lifts.md) still has to work together.

## Which right angle have we established?

In [Euclid's chord proof](forget-an-angle.md#a-construction-that-gets-rid-of-the-angle) we can draw a perpendicular whenever we please. Here the first four-point test tells us that two vertical edges have the same length. To recover the cost of a single diagonal, the proof also uses a whole family of possible enlargements of the experiment.

This is an earlier use of orthogonality in the manuscript than [the calculation on page 481](orthogonality.md#whose-mixed-entries-are-they). The directions on these pages are changes of variance parameters. On page 481 the entries come from heights of chosen point shifts. The shared algebra does not identify the two forms.

[Inputs](../reports/third-direction/angle-inputs.md) · [Exact finite models](../experiments/angle_blocks.py) · [Controls](../experiments/test_angle.py) · [Reading room](reading.md)

~~~sh
lake build Client.Diagonals
python3 -B -m unittest discover -s experiments -p test_angle.py
./scripts/read OAIRANK 192
./scripts/read OAIRANK 193
./scripts/read OAIRANK 217
~~~
