# When does the third point count?

Try to tell these two triples apart on the curve $y^2+xy=x^3-x^2-79x+289$.

$$
\begin{aligned}
P_1&=(-10,7), &P_2&=(-9,19), &P_4&=(-7,25),\\
Q&=P_1+P_2, &Q_n&=Q+2^nP_4, &n&\ge0,\\
T&=(P_1,P_2,Q), &&T_n=(P_1,P_2,Q_n).
\end{aligned}
$$

Take $n=1$. The chord of slope 12 gives $Q=(176,-2415)$. Adding $2P_4$ gives

$$
Q_1=\left(\frac{10982}{31^2},-\frac{1002575}{31^3}\right).
$$

At 17 the two points reduce to $(6,16)$ and $(0,0)$. Ask if their difference is a double. Yes. A quadruple? Yes again. Keep asking at 17 and the answer will always be yes. **Over the rationals the second answer is no.**

~~~sh
python3 -B experiments/third_direction.py --pair 1 2
python3 -B experiments/third_direction.py --pair 1 2 --primes 17 31
~~~

## What did we let the reader see?

At depth $k$ the reader receives the ordered triple of classes modulo $2^k$ times the group. In a finite group it can simply make a set of all doubles, then double that set, and continue. The first two entries of the triples agree, so the only membership test is on $2^nP_4$.

| Prime | Size of the group | Order of $P_4$ | Order of $2P_4$ |
|---:|---:|---:|---:|
|5|10|5|5|
|11|18|18|9|
|13|20|10|5|
|17|24|6|3|
|47|56|7|7|
|227|218|218|109|
|31|36|36|18|

In a group of order three, doubling twice is the identity. This explains what happened at 17. At each of the first six primes $2P_4$ has odd order, so every power of two is invertible on its cyclic subgroup. For **every** $n\ge1$ all six readers agree with $T$ forever. All six still see different points if we let them read the points themselves. At each prime the order of $P_4$ has an odd divisor greater than one.

At 31, $Q_1$ reduces to the point at infinity. Every quadruple is killed by nine since the group has order 36. But $9(2P_4)=(12,25)$ there. Adding this prime catches $T_1$. It misses $T_2$ forever, because $4P_4$ has order nine. The [test](../experiments/test_third_direction.py) tries the good odd primes in order through 31.

Changing the finite list can only delay the same difficulty. Take $n$ at least the largest exponent of two in the orders of the reductions of $P_4$ on that list. Then each $2^nP_4$ has odd order.

### The global test

At 3 the group has order seven and reduction preserves rational 2-torsion. Thus doubling over $\mathbb Q$ has trivial kernel. Also $P_4$ has no rational half, as one sees by enumerating doubles at 17. Consequently

$$
Q_n\equiv Q\pmod{2^k E(\mathbb Q)}
\quad\Longleftrightarrow\quad k\le n.
$$

For $k\le n$ a witness is $2^{n-k}P_4$. For $k>n$ cancel $n$ doublings from a proposed witness to get a half of $P_4$. The reusable [Lean proof](../Dovetail/ThirdDirection.lean) calls these steps `reaches` and `depth`. [Doubling on a group of order two](../clients/Client/ThirdDirection.lean) shows what losing cancellation costs.

Fix any finite depth **first**. We can choose $n$ so that even the actual Kummer images of the two triples agree through that depth. The same rational witness works at every place. This concerns the images of the specified points, including their projections to lower levels. It says nothing about other lifts of those images. Fix the triples first and the global reader separates them at $n+1$.

## What does the height reader see?

Use the canonical height of the origin divisor as squared length. The plane spanned by $P_1,P_2$ in the real vector space of rational points modulo torsion has a particularly useful ruler. Let $s$ be the distance of $P_4$ from it.

The distance of $Q$ from this plane is zero. That of $Q_n$ is $2^n s$. Here is one way to compute it. Put $\Delta_{12}=\det G(P_1,P_2)$ and $\Delta=\det G(P_1,P_2,P_4)$ for the matrices of inner products. Subtract the first two vectors from the third. This preserves volume. Scaling the remaining vector by $2^n$ scales squared volume by $4^n$. Thus

$$
\det G(T)=0,\qquad \det G(T_n)=4^n\Delta,\qquad s^2=\frac{\Delta}{\Delta_{12}}.
$$

[`ThirdDirection.shift`](../Dovetail/ThirdDirection.lean) proves the polynomial identity for any multiplier. The [three readings at 17 and 5](vanishing.md#start-with-the-points) already establish independence of $P_1,P_2,P_4$. Alternatively, compute the heights. After six doublings our [interval calculation](../reports/third-direction/calculation.md) gives

$$
1.640391\le\Delta\le1.658063,\qquad
1.022981\le s^2\le1.037449.
$$

This is the first place to separate a third direction from a third name. As the global quotient reader takes longer to notice the difference, the squared volume **quadruples at each step**.

## Round one coordinate

[Equation (3.5) on p.36](three-labels.md) needs nearly orthonormal directions made from division points. Start with the unit normal obtained by removing from $Q_n$ its projection onto our plane and normalizing. It is the **same vector for every $n$**. In the basis $T_n$ its last coordinate is $1/(2^n s)$, since only the last vector sticks out of the plane.

Multiply all coordinates by $R$ and round to nearest integers. Will the last one round to zero? Use $R=2^{k-1}$ for this experiment. It rounds to zero precisely when

$$
4^k < 4^n s^2.
$$

An enclosure touching the boundary is left undecided. With $1<s^2<4$ this test answers yes exactly when $k\le n$. The height and quotient pictures coincide.

Hold $n=k=1$ fixed. We are asking whether $s^2>1$. Vary the number of doublings in the [height calculation](../reports/third-direction/calculation.md#what-has-been-certified). The point $Q_1$ stays fixed.

| Height doublings | Enclosure of $s^2$ |
|---:|---:|
| 3 | $[0.586638,1.538946]$ |
| 4 | $[0.916261,1.147991]$ |
| 5 | $[1.001378,1.059260]$ |
| 6 | $[1.022981,1.037449]$ |

The fifth doubling settles this cell and every other cell with $k=n$. Now move one column right without another doubling. The question becomes $s^2>4$.

![Six grids. Over Q the yes cells are k at most n. The six primes miss every difference from n equals one. Adding 31 catches that row. Rounding has eight uncertain cells after three doublings. After six it matches the global grid. Tripling the displacement adds one diagonal.](third.svg)

**Break the coincidence.** Use $Q+3\cdot 2^n P_4$. Multiplication by three is invertible in every quotient by $2^k$, preserving every agreement in the top row. The squared distance is nine times as large. Now $4<9s^2<16$, so the bottom right test answers yes through $k=n+1$. The last coordinate has disappeared at the first level that distinguishes the global classes.

Did we need six doublings for that panel? Multiply both endpoints of the **first** interval in the table by nine.

~~~sh
python3 -B experiments/third_direction.py --pair 1 1 --stage 3
python3 -B experiments/third_direction.py --pair 1 1 --stage 6
python3 -B experiments/third_direction.py --pair 1 2 --odd 3 --stage 3
~~~

To take an apparent agreement apart, run `cd experiments` and open Python.

~~~python
from third_direction import sheets, volume_sheet, same_point, local

global_q, six, rounded = sheets()
t, k = (six - global_q).pair(1, 1)   # row n, column k-1
print(t.points, k)
print(same_point(t, 17), local(t, k, 17), local(t, k, 31))
print(volume_sheet().rows[2])        # T_1, stages 0 through 6
~~~

The last line asks whether the volume is zero. The first three intervals cannot decide. The remaining four exclude zero. The dependent triple, in row zero, has a symbolic certificate at every stage.

Try [rounding all three vectors](rounding.md). The first test leaves one coordinate undecided between 31 and 32. Can we certify the estimate before deciding it? Can we then decide it from the very same six heights?

This experiment fixes a scale and varies the generators. The [argument in Chapters 3–7](three-labels.md) fixes the generators first. What permits that reversal, and how does one extra direction ever reach a complex derivative?
