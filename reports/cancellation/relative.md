# Keep 47 or keep 113?

19 December 2026 · [Back to 233](README.md) · [The two covers](eight.md#two-rational-questions) · [Finite certificates](../../experiments/test_cancellation.py)

We have two classes left after using the points already in hand. They are represented by $\xi$ and $\epsilon\xi$. Both cancel at 233 and 31. At 19 the first cancels and the second does not. What further distinction would we lose by allowing the unit?

**Look at the same lift at 47 and 113.** On our twist $d=118081$, multiply the first reduction by 14 and the second by 30. Write $+$ for ordinate 15 and $-$ for ordinate $-15$ in the respective fields. The two possible pairings are

| Class | One lift | Its negative |
|---|---|---|
| $\xi$ | $(+,+)$ | $(-,-)$ |
| $\epsilon\xi$ | $(-,+)$ | $(+,-)$ |

The lifts exist unconditionally in the 4-Selmer group. Existence of the corresponding rational points is open. The two columns have no preferred order. **The pairing of the columns across places is fixed.** Reversing one local sign convention exchanges the names “equal” and “opposite”. It leaves the fact that the two rows give different pairings intact.

## How to compare the rows

Let $j$ be the [inclusion of labels](eight.md#sixteen-lifts-and-eight-classes) into the 4-Selmer group. Fix either signed lift $Z$ in the first row. We have $2Z=j(13)$ and $-Z=Z+j(13)$. The two lifts in the second row are exactly
$$
Z+j(2),\qquad Z+j(15).
$$
Indeed the three readings of the difference must be $0,0,1$ at 233, 31, 19. Exactly those two masks give that answer. They differ by 13, so the displayed lifts are negatives.

At 47 and 113 the twist groups have orders 56 and 120. Multiplication by one quarter of the respective order again defines a reading of a local class modulo quadruples. Use [the same row calculation](eight.md#the-three-readings).

| Prime | Nonzero point killed by two | Its two halves | Row mask | On 13 | On 2 | On 15 |
|---:|---|---|---:|---:|---:|---:|
| 47 | $(39,0)$ | $(42,\pm15)$ | 1 | 1 | 0 | 1 |
| 113 | $(70,0)$ | $(44,\pm15)$ | 15 | 1 | 1 | 0 |

A lift over 13 reads a half in each column. Adding the nonzero point killed by two negates that half. Hence matching the two rows **by keeping 47 fixed** requires $j(2)$. Matching them **by keeping 113 fixed** requires $j(15)$. Switching from $Z$ to $-Z$ negates the corresponding partners and preserves these two rules. No ordering of local residues is involved.

There is a useful check on the normalization. On **any** of the eight classes let $r=0$ for equal signs at 47 and 113, $r=1$ for opposite signs. Translating by $j(w)$ changes $r$ by the sum of the rows at these places. In mask addition $1+15=12+2$, the sum of the rows at 31 and 19. The readings on $\xi$ fix the constant, so
$$
r=c_{31}+c_{19}.
$$
In particular the relative sign reads 19 directly once 31 cancels. Before that normalization adding twice the known point of label 8 reverses the relative sign while leaving 19 alone. Cancellation at 233 alone permits both pairings.

What would make each matching a translation by a rational point on the twist? If the 4-Kummer class of a rational point belongs to $j(W)$, its image modulo doubles is zero. Write the point as $2N$. Its 4-Kummer class is $j$ of the label of $N$, and conversely any such $N$ works. Since we already have a rational $T$ of label 9,
$$
2=U+9,\qquad 15=V+9
$$
in mask addition. Thus **keeping 47 fixed is realizable by a rational translation exactly when $U$ is rational. Keeping 113 fixed is realizable exactly when $V$ is rational.** We mean a translation of the Selmer lifts by a rational Kummer class. This does not require either row to have a rational point.

These are the very labels of $X+T$ and $Y+T$ in the [separate tests at 2](proof.md). For a decomposition $Z=X+Y$ the two partners can be written $Z+2(X+T)$ and $Z+2(Y+T)$. The exchange $(X,Y)\mapsto(X+2T,Y-2T)$ reverses the order at 233 while preserving both partners, since $4T=0$ in the 4-Selmer group. Knowing which local half went to $U$ at 233 and being able to perform one of the two rational translations are different questions.

## Which row has equal signs?

To fix the first table we have to use the **same** choice of map from a two-cover to the quartic at both primes. Here are the details so that this is checkable without any rational point on that cover.

For $\delta=\xi\epsilon^c$, $c=0,1$, write $v$ in the power basis $1,\tau,\tau^2,\tau^3$ and use the [two quadrics](eight.md#two-rational-questions)
$$
\delta v^2=a-b\tau.
$$
The norm of $\delta$ is $d$. Choose the map
$$
t=a/b,\qquad z=N(v)/b^2,\qquad d z^2=F(t).
$$
This is the choice of one of the two maps in [Bruin–Stoll §3, p.4](https://arxiv.org/pdf/0803.2052#page=4) [TWOCOVER@4] with $y=dz$. The other choice negates $z$ **everywhere**. Local points can be found separately because a point on this same signed cover always maps into the specified local coset modulo quadruples.

The table gives residue certificates. The minor is the determinant of the derivatives of the $\tau^2,\tau^3$ coefficients with respect to $v_1,v_2$, taking $v_0=1$. Each minor is nonzero, so Hensel lifting gives an actual local point with these residues.

| $p$ | $c$ | $v$ | Minor | $(a,b)$ | $N(v)$ | $(t,z)$ | $D$ on $E^d$ | Reading |
|---:|---:|---|---:|---|---:|---|---|---|
| 47 | 0 | $(1,0,38,11)$ | 6 | $(32,31)$ | 1 | $(45,9)$ | $(25,33)$ | $(42,15)$ |
| 113 | 0 | $(1,1,46,108)$ | 107 | $(87,48)$ | 74 | $(23,89)$ | $(67,100)$ | $(44,15)$ |
| 47 | 1 | $(1,0,0,11)$ | 20 | $(44,39)$ | 19 | $(18,26)$ | $(30,27)$ | $(42,32)$ |
| 113 | 1 | $(1,0,88,107)$ | 72 | $(21,41)$ | 67 | $(108,84)$ | $(33,85)$ | $(44,15)$ |

To reproduce $D$, choose $s^2=d\bmod p$ and put
$$
u=(t^2+t-2+sz)/2,\qquad R=(1+u,tu-15).
$$
If $2R-(1,14)=(x,y)$ on the original equation, then
$$
D=(4dx,ds(8y+4x)).
$$
Changing $s$ exchanges the two residual points and reverses the sign in the change of coordinates, leaving $D$ unchanged. Changing $z$ alone negates $D$. The [replay](../../experiments/test_cancellation.py) checks both roots of $d$ and both global orientations. As a control, allowing a new choice of orientation at just one prime reverses the conclusion in either row.

We came to these two primes by asking which of the old rows distinguish 2 from 15 and have group order divisible by four. The common number 15 in the two pairs of ordinates is an exact feature of these coordinates. The rule for keeping a place fixed needs only the two halves at each place.
