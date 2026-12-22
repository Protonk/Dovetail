# One number for all the readings

22 December 2026 · [Prediction](before.md) · [Proof of the old digits](../../notes/segments.md) · [New calculation](digits.txt) · [Program](../../experiments/through_digits.py)

Fix the [curve of conductor 53771](../../notes/row-input.md), sign $+1$, and the ordinary series at 5 with cyclotomic generator 6 on the trivial Teichmüller branch. Write $v(5)=1$, $v(0)=\infty$, $X=1+T$, and
$$
F(T)=T^2G(T),\qquad G(T)=a+bT+cT^2+\cdots.
$$
The two zeros at the origin are [arithmetic input](../../notes/layers.md#four-inputs). At first allow any integral series of this shape with $a,b\in5\mathbb Z_5$ and $c$ a unit. We will say when the reader gets reflection and when it gets the masses.

## Start with only two lower bounds

Give the reader $v(F(50)),v(F(-50))\ge9$. In $G$ these are congruences modulo 3125. Terms from degree three on have valuation at least six. Adding and subtracting gives
$$
a\equiv625c\pmod{3125},\qquad b\equiv0\pmod{125}.
$$
See [the integer proof](../../clients/ThreeFours.v). Thus $v(a)=4$. At depth $k=v(t)=1$ the unique leading term of $F(t)$ has degree four. For $k>2$ it has degree two. The respective answers are exactly $4$ and $2k+4$.

We can throw away the two floors and hand over just the exact answer 12 at 625. That alone excludes $a=0$, which would give at least 13. In fact it forces $v(a)=4$. The analogous answer 10 at 125 still admits $T^3(T-5)$. Neither use requires pretending the floors are sharp. In the broad class
$$
T^2\big((T-50)(T+50)+3125i+125j(T-50)\big)
$$
reads $9+v(i),9+v(i-4j)$ at the two old sites. The two arguments can be chosen independently. Reflection will remove this freedom.

## What no further digit can change

Put $H(u)=G(25u)/625$. Its coefficients are integral, tend to zero, and
$$
H(u)\equiv c(1+u^2)\pmod5,\qquad v(F(25u))=8+v(H(u))\quad (u\ \text{a unit}).
$$
The two root classes are $2,3\bmod5$. On either class the divided difference of $H$ is a unit, reducing to $c(u+w)$ at $u,w$. Hence distances are preserved. Modulo $5^j$ the $5^{j-1}$ inputs of each such class map injectively onto the equally numerous multiples of 5. Passing to compatible residues gives exactly one root per class. Within the class the excess above 8 is the valuation of distance to that root.

This already prices the entire experiment. With **uniform counting of units** modulo $5^j$, exactly two classes have reading at least $8+j$. The fraction is $1/(2\cdot5^{j-1})$ for every $j\ge1$. Half have reading 8. The later exact frequencies follow by subtraction at successive depths. No averaging over series, curves, roots or choices of the editor entered. One can read this as a Haar statement on units by taking the compatible finite counts.

## Return every old mass to the reader

Give the [old ordinary weights](../../notes/segments.md#what-the-precision-means) $w_j$ on exponents modulo $h=3125$, at denominator $5h$. Even allow exact weights. Give [reflection](../../notes/component.md#an-arithmetic-scalar)
$$
I(F)=X^\beta F(X^{-1}-1)=F,\qquad 6^\beta=\langle53771\rangle^{-1}.
$$
Here $\beta\equiv2601\bmod3125$. These conditions concern the **same** curve. For the next argument a completion means any integral formal series with these masses, this reflection and the two central vanishings. No claim is made that every completion is an elliptic curve.

To fold a series, evaluate $T$ at $X-1$ in the group ring with $X^h=1$. This converges because $(X-1)^h$ vanishes modulo 5 there. Powers $X^s$ for $s\in\mathbb Z_5$ then depend only on $s\bmod h$ by continuity. Thus folding records exactly the finite masses. Through degree four the coefficients of any completion agree modulo $h$ with those of
$$
P(T)=\sum_{j=0}^{h-1}w_jX^j .
$$
Indeed $\binom{s}{k}\bmod h$ for $k<5$ depends only on that residue. This applies to polynomials by grouping the powers of $X$ and to integral series by continuity. Consequently $P(0)=0$ by augmentation, $P'(0)/h$ is integral, and $(a,b,c)\equiv(625,1250,2401)\bmod h$. Every completion passes the two floors above.

Here is a family a reader can build from these data alone. Write $\Pi=(1+I)/2$ and
$$
 F_d=\Pi\left(P-\frac{P'(0)}h(X^h-1)+dT(X^h-1)\right)=F_0+dK,\qquad d\in\mathbb Z_5.
$$
The subtraction kills the linear term. Both corrections fold to zero. The old weights are invariant under $j\mapsto\beta-j$, so the average preserves them. It enforces reflection since $I^2=1$. The factor $1/2$ has no probabilistic meaning. In particular every $F_d$ is a completion. Directly,
$$
K=\tfrac12 T(X^h-1)(1+X^{\beta-1-h}).
$$
At $t=25u$ for a unit $u$, $v(K(t))=9$. Each fifth power of $1+t$ raises the valuation of its difference from 1 by one, by binomial expansion. In fact $K(25u)/5^9\equiv u^2\bmod25$. In $(X^h-1)/(ht)$ the term with $t^{j-1}$ for $j\ge2$ has valuation at least $2(j-1)-v(j)\ge2$. The other normalized factor is also 1 modulo 25.

## Recover every possible answer at the named sites

For $u\equiv2,3\bmod5$ set
$$
R(u)=-F_0(25u)/K(25u),\qquad \rho(u)=-u/(1+25u).
$$
This is integral. Both numerator and denominator have the same reflection multiplier, so $R(\rho(u))=R(u)$. The family reads
$$
\boxed{\quad v(F_d(25u))=9+v(d-R(u)).\quad}
$$
At **one** such site every answer from 9 through infinity is possible, even with the old masses fixed.

At **all** the sites together one common $d$ is necessary and sufficient. Here is the extra argument.

1. The series $F_{R(w)}$ has a root at $25w$. The divided difference calculation in its root class gives $9+v(R(u)-R(w))=8+v(u-w)$. Thus on each class $R$ gives a bijection from sites modulo $5^{j+1}$ to parameters modulo $5^j$, for every $j\ge0$. The bijections commute with reduction.
2. Any completion has a unique root $25w$ with $w\equiv2\bmod5$. Choose $d=R(w)$. Its other root on this annulus is $25\rho(w)$, as is the other root of $F_d$. On both classes valuations depend only on distance to the corresponding root. Elsewhere in $5\mathbb Z_5$ all the answers are already fixed, including infinity at zero. This proves agreement of the **entire valuation function**. The root in the first class proves uniqueness of $d$ for that function. It does not identify the power series.
3. Conversely $F_d$ realizes the function for every $d$. To read a new floor $9+j$ impose $d\equiv R(u)\bmod5^j$. To read equality also exclude its child modulo $5^{j+1}$. One can now use [Opus's ball calculation](../opus-03/README.md) with this single coordinate. A finite list of floors and finite equalities only needs a finite table. No unlimited precision is required to report a capped answer.

This gives two experiments with identical counts. Fix any completion and vary the site uniformly on **one** branch modulo $5^{j+1}$. Or fix a site there and draw $d$ uniformly modulo $5^j$. In each experiment exactly one of $5^j$ choices reaches $9+j$. The first assertion holds for *every* completion. The second requires a new choice of measure. Neither licenses redrawing $d$ between questions. For instance $R(3)=5$ and $R(22)=15$ modulo 25. Both sites can reach 11 separately. They cannot both do so in one file.

## How much uniformity do we need?

Fix a precision $9+j$ and any nonnegative site weights of positive total on the units modulo $5^{j+1}$. Choose them **before** learning $d$. The law of the reading capped at $9+j$ is the same for every completion **if and only if the total weight on each reflected pair in the two root classes is the same**.

Indeed for parameter $d$ the top answer occurs on exactly the two sites with $R(u)=d\bmod5^j$. They are exchanged by $\rho$. Since every parameter occurs, their total must be constant. Conversely each lower threshold $9+i$ collects the weights on the $5^{j-i}$ pairs in a single residue class modulo $5^i$. Equal pair totals suffice. The units outside the two branches always give 8 and can carry arbitrary weight.

One can even keep just one representative of each pair, switching branches as often as one likes. Give each retained site the former pair total. This preserves the law **for each fixed file**. At modulus 125 the two [rows of parameters](digits.txt) give 25 pairs. One of them is $\{3,97\}$. Moving weight from 3 to 97 is free. Moving it to 22 changes the chance of reaching 11 when $d=5\bmod25$. If earlier evidence restricts $d$ to one residue ball, only the pairs indexed by that ball must balance. Outside it the distance to every possible $d$ is fixed.

## What exactly does one more level buy?

Keep the original coordinate $R$. At **any** level $h'=5^L$ with $L\ge5$, give all exact masses there, compatible with at least one completion. The possible valuation parameters now form **one entire residue class modulo $5^{L-5}$**.

To see the restriction, two completions folding to those masses have coefficients of degree $i$ congruent at least to precision $L-v(i!)$. Indeed $i!\binom{s}{i}$ is an integral polynomial, so grouping powers by $s\bmod h'$ gives the congruence as above. Degrees zero and one cancel exactly. At $25u$ the difference therefore has valuation at least
$$
 L+\min_{i\ge2}\{2i-v(i!)\}=L+4.
$$
Here $i=2$ attains the minimum and $v(i!)\le i/4$. At a root in the first class of one completion, the other must read at least $L+4$. By the boxed formula the parameters agree modulo $5^{L-5}$.

For the reverse inclusion, take a proposed $d$ in that residue class. Choose $w$ on the first branch with $R(w)=d$. Any one available completion $J$ has $v(J(25w))\ge L+4$. Replace $h$ by $h'$ in $K$ above. The result $K_{h'}$ has valuation exactly $L+4$ there. Hence
$$
 J-\frac{J(25w)}{K_{h'}(25w)}K_{h'}
$$
is integral, still has every prescribed mass and both central zeros, respects reflection, and realizes the proposed root. It realizes the whole valuation function for $d$. This also explains why an exact zero at a named noncentral site has no finite certificate from these levels alone if it remains possible forever. Every finite stage still offers nonzero alternatives there. Conversely, at a site where the actual value is nonzero, the increasing precisions eventually certify its valuation.

This is a statement about **all formal completions**. It supplies no second modular form, and the choice of $J$ in the existence proof need not be hidden data. The construction of $F_0$ from the new masses with $h'$ in place of $h$ gives one such $J$.

## Where the pretense works

Using just the old masses choose $d$ modulo 5 so that $a/625\equiv11\bmod25$. The least representative is 4. This choice was made **after** seeing the new answers, to test the proposed substitution. In $F_4$ we have $H(u)\equiv u^2+11\bmod25$, whereas the actual reading gives $u^2+16$. The stand-in makes all five old floors sharp.

| $t$ | Old evidence | Stand-in | Actual at denominator $5^7$ | Actual at $5^8$ |
|---:|---:|---:|---:|---:|
| 50 | $\ge9$ | 9 | 9 | 9 |
| −50 | $\ge9$ | 9 | 9 | 9 |
| 175 | $\ge9$ | 9 | 9 | 9 |
| 75 | $\ge9$ | 9 | $\ge10$ | $\ge11$ |
| 550 | $\ge9$ | 9 | $\ge10$ | 10 |

The actual **valuation parameter** is $0\bmod5$ and then $5\bmod25$. This is relative to the displayed choice of $F_0,K$. It says nothing about equality of the actual series with $F_5$. At depth two the exact census is

| Unit modulus | $v=8$ | $v=9$ | $v=10$ | Unresolved unit classes |
|---:|---:|---:|---:|---|
| 5 | 2 | | | $2,3$ at least 9 |
| 25 | 10 | 8 | | $3,22$ at least 10 |
| 125 | 50 | 40 | 8 | $3,97$ at least 11 |

The stand-in gets every count right. To transport the readings one by one at a finite precision, translate the class $2\bmod5$ by the difference between the two root residues in that class. On $3\bmod5$ use the conjugate translation by $\rho$, and fix the other classes. This permutation commutes with reflection, preserves distances within each class and matches all capped readings. The successive translations are $0,5,80$ modulo $5,25,125$. **It costs new data to say which sites correspond.** For the count alone the existence proof suffices. [Rocq checks the abstract permutation step](../../Dovetail/Receipts.v#L268).

Simple negation gets the correspondence wrong. At $u=3$ the reflected class is 97 modulo 125. The negative class 122 has exact valuation 10. The coarser observations did not distinguish the two operations.

[Calculation, price of the extra digits and failed lifts](calculation.md) · [Other ways of using a bound](README.md)
