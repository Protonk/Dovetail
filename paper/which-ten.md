# Which Ten?

*Simultaneous reduction of rational points on an elliptic curve and its quadratic twists*

Adam (<adam@adampunk.com>)

## Abstract

On the elliptic curve $y^2+xy=x^3-x^2-79x+289$, prescribe the reduction of a rational point modulo 5, 11 and 17. Which of the twenty points modulo 13 can occur? Exactly ten. A product of four local signs tells us which ten. We prove the restriction by reciprocity and construct a rational point for every permitted record without first determining the rank.

For a family of quadratic twists, we compare the observations available from rational points with those permitted by successive descents. We exhibit four local measurements for which the two lists eventually agree if and only if the 2-primary part of the Tate–Shafarevich group is finite.

How long can an impossible request survive? On the twist by 118081, descent through 8 already identifies which of the sixteen 2-Selmer classes come from rational points. Yet 2,048 classes in the 16-Selmer group still accommodate a request for the point at infinity modulo 5 and 19 and the point $(4,0)$ modulo 13. At 32 none do. Fifteen multiples of one rational point supply every surviving record.

Adding two more primes gives an impossible request that survives every power of two.

---

At 5 and 11 I want the point at infinity. At 13 I want $(5,10)$. At 17 may I have $(7,7)$? What if I ask for $(8,2)$ instead?

All four replies must belong to **one rational point** on Stein's curve
$$
E\colon y^2+xy=x^3-x^2-79x+289.
$$

No to the first question. Yes to the second. Changing the request at 17 exchanges the entire list of acceptable replies at 13.

Here are four rational points to work with, in a fixed order.
$$
P_1=(-10,7),\quad P_2=(-9,19),\quad P_3=(-8,23),\quad P_4=(-7,25).
$$
Put $R=P_3-3P_2$. Do the additions in the four small groups, writing $O$ for the point at infinity.

| Point | 5 | 11 | 13 | 17 |
|---|---|---|---|---|
| $R$ | $O$ | $(8,7)$ | $(1,11)$ | $(2,16)$ |
| $2R$ | $O$ | $O$ | $(6,8)$ | $O$ |

Start at $-5P_1-10P_3$. Its record is $(O,O,O,(7,7))$. Add $2R$. Only the reply at 13 changes. Step ten brings you back to $O$ at 13. Could I have been taking eleven steps at a time?[^replay]

[^replay]: If positions agree in the record exactly modulo ten, changing the integer step $k$ to $11k$ preserves every reply. For the same ruler $q(t)=a+bt+ct^2$ it multiplies $q(0)-2q(10k)+q(20k)$ by 121. [Proof](https://github.com/Protonk/Dovetail/blob/main/Dovetail/Connections.md#replay) · [Other End p.1](https://github.com/Protonk/Dovetail/blob/main/paper/start-at-the-other-end.md#start-at-the-other-end) · [How Deep? p.18](https://github.com/Protonk/Dovetail/blob/main/paper/how-deep.md#17-which-way-did-i-go)

Now start at $3P_1-7P_2+P_3-5P_4$. This gives the affirmative answer. Add $2R$ again.

| Step | With $(7,7)$ at 17 | With $(8,2)$ at 17 |
|---:|---|---|
| 0 | $O$ | $(5,10)$ |
| 1 | $(6,8)$ | $(5,11)$ |
| 2 | $(4,3)$ | $(9,5)$ |
| 3 | $(3,3)$ | $(12,12)$ |
| 4 | $(8,11)$ | $(0,9)$ |
| 5 | $(7,3)$ | $(1,1)$ |
| 6 | $(8,7)$ | $(1,11)$ |
| 7 | $(3,7)$ | $(0,4)$ |
| 8 | $(4,6)$ | $(12,2)$ |
| 9 | $(6,12)$ | $(9,12)$ |

Between them these two columns contain every point at 13. Why can no other rational point put even one entry from the second column into the first?

<!-- page -->

## How many directions are there?

We already have a rational point, $O$. [Wiles opens the Clay problem](https://www.claymath.org/wp-content/uploads/2022/05/birchswin.pdf#page=1) by distinguishing this question of existence from the question of how many more points there are. By Mordell's theorem, for any elliptic curve $C/\mathbb Q$,
$$
C(\mathbb Q)\simeq\mathbb Z^r\oplus F,\qquad F\text{ finite}.
$$
There are infinitely many points precisely when $r>0$. Can we read $r$ from experiments like the one on the first page?

At a good odd prime $p$, call two replies equivalent if their difference is twice a point of $C(\mathbb F_p)$. For a finite set $S$ of such primes keep the classes produced by **one and the same rational point** as it varies. Write
$$
R_S(C)=\operatorname{im}\left(C(\mathbb Q)/2C(\mathbb Q)
\longrightarrow\prod_{p\in S}C(\mathbb F_p)/2C(\mathbb F_p)\right).
$$
With $t_C=\dim_{\mathbb F_2} C(\mathbb Q)[2]$, the source has size $2^{r+t_C}$ since $|F/2F|=|F[2]|$. Each doubling of the image size witnesses one more direction modulo two. We prove after §7 that some finite $S$ sees them all.

**Try 17 first.** On our curve $E$, the group at 3 has order seven. Rational 2-torsion injects there, so $t_E=0$. At 17 the doubles are
$$
O,\ (1,2),\ (1,14),\ (2,16),\ (4,3),\ (4,10).
$$
At 17, $P_1$ reduces to $(7,7)$ and $P_2$ to $(8,2)$. Their classes $A,B$ are nonzero and distinct since their sum $(6,16)$ is also missing from the list. At 5, 11 and 13 write 0 for a double and 1 for the other class.

| Rational point | 17 | 5 | 11 | 13 |
|---|:---:|:---:|:---:|:---:|
| $P_1$ | $A$ | 0 | 0 | 0 |
| $P_2$ | $B$ | 1 | 0 | 0 |
| $U=3P_1+P_2+P_4$ | 0 | 1 | 1 | 0 |
| $V=2P_1+P_2+P_3$ | 0 | 0 | 1 | 1 |

Read from the left. At 17 the first two rows give four classes. Adding $U$ holds 17 fixed and changes 5. Adding $V$ holds both fixed and changes 11. Thus 17, then 5, then 11 give exactly $4,8,16$ classes, filling each product. In particular $r\ge4$.

We chose these sums so that “fixed” holds even for the points themselves. At 17 both sums give $O$. At 5, $V$ also gives $O$. In §11 we shall ask what survives between these two demands when we work modulo quadruples.

Adding 13 gives no further direction among these sums. Could another rational point give us one? This is the question behind the two lists of ten.

<!-- page -->

## What does the $L$-series count?

[Wiles, pp.1–2](https://www.claymath.org/wp-content/uploads/2022/05/birchswin.pdf#page=2) counts the affine solutions $N_p$ on a short equation. Our groups include $O$, so at a good prime of that equation
$$
a_p=p-N_p=p+1-\#C(\mathbb F_p).
$$
At 17, for example, $a_{17}=17-23=-6$. This count enters the Euler factor $(1-a_p p^{-s}+p^{1-2s})^{-1}$. Which classes at 17 occur together with a given class at 13 does not enter either factor separately.[^count_invert]

**The rank equality.** Form the product over $p\nmid 2\Delta_{\mathrm{cub}}$, where $\Delta_{\mathrm{cub}}$ is the discriminant of the short cubic. Continue it analytically from $\operatorname{Re}s>3/2$ and call the result $L_{\mathrm W}$. Put $\rho=\operatorname{ord}_{s=1}L_{\mathrm W}(C,s)$. The prize question asks whether for every elliptic curve over $\mathbb Q$
$$
L_{\mathrm W}(C,s)=c(s-1)^r+\cdots,\qquad c\ne0,
\qquad\text{or equivalently}\qquad \rho=r .
$$
OpenAI presents a proof in [Theorem 1.1 of its 19 December 2026 preprint](https://github.com/openai/math/blob/da599f2cecbc41da346df8a6f7af76ef37f27771/preprints/On-the-Birch-and-Swinnerton-Dyer-Conjecture-for-elliptic-curves-over-Q-December-19-2026/paper.pdf#page=1). The formula for $c$ after restoring the omitted factors is a further conjecture.

**Which function do we differentiate?** For our curve [Stein (1.4.1)](https://wstein.org/books/bsd/bsd.pdf#page=16), $Z=4x-1,\ Y=8y+4x$ give
$$
Y^2=Z^3-1267Z+17230,\qquad \Delta_{\mathrm{cub}}=2^{10}\cdot117223 .
$$
Both omitted primes are multiplicative, as we check in §2. Counting on the minimal model gives $a_2=-1$, $a_{117223}=1$. Write $L$ for the series with all finite factors. Then
$$
L_{\mathrm W}(E,s)=(1+2^{-s})(1-117223^{-s})L(E,s).
$$
The multiplier at 1 is $175833/117223$. With conductor $N=234446$ we also use
$$
g(z)=(2\pi/\sqrt N)^{-z}\Gamma(1+z)L(E,1+z).
$$
These changes preserve the order of vanishing. Later coefficients can change. In general every omitted local denominator at 1 is nonzero, being $\#C(\mathbb F_p)/p$ at good reduction, $1\pm1/p$ at multiplicative reduction or 1 at additive reduction.

**What follows from 17?** [The theorem on Wiles's p.4](https://www.claymath.org/wp-content/uploads/2022/05/birchswin.pdf#page=4) gives $r=\rho$ if $\rho=0$ or 1. The two classes $A,B$ and the count at 3 give $r\ge2$, excluding both cases. Hence $L(E,1)=L'(E,1)=0$. The next two rows increase the rank bound. This low-order theorem stops here.

Return now to 13. We can prove exactly which ten points occur, even if we know nothing about derivatives or upper bounds for the rank.

[^count_invert]: At a fixed good prime the trace determines the group order and conversely. Equal traces at two primes give orders differing by the difference of the primes. [Proof](https://github.com/Protonk/Dovetail/blob/main/Dovetail/Connections.md#count_invert) · [Other End p.6](https://github.com/Protonk/Dovetail/blob/main/paper/start-at-the-other-end.md#5-make-the-signal-from-the-curve) · [How Deep? p.35](https://github.com/Protonk/Dovetail/blob/main/paper/how-deep.md#34-can-i-leave-you-my-answer)

<!-- page -->

## 1. One sign at each prime

Use $X=4x$, $Y=8y+4x$. Then
$$
Y^2=h(X),\qquad h(X)=X^3-3X^2-1264X+18496.
$$
At each prime in $I=\{5,11,13,17\}$ select the indicated root $\theta_p$ of $h$ modulo $p$. Write $\chi_p$ for the quadratic character. Define
$$
s_p(O)=1,\qquad
s_p(x,y)=\begin{cases}
\chi_p(X-\theta_p)&\quad X\ne\theta_p,\\
\chi_p(h'(\theta_p))&\quad X=\theta_p.
\end{cases}
$$

| $p$ | Order | $\theta_p$ | $s_p(P_1),\ldots,s_p(P_4)$ | Kernel size |
|---:|---:|---:|:---:|---:|
| 5 | 10 | 1 | $+--+$ | 5 |
| 11 | 18 | 10 | $++--$ | 9 |
| 13 | 20 | 2 | $++-+$ | 10 |
| 17 | 24 | 12 | $+---$ | 12 |

These characters are homomorphisms. See [Cremona, §§2.1–2.2](https://johncremona.github.io/papers/filter.pdf#page=3), or check all pairs using the addition law. At the first three primes the kernel is the subgroup of doubles. At 17 there are four classes modulo doubles. Call the classes of $P_1,P_2$ respectively $A,B$. The character reads the coefficient of $B$. Indeed $4\cdot7-12=16$ is a square modulo 17 while $4\cdot8-12=3\bmod17$ is a nonsquare. Both points are non-doubles.

At 13 the opening request has $X=7$ and $X-\theta_{13}=5$, a nonsquare. With $O$ twice we therefore need a minus sign at 17. The following theorem makes that necessary and sufficient.

For the exceptional abscissa try $(7,3)$ at 13. We get $X=2$, so the ordinary difference would give zero. Use $h'(2)=10\bmod13$. Since $6^2\equiv10$, the sign is plus. In [`Dovetail.LocalSigns`](https://github.com/Protonk/Dovetail/blob/main/Dovetail/LocalSigns.lean), `product` records minus as true. Two minuses cancel.

**Theorem 1.** A record $(Q_p)_{p\in I}$ in the product of the four reduced groups is attained by one rational point of $E$ if and only if
$$
\prod_{p\in I}s_p(Q_p)=1.
$$
Exactly 43,200 of the 86,400 records occur. Every assignment at any three sites occurs and admits half the remaining group as completions.

**Theorem 2.** Fix any finite set of inspected primes. Prescribe one point at each of finitely many good odd primes, including $I$. A positive quadratic twist of $E$ has a rational point giving all these replies, while preserving the reduced equations and local isomorphism classes at every inspected prime. The twist can depend on the whole request. It can be chosen nontrivial, with sign $+1$ and analytic order at least two.

In our construction, if the four signs multiply to $-1$, at least one new bad prime must contribute a minus sign. We give the transfer formula in §6 and locate such a prime for the opening request.

<!-- page -->

## 2. A restriction on every rational point

The cubic and the valuation argument come from [manolosake, ArithmeticAndPadic234446.lean, lines 12–33](https://github.com/manolosake/open-math-agents/blob/f53463daf511392325c5a84f3338bfde8f5be1cc/research/bsd/ArithmeticAndPadic234446.lean#L12-L33). We give the details because the valuation at 2 and the choice of place at 17 matter.

On the original equation $\Delta=4\cdot117223$ and $c_4=3801$ is a unit at both bad primes. The model is minimal with multiplicative reduction at each, so the conductor is $N=234446$.

Let $K=\mathbb Q(t)$ with $f(t)=0$, where
$$
f(T)=T^3-T^2-64T+170,\qquad b=46-6t-t^2 .
$$
The cubic $f$ has no root modulo 3. Substitution gives $h(b)=0$, and $b$ is nonrational by the power basis. The two discriminants are
$$
\operatorname{disc}(f)=4\cdot117223,\qquad
\operatorname{disc}(h)=256\operatorname{disc}(f).
$$
The integer 117223 is prime by trial division. The only possible nontrivial index for $\mathbb Z[t]$ is two. It would give field discriminant $117223\equiv3\bmod4$, impossible for a number field. Thus $\mathcal O_K=\mathbb Z[t]$, and $\mathbb Z[b]$ has index 16.

**Even valuations.** For an affine rational point put $\alpha=X-b$. Its norm $h(X)=Y^2$ is nonzero. Every finite valuation of $\alpha$ is even.

* At a pole the leading term gives $2v_p(Y)=3v_p(X)$. Hence $v_p(X)$ is even. At every place above $p$, subtracting the integral element $b$ preserves the valuation of $X$.
* For integral $X$ at an odd prime, any divisor above $p$ must contain $b-X$. Since $b$ generates the local order, quotienting by $p,b-X$ leaves at most $\mathbb F_p$. Thus there is at most one such place and its residue degree is one, even at 117223.
* At 2, $f(T)\equiv T^2(T-1)$. The two primes have degree one and the residues of $b$ are 0 and 1. Again at most one can divide $\alpha$.

In the last two cases the valuation of the norm is the sum of the ideal valuations weighted by residue degrees. It is even, as required.

**The multiplier.** Take
$$
\beta=1-(2t+16)^2=-255-64t-4t^2
      = (5b^2+113b-5238)/2 .
$$
Its norm is $-5^3\cdot11\cdot13\cdot17$. The roots of $f$ lie in $(-8.7,-8.6),(2,3),(6,7)$ by endpoint signs. Hence $\beta$ is totally negative. Also $\beta\equiv1\bmod4\mathcal O_K$.

<!-- page -->

## 3. Exclusion and attainment

Which prime above 17 should enter? To cancel the first three signs we need $+1$ on $P_1$ and $-1$ on $P_2$. Since $A,B$ are a basis this fixes the character. Of the roots $0,8,12$ only 12 works. Look for $2t+c$ vanishing at the selected residues of $t$ in the table below. The least positive $c$ for 5 and 11 is 15, and for 13 and 17 it is 17. Try their product with a minus sign.
$$
\beta=-(2t+15)(2t+17),\qquad
\mathrm N(2t+15)=-5^3\cdot11,\quad \mathrm N(2t+17)=-13\cdot17.
$$
These norms are resultants with $f$. In each pair, substituting the root of the linear factor gives the unique prime above $p$ in its support. For instance $f\equiv T(T^2-T+1)\bmod 5$ and only $T=0$ works. The norm gives each exponent.

| $p$ | $t\bmod p$ | $b\bmod p$ | $v_{\mathfrak p}(\beta)$ |
|---:|---:|---:|---:|
| 5 | 0 | 1 | 3 |
| 11 | 9 | 10 | 1 |
| 13 | 11 | 2 | 1 |
| 17 | 0 | 12 | 1 |

The two factors belong together. On $P_2$ the signs at 5 and 11 multiply to $-1$, and so do the signs at 13 and 17. Neither pair alone gives a product identically $+1$. The leading minus sign in $\beta$ gives the congruence at 2. Either common sign works at the real places.

Apply the product formula $\prod_v(\alpha,\beta)_v=1$ for quadratic Hilbert symbols over $K$ [Shastri, §§5–8, Theorem 4](https://www.bprim.org/sites/default/files/rlmain.pdf#page=7).

* **Real places.** The factors multiply to $+1$ because $\beta$ is totally negative and $\operatorname{N}(\alpha)>0$. Two individual factors are negative for $P_1$.
* **Above 2.** The integral polynomial $z^2-z+(1-\beta)/4$ has unit discriminant $\beta$. It splits at $t=0$ modulo 2 and is irreducible at $t=1$. The quadratic algebra is split or unramified. In the latter case every unit is a norm, and a uniformizer squared is a norm. Even valuation suffices.
* **Odd places.** After removing squares from $\alpha$ we have a unit. Its symbol is trivial against a unit and is its residue character against an element of odd valuation. This follows by adjoining its square root, which gives a split or unramified algebra. The four places in the table remain.

At each of those four places the field is locally $\mathbb Q_p$. At an ordinary affine reduction the factor is $\chi_p(X-\theta_p)$. At the root write $h(X)=(X-b)h_1(X)$. The other factor is a unit reducing to $h'(\theta_p)$. Since $(X-b)h_1(X)=Y^2$, the unit part of $X-b$ has the same character as $h_1(X)$. At a pole $h(X)/X^3$ and $(X-b)/X$ both reduce to 1, so the unit part of $X-b$ is a square. The rational identity gives four plus signs directly. This proves exclusion.

<!-- page -->

## From signs back to points

The exclusion applies to every rational point. For attainment we need only the four sums from the first pages. Here are their reductions in the order in which we will set the replies.

| Point | 17 | 5 | 11 | 13 |
|---|---|---|---|---|
| $P_1$ | $(7,7)$ | $(0,2)$ | $(1,7)$ | $(3,7)$ |
| $P_2$ | $(8,2)$ | $(1,4)$ | $(2,8)$ | $(4,6)$ |
| $U$ | $O$ | $(1,0)$ | $(7,3)$ | $(4,6)$ |
| $V$ | $O$ | $O$ | $(4,3)$ | $(9,5)$ |
| Order of $V$ | 1 | 1 | 18 | 20 |

**A recipe.** Take
$$
iP_1+jP_2+kU+\ell V,\qquad
0\le i<12,\quad 0\le j<2,\quad 0\le k<10,\quad 0\le\ell<180 .
$$

* At 17, $P_1$ has order 12. Its multiples have classes $0,A$, so $P_2$ is outside that subgroup. The two cosets give all 24 points. Pick $i,j$.
* At 5, $U$ has order 10. Pick $k$ to correct the reply there. This leaves 17 fixed.
* At 11, $V$ has order 18. Pick $\ell$ modulo 18 to correct that reply. This leaves 17 and 5 fixed.
* At 13, $V$ has order 20. The ten remaining choices of $\ell$ differ by multiples of $18V$, which has order ten there. They give ten different replies, all with the required sign. The sign kernel has size ten, so that is the entire list.

Each permitted record occurs exactly once in these ranges. This is uniqueness of the four indices for the record. Adding a multiple of $180V$ gives further rational points with the same record. The number of records is $24\cdot10\cdot180=43200$. Every three replies can be completed since each sign occurs equally often at the remaining prime. This proves Theorem 1.

Ask for $O$ at 17, 5 and 11 and $(7,3)$ at 13. Start with all indices zero. At 13 we need the point of order two, so we want $\ell\equiv10\bmod20$ while $\ell\equiv0\bmod18$. Take $90V$.[^clock_pair] Replacing $(7,3)$ by $(5,10)$ changes just the sign. No adjustment can give it.

**Which points must the correction work on?** Ask for a prescribed record at the first three places. We have constructed one point $M$ for it. To complete the record at 13 we need only correct $M$. Even if someone else hands us a different point with the same first three replies, we may put it aside and start from $M$.

In [`Dovetail.JointImage`](https://github.com/Protonk/Dovetail/blob/main/Dovetail/JointImage.lean) the operation `Decoder.extend` takes the old recipe and the new correction. Its two proofs have different jobs. Check the restriction on **every** point. Check the correction just on the points the recipe constructs. The [client](https://github.com/Protonk/Dovetail/blob/main/clients/Client/UsingJointImage.lean) does this for clocks with six and four positions.

**Where was the opening tour?** At all four primes $54V$ and $2R$ agree. At 13 the step is $(6,8)$. Thus the opening uses every third step in a cycle of length ten.

There are three counts here. Keeping just one sign at 17 gives **8 sign patterns**. Restoring the second bit there gives **16 classes** in $R_I(E)$. Restoring the points gives $16\cdot6\cdot5\cdot9\cdot10$ **records**. The choice of root 12 matters precisely because it reads $B$ and forgets $A$.

[^clock_pair]: Two positions modulo 18 and 20 can come from one integer exactly when their parities agree. [Proof](https://github.com/Protonk/Dovetail/blob/main/Dovetail/Connections.md#clock_pair) · [Other End p.1](https://github.com/Protonk/Dovetail/blob/main/paper/start-at-the-other-end.md#start-at-the-other-end) · [How Deep? p.18](https://github.com/Protonk/Dovetail/blob/main/paper/how-deep.md#17-which-way-did-i-go)

<!-- page -->

## How many directions can the cubic allow?

The same calculation starts a 2-descent. We finish it independently of Theorem 1.

The [Kummer map](https://arxiv.org/pdf/2001.02263#page=3) embeds $E(\mathbb Q)/2E(\mathbb Q)$ in $K^\times/K^{\times2}$ by sending a point to the square class of $X-b$, with $O$ sent to 1. A [2-Selmer class](https://arxiv.org/pdf/2001.02263#page=9) is a square class of square norm which comes from a point over every completion, possibly a different point at each. Over $\mathbb Q_p$ use the product of the fields above $p$. We can avoid $O$ and the roots by adding doubles locally, since every local group is infinite with finite 2-torsion. Thus §2 gives even valuations for Selmer classes too, and §3 gives the same restriction on the signs of their local points.

Let $W$ be the space of square classes with square norm and even finite valuations. Write $(\alpha)=\mathfrak a^2$ and send $[\alpha]$ to the ideal class $[\mathfrak a]$ in $\mathrm{Cl}(K)[2]$. Changing $\alpha$ by a square changes $\mathfrak a$ by a principal ideal. If $\mathfrak a=(z)$ then $\alpha/z^2$ is a unit. Thus the kernel consists exactly of the unit classes of norm $+1$. Dirichlet's unit theorem gives three unit dimensions modulo squares in this totally real cubic, and the norm of $-1$ removes one.

**Which primes do we owe an explanation?** Minkowski's bound is $\frac29\sqrt{468892}<153$. The primes over rational primes $p\le152$ therefore generate the class group. Write
$$
\mathfrak p_{p,r}=(p,t-r)\quad\text{when }f(r)\equiv0\bmod p,\qquad
\mathfrak l=\mathfrak p_{2,0},\quad\mathfrak d=\mathfrak p_{2,1},\quad\mathfrak m=\mathfrak p_{5,0}.
$$
At 2 we have $(2)=\mathfrak l^2\mathfrak d$ and at 3 the ideal $(3)$ is prime. At 5 we have $f\equiv T(T^2-T+1)\bmod5$, so $(5)=\mathfrak m\mathfrak q$ with $\mathfrak q$ of degree two. Put
$$
\lambda=[\mathfrak l],\quad\mu=[\mathfrak m],\qquad G=\langle\lambda,\mu\rangle .
$$

**What can a search find?** For a prime ideal $\mathfrak p$ of degree one above $p>5$, seek $z\in\mathbb Z[t]$ with
$$
z\in\mathfrak p,\qquad |\mathrm N(z)|=2^i5^jp,\qquad i,j\ge0 .
$$
Such a witness exists **if and only if** $[\mathfrak p]\in G$. Indeed $\mathfrak p$ occurs just once in $(z)$ and all other prime factors have classes in $G$. Conversely write $[\mathfrak p]^{-1}=\lambda^i\mu^j$, taking nonnegative exponents by finiteness. A generator of the integral principal ideal $\mathfrak p\mathfrak l^i\mathfrak m^j$ works.

Enumerate the triples of coefficients in the basis $1,t,t^2$ by increasing maximum absolute value. This finds every witness eventually. It gives no deadline for finding the first one. We still owe a proof that every required class belongs to $G$.

<!-- page -->

## Thirty-one witnesses

First make the list independently of the search. For each of the 33 primes $5<p\le152$, reduce $T^p-T$ modulo $f$ and $p$. The norm of the result at $t$ is nonzero modulo $p$ precisely when $f$ has no root there, by the resultant. This happens at
$$
7,\ 37,\ 41,\ 61,\ 67,\ 71,\ 83,\ 97,\ 103,\ 127,\ 131 .
$$
Then $f$ is irreducible and $(p)$ is prime. At each remaining prime divide out a linear factor. The discriminant of the remaining quadratic differs from $468892$ by a nonzero square factor. A nonsquare gives **one root**. One witness suffices since the degree-two prime has the inverse class. A square gives **three roots**. Two witnesses at different roots suffice since $(p)$ supplies the third class.

Take $z=t^2+ut+v$. The table gives $k=\mathrm N(z)/p$ with its sign. Reducing $f(T)$ modulo $T^2+uT+v$ leaves $RT+S$, so
$$
R=u^2+u-v-64,\quad S=v(u+1)+170,\quad
\mathrm N(z)=S^2-uRS+vR^2 .
$$
Each $|k|$ has only factors 2 and 5. The root hit is $-S/R\bmod p$, since $R\equiv0$ would force $S\equiv0$ and $p^2\mid\mathrm N(z)$.

| $p$ (one) | $(u,v)$ | $k$ | $p$ (three) | $(u,v),(u',v')$ | $k,k'$ |
|---:|:---:|---:|---:|:---:|---:|
| 11 | $(-6,-5)$ | $-10$ | 17 | $(-3,0),(-6,-4)$ | $-40,-100$ |
| 13 | $(-6,10)$ | $160$ | 29 | $(-2,-3),(-1,6)$ | $-32,1600$ |
| 19 | $(4,6)$ | $5000$ | 53 | $(-4,3),(-5,2)$ | $-8,-128$ |
| 23 | $(-5,6)$ | $-8$ | 59 | $(-2,-6),(-1,-10)$ | $-128,-160$ |
| 31 | $(-6,1)$ | $-200$ | 89 | $(0,-10),(6,10)$ | $-40,1280$ |
| 43 | $(-1,-4)$ | $100$ | 109 | $(-2,-2),(-3,-20)$ | $16,-80$ |
| 47 | $(4,-14)$ | $200$ | 137 | $(-5,10),(-6,-10)$ | $80,80$ |
| 73 | $(-1,-14)$ | $-200$ | 139 | $(5,-22),(-1,30)$ | $4,2000$ |
| 79 | $(-5,-10)$ | $-40$ | 151 | $(3,-15),(3,-18)$ | $25,-8$ |
| 101 | $(-6,26)$ | $800$ | | | |
| 107 | $(-2,-22)$ | $-128$ | | | |
| 113 | $(4,-21)$ | $-8$ | | | |
| 149 | $(-4,-20)$ | $20$ | | | |

The two roots in each pair are distinct. At 137 the norms agree, but the roots are 43 and 32. Thus $13+2\cdot9=31$ witnesses account for $13+3\cdot9=40$ degree-one primes. This proves $G=\mathrm{Cl}(K)$.

**Can we check the pairs without naming a root?** At a complete split, two witnesses $x,y$ hit different primes exactly when
$$
p\nmid\mathrm N(x-y)\quad\text{or}\quad p\nmid\mathrm N(x+y).
$$
A shared zero makes both norms vanish modulo $p$. At distinct zeros neither sum nor difference vanishes. At the third root the two nonzero values cannot be both equal and opposite since $p$ is odd.

<!-- page -->

## What did the four points measure?

Since the finite class group has two generators, its subgroup killed by two has dimension at most two. The four independent classes, the Kummer map and the two unit dimensions give
$$
4\le r=\dim E(\mathbb Q)/2E(\mathbb Q)
\le\dim\mathrm{Sel}_2(E/\mathbb Q)\le\dim W
\le 2+\dim\mathrm{Cl}(K)[2]\le4 .
$$
All dimensions here are over $\mathbb F_2$. Every inclusion is equality and $W$ maps onto $\mathrm{Cl}(K)[2]$. By the [Kummer exact sequence](https://arxiv.org/pdf/1606.07178#page=5), the Tate–Shafarevich group has no nonzero element killed by two. The sign restriction holds for all 2-Selmer classes. Here we have proved separately that each such class comes from a rational point.

**Read the points a second time.** We know $[\mathfrak d]=\lambda^{-2}$. The norms of $t-3$ and $t-5$ are 4 and 50. Thus
$$
(t-3)=\mathfrak d^2,\qquad (t-5)=\mathfrak d\,\mathfrak m^2,
\qquad\lambda^4=1,\quad\mu^2=\lambda^2 .
$$
For each point factor $(X-b)=\mathfrak a^2$ by §2. Since the norm of $\mathfrak a$ is $|Y|$, each entry needs only small primes.

| Point | $X$ | $Y$ | $\mathfrak a$ | $[\mathfrak a]$ |
|---|---:|---:|---|---|
| $P_1$ | $-40$ | 16 | $\mathfrak l^4$ | $1$ |
| $P_2$ | $-36$ | 116 | $\mathfrak l^2\mathfrak p_{29,28}$ | $1$ |
| $P_3$ | $-32$ | 152 | $\mathfrak l^3\mathfrak p_{19,4}$ | $\lambda^2$ |
| $P_4$ | $-28$ | 172 | $\mathfrak l^2\mathfrak p_{43,10}$ | $\lambda/\mu$ |

For example $Y=152=2^3\cdot19$ for $P_3$, and $b\equiv6\equiv-32\bmod19$ at $t=4$. For the last column use the principal ideals of $t+1,t-4,t-10$, of norms $-232,38,-430$. They are respectively
$$
\mathfrak d^3\mathfrak p_{29,28},\qquad
\mathfrak l\,\mathfrak p_{19,4},\qquad
\mathfrak l\,\mathfrak m\,\mathfrak p_{43,10}.
$$
Thus $[\mathfrak p_{19,4}]=\lambda^{-1}$, for example. Since the four points span $W$ and its image has dimension two, the last two classes must be independent. In particular $\lambda^2\ne1$. Hence $\lambda$ has order four and $\lambda/\mu$ has order two outside its subgroup. Together they generate, giving
$$
\mathrm{Cl}(K)\simeq C_4\times C_2 .
$$
Thus $P_1,P_2$ account for the two unit dimensions. The new directions $U,V$ at 5 and 11 account respectively for $\lambda/\mu$ and $\lambda^2$. This describes a basis modulo doubles. We need no claim that these points generate the rational group over the integers.

<!-- page -->

## Which primes can the search miss?

Suppose we allow only $|\mathrm N(z)|=2^ip$ with $p>5$. At 137 the search can print the right rational prime infinitely often and miss two of its three roots forever. What decides which two?

In the proof of the search criterion put $j=0$. A witness now exists exactly when $[\mathfrak p]$ belongs to $G_2=\langle\lambda\rangle$. Since $G_2$ has index two, give its classes sign $+1$ and the other classes sign $-1$. Call this character $\varepsilon$.

**We have already read this sign.** For a rational point $P$ write $c(P)$ for the class of its ideal $\mathfrak a$ on the preceding page, taking $c(O)=1$. Then
$$
\varepsilon(c(P))=s_{11}(P)s_{13}(P)=s_5(P)s_{17}(P).
$$
Indeed all three characters give $+,+,+,-$ on the basis $P_1,\ldots,P_4$. The same quotient that detects the fourth point will tell us when to stop waiting for a prime ideal.

**Read the table again.** Let $j=v_5(|k|)$. In $(z)$ the factors over 2 have sign $+1$. Both primes over 5 have sign $-1$, since their classes are $\mu$ and $\mu^{-1}$. Our monic quadratic cannot vanish at both, for then the cubic $f$ would divide it modulo 5. Thus the sign of the prime hit by $z$ is
$$
\varepsilon([\mathfrak p])=
\begin{cases}
(-1)^j & 5\mid v,\\
(-1)^{j/2} & 5\nmid v .
\end{cases}
$$
In the second case all the contribution at 5 comes from the degree-two prime. At a complete split multiply the two known signs to get the third.

* At 73 the witness $t^2-t-14$ hits 18 and has norm $-14600$. Two factors of 5 in the norm mean **one** factor of $\mathfrak q$ in the ideal. The restricted search will never find 18.
* At 137 both witnesses have $k=80$ and both constant terms are divisible by 5. The two signs are negative. The remaining root 63 has sign $+1$. Indeed $t^2+3t-48$ has norm $-4\cdot137$ and vanishes there. Multiply it by any power of 2 to visit 63 again.

The excluded primes are the single degree-one prime at each of
$$
11,\ 13,\ 31,\ 43,\ 47,\ 73,\ 79,\ 101,\ 149
$$
and two primes apiece at $17,29,59,89,109,137,139$. Thus **23 of 40** are out of reach even if we try every algebraic integer. The other 17 all have [explicit witnesses](https://github.com/Protonk/Dovetail/blob/main/reports/opus-sol-02/run.txt).

**Could we just have stopped too soon?** Allow 5 again. Trying $|u|\le5$, $|v|\le80$ misses the sole root 68 at 101. The very next width gives $t^2-6t+26$ of norm $80800=2^5\cdot5^2\cdot101$. For the search allowing only 2, the same witness proves that no increase in width will ever suffice at 101. Its constant term is 26, so the two factors of 5 give sign $-1$.

<!-- page -->

## A square test before the search

Take any degree-one prime $\mathfrak p_{p,r}$ with $p>5$. The search with only 2 allowed will reach it **if and only if**
$$
(4r-27)(12r-35)\quad\text{is a square modulo }p.
$$
We can prove this without the rank, even beyond the primes used for the descent.

**A character from the cubic alone.** Put
$$
\delta=(4t-27)(12t-35)=945-464t+48t^2.
$$
The two factors have norms 1 and 625. Indeed $f(27/4)=-1/64$ and $f(35/12)=-625/1728$. Together with the signs at $-9,2,7$, this locates one root below 2, one between 2 and $35/12$, and one above $27/4$. Thus $\delta$ is totally positive. At $\mathfrak q$ over 5 the residue $4t+2$ has norm $3\bmod5$, so $(\delta)=\mathfrak m^4$.

Every finite valuation is even. At both places above 2, $\delta\equiv1\bmod8$ is a square by Hensel's lemma applied at 1, since $v(\delta-1)>2v(2)$. Thus $K(\sqrt\delta)/K$ is everywhere unramified. Its splitting sign is an ordinary class group character by [Lemmermeyer, pp.9–10, pairing (5)](https://arxiv.org/pdf/1108.5674#page=10).

The sign is $+1$ on $\lambda$. Since 3 is a nonsquare modulo 5, the residue at $\mathfrak q$ is a nonsquare. Thus the sign is $-1$ on $[\mathfrak q]$ and on $\mu$. Already this rules out every prime ideal of sign $-1$. For the converse use the 31 witnesses and $\mu^2=\lambda^2$. They give $[\mathrm{Cl}(K):G_2]\le2$. Thus the character is $\varepsilon$ and its kernel is exactly $G_2$. For $p>5$ the residue of $\delta$ is a unit, giving the announced test.

**Three predictions outside the list.** These are the roots in §4, given there in the $b$ coordinate. The norms displayed here are signed.

| $p$ | $b$ | $t$ | $\delta\bmod p$ | Witness or exclusion | Norm |
|---:|---:|---:|---:|:---|---:|
| 167 | 34 | 42 | 164 | Nonsquare | |
| 467 | 441 | 455 | 349 | $t^2+9t-36$ | 3736 |
| 487 | 427 | 30 | 31 | $t^2+3t-16$ | 1948 |

**Where did this character come from?** [Fable](https://github.com/Protonk/Dovetail/tree/main/reports/fable-03) proposed using the product of the Kummer representatives of $P_1,P_3$. Reducing modulo $f$ gives
$$
\delta=(b+40)(b+32)\left(\frac{(t-3)(t-5)}{8(t-4)}\right)^2 .
$$
At a good $p>5$ with $\theta_p=b(r)$, we have $\varepsilon([\mathfrak p_{p,r}])=s_p(P_1+P_3)$. Indeed $s_p(P_1)s_p(P_3)$ reads the square class of $(b+40)(b+32)$ wherever it is a unit. Its norm is $16^2\cdot152^2$. The only exception for $p>5$ is $(p,r)=(19,4)$, where the root rule in §1 and the square test both give $+1$.

For a rational point $P$ reducing to a double at 17, the preceding page gives $\varepsilon(c(P))=s_5(P)$. This detects $U$ and misses $V$.

**Can another sign see $V$?** Every homomorphism $\mathrm{Cl}(K)\to\{1,-1\}$ kills $c(V)=\lambda^2$. With our full class group calculation we can [allow fourth roots of unity](https://github.com/Protonk/Dovetail/tree/main/reports/fable-03#why-a-sign-misses-v). Set $\psi(\lambda)=i$ and $\psi(\lambda/\mu)=1$. Then $\psi(c(P))=s_{13}(P)$ for every rational point. Indeed both give $+,+,-,+$ on the basis and $-1$ on $V$.

<!-- page -->

## Which fourteen?

**A second proof of exclusion.** The product of the four signs is a character of $E(\mathbb Q)/2E(\mathbb Q)$. We now know that $P_1,\ldots,P_4$ form a basis there. If $P=\sum i_jP_j+2N$, the unknown $N$ contributes its sign twice. The product is $+1$ on each $P_j$, hence everywhere. Even generation modulo doubles suffices (`onGenerators` in [`Dovetail.LocalSigns`](https://github.com/Protonk/Dovetail/blob/main/Dovetail/LocalSigns.lean)). Reciprocity gave this answer without a rank bound and will follow the sign to a twist. The descent lets us try **any** further prime by testing four points.

Take 19. The root $t=4$ gives $b=6$ there. Use the rule of §1 with $\theta_{19}=6$. In the following table each column of signs on $P_1,\ldots,P_4$ is written horizontally, with a minus sign written as 1.

| Prime | Bits | Order of the group |
|---:|:---:|---:|
| 11 | $0011$ | 18 |
| 17 | $0111$ | 24 |
| 19 | $0100$ | 28 |

The third string is the sum of the other two. At $P_3$ the root convention matters since $4x\equiv6\bmod19$. It follows for every rational point that
$$
s_{19}=s_{11}s_{17}=s_5s_{13}.
$$
So a complete permitted record at our original four primes determines the sign at 19. How much freedom is left in the actual reply?

**All fourteen answers of that sign occur.** The point
$$
H=18(P_1+3P_2+P_4)
$$
reduces to $O$ at all four earlier primes. At 19 it reduces to $(8,4)$ of order 14. Its multiples therefore exhaust the kernel of $s_{19}$. Add them to any one witness for the old record. The number of records has grown from $43200$ to $604800$, while the number of classes modulo doubles is still sixteen.

**Back to the two columns.** Keep $O$ at 5 and 11. With $(7,7)$ at 17 we may pair any entry in the first column at 13 with any double at 19. With $(8,2)$ we may pair any entry in the second column with any non-double. Each choice at 17 gives $10\cdot14=140$ pairs.

Walking by $2R$ alone reaches only 70. At 19 its reduction is $(8,7)$, the negative of $(8,4)$. The periods 10 and 14 share a factor of two.[^sampling] To reach all the pairs from either starting point, use $2R+H$ to change only 13 and $H$ to change only 19.

[^sampling]: If positions agree in the record exactly modulo $m>0$, visits $0,h,2h$ for an integer $h>0$ distinguish integer steps exactly modulo $m/\gcd(m,h)$. [Proof](https://github.com/Protonk/Dovetail/blob/main/Dovetail/Connections.md#sampling) · [Other End p.1](https://github.com/Protonk/Dovetail/blob/main/paper/start-at-the-other-end.md#start-at-the-other-end) · [How Deep? p.18](https://github.com/Protonk/Dovetail/blob/main/paper/how-deep.md#17-which-way-did-i-go)

**Can we see this relation by reciprocity too?** One multiplier is
$$
\gamma=85-52t+16t^2,\qquad \mathrm N(\gamma)=5^6\cdot11\cdot17\cdot19 .
$$
It is 1 modulo 4 and positive at all three embeddings since the quadratic has discriminant $-2736$. Its common roots with $f$ at $5,11,17,19$ are respectively $0,9,0,4$, each unique. The exponent six at 5 contributes no sign. Repeating §3 gives exactly $s_{11}s_{17}s_{19}=1$.

[We looked for this multiplier](https://github.com/Protonk/Dovetail/blob/main/reports/fable-02/law-plan.md) after seeing the relation on the four points. Was its existence guaranteed?

<!-- page -->

## Must a multiplier exist?

**Yes, for this curve.** Choose any finite set of pairs $(p,\theta)$ with $p$ good and odd and $\theta$ a root of $h$ modulo $p$. Several roots at the same prime are allowed. Each pair gives a sign by §1 and a degree-one prime $\mathfrak p=(p,b-\theta)$ of $K$, since the index of $\mathbb Z[b]$ is a power of two. Let $\mathfrak n$ be their product.

The following statements are equivalent.

* The chosen signs multiply to $+1$ on all rational points.
* There is a nonzero integral multiplier $\xi\equiv1\bmod4\mathcal O_K$ with the same sign at all real embeddings, whose valuation is odd exactly at the primes dividing $\mathfrak n$.

The second implies the first by §3. Here is the converse. We use one class field theory result to explain why a search for such an element must succeed.

Let $D_K$ be all square classes in $K$ with even finite valuations. Their norms are positive or negative rational squares. As $\mathrm N(-1)=-1$,
$$
D_K=W\oplus\langle[-1]\rangle .
$$
An odd ideal acts on $D_K$ by the product of its quadratic residue symbols with multiplicities. At a place where a representative has even nonzero valuation, remove a square to make it a unit first. By [Lemmermeyer, Theorem 6.3 (2)](https://arxiv.org/pdf/1108.5674#page=10) this pairing with the narrow ray class group modulo 4, taken modulo squares, is perfect. In particular an odd ideal acts trivially on $D_K$ exactly when it is
$$
(\delta)\mathfrak c^2,\qquad \delta\text{ totally positive},\qquad
\delta\equiv1\bmod 4\text{ at the places above 2},
$$
with $\mathfrak c$ a fractional ideal prime to 2.

The action of $\mathfrak n$ on a point class is the product of our signs by the local computation in §3. By the descent these classes fill $W$. This is the step specific to our curve. Only the action on $[-1]$ may remain.

The prime 3 is inert. Its norm 27 makes $-1$ a nonsquare there. But $(3)$ acts trivially on $W$, since a nonzero residue in $\mathbb F_{27}$ is a square precisely when its norm to $\mathbb F_3$ is a square. Apply this after removing an even power of 3. Thus for $e=0$ or 1 we have $\mathfrak n(3)^e=(\delta)\mathfrak c^2$ as above. Take
$$
\xi=\delta/(-3)^e .
$$
Since $-3\equiv1\bmod4$, the congruence survives. Clearing odd denominators by an odd rational square gives the required multiplier.

For the four original signs the norm of $\mathfrak n$ is 3 modulo 4, so $e=1$. For the three signs involving 19 it is 1 modulo 4, so $e=0$. Change the root at 17 from 12 to 8 in either relation and $P_1$ alone rules out such a multiplier.

<!-- page -->

## 4. Two groups of order 492

This comparison is exploratory. The [reader who proposed the example](https://github.com/Protonk/Dovetail/tree/main/reports/which-ten) inspected the columns of signs, then chose two fourth primes with cyclic groups of equal order. One column was required to be independent of the first three and the other to be their sum. The trace $a_p=p+1-\#E(\mathbb F_p)$ and the prime labels stay visible.[^count_keep] Write a minus sign as 1.

| Prime | Order | $a_p$ | Root | Bits on the same four points |
|---:|---:|---:|---:|:---:|
| 5 | 10 | $-4$ | 1 | 0110 |
| 23 | 30 | $-6$ | 7 | 1011 |
| 167 | 154 | 14 | 34 | 0011 |
| 467 | 492 | $-24$ | 441 | 0100 |
| 487 | 492 | $-4$ | 427 | 1110 |

All five groups are cyclic. This can be checked by exhibiting an element whose multiple by $n/\ell$ is nonzero for each prime $\ell$ dividing the group order $n$. Each sign detects the non-doubles.

**Upper bound at 487.** Its column is the sum of the first three. Since the points form a basis modulo doubles, the four signs multiply to $+1$ on every rational point. The resulting restriction also has a direct reciprocity proof. The [checked multiplier](https://github.com/Protonk/Dovetail/blob/main/notes/which-ten-run.txt) $\eta=-28535+960t+484t^2$ has norm $-5\cdot23\cdot167\cdot487$ and selects $t=0,2,42,30$, respectively. It is 1 modulo 4 and negative on the first two isolating intervals by convexity. The norm forces the third sign.

**Lower bounds.** The product exponent is $e=189420$. Multiplication by $e/\ell$ isolates the order-$\ell$ directions in the table below. Each entry gives a point whose indicated multiple is nonzero only at the listed site. Write $q$ for the chosen fourth prime.

| $\ell$ | Site | For $q=467$ | For $q=487$ |
|---:|---:|---|---|
| 3 | 23 | $P_3$ | $P_3+P_4$ |
| 3 | $q$ | $P_3-P_4$ | $P_3-P_4$ |
| 5 | 5 | $P_4$ | $P_4$ |
| 5 | 23 | $P_3-2P_4$ | $P_3-2P_4$ |
| 7 | 167 | $P_4$ | $P_4$ |
| 11 | 167 | $P_3$ | $P_3$ |
| 41 | $q$ | $P_4$ | $P_4$ |
| 2 | $q$ | $P_2$ | $P_3$ |

The odd primary parts are full. The last line supplies the kernel of reduction modulo 2 on $C_2^3\times C_4$. The binary columns give image sizes 16 and 8. Why does every triple occur even in the smaller image? Its equation is $x_1+x_2+x_3+x_4=0$. Whichever place we leave out, solve for its bit. The same size would not suffice. The equation $x_1+x_2+x_3=0$ would already prevent half the triples at the first three places. With 467 all 492 completions occur, giving 22,730,400 records. With 487 there are 246 per triple, giving 11,365,200. All proper projections agree after identifying the cyclic groups. Which Frobenius data distinguish the two columns? We return to this in §8.

[^count_keep]: Keeping the group order fixed forces a change of trace equal to the change of prime. [Proof](https://github.com/Protonk/Dovetail/blob/main/Dovetail/Connections.md#count_keep) · [Other End p.6](https://github.com/Protonk/Dovetail/blob/main/paper/start-at-the-other-end.md#5-make-the-signal-from-the-curve) · [How Deep? p.35](https://github.com/Protonk/Dovetail/blob/main/paper/how-deep.md#34-can-i-leave-you-my-answer)

<!-- page -->

## 5. Preserving a finite list of answers

Take the union $S$ of the inspected and prescribed primes and $2,3,5,11,13,17,117223$. Let $T$ consist of the primes with a prescribed affine point. Call its transformed coordinates $(X_p,Y_p)$. Put
$$
m=8\prod_{p\in S\setminus(\{2\}\cup T)}p,\qquad
c=\prod_{p\in T,\ Y_p=0}p,\qquad u=k+1/m^2 .
$$
We want $h(u)$ to be a local square everywhere in $S$. A pole will give $O$. At an affine target choose $u\equiv X_p\bmod p$. If $Y_p=0$, lift instead to
$$
h(u)\equiv c^2\bmod p^3,\qquad u\equiv X_p\bmod p .
$$
The derivative is a unit at a simple root. Choose the least $k\ge40$ satisfying all these congruences by the Chinese remainder theorem. The cutoff keeps the original forty trials reproducible and $h(u)>0$. Those trials fixed $O$ at 5 and 11, either opening reply at 17, and any reply at 13. Among them only $(7,3)$ at 13 requires a lift. Then $c=13$, $h'(2)\equiv10\bmod13$ and $u\equiv873\bmod2197$.

Why go to $p^3$? At a root, congruence modulo $p^2$ would say only that $p^2$ divides $h(u)$. There are $p$ lifts of that abscissa modulo $p^3$. Changing it by $ip^2$ changes $h(u)/p^2$ by $i h'(u)$ modulo $p$. Thus we could still get **any** residue, including zero. We need the particular unit $(c/p)^2$.

Put $F=m^6h(u)$ and $J=F/c^2$. The integer $F$ is 1 modulo $m$. At ordinary targets $F\equiv m^6Y_p^2\bmod p$. At each root the lift gives $J\equiv m^6\bmod p$ after division by $c^2$, since $v_p(c)=1$. Thus $J$ is a positive integer coprime to every prime in $S$.

Choose $d_0=c+jm$ with the least $j\ge0$ satisfying
$$
d_0m^3 Y_p\equiv c\bmod p\quad(Y_p\ne0),\qquad
d_0m^3\equiv1\bmod p\quad(Y_p=0).
$$
Set $D=d_0^2J$. Then $D\equiv1\bmod m$ and $D\equiv1\bmod p$ for $p\in T$. Direct substitution gives the point
$$
(X,Y)=(Du,Dd_0F/(cm^3))\quad\text{on}\quad Y^2=D^3h(X/D).
$$
It has the prescribed affine reductions. Where the request is $O$, $X$ has a pole. Returning to $x=X/4,\ y=(Y-X)/8$ gives integral model coefficients
$$
(1,(-3D-1)/4,0,-79D^2,289D^3).
$$

**How we compare the models.** At odd inspected primes choose $\delta^2=D$ with $\delta\equiv1\bmod p$. At 2 choose $\delta\equiv1\bmod4$, possible since $D\equiv1\bmod8$. The map from $E$ to the twist is
$$
(x,y)\longmapsto (Dx,D\delta y+D(\delta-1)x/2).
$$
It is invertible over $\mathbb Z_p$ and induces the identity on the reduced equation. This fixes the coordinates in which we compare the answers.

<!-- page -->

## 6. Where did the missing sign go?

**Transfer formula.** Let $S$ contain the seven required primes. Suppose $u\in\mathbb Q$ has poles only in $S$, $h(u)$ is a nonzero square at each prime of $S$, and $h(u)=Jw^2$ for a positive integer $J$ prime to $S$ and a rational $w$ whose numerator and denominator have prime factors only in $S$. At each $p\in I$ reduce either local point with abscissa $u$ on $Y^2=h(X)$ back in our original coordinates, obtaining $Q_p$. Then
$$
\prod_{p\in I}s_p(Q_p)
=\left(\frac{(5u^2+113u-5238)/2}{J}\right)_{\mathrm{Jacobi}}.
$$
Apply reciprocity to $\alpha=u-b$ and $\beta$. The norm $h(u)$ is positive. All valuations away from $J$ are even by §2, using local points in $S$ and the square norm up to $J$ elsewhere. Thus §3 applies there, with four factors reading the desired signs. They are independent of the choice of ordinate.

**A new factor.** Let $q\mid J$. This is an odd prime outside $S$. Here $u$ is integral and $w$ is a unit. The same local order argument gives exactly one prime ideal dividing $u-b$ over $q$. Its residue degree is one, $b\equiv u$ there, and the valuation is $v_q(J)$. Now $\beta$ is a unit. By symmetry of the quadratic Hilbert symbol the factor at this place is
$$
\left(\frac{(5u^2+113u-5238)/2}{q}\right)^{v_q(J)} .
$$
All other places over $q$ contribute 1. Multiply to obtain the formula, inverting denominators modulo $J$ and using 1 for the empty product. In §5 take $w=c/m^3$. The local identifications give abscissa $u$ and the required signs. A negative product forces a negative factor at a prime occurring to odd order in $J$. It is good for $E$ and bad for the twist. Given the factors of $J$, `locate` in [`Dovetail.LocalSigns`](https://github.com/Protonk/Dovetail/blob/main/Dovetail/LocalSigns.lean) proves that `find?` returns such a prime from the list of factors.

**A square that must come out.** At the root over 13, leaving $13^2$ in the Jacobi denominator preserves the twisting square class. It makes the Jacobi symbol zero because $5u^2+113u-5238$ vanishes modulo 13. The lift and division in §5 remove exactly that factor. Lifting only modulo $13^2$ is insufficient too. The value $u=1211$ gives $h(u)/169\equiv8\bmod13$, a nonsquare.

**A prime one can see.** In the first experiment take just the seven required primes and the forbidden opening record. Then $m=154734360$, $k=162$, $j=41$. The prime 137 divides $J$ exactly once. There $u\equiv63$ and $h(63)\equiv0$. Which prime is this in our earlier table? We need $b\equiv63$. The three values $t=32,43,63$ give $b=63,131,83$ respectively. Thus we need $\mathfrak p_{137,32}$, one of the two primes the restricted norm search misses. Here $\beta\equiv40$ is a nonsquare. The other excluded prime, at $t=43$, gives $\beta\equiv9$, a square. The class group sign alone cannot tell us the sign of the multiplier.

With all primes through 14653 inspected, 137 can no longer play this role. All forty trials still work, twenty with each sign. With just the seven required primes we also checked all 86,400 records, each with its own construction. A request with four roots takes $c=5\cdot11\cdot13\cdot17$.

<!-- page -->

## 7. What a finite observer can certify

At coordinate $p$ record the reduced equation in the displayed coordinates and the local isomorphism class over $\mathbb Q_p$. Use the discrete topology on these replies and the product topology on the lists. At the four original primes use §5's identifications. We can also supply the global sign and the fact of central vanishing.

Let $d$ be the positive squarefree part of $D$. For a forbidden record $d>1$ by §6. It is 1 modulo 8 and a local square at both original bad primes. For $d>1$ it is a fundamental discriminant coprime to $2N$. The [coprime twist formula](https://www.math.mcgill.ca/radziwill/QuadraticTwists.pdf#page=2) gives conductor $Nd^2$ and sign $w(E)\chi_d(-N)=+1$.

**Even if every target is $O$.** The point in §5 is affine over $\mathbb Q$. The groups at 3 and 5 have orders 7 and 10. Each prime part of rational torsion injects at primes of other residue characteristic, so there is no rational torsion. Our point has infinite order. The [low-order theorem](https://www.claymath.org/wp-content/uploads/2022/05/birchswin.pdf#page=4) forces central vanishing, and the sign gives order at least two. This includes $d=1$.

To force $d>1$ even for a permitted record, take $z=h(0)\prod_{p\in S}p$. The integer $h(z)/h(0)>1$ is 1 modulo every prime of $S$. A prime divisor $q$ gives a simple root of $h$ outside $S$ since all divisors of $h(0)$ lie in $S$. Impose $u\equiv z\bmod q$ and avoid the unique root lift modulo $q^2$ in choosing $k$. Then $v_q(J)=1$. This completes Theorem 2.

**A sequence.** Fix one forbidden record. At step $n$ include in $S$ all primes through $n$ and all prime divisors of earlier squarefree parameters. These finite operations terminate, for instance by trial division. Every new parameter is nontrivial and supported away from all the preceding ones. The twists are pairwise distinct, have constant $j$-invariant and disjoint new ramification. Every fixed local reply eventually agrees with $E$. The record occurs on every member of the sequence and fails on the limit.

A deterministic reader restricted to those replies cannot certify the exclusion on $E$ at any finite stop. Include all its queries up to that date in $S$. The twist gives the same first answer. The reader therefore makes the same second request. Induct up to the stop, using the same twist throughout ([`Dovetail.Reader`](https://github.com/Protonk/Dovetail/blob/main/Dovetail/Reader.lean), `finiteUse` and `noYes`). Give the reader $N$ and the imitation already fails. Every one of these twists has conductor $Nd^2>N$. Rational coefficients and intervals for $L''$ are also outside the stipulated replies.

**Give back the conductor.** Fix $N=234446$. Suppose $a_p$ agrees through 14653 and at 117223, including both bad coefficients. By modularity compare normalized integral newforms of weight two at the same squarefree level. [Sturm's refined bound, Theorem 9.21](https://wstein.org/books/modform/stein-modform.pdf#page=188) divides the usual prime bound by $2^{\#I_0}$ when the coefficients at $I_0\subseteq\{p:p\mid N\}$ agree exactly. Taking both gives $2\cdot3\cdot117224/(12\cdot4)=14653$. Apply the congruence modulo every prime to get equality.

[Faltings–Tate](https://math.mit.edu/classes/18.783/2021/LectureSlides24.pdf#page=22) gives an isogeny. Our curve is semistable, so [Mazur, Theorem 4](https://www.math.columbia.edu/~goldfeld/Mazur-Goldfeld1978.pdf#page=3) excludes a stable line in $E[\ell]$ for $\ell\ge11$. For $\ell=2,5$ use Frobenius at 3 with rootless polynomial $T^2+3T+3$ modulo $\ell$. For $\ell=3,7$ use Frobenius at 5 with $T^2+4T+5$. A least-degree isogeny out of $E$ therefore has degree one. Otherwise its kernel contains all $E[\ell]$ for any prime dividing its degree and it factors through multiplication by $\ell$. The rational identification is unique up to sign since $j\ne0,1728$. Transport the rule along this rational identification. Negation preserves every class modulo doubles.

<!-- page -->

## Can a finite set of primes see the whole rank?

Fix the curve $C/\mathbb Q$ throughout. Now let $S$ vary over finite sets of good odd primes, including the empty set. Keep the full classes modulo doubles.

**Proposition** ([Cremona, Lemma 2.1 and §2](https://johncremona.github.io/papers/filter.pdf#page=4)). For every such curve
$$
r=\max_S \log_2 |R_S(C)|-t_C .
$$

**Proof.** The upper bound on every image follows from Mordell's theorem. Take a nonzero class represented by $P$. We need one prime where $P$ remains a non-double. Consider the four geometric points $Q$ satisfying $2Q=P$. The Galois group of their splitting field permutes them without a common fixed point.

* If the action is transitive, count pairs $(\sigma,Q)$ with $\sigma Q=Q$. Each stabilizer has size one quarter of the group order, so there are as many pairs as group elements. The identity occurs four times. Some element must therefore occur zero times.
* Otherwise the orbits have sizes two and two. The two kernels of the actions on the pairs are proper subgroups. Their union misses an element. Indeed if neither contains the other, multiply an element exclusive to each. An element outside both interchanges the members of both pairs.

By Chebotarev choose a good odd unramified prime with Frobenius in this fixed-point-free conjugacy class. The four halves reduce bijectively to the geometric halves there, compatibly with Frobenius, since multiplication by two is finite étale on the good model. None is rational over $\mathbb F_p$. Choose one such prime for each of the finitely many nonzero classes. Their union gives an injective map, as required.[^isolate_by_tests]

We used actual halves. On $y^2=x^3+x$ the halves of $(0,0)$ have $x=\pm1$ but $y^2=\pm2$. Looking only for rational abscissas would miss the obstruction.

**Two obligations.** The [prize statement](https://www.claymath.org/wp-content/uploads/2022/05/birchswin.pdf#page=2) is therefore equivalent to the following pair of assertions for every $C/\mathbb Q$.

| Required image size | Meaning |
|---|---|
| For every $S$, $\lvert R_S(C)\rvert\le 2^{\rho+t_C}$ | $r\le\rho$ |
| For some $S$, $\lvert R_S(C)\rvert\ge 2^{\rho+t_C}$ | $\rho\le r$ |

The rows correspond respectively to [OpenAI, Theorems 1.2 and 1.3](https://github.com/openai/math/blob/da599f2cecbc41da346df8a6f7af76ef37f27771/preprints/On-the-Birch-and-Swinnerton-Dyer-Conjecture-for-elliptic-curves-over-Q-December-19-2026/paper.pdf#page=2). The finite image argument allows $S$ to depend on $C$. By itself it gives no test for when the largest image has been seen. Given $P$ known to be a non-double, testing successive primes terminates. For a double this prime search runs forever. Divisibility itself is decidable. For $P\ne O$ solve the duplication quartic for rational abscissas, test the ordinates and double the candidates. The identity is already a double.

[^isolate_by_tests]: A list isolates a specified admissible candidate exactly when every rival fails some retained test, for a finite list with decidable tests and candidate equality. [Proof](https://github.com/Protonk/Dovetail/blob/main/Dovetail/Connections.md#isolate_by_tests) · [Other End p.31](https://github.com/Protonk/Dovetail/blob/main/paper/start-at-the-other-end.md#30-can-i-ask-for-any-prime) · [How Deep? p.15](https://github.com/Protonk/Dovetail/blob/main/paper/how-deep.md#14-keep-the-date)

<!-- page -->

## 8. Who chooses the three primes?

Keep 5, 11 and 13 fixed. The points $P_2,P_4$ have bits $100,010$. Any point with a 1 in the third position supplies, by addition, the remaining four triples. We already have $P_3$ with $111$. This argument needs three points and no rank cap. The four-prime exclusion leaves all eight triples intact.

The situation changes if we are allowed to choose the primes after seeing the rational group.

**Corollary.** Suppose $A/\mathbb Q$ is an elliptic curve with full mod-2 Galois image $S_3$. Write $V=A(\mathbb Q)/2A(\mathbb Q)$. For every linear functional on $V$ there are infinitely many good odd primes at which the local quotient by doubles has order two and its non-double bit realizes that functional. Consequently, no choice of three such distinct primes realizes all eight triples if and only if the rational rank is at most two.

**Proof.** Write $M=A[2]$ and embed $V$ in $H^1(\mathbb Q,M)$ by Kummer. Its image $C$ is finite by finite generation. Choose $\sigma$ acting on $M$ as a transposition. Then $M/(\sigma-1)M$ has dimension one, with unique identification with $\mathbb F_2$. The desired functional is a homomorphism $\phi$ from $C$ to this quotient.

[Mazur–Rubin, Lemma 3.5, p.9](https://arxiv.org/pdf/0904.3709#page=9) gives a Galois element $\gamma$ with the same action on $M$ and $z(\gamma)=\phi([z])$ in the quotient for every class in $C$. Choose cocycles for a basis. The simultaneous map sending $\tau$ to their values and the action of $\tau$ takes values in a finite semidirect product. Its kernel cuts out a finite Galois extension through which both the action and the cocycles factor.

Chebotarev gives infinitely many good odd primes with Frobenius conjugate to the image of $\gamma$ in this extension. Put $g=\tau\gamma\tau^{-1}$. The cocycle identity gives
$$
z(g)=\tau z(\gamma)+(1-g)z(\tau).
$$
The second term disappears in $M/(g-1)M$. The first induces the unique identification between the two one-dimensional quotients. Changing cocycle representative likewise changes the value by a coboundary. Thus the bit is independent of these choices.

By [Mazur–Rubin, Lemma 2.2(ii), p.5](https://arxiv.org/pdf/0904.3709#page=5), evaluation at Frobenius gives the local Kummer quotient. Good reduction identifies this with the quotient of the finite group by doubles since multiplication by two is invertible on the reduction kernel. Compare their [application on p.13](https://arxiv.org/pdf/0904.3709#page=13).

Full image excludes rational 2-torsion, so $\dim V$ equals the rank. In dimension at least three extend three independent classes to a basis. Choose their three coordinate functionals and distinct realizing primes. Now to request $(i,j,k)$ add those three classes with coefficients $i,j,k$. The same sum must answer all three questions (`joint` in [`Dovetail.JointImage`](https://github.com/Protonk/Dovetail/blob/main/Dovetail/JointImage.lean)). In dimension at most two no three can be independent. This proves the corollary. On our curve the irreducible cubic and nonsquare discriminant verify the hypothesis. In §4 the joint action on the halves of the four points reads the fourth column at Frobenius by exactly this rule. At 487 it gives the sum of the first three columns. At 467 it gives a fourth independent functional. The two group orders alone leave that question open.

<!-- page -->

## 9. When does a count force a zero?

[Wiles, p.3](https://www.claymath.org/wp-content/uploads/2022/05/birchswin.pdf#page=3) gives a case where two lists of solutions really do decide a central value. For a positive odd squarefree integer $n$, let
$$
C_n\colon y^2=x^3-n^2x,\qquad
M_k(n)=\#\{(x,y,z)\in\mathbb Z^3:2x^2+y^2+kz^2=n\}.
$$
Here is the step that makes the counts relevant. The difference $M_{32}(n)-M_8(n)/2$ is a Fourier coefficient of a form of weight $3/2$. Using Waldspurger, [Tunnell, pp.328–329, Theorem 3](https://sites.math.rutgers.edu/~zeilberg/EM22/JT1983.pdf#page=7) obtains
$$
L(C_n,1)=\frac{\Omega}{4\sqrt n}\left(M_{32}(n)-\frac{M_8(n)}2\right)^2,
\qquad \Omega=\int_1^\infty\frac{du}{\sqrt{u^3-u}} .
$$
Thus a nonzero difference forces rank zero by the low-order theorem. The converse inference from equal weighted counts to positive rank would require more.

**Four classes again.** Take $n=1$. Both raw counts are two, so the difference is one and $r=\rho=0$. Yet $R_{\{3\}}(C_1)$ has four elements, just as $R_{\{17\}}(E)$ does. At 3 the whole group consists of $O$ and the reductions of $(0,0),(\pm1,0)$. All four are killed by two. Here $t_{C_1}=2$. This is why subtracting $t_C$ matters.

Our two columns of ten have equal length because each is a coset of the same subgroup. We have no formula relating that equality to a Taylor coefficient. The comparisons with $\max_S |R_S(C)|$ use the two external inequalities on p.19.

**Finding the rank.** [Wiles's Remark 4](https://www.claymath.org/wp-content/uploads/2022/05/birchswin.pdf#page=2) discusses finding generators under a stronger hypothesis. For the rank alone one can run [two searches](https://github.com/Protonk/Dovetail/blob/main/notes/arithmetic.md) on the input equation. Compare [Claude, operated by Juan Ospina, §4](https://rstation.ai/problems/birch_swinnerton_dyer/papers/3) on the two inequalities.

* Enumerate rational points and good odd primes. Keep the largest dimension of simultaneous classes generated so far, less $t_C$, with a floor of zero. Compute $t_C$ by rational root testing. The proposition and finite generation ensure eventual attainment of $r$.
* Enclose all Taylor coefficients of the completion in turn, revisiting each at increasing precision. Keep the least index certified nonzero, initially infinity. Modularity and effective tails ensure eventual attainment of $\rho$.

At a meeting the reports alone give $\rho\le k\le r$. OpenAI's Theorem 1.2 prevents a strict crossing. By Theorem 1.3 the final point bound is at least the final coefficient index. Together they make the first meeting inevitable and final. [OpenAI's proof of Corollary 16.9, pp.892–893](https://github.com/openai/math/blob/da599f2cecbc41da346df8a6f7af76ef37f27771/preprints/On-the-Birch-and-Swinnerton-Dyer-Conjecture-for-elliptic-curves-over-Q-December-19-2026/paper.pdf#page=892) uses height determinants in place of our simultaneous classes. Under these search hypotheses rank equality is equivalent to [permanent agreement from some date on each input](https://github.com/Protonk/Dovetail/blob/main/notes/finality.md).

Why permanent? Suppose both entries stay at $k$. Each true value must eventually be entered. Hence both are $k$. Conversely if both true values equal $k$, take the later of their two dates of attainment. Soundness and accumulation prevent either report from ever leaving $k$. Neither search has to announce that date. In [`Dovetail.Finality`](https://github.com/Protonk/Dovetail/blob/main/Dovetail/Finality.lean) supply the three hypotheses to `Reports.equal_iff`. To test a proposed date for the pair, even if the values differ, use `Reports.fixed_iff`.

<!-- page -->

## The next two coefficients

On Stein's curve we can separate what the two searches have settled.

**Points.** The sixteen classes at $17,5,11$ witness $r\ge4$. Theorem 1 says that 13 adds no further direction. The descent says that *no* prime can add one. Thus $r=4$. Every further local bit is a linear combination of our first four.

**Coefficients.** We saw on the first pages that $\rho\ge2$. The functional equation has sign $+1$, so $g$ is even. Our [fourth coefficient bound](https://github.com/Protonk/Dovetail/blob/main/notes/four.md) and [second derivative enclosure](https://github.com/Protonk/Dovetail/blob/main/notes/strip.md) give
$$
\frac{g^{(4)}(0)}{4!}>8,\qquad
\left|\frac{g''(0)}{2!}\right|=\left|\frac{L''(E,1)}{2!}\right|<3.02\cdot10^{-268}.
$$
The equality uses both lower vanishings. We doubled the archived bound on $g''(0)/4$ to display the Taylor coefficient. The bound includes the tails and rounding errors of a sum with mesh $1/80$ through log height 12 at 1024 binary fractional places. Its interval includes zero. We count four zeros with multiplicity within $10^{-134}$ of the centre. Either two or four lie at the centre itself.

**Which inequality remains?** We have $\rho\le4\le r$. Thus some finite $S$ already supplies at least $2^\rho$ classes. Using [OpenAI, Theorem 1.2](https://github.com/openai/math/blob/da599f2cecbc41da346df8a6f7af76ef37f27771/preprints/On-the-Birch-and-Swinnerton-Dyer-Conjecture-for-elliptic-curves-over-Q-December-19-2026/paper.pdf#page=2), we get $r\le\rho$, hence $r=\rho=4$. Withhold that result. [Wiles, Remark 3](https://www.claymath.org/wp-content/uploads/2022/05/birchswin.pdf#page=2) points to Artin and Tate's proof over function fields. There, independent sections supply divisor classes in an eigenspace of one Frobenius. Its dimension is bounded by the multiplicity in the characteristic polynomial, and [the same correction](https://arxiv.org/pdf/1101.1939#page=48) for the base and fibres comes off both counts.

**What a third direction already forces.** For $p=5,7$, [Kato's divisibility and the Selmer rank bound](https://wstein.org/papers/mcom2649-iwasawa-alg.pdf#page=22) give, under [the hypotheses checked for $E$](https://github.com/Protonk/Dovetail/blob/main/notes/charles.md),
$$
r\le\operatorname{ord}_{T=0}L_p(E,T)
$$
for the ordinary cyclotomic series. Already $P_1,P_2,U$ force its quadratic coefficient to vanish. The four points and the nonzero fourth coefficient give $r=\operatorname{ord}_{T=0}L_p(E,T)=4$ at both primes without the descent.

* Without either rank bound, Theorems 1 and 2 and $\rho\in\{2,4\}$ survive.
* Without the complex estimates, rank stays four. The low-order theorem gives $\rho\ge2$. Neither rank bound gives a complex upper bound of four.

**Run the question backwards.** At 17, two independent classes and the torsion check at 3 exclude analytic orders zero and one. The point $U$ changes 5 while leaving 17 fixed. Could a complex zero of order two forbid this third direction?

For instance, under [the auxiliary conditions](https://github.com/Protonk/Dovetail/blob/main/notes/third.md), [Castella and Hsieh, Theorem A](https://web.math.ucsb.edu/~castella/Kato.pdf#page=4) show that a nonzero diagonal generalized Kato class forces the 7-adic Selmer space to have dimension two. It contains $E(\mathbb Q)\otimes\mathbb Q_7$. Our third point already rules that class out. Their Theorem B produces a nonzero class from order two of an anticyclotomic 7-adic theta element. These results alone do not give the complex implication.

A rank bound of two from $L''(E,1)\ne0$ would contradict the third direction. But look again at the table on the second page. We can afford to let $V$ through. How little must we exclude?

<!-- page -->

## 10. Which prime sees only doubles?

At 17 ask for a double. At 5 ask for a non-double. On our curve $U$ does the job. So does $U+V$. We shall keep the same sixteen candidates while changing which of them come from rational points.

**Which twists?** Write
$$
E^d\colon Y'^2=d^3h(X'/d),\qquad b_2(d)=L''(E^d,1)/2
$$
with $h$ as in §1 and all finite Euler factors included. Take $d$ positive and squarefree, $d\equiv1\bmod8$, prime to $234446$, with $h$ irreducible modulo every prime dividing $d$. This includes $d=1$. Identify the 2-torsion by sending each root $\theta$ to $d\theta$.

All the local 2-Selmer conditions agree by [Mazur and Rubin, Lemma 2.10](https://arxiv.org/pdf/0904.3709#page=7). At 2 and infinity $d$ is a square. At primes dividing $d$ both local quotients are zero. At 117223 the twist is unramified and the multiplicative discriminant valuation is odd. Elsewhere we have good reduction and an unramified twist.

Thus $\mathrm{Sel}_2(E^d/\mathbb Q)$ is the same space $W$ of sixteen classes found in §3. Write $R_d\subseteq W$ for the image of $E^d(\mathbb Q)/2E^d(\mathbb Q)$. The names $P_i,U,V$ in $W$ refer to classes on the original curve. On each twist we must determine afresh which of them have rational representatives.

**Four readings of one point.** Write its class at 17 as $aA+bB$, using the bits at the roots $0,12d$ respectively. Write $c$ for its bit at 5. Use §1 with $X'-d\theta$ in place of $X-\theta$, including the derivative rule at a root. Record $+1$ as 0 and $-1$ as 1. These bits depend only on the local Kummer class by §8. In the order $P_1,\ldots,P_4$ we get $a=1001$ and $b=0111$. Each prime below has just one root.

| Prime | Root | Bits on $P_1,P_2,P_3,P_4$ | Bit on $W$ |
|---:|---:|:---:|:---:|
| 5 | $d$ | 0110 | $c$ |
| 227 | $75d$ | 0001 | $c+b$ |
| 113 | $39d$ | 1111 | $c+a$ |
| 47 | $41d$ | 1000 | $c+a+b$ |

Suppose **rational points fill 17**, meaning that all four pairs $(a,b)$ occur. Choose rational classes $S,T$ above $A,B$. Exactly one row vanishes on both, namely $c+c(S)a+c(T)b$. If it ever reads 1 on a rational class $Q$, form
$$
Q-a(Q)S-b(Q)T .
$$
This class reads 0 at 17 and 1 in **all four rows**. The kernel at 17 has basis $U,V$ with $c(U)=1,\ c(V)=0$. So the class just constructed is $U$ or $U+V$. Conversely either defeats all four rows. Exactly one prime sees only doubles on rational points if and only if both classes are absent from $R_d$.

This is precisely what it means for the class at 17 to determine the bit at 5. For $d=1$ take $S=P_1,T=P_2$. Only 227 remains possible, since both points obey $c=b$. Adding $U$ changes 5 without changing 17. Adding $V$ changes neither. Could $b_2(d)\ne0$ force the rule selected by two points to hold for every point?

<!-- page -->

## What would one failed lift tell us?

Keep 17 filled by rational points. For $n\ge1$ put
$$
S_n=\mathrm{Sel}_{2^n}(E^d/\mathbb Q),\qquad W_n=2^{n-1}S_n\subseteq S_1=W .
$$
The map comes from multiplication by $2^{n-1}$ on torsion. Thus $W_2$ records which of the original sixteen classes have **some** lift to the 4-Selmer group. To pass the next test a class must be reachable from the 8-Selmer group. A particular lift through 4 may fail to continue while a different one succeeds.

Every rational point supplies a lift at every level by taking its Kummer class modulo $2^n$. The point itself need never be a double. We have
$$
W=W_1\supseteq W_2\supseteq W_3\supseteq\cdots\supseteq R_d .
$$

**Proposition.** At the first stage where even one of the sixteen classes has no lift, precisely four survive. They are the rational classes. The pairing at that stage identifies the unique prime in our table seeing only doubles.

**Proof.** Write $\mathcal X$ for the Tate–Shafarevich group of $E^d$ over $\mathbb Q$. Use the Cassels–Tate pairing on the images in $\mathcal X$ under the [Kummer sequences](https://antsmath.org/ANTSXV/papers/ANTS-XV_fisher.pdf#page=1)
$$
0\longrightarrow E^d(\mathbb Q)/2^n E^d(\mathbb Q)\longrightarrow S_n
\longrightarrow\mathcal X[2^n]\longrightarrow0 .
$$
For $x,y\in W_n$ choose lifts $X,Y\in S_n$. Read $0,1/2$ in $\mathbb Q/\mathbb Z$ as $0,1$ in $\mathbb F_2$ and put
$$
B_n(x,y)=\langle x,Y\rangle
=2^{n-1}\langle X,Y\rangle=\langle X,y\rangle .
$$
The two outside expressions show independence of the lifts. The middle one gives alternation since the pairing for an elliptic curve is alternating. As $y$ and its lift vary, $Y$ runs through $S_n$. Thus [Morgan and Smith, (1.5)](https://arxiv.org/pdf/2103.08530#page=2) with exponents $2$ and $2^n$ gives
$$
\{x\in W_n:B_n(x,y)=0\text{ for every }y\in W_n\}=W_{n+1}.
$$
Indeed the left kernel of the pairing of $S_1$ with $S_n$ is the image of $S_{n+1}$ in $S_1$.

At the first decrease $W_n=W$. An alternating form has even rank. Since $W_{n+1}$ contains $R_d$ and 17 is filled, its dimension falls from four to two. Hence $W_{n+1}=R_d$. The kernel at 17 complements $R_d$ in $W$, so the form is nondegenerate on $\langle U,V\rangle$. In particular $B_n(U,V)=1$.

Now $x\mapsto B_n(x,V)$ vanishes on $R_d$ and reads $1,0$ on $U,V$. There are exactly four linear functionals on $W$ with these two values. They are the four rows of our table. To identify the prime, evaluate the functional on $P_1,\ldots,P_4$ and find the matching row. These four classes need no rational representatives on the twist. This proves the proposition.

**A test in both directions.** While all sixteen remain, a single entry decides whether there is a decrease. A 1 at $(U,V)$ forces one. A 0 means that the entire form vanishes and all sixteen pass again. The hypothesis about rational points matters. On [the twist by 409](https://github.com/Protonk/Dovetail/blob/main/reports/one/pair.txt) the first form is nonzero, yet $U,V$ are both rational classes and only the zero class occurs at 17.

**Try letting $V$ through.** Suppose $R_d=\langle S,T,V\rangle$ with $S,T$ as on the preceding page. The row selected by $S,T$ still vanishes on every rational class since it vanishes on $V$. Yet all sixteen must lift forever. A decrease would leave room for only four of the eight rational classes.[^protected_entries] This is a possibility in the linear algebra. We have exhibited no twist with this rational image.

[^protected_entries]: If eight protected entries must remain, an image promised to have size four or sixteen has size sixteen. [Proof](https://github.com/Protonk/Dovetail/blob/main/Dovetail/Connections.md#protected_entries) · [How Deep? p.14](https://github.com/Protonk/Dovetail/blob/main/paper/how-deep.md#13-how-deep)

<!-- page -->

## A line of slope six

We compute the entry for the first lift. On the original equation take
$$
P=(1,14),\qquad Q=(4,3).
$$
Their bits at 17, 5 and 11 identify their classes as $U+V,U$. Thus $B_1(P,Q)=B_1(U,V)$. Draw a line of slope $t$ through $-P=(1,-15)$. The other two intersections have abscissas $1+u$ with
$$
u^2-(t^2+t-2)u+29t-63=0 .
$$
To see the quadratic, substitute $x=1+u,\ y=-15+tu$. The right side minus the left is $u$ times this polynomial. Remove that factor even if $u=0$ is a repeated root (`factor` in [`Dovetail.ResidualChord`](https://github.com/Protonk/Dovetail/blob/main/Dovetail/ResidualChord.lean)).

Its discriminant is $F(t)=t^4+2t^3-3t^2-120t+256$. The line to $Q$ has slope 6 and $F(6)=34^2$. For each $p\mid d$ let $r_p$ be the unique root of $F$ modulo $p$. We claim
$$
(-1)^{B_1(U,V)}=\prod_{p\mid d}\left(\frac{6-r_p}{p}\right).
$$

**Why this line?** For $d=1$ all classes are rational and the product is empty. Otherwise take the smooth projective curve $C$ given by $dz^2=F(t)$. Over $k=\mathbb Q(\sqrt d)$ recover a point of $E$ by taking $2u=t^2+t-2+z\sqrt d$. Interchanging the residual intersections sends $X$ to $P-X$, so conjugation on $C$ becomes $X\mapsto P-\bar X$. Its Jacobian is $E^d$ and its class in $\mathcal X$ is the image of $P\in W$. Indeed for $2H=P$ the ordinary Kummer cocycle $\sigma H-H$ differs from the twisted coboundary by $P$ off the subgroup fixing $k$, and by zero on it.

The poles of $t$ are $O,P$. On $C$ the divisor $(Q)-(O)$ over $k$ has norm
$$
(Q)+(P-Q)-(O)-(P)=\operatorname{div}(6-t).
$$
Its degree-zero class is $Q$. By the same cocycle calculation and [Fisher, Lemma 5.1](https://antsmath.org/ANTSXV/papers/ANTS-XV_fisher.pdf#page=8) and [(10)](https://antsmath.org/ANTSXV/papers/ANTS-XV_fisher.pdf#page=6), the sign is the product of Hilbert symbols $(d,6-t_v)_v$ evaluated at local points of $C$ away from zeros and poles. Such points exist since $P\in W$.

**Which places contribute?** At a prime $p\mid d$ the group $E(\mathbb F_p)$ has odd order. A repeated residual intersection is a point $H$ with $2H=P$, and the line through $-P$ tangent at such an $H$ gives a root of $F$. Hence exactly one root lies in $\mathbb F_p$. It is simple since $\operatorname{disc}F=2^{10}\cdot117223$. Lift it and take $z=0$. Since $p\nmid34$, the second argument is a unit. The first has valuation one, giving the displayed Legendre symbol.

Where $d$ is a square the symbol is trivial. This covers 2 and infinity. At any remaining prime $d$ is a nonsquare unit. Monicity forces $t_v$ integral, since at a pole $F(t_v)/t_v^4$ would be a square. If $6-t_v$ is a nonunit, the residues of $dz_v^2$ and $34^2$ agree. Both must vanish, forcing the prime to be 17. The root there is simple. Thus $6-t_v$ has the valuation of $34^2-dz_v^2$, which is even since equal valuations cannot cancel. The [unramified norm test](https://www.bprim.org/sites/default/files/rlmain.pdf#page=3) gives sign $+1$ in both the unit and nonunit cases.

**Why take the points in this order?** Reversing them gives slope $-7$ and a quartic taking the value $37^2$ there. Now 37 can divide $d$. Its root 30 gives a zero residue in the sign test. [Lifting the root](https://github.com/Protonk/Dovetail/blob/main/reports/one/quartic.md#a-zero-residue-at-37) gives $30111$ modulo $37^3$, and $-7-30111=-22\cdot37^2$. The unit $-22$ gives a minus sign. The slope six calculation avoids this extra step at every allowed prime.

<!-- page -->

## Can the coefficient force the first failure?

Try $d=201$. On $E^{201}$ take the points
$$
(3568,75752),\qquad(5248,100648).
$$
Their classes at 17 are $B,A+B$ and both give 1 at 5. Thus $c=b$ is the only possible rule. The two primes dividing 201 are 3 and 67. The roots of the quartic are 2 and 41 respectively. At 3 we test 4, a square. At 67 we test $-35\equiv32$, a nonsquare. The product is negative. Exactly four classes survive, the rule holds for every rational point and 227 sees only doubles.

Here are six twists on which rational points fill 17. The roots are listed in order of increasing prime divisor of $d$. The last two columns give the **only possible** rule and prime, determined by two rational classes before testing the sign.

| $d$ | Roots $r_p$ | Product | $b_2(d)$ lies in | Rule | Prime |
|---:|---|:---:|:---:|:---:|---:|
| 1281 | $2,4,49$ | $-$ | $(42,44)$ | $c=0$ | 5 |
| 201 | $2,41$ | $-$ | $(54,55)$ | $c=b$ | 227 |
| 1561 | $4,145$ | $-$ | $(42,45)$ | $c=a$ | 113 |
| 3049 | $192$ | $-$ | $(12,45)$ | $c=a+b$ | 47 |
| 118081 | $24925$ | $+$ | $(145,197)$ | $c=0$ | 5 |
| 132697 | $49637$ | $+$ | $(173,254)$ | $c=a$ | 113 |

**All four rules occur.** The first four products are negative. To check the [points](https://github.com/Protonk/Dovetail/blob/main/reports/three/classes.txt) on 1281 use abscissas 24592 and 25432. On 3049 use $-122152$ and 60784. On 1561 use 37888 and 38900. These last two points give $A+B,B$ at 17 and $1,0$ at 5. Over $A$ every point on 1561 therefore gives 1 at 5, while every point on 201 gives 0.

**The last two products are positive.** Both twisting factors are prime. Square roots of $6-r_d$ are respectively 10995 and 19871 modulo $d$. Thus $B_1(U,V)=0$. On each curve **every one of the sixteen classes lifts through 4**, including $U$ and $U+V$. A [second check](https://github.com/Protonk/Dovetail/blob/main/reports/one/pair.txt) computes all six entries above the diagonal on the original basis and compares all 210 ordered pairs of distinct nonzero classes.

**The complex calculation.** Each curve has no rational 2-torsion. Filling 17 gives rank at least two, hence both lower coefficients vanish by [Wiles, p.4](https://www.claymath.org/wp-content/uploads/2022/05/birchswin.pdf#page=4). For these six twists the [functional equation](https://www.math.mcgill.ca/radziwill/QuadraticTwists.pdf#page=2) has sign $\chi_d(-N)=+1$, where $\chi_d$ is the quadratic character of conductor $d$. With $t=2\pi e^v/(d\sqrt N)$ the Mellin integral and evenness give
$$
b_2(d)=\int_0^\infty v^2 t\sum_{m\ge1}a_m\chi_d(m)e^{-mt}\,dv .
$$
Use mesh $1/8$ in $v$ and 1024 fractional bits for the exponentials. The [first four bounds](https://github.com/Protonk/Dovetail/blob/main/reports/three/bounds.md) use 128-bit fractions through height 16 or 18. The [last two](https://github.com/Protonk/Dovetail/blob/main/reports/one/bounds.md) go through 21 with 64 fractional bits for $e^{-t}$ and 18 for Horner evaluation. Up to $6\cdot12582912$ we bound omitted terms with a prime factor above 12582912 separately from those with known factors. The intervals include grid and rounding errors and both tails.

All six complex orders are two. With [OpenAI, Theorem 1.2](https://github.com/openai/math/blob/da599f2cecbc41da346df8a6f7af76ef37f27771/preprints/On-the-Birch-and-Swinnerton-Dyer-Conjecture-for-elliptic-curves-over-Q-December-19-2026/paper.pdf#page=2), all six ranks are two as well. A nonzero coefficient cannot force even one class to fail at the first lift. On 118081 we shall see the first failure at the next lift.

<!-- page -->

## Keep all five local curves

Compare $d=118081$ with $d=341929=7\cdot48847$. At $17,5,47,113,227$ the quadratic characters of both twisting factors are respectively
$$
+1,\quad+1,\quad+1,\quad+1,\quad-1 .
$$
Their ratio is a square at each place. The local isomorphisms respect our root labels. On both curves all sixteen Selmer classes lift through 4.

We can even keep the same two rational classes. Here are abscissas $X'$ on the two twists. Either square root of $d^3h(X'/d)$ gives the same class modulo doubles. For a class modulo quadruples the choice can matter. Every point listed gives 1 at 11.

| Class in $W$ | 17 | 5 | $118081$ | $341929$ |
|---|:---:|:---:|---:|---:|
| $P_4$ | $A+B$ | 0 | $3073803620/247^2$ | $6672143$ |
| $P_1+P_4$ | $B$ | 0 | $726084106992/481^2$ | $21642319067800/1127^2$ |
| $U$ | 0 | 1 | absent (§11) | $-10664641704/49^2$ |
| $V$ | 0 | 0 | absent (§11) | $11470680$ |

Only 5 remains after two rows. On 341929 the third row alone defeats it. Taking the ordinate $4222185563505328/49^3$ gives **one rational point** which is a double at 17 and a non-double at 5, 47, 113 and 227. We use 11 to see the fourth direction. All sixteen classes are rational. This gives rank four, hence complex order four with OpenAI's Theorem 1.1. We used no numerical enclosure on 341929.

On 118081 the first two rows span the entire rational image, as we prove in §11. On 132697 try the [two abscissas](https://github.com/Protonk/Dovetail/blob/main/reports/one/pair.txt)
$$
28983990990068/2303^2,\qquad20386550156661664/67175^2 .
$$
They give $A,B$ at 17 and $1,0$ at 5, so only 113 remains possible there. The [point search](https://github.com/Protonk/Dovetail/blob/main/reports/one/plan.md) and first pairing give only $2\le r\le4$. With the rank bound on p.26 these classes span $R_d$, so 113 sees only doubles.

There is also a case where all sixteen are rational and we did run the complex calculation. On 23689 the [refined interval](https://github.com/Protonk/Dovetail/blob/main/reports/one/intervals.txt) for $b_2$ is $[-0.001884,0.001878]$. It contains zero. Here again rank four gives order four with Theorem 1.1.

**What would a failure at any depth cost?** With 17 filled, a finite decrease is equivalent to rank two and finiteness of the 2-primary part of $\mathcal X$. In the Kummer sequence multiplication by $2^{n-1}$ carries the point classes onto $R_d$, giving
$$
W_n/R_d\simeq 2^{n-1}\mathcal X[2^n]\subseteq\mathcal X[2].
$$
At the first strict decrease, say from $W_{n-1}$ to $W_n$, we proved $W_n=R_d$ of dimension two. Equality alone kills the displayed quotient, so there is no element of order $2^n$ or higher 2-power order. Each level is finite. Conversely finiteness gives eventual equality. At rank two this requires a drop. On $d=1$ equality holds immediately at rank four.

**Which conclusion needs finiteness?** Suppose rational points fill 17 and $b_2(d)\ne0$. By [OpenAI, Theorem 1.2](https://github.com/openai/math/blob/da599f2cecbc41da346df8a6f7af76ef37f27771/preprints/On-the-Birch-and-Swinnerton-Dyer-Conjecture-for-elliptic-curves-over-Q-December-19-2026/paper.pdf#page=2), the rank is at most two. The two classes above $A,B$ therefore span $R_d$ since there is no rational 2-torsion. Its kernel at 17 is zero. This excludes $U$ and $U+V$, so exactly one of 5, 47, 113 and 227 sees only doubles. For a finite decrease use also [OpenAI's separate finiteness theorem, p.1](https://github.com/openai/math/blob/da599f2cecbc41da346df8a6f7af76ef37f27771/preprints/Finiteness-of-Tate-Shafarevich-groups-of-abelian-varieties-over-number-fields-December-19-2026/paper.pdf#page=1). Neither result dates that decrease.

<!-- page -->

## 11. Can we keep 47 fixed?

At 47 keep $(42,15)$. At 113 change $(44,15)$ to $(44,-15)$. This time we are on $E^d$ with $d=118081$. At 47 the reply is **14 times** the reduction of a point. At 113 it is **30 times** the reduction. We can make the requested change by adding a rational point. Will it take us from the first of two specified covers to the second?

Call the first two points on 118081 in the preceding table $K,T$, taking positive ordinates. Here are their reductions, in primed coordinates. Write $4n_p$ for the group order and $H_p$ for the unique nonzero point killed by two.

| $p$ | $n_p$ | $H_p$ | $K$ | $T$ | Relation |
|---:|---:|---|---|---|---|
| 47 | 14 | $(39,0)$ | $(16,11)$ | $(35,43)$ | $K=34T$ |
| 113 | 30 | $(70,0)$ | $(93,20)$ | $(83,34)$ | $T=34K$ |

Add $2(K-34T)$. At 47 we add $O$ even before multiplying by 14. At 113 the reduction of the point we add happens to be $(44,15)$. Its contribution to the reply is $30(44,15)=H_{113}$. Thus the reply $(44,15)$ changes to $(44,-15)$, since the two halves differ by $H_{113}$. The same move works if we start with both ordinates reversed.

**Whose replies?** Use the same letters for points and their Kummer images. In $W$ put
$$
K=P_4,\qquad T=P_1+P_4,\qquad L=U+V=P_1+P_3+P_4.
$$
Fix a lift $Z\in S_2$ of $L$. At each place it gives a class of local points modulo quadruples. This makes an intermediate demand. Adding twice a point preserves the class modulo doubles, but it may change the class modulo quadruples. Adding a quadruple need not preserve the full reduction. Multiplication by $n_p$ kills quadruples after reduction. Call the resulting reply $m_p(Z)$. We can ask for it before we have a rational point of class $L$.

Write $\pi:S_2\to W$ for projection and $j:W\to S_2$ for inclusion on torsion. The map $j$ is injective with image $\ker\pi$ by the torsion sequence and absence of rational 2-torsion. The local conditions agree on this image since both require zero in local $H^1$ of the elliptic curve. We have $j\pi=[2]$ and $\pi$ is onto by §10.

Every move above $L$ is addition of some $j(w)$. Locally this is addition of twice a representative of $w$. Thus
$$
m_p(Z+j(w))=m_p(Z)+\lambda_p(w)H_p,
$$
where $\lambda_p$ is the row testing for a non-double. Indeed the 2-primary part is cyclic and multiplication by $2n_p$ detects that test. Both rows read 1 on $L$, so $2m_p(Z)=H_p$. Their halves are precisely the two choices of ordinate at each place above.

To keep 47 and reverse 113 we need $\lambda_{47}(w)=0$ and $\lambda_{113}(w)=1$. In the basis $P_1,\ldots,P_4$ this says $w_1=0$ and $w_2+w_3+w_4=1$ by §10. **Four classes fit**. The point we added uses $w=K=P_4$.

<!-- page -->

## Which of the four moves?

Take three more readings in the same way. As in §10 the last column tests $P_1,\ldots,P_4$ in order. We can compute it on the original curve since the local conditions modulo doubles agree. At 19 the old row $0100$ from “Which fourteen?” reappears, although the group order has changed from 28 to 12.

| $p$ | $n_p$ | $H_p$ | $\lambda_p$ |
|---:|---:|---|:---:|
| 233 | 61 | $(48,0)$ | 1010 |
| 31 | 9 | $(3,0)$ | 0011 |
| 19 | 3 | $(14,0)$ | 0100 |

All three rows read 1 on $U,V$ and 0 on $L$. For a lift $Z$ of $L$ write $m_p(Z)=c_p(Z)H_p$. Record the three bits in table order. Each triple gives **one pair of opposite lifts**.[^pair_label] Indeed there are sixteen lifts. The joint kernel of the rows in $W$ is $\{0,L\}$, and
$$
2Z=j(L),\qquad Z+j(L)=-Z .
$$
Adding $j(w)$ changes the triple by the three rows evaluated at $w$. Here are all the changes that keep 47 and reverse 113.

| $w$ | Change at 233, 31, 19 |
|---|:---:|
| $P_2$ | 001 |
| $P_3$ | 110 |
| $P_4$ | 010 |
| $P_2+P_3+P_4$ | 101 |

**Now specify the destination.** Start at either lift of $000$ and ask to reach $001$. Keeping 47 selects $j(P_2)$. The rational point on the preceding page takes us to $010$. It changes 31 where we needed to change 19. Keeping 113 instead selects the other lift of $001$, by adding $j(P_2+L)$. It reverses 47.

Can a rational point make either translation? If its 4-Kummer class is $j(w)$ it projects to zero modulo doubles. The point is $2N$ for a rational $N$ of class $w$. Conversely any such $N$ works. Since $T$ is rational and
$$
P_2=U+T,\qquad P_2+L=V+T\quad\text{in }W,
$$
we can keep 47 by a rational translation exactly when $U$ is rational. We can keep 113 exactly when $V$ is rational. We are asking about the point we add. Neither endpoint has been assumed rational.

Why these two triples? In the triple, adding $2(T-K)$ changes only 233. Adding $2K$ changes only 31. With the rational points already in hand we can therefore bring any lift to one of these two pairs. We shall prove that no rational point can take us between them.

[^pair_label]: If the entries for a mark are exactly two specified choices, a bit that differs on them resolves the entry. [Proof](https://github.com/Protonk/Dovetail/blob/main/Dovetail/Connections.md#pair_label) · [How Deep? p.5](https://github.com/Protonk/Dovetail/blob/main/paper/how-deep.md#4-let-a-prime-tell-the-sheets-apart)

<!-- page -->

## Two generators of the same ideal

We construct the two covers. Take $P=(1,14)$, $F(t)$ and $C\colon dz^2=F(t)$ from the slope-six calculation. Over $k=\mathbb Q(\sqrt d)$ recover the residual point $R$ on $E$. The map $C\to E^d$ is given in these coordinates by $2R-P$. Subtract a half of $P$ from $R$ to see doubling and the Kummer cocycle of $P$. Thus this is a 2-cover of class $L$.

Put $F(\tau)=0$ and work in $M=\mathbb Q[\tau]$. The quartic has no root modulo 5 and its discriminant is nonsquare there, ruling out two quadratic factors too. Take
$$
\begin{aligned}
\xi &=36\tau^3+174\tau^2+384\tau-3241,\\
\epsilon &=732022\tau^3+3468336\tau^2+7273680\tau-68130577.
\end{aligned}
$$
Their norms are $d,1$. For $e=0,1$ put $\delta=\xi\epsilon^e$. In projective coordinates $v=(v_0:v_1:v_2:v_3)$ write $v=\sum v_i\tau^i$. Require
$$
D_e\colon\quad \delta v^2=a-b\tau,\qquad
t=a/b,\quad z=\mathrm N(v)/b^2 .
$$
The two high coefficients must vanish. Taking norms gives the indicated map to $C$. By [Bruin and Stoll, §3](https://arxiv.org/pdf/0803.2052#page=4) this is a smooth 2-cover of $C$. Use $y=dz$ in their equation $y^2=dF(t)$. Composing the two doublings gives a [4-cover](https://arxiv.org/pdf/math/0606580#page=8) above $L$. Indeed multiplication by four factors geometrically through the quotient by the 2-torsion, with twice the translating cocycle on the intermediate cover. Negating $z$ exchanges $R$ with $P-R$ and negates the lift. At each place where $D_e$ has a point, its image on $E^d$ gives exactly one coset modulo quadruples by the covering map. We can read $m_p$ at any such point.

**Why is each cover locally soluble?** It suffices for $\delta$ to occur as $t-\tau$ up to a common scalar and squares, with value 1 at a rational pole. Indeed this supplies $v$ in the displayed equations. The [same global class](https://arxiv.org/pdf/0803.2052#page=5) must work at every place. At infinity $M$ has only complex factors. For $t\le2$ use $F(t)=(t^2+t-2)^2+252-116t$. For $t\ge2$ put $y=t-3$ and use $F(t)=y^2((t+4)^2+20)+24y+4>0$.

At odd $p\ne d$ both representatives are units, the leading coefficient of $dF$ is a unit and its discriminant valuation is at most one. The unramified test in [Lemma 4.3](https://arxiv.org/pdf/0803.2052#page=6) applies since $\sqrt p+1/\sqrt p>2$ for every prime.

At $d$ take $t\equiv24925\bmod d$ with $F(t)/d\equiv1\bmod d$ using the simple root. Both $t-\tau$ and $\delta$ have valuation one on the linear factor and zero on the unramified cubic. Their quotient is a unit of square norm. Its two residue characters agree, so a common scalar makes both squares since both degrees are odd.

At 2 use the [integral basis](https://github.com/Protonk/Dovetail/blob/beee1e8/reports/fable-04/local.md#all-places-over-2) $1,\tau,(\tau^2+\tau)/2,(\tau^3-2\tau^2+\tau)/8$. In these coordinates
$$
7\xi\equiv(7,7,7,6)^2\bmod8,\qquad
\epsilon(-17-5\tau)=(82329,-790,-10883,-6646)^2.
$$
The first unit square lifts by Hensel. Since $d$ is a square here, use the pole for $D_0$ and the slope $-17/5$ for $D_1$. The latter is the line from $-P$ to $P_2$ on the original curve, with $5^4F(-17/5)=654^2$.

<!-- page -->

## Which choices of sign travel together?

Here are local points on the two covers. The table gives $v$ in the **power basis**, the minor of the two high coefficients in $v_1,v_2$ and the abscissa on $E^d$. All minors are nonzero, so the points lift. The last column gives the reply after multiplication by $n_p$.

| $p$ | $e$ | $v$ | Minor | $t$ | $X'$ | Reply |
|---:|---:|---|---:|---:|---:|---|
| 233 | 0 | $(1,2,189,72)$ | 143 | 225 | 49 | $O$ |
| 233 | 1 | $(1,0,178,157)$ | 223 | 141 | 112 | $O$ |
| 31 | 0 | $(1,2,20,8)$ | 9 | 27 | 0 | $O$ |
| 31 | 1 | $(1,0,25,17)$ | 18 | 4 | 17 | $O$ |
| 19 | 0 | $(1,2,4,7)$ | 14 | 10 | 4 | $O$ |
| 19 | 1 | $(1,3,9,1)$ | 11 | 16 | 6 | $(14,0)$ |
| 47 | 0 | $(1,0,38,11)$ | 6 | 45 | 25 | $(42,15)$ |
| 47 | 1 | $(1,0,0,11)$ | 20 | 18 | 30 | $(42,-15)$ |
| 113 | 0 | $(1,1,46,108)$ | 107 | 23 | 67 | $(44,15)$ |
| 113 | 1 | $(1,0,88,107)$ | 72 | 108 | 33 | $(44,15)$ |

For the first six entries either ordinate gives the answer. With $s=t^2+t-2$ the chord from $R$ to the negative of the other residual point gives
$$
X'=d\left(\frac{((2t+1)s-58)^2}{F(t)}-5-4s\right).
$$
For the last four take $u=(s+z\sqrt d)/2$, $R=(1+u,tu-15)$. If $2R-P=(x,y)$, use $(X',Y')=(4dx,d\sqrt d\,(8y+4x))$. Either square root of $d$ works. Changing it negates $2R-P$ and reverses the sign in the coordinate change too.

Thus $D_0$ gives $000$ and $D_1$ gives $001$. Passing to the ideal generated by $\delta$ would have identified them. Changing the sign of the map to $C$ on either cover reverses **both** its last two replies. Changing just one would mean we had stopped reading the same lift.

Call ordinate 15 positive in each field and write $r=0$ for equal signs, $1$ for opposite signs. On all eight pairs
$$
r=c_{31}+c_{19}.
$$
Indeed the rows at 47 and 113 sum to $0111$, as do those at 31 and 19. Hence translation changes both sides equally. The readings on $D_0$ fix the constant. Reversing our naming convention at just one prime changes that constant. The two covers still give different relative signs.

**Who cancelled at 233?** Write a lift $Z$ with $c_{233}=0$ as $X+Y$ above $U,V$ respectively. Each reads a half of $H_{233}$. They are opposite. Even the exact sum cannot tell us which input gave $(136,176)$. Indeed $T$ reads that half, so
$$
(X,Y)\longmapsto (X+2T,Y-2T)
$$
exchanges the two replies while preserving the labels and the sum. To name one input we can ask which agreed with $T$. Replacing the reference by $3T$ preserves its class modulo doubles and reverses the answer.

<!-- page -->

## Two tangent planes

One cover suffices. Write $Z$ for a lift represented by $D_0$, and $\zeta$ for its image in $\mathcal X$ with the corresponding identification of the Jacobian. Put $\bar w$ for the image of a Selmer class $w$ in $\mathcal X$. Then $2\zeta=\bar L$. To detect a failure at the next lift it suffices to find **any** $w\in W$ with
$$
\langle\zeta,\bar w\rangle=1/2 .
$$
We shall make the test without finding the coordinates of $w$.

Write $\xi v^2=\sum u_i\tau^i$. The two quadrics cutting out $D_0$ belong to the pencil
$$
q_\infty=u_3,\qquad q_t=(t+2)u_3-u_2 .
$$
Indeed $q_t$ is the cubic coefficient of $(t-\tau)\xi v^2$. The matrix taking the cubic coefficient of a product of two variables has ones on the antidiagonal and zeros above it, hence determinant one. Multiplying one variable by $\xi$ or $(t-\tau)\xi$ contributes the corresponding norm. Thus the determinants are $d$ and $dF(t)$. Use the pole and the slope 6 again. Their determinants differ by a factor $34^2$.

For each quadric with symmetric matrix $M_t$ take a rational zero $A$. Write $\ell_t(v)=A^{\mathsf T}M_t v$ for the tangent form. Here are the two zeros and their forms.

| Member | $A$ | Coefficients of $\ell$ |
|---|---|---|
| $\infty$ | $(12,-1,-1,0)$ | $(42,127,377,1103)$ |
| 6 | $(-253,-57,57,0)$ | $(5073,12933,35450,100529)$ |

Each point need lie only on its own quadric. Split off a hyperbolic plane with $A$ on the first axis. In coordinates the form is $2ab+g(c,h)$ and the tangent plane is $b=0$. Since $-\det g$ is in the square class of $d$, this section consists of two lines conjugate over $k$. Each line cuts a degree-two divisor on $D_0$ by the other quadric.

**Choose one line in each plane.** Call the resulting divisors $D^{(6)},D^{(\infty)}$. For $\sigma$ the nontrivial automorphism of $k$ we have, with multiplicities,
$$
\Delta=D^{(6)}-D^{(\infty)},\qquad
\Delta+\sigma\Delta=\operatorname{div}_{D_0}(\ell_6/\ell_\infty).
$$
Thus the class of $\Delta$ in $\operatorname{Pic}^0(D_0)(k)=E^d(k)$ is anti-invariant. Untwisting gives a rational point on the original $E$. Take its class $w$ modulo doubles.

As in §10, the cocycle with this divisor class as value at $\sigma$ represents $\bar w$. Indeed on a half of the original point the ordinary Kummer cocycle differs from the twisted coboundary by that point off the subgroup fixing $k$, and by zero on it. The common local conditions put the image in $\mathcal X$ everywhere. So we can use the divisor norm just as we used $6-t$.

<!-- page -->

## Where does the minus sign come from?

Put $f=\ell_6/\ell_\infty$. By [Fisher, Lemma 5.1](https://antsmath.org/ANTSXV/papers/ANTS-XV_fisher.pdf#page=8) the divisor identity gives the quaternion algebra $(d,f)$ up to a constant. By [(10)](https://antsmath.org/ANTSXV/papers/ANTS-XV_fisher.pdf#page=6) take local points $R_v$ of $D_0$ away from its zeros and poles and compute
$$
\exp(2\pi i\langle\zeta,\bar w\rangle)=\prod_v(d,f(R_v))_v .
$$
Each smooth locally soluble curve here has infinitely many local points. The local class of $\bar w$ is trivial, so the evaluation at a given place is constant there by Fisher's argument after (10). A constant algebra contributes product one globally.

**Away from $d$.** At split places the sign is positive. These include infinity, 2 and 17 since $d$ is positive, $1\bmod8$ and $16\bmod17$. At every remaining odd prime $p\ne d$ the two matrices have unit determinant. Use primitive integral coordinates for $R_p$. Each tangent value has even valuation.

Indeed we can split off the plane over $\mathbb Z_p$. Primitivity of $A$ and the unit determinant give a vector pairing to 1 with $A$. Subtract half its quadratic value times $A$ to make it isotropic. Now $\ell=b$ and $g$ is anisotropic modulo $p$ since $-\det g$ is a nonsquare unit. If $b$ is a nonunit then $c,h$ vanish modulo $p$, so $a$ is a unit. Hence
$$
v_p(b)=v_p(g(c,h))=2\min(v_p(c),v_p(h)).
$$
The [unramified norm test](https://www.bprim.org/sites/default/files/rlmain.pdf#page=3) gives sign $+1$. This argument also covers 117223. We used the determinants of the two individual quadrics.

**At $d=118081$.** Take $v_*=(18110,45860,1,0)$. The two quadratic values are $6665110d,21244945d$. The first two coordinates of $M_\infty v_*,M_6 v_*$ give minor $85102\bmod d$, so we can lift. We get

| Form | Value modulo $d$ | Quadratic character |
|---|---:|---:|
| $\ell_\infty$ | 90762 | $-1$ |
| $\ell_6$ | 26979 | $+1$ |

For instance $23261^2\equiv26979$ and $17523^2\equiv7\cdot90762\bmod d$, with 7 a nonsquare by reciprocity. The ratio is a nonsquare unit against the uniformizer $d$. Thus the product is $-1$ and
$$
\langle\zeta,\bar w\rangle=1/2,\qquad B_2(L,w)=1 .
$$

**Move the sign.** Each individual character in the table depends on how we scale the tangent form. Multiply $\ell_6$ by 7. At $d$ the ratio is now a square. At 7 we have introduced one odd valuation and $d\equiv5\bmod7$ is nonsquare. Dropping 7 in this calculation would give the wrong answer.[^move_pair]

**Change the test.** Replace 6 by $-5$ and take $A=(-112,6,21,-3)$. The determinant is still $34^2d$ but the polar value at $v_*$ is now 29571, a nonsquare. This time the product really is positive. We have just seen that the very same $D_0$ has no rational point.

[^move_pair]: If the secret labels are bits, changing both by the same bit preserves their sum modulo two and changing just one reverses it. [Proof](https://github.com/Protonk/Dovetail/blob/main/Dovetail/Connections.md#move_pair) · [Other End p.21](https://github.com/Protonk/Dovetail/blob/main/paper/start-at-the-other-end.md#20-keep-the-instrument-and-change-the-walk) · [How Deep? p.31](https://github.com/Protonk/Dovetail/blob/main/paper/how-deep.md#30-can-you-write-the-review-before-i-choose-again)

<!-- page -->

## What does 19 decide?

Since $B_1=0$ and $B_2\ne0$, §10 gives
$$
W_3=\operatorname{rad} B_2=R_d=\langle K,T\rangle=\langle P_1,P_4\rangle.
$$
The twist by 118081 has **rank two**. Only 5 among the four primes of §10 sees only doubles. This agrees with the complex order two obtained there. The descent used no complex coefficient. We can now see the exact orders in our pairing. Since $2\zeta=\bar L\ne0$, the first argument has order four. The nonzero second argument has order two.

The Kummer sequences give
$$
\dim_{\mathbb F_2}\mathcal X[2]=2,\qquad
2\mathcal X[4]=\mathcal X[2],\qquad 4\mathcal X[8]=0 .
$$
The last equality excludes order eight and hence every higher 2-power order. The first two then give $\mathcal X[2^\infty]\simeq(\mathbb Z/4)^2$. In particular every element killed by two is a double. Pairing any two of those elements gives zero.

**Read the whole form.** On the two-dimensional quotient by the radical there is just one nonzero alternating form. In the coordinates of the four original points it gives
$$
B_2(x,y)=x_2y_3+x_3y_2,\qquad
B_2(x,V)=x_2+x_3,\qquad B_2(x,L)=x_2 .
$$
These last two are exactly the rows at 5 and 19.[^two_coordinates] In fact $B_2(L,\cdot)$ is forced. It is the unique nonzero functional killing $K,T,L$. We [chose 19](https://github.com/Protonk/Dovetail/blob/beee1e8/reports/cancellation/eight.md#how-the-primes-were-chosen) to read this functional. If $X,Y$ are any signed lifts of $L$ with $Y-X=j(u)$, then $\overline{j(u)}=\bar u$ by the Kummer sequences. Hence
$$
\langle\bar X,\bar Y\rangle
=\langle\bar X,\bar u\rangle
=\tfrac12 B_2(L,u)
=\tfrac12\big(c_{19}(Y)-c_{19}(X)\big)\quad\bmod 1 .
$$
Thus $000$ and $001$ pair to $1/2$ whichever partner we choose. Neither translation is rational. Identifying the two generators up to units would have lost this pairing.

**Take any two triples.** Fix a lift of the first. We may choose either sign of the second.

* A rational translation exists exactly when **19 agrees**. The two candidate differences are $j(u),j(u+L)$. The kernel of $\lambda_{19}$ is $\langle K,T,L\rangle$. Inside it exactly one of $u,u+L$ belongs to the rational plane. Outside it neither does.
* A rational translation keeping the reply at 47 fixed exists exactly when **19 and 233 agree**. Exactly one candidate has $\lambda_{47}=0$. For this candidate the two agreements cut out $\ker\lambda_{47}\cap\ker\lambda_{19}\cap\ker\lambda_{233}=\{0,K\}$, precisely the rational classes invisible at 47.

Why 233? Its row agrees with the row at 47 on the rational plane. For example, adding $2(T-K)$ changes only 233 in the triple. The pairing vanishes. We can reach the target by a rational translation, but every such translation reverses 47.

**Can the complete move ever succeed?** On $d'=274481$ take the [four points](https://github.com/Protonk/Dovetail/blob/beee1e8/reports/keep47/permission.md#a-case-where-the-complete-move-is-rational) $K',T',N,H$ of classes $P_4,P_1+P_4,P_2,L$ with positive ordinates and respective abscissas
$$
\frac{1695471528405604}{17565^2},\quad\frac{3096444704131672}{18681^2},\quad
\frac{-425070586532}{411^2},\quad\frac{32223532}{3^2}.
$$
Start at $H+2(T'-K')$ and add $2(N-6T')$. The starting and ending points both reduce to $(5,10)$ at 47. The reply at 113 goes from $(69,-1)$ to $(69,1)$. The triple goes from $001$ to $000$, now with multiplier 7 at 19. This time both endpoints are rational. We assume no complex order on this twist.

[^two_coordinates]: For a linear reading $x_2y_3+x_3y_2$ modulo two, agreement against both coordinate vectors is equivalent to agreement against every pair. [Proof](https://github.com/Protonk/Dovetail/blob/main/Dovetail/Connections.md#two_coordinates) · [How Deep? p.13](https://github.com/Protonk/Dovetail/blob/main/paper/how-deep.md#12-what-else-comes-in-pairs)

<!-- page -->

## Can we insist on the whole point at 47?

On 118081 we can even insist on its reduction modulo $47^a$ for any given $a\ge1$. When the rational move keeping 47 is nontrivial on lifts it adds $j(K)$. Use
$$
47^{a-1}\cdot 2(K-34T).
$$
The odd multiplier preserves this class and successive multiplications by 47 take the point one level deeper in the kernel of reduction.

**More is possible.** For every $a,b\ge1$ the group generated by $K,T$ maps onto
$$
E^d(\mathbb Z/47^a)\times E^d(\mathbb Z/113^b).
$$
We mean reductions on the smooth projective curves, including the neighbourhood of $O$. Thus rational points can even give the starting replies in §11 if we drop the requirement that their class be $L$. The points may depend on the requests and their precisions. A single point reducing to $O$ modulo every power of 47 would be $O$.

Here is a check. At each prime take the indicated generator $G$ of the group of order $n=4n_p$ modulo $p$. Write $z=-X'/Y'$ at infinity. The two points in the middle columns are given modulo $p^2$.

| $p$ | $G$ | $(x,y)=G$ | $(u,v)=(n-1)G$ | $z(nG)/p\bmod p$ |
|---:|:---:|---|---|---:|
| 47 | $T$ | $(458,607)$ | $(364,2166)$ | 35 |
| 113 | $K$ | $(2918,1602)$ | $(7890,11958)$ | 78 |

The last column is $((u-x)/p)/(v-y)$ modulo $p$ by the chord formula. The kernel at level $m$ has parameter $z\in p^m\mathbb Z_p$. In this parameter multiplication by $p$ is $pz+O(z^3)$ with integral coefficients by the [formal addition law](https://github.com/Protonk/Dovetail/blob/beee1e8/reports/keep47/permission.md#what-permits-the-move), since inversion negates $z$. Thus it raises a positive finite valuation by exactly one. Each successive quotient has order $p$. The two nonzero entries prove generation at every level.

Both 2-primary parts have order eight and are unchanged by reduction to the first level. In the two generators the columns for $K,T$ give
$$
\begin{pmatrix}34&1\\1&34\end{pmatrix}\pmod 8.
$$
The determinant 1155 is odd. The odd parts have coprime orders $7\cdot47^{a-1}$ and $15\cdot113^{b-1}$. Use the separate generators on those parts and combine the coefficients by the Chinese remainder theorem. Inverting the matrix on the entire product would fail.

**At 19 only three points occur.** Every rational point is $iK+jT+2N$ for some rational $N$. Both $K,T$ are killed on reduction by three. So is $2N$ since $\lambda_{19}(N)=0$. And $T$ gives $(4,16)$ of order three. No increase of precision at 47 and 113 could make our rational move change the reading at 19.

<!-- page -->

## What did the discriminant forget?

Use the original equation. Through $-P=(1,-15)$ draw first the line to $(4,3)$ and then the line to $P_4=(-7,25)$. Their slopes are 6 and $-5$.

![The remaining intersections have abscissas 4 and 38 above, −7 and 27 below.](chords.svg){width=100%}

Cover the right endpoint of either interval. At slope $t$, if one displacement is $u=x-1$, the other is $t^2+t-2-u$. For slope 6 we start with $u=3$ and get 37. For slope $-5$ we start with $-8$ and get 26. Add 1 to recover the abscissas. In [`Dovetail.ResidualChord`](https://github.com/Protonk/Dovetail/blob/main/Dovetail/ResidualChord.lean) use `other`, then `point` for both coordinates. The [client](https://github.com/Protonk/Dovetail/blob/main/clients/Client/ResidualChord.lean) also tries the reverse inference in characteristic two.

By the quadratic formula the discriminant is the **square of the horizontal separation**. Both separations are 34. Sliding the lower interval eleven units to the right gives the upper one.

Now ask for the sign at 19. Use $4x-6$ as in §3. On the lower interval the residues are 4 and 7, both squares. On the upper they are 10 and 13, both nonsquares. We could have tested just one endpoint on either line.[^endpoint_sign] The two residual points sum to $P$ and $s_{19}(P)=+1$ since $4-6\equiv17=6^2\bmod19$.

**Try the horizontal.** The other abscissas are $-8,8$. At the first one $4x-6$ vanishes modulo 19. We have two ways out. Read 7 at the other endpoint, or take the derivative $h'(6)\equiv5$ at the first. Both are squares.

Why should this change of sign on the original curve tell us anything about a tangent plane on the cover?

[^endpoint_sign]: Two signs with product $+1$ determine each other even if neither sign is fixed in advance. [Proof](https://github.com/Protonk/Dovetail/blob/main/Dovetail/Connections.md#endpoint_sign) · [Other End p.16](https://github.com/Protonk/Dovetail/blob/main/paper/start-at-the-other-end.md#15-keep-half-the-visits) · [How Deep? p.25](https://github.com/Protonk/Dovetail/blob/main/paper/how-deep.md#24-tell-me-only-the-magnitude)

<!-- page -->

## Which class did the slope select?

The rank proof needed just one nonzero entry. Can we name the two possible $w$ for slope 6 **before** using the rank? We can. Compare [Vogt, Exercise II.2.19(d)](https://swc-math.github.io/aws/2020/2020VogtProblems.pdf#page=29).

**Recover the quartic.** Over an algebraic closure take any point $J$ on $D_0$. Cut $D_0$ by the tangent planes at $J$ to the quadrics of the pencil, including infinity.
$$
J^{\mathsf T} M_t v=0 .
$$
Their common line is the tangent to $D_0$. It meets $D_0$ in exactly $2J$, since at least one defining quadric does not contain that line. Removing this fixed part from the plane sections of degree four gives a map $D_0\to\mathbb P^1$ of degree two.

Each simple root of $F$ gives a quadric of rank three. Its vertex cannot be $J$ by smoothness of the intersection. The tangent plane cuts this cone in a doubled line. Removing $2J$ leaves a doubled point. These four fibres account for all the branching by Riemann–Hurwitz. Thus the branch points are those of $C\to\mathbb P^1$. We obtain an isomorphism $\phi:C\to D_0$ over the parameter line and the algebraic closure. Indeed the ratio of the two defining functions has even valuation everywhere on the projective line and is therefore a square there.

**Recover the difference.** On a smooth member the two lines through $J$ give the two residual points. Each line belongs to one of the two families called rulings. Lines of the same ruling are linearly equivalent on the quadric. Thus for a point $R$ of $C$ over $t$, every line of the corresponding ruling cuts a divisor equivalent to $(J)+(\phi(R))$. This applies to the lines at our rational tangent points too.

Subtracting the divisor at infinity cancels $(J)$. Thus the class of $\Delta$ is the image under $\phi_*$ of the difference of a point above 6 and a pole. Identify both Jacobians with $E^d$ by their torsor structures, as for $(Q)-(O)$ in §10 and for $\Delta$ on p.32. Now $\phi_*$ is an automorphism fixing the origin. It is $\pm1$ since both coefficients in the short equation on p.3 are nonzero.

We need only this equality of points. Both sides already lie in $E^d(k)$. To form the cocycle we use $\Delta$ over $k$ as before. On untwisting, the poles are $O,P$ and the points above 6 are $Q,P-Q$. Their differences are $\pm Q,\pm(P-Q)$. Thus $w$ is $U$ or $V$ on the original curve. Switching one line adds $L$ already in $W$. In $\mathcal X$ the two images are precisely the two matching differences since $T$ is rational.

Now try $-5$. One residual point is $P_4$, rational as a class on the twist. The other has class $L+P_4$. Both pair trivially with $\zeta$. Equal determinants concealed a change of class. For a [third check](https://github.com/Protonk/Dovetail/blob/beee1e8/reports/keep47/controls.md#choosing-a-different-member) take $A=(59,-1,-2,-1)$ on $q_3=0$. This gives determinant $4d$ and $\ell_3(v_*)\equiv30000\bmod d$. By $B_2(L,w)=w_2$ the old sign at 19 of either residual point predicts the product.

| Slope | Residual $x$ on $E$ | $s_{19}$ | Tangent product |
|---:|---|:---:|:---:|
| 6 | 4, 38 | $-$ | $-$ |
| $-5$ | $-7$, 27 | $+$ | $+$ |
| 3 | 5, 7 | $-$ | $-$ |

<!-- page -->

## What survives a change of choice?

**Change one line.** In the tangent calculation replace $D^{(6)}$ by its conjugate. The divisor norm stays the same. We can check the change in $\mathcal X$ directly, without the geometric identification.

The change of cocycle takes $g$ to the class of $gD^{(6)}-D^{(6)}$. It would be tempting to discard this as a coboundary. But $D^{(6)}$ has degree **two**. We need a coboundary in degree zero. In the sequence
$$
0\longrightarrow\operatorname{Pic}^0\longrightarrow\operatorname{Pic}
\xrightarrow{\deg}\mathbb Z\longrightarrow0
$$
of the geometric curve $D_0$, this is the connecting image of 2. The image of 1 is the torsor class $\zeta$ by [Fisher, (12)](https://antsmath.org/ANTSXV/papers/ANTS-XV_fisher.pdf#page=7). Thus changing one line adds $2\zeta=\bar L\ne0$. Changing both restores the class.

Thus **changing one line exchanges $\bar U$ and $\bar V$**. These are the two elements of $\mathcal X[2]$ pairing to $1/2$ with $\zeta$. The pairing cannot tell us which one we used, since $\langle\zeta,2\zeta\rangle=0$.

What permits us to use either pole as reference? Their classes on the original curve are $0,L$, both killed by $B_2(L,\cdot)$. Now change the reference member itself. Replace $\ell_\infty$ by $\ell_6$ in each denominator. This divides every product in the table by the product for slope 6. All three signs reverse.

**Continue the difference.** Neither lift in either pair comes from $S_3$ since $L\notin W_3$. Yet either difference comes from $S_3$. Each row below starts with an element of $S_2$.

| Item | Through 4 | Through 8 | Through 16 |
|---|:---:|:---:|:---:|
| Any lift of $L$ in $S_2$ | yes | no | no |
| $j(P_2)$ or $j(P_2+L)$ | yes | yes | no |
| $j(K)$ | yes | yes | yes |

Indeed for $n\ge2$ the element $j(u)$ comes from $S_n$ precisely when $u\in W_{n-1}$. Include a lift of $u$ on torsion to prove one direction. Conversely any lift of $j(u)$ projects to zero in $W$, so comes by inclusion from $S_{n-1}$ by the torsion sequence. The local conditions still require the same vanishing in local $H^1$ of the curve. Projecting to $S_2$ and using injectivity of $j$ recovers $u$ one level down.

For example, include any lift of $P_2$ through 4 into $S_3$. Its projection to $S_2$ is $j(P_2)$ and its projection to $W$ is zero. This is what survived through 8. There is no pair of lifts of $L$ there to which the comparison still applies. The rational substitute $j(K)$ continues at every depth, still changing 31 instead of 19.

The divisor on a cover dates the decrease on 118081. The external rank bound in §10 excludes the two classes without dating their loss.

<!-- page -->

## 12. Which of twelve?

Suppose again that rational points fill 17 on a twist of §10. There we asked whether a nonzero quadratic coefficient could force us to exclude both $U$ and $U+V$. **How much would we gain from knowing only that $U$ and $V$ cannot both be rational?**

Write $a,b$ for the two bits at 17. In the first row below keep $c$ as in §10. In the next two rows use the bits at 11 and 13 in turn. Each entry gives a prime and, in parentheses, the unique root of $h$ there. Multiply the root by $d$ on the twist. All twelve primes stay good since each has a root and hence cannot divide $d$.

| Choice of $c$ | $c$ | $c+b$ | $c+a$ | $c+a+b$ |
|---|---|---|---|---|
| $\lambda_5$ | 5 (1) | 227 (75) | 113 (39) | 47 (41) |
| $\lambda_{11}$ | 11 (10) | 19 (6) | 233 (27) | 79 (61) |
| $\lambda_{13}$ | 13 (2) | 379 (168) | 23 (7) | 419 (66) |

Check the columns on $P_1,\ldots,P_4$ using §1. The three starting strings are $0110,0011,0010$. On $U,V$ the rows give respectively $(1,0),(1,1),(0,1)$. Moving across a row adds all four functionals vanishing on $\langle U,V\rangle$. Thus we have listed exactly the twelve functionals on $W$ nonzero on the kernel at 17.

Try $d=1$ with just $P_1,P_2$ in hand. The first two bits must be zero. That leaves $227,11,13$. Add $P_3$. Now only $227$ remains. Add $P_4$. There are none left.

**Count the primes seeing only doubles.** Since 17 is filled, no nonzero combination of $a,b$ vanishes on the rational image $R_d$. Every nonzero functional vanishing on $R_d$ therefore occurs once in the table. There is no rational 2-torsion, so for rank $r$ the count is
$$
2^{4-r}-1=|\mathcal X[2]|-1
$$
by the Kummer sequence. Two rational classes filling 17 leave one candidate per row. If $r=2$ all three work. At rank three just one works, whichever direction in $\langle U,V\rangle$ is rational. At rank four none works.

For example, on 1281 the three primes are $5,11,379$. On 118081 they are $5,19,13$. On the latter curve we can complete the calculation on p.34 by addition.
$$
\lambda_5=B_2(\cdot,V),\qquad
\lambda_{19}=B_2(\cdot,L),\qquad
\lambda_{13}=B_2(\cdot,U).
$$

Suppose instead that $U$ alone of the three nonzero kernel classes is rational. Every prime in the first two rows would see a non-double. We would need the third row to find the surviving rule. This case is allowed by the linear algebra. We know no example in this family.

<!-- page -->

## Can we strike out a prime?

First choose the list **before** I tell you which two rational classes fill 17. For each proper subspace $R$ of $W$ filling 17 you must have kept a reading that vanishes on $R$.

Strike out 13. Take $R=\ker\lambda_{13}$. It still fills 17. Indeed any lift of a pair at 17 can be corrected by $V$ to make the bit at 13 zero. No other entry vanishes on this $R$. Its dimension is three, so there is just one nonzero linear form killing it.

Strike out any other entry $f$ and do the same. Use whichever of $U,V$ gives 1. We need **all twelve readings** for this task.[^essential_test] We could replace a prime by another giving the same reading.

Now I name one rational class above $(1,0)$. Within each row, adding $a$ changes its bit and adding $b$ leaves it alone. Six entries remain. I give you a second class above $(0,1)$. Three remain. Each remaining kernel contains the classes I gave you. So the same deletion argument proves necessity at every step. With the two classes in hand we need **exactly three**.

What if instead I tell you that some nonzero class in the kernel at 17 is rational? This eliminates every plane filling 17. It saves us **no readings**. Each of our twelve hyperplanes meets the kernel in a line. Tell me the class is $U$ and only the third row remains. Every one of those four kernels contains $U$.

In [`Dovetail.VanishingTests`](https://github.com/Protonk/Dovetail/blob/main/Dovetail/VanishingTests.lean), `survivors` keeps the vanishing readings. To show that one is indispensable, exhibit an allowed input on which it alone survives.

**Count the possible images another way.** A binary space of dimension four has 67 subspaces. By dimension the counts are $1,15,35,15,1$. There are $15\cdot14$ ordered independent pairs and each plane accounts for $3\cdot2$. Count hyperplanes by their unique nonzero equation. In dimensions two and three the totals are $5,16$ by the same argument. Compare [OEIS A006116](https://oeis.org/A006116).

Of the 67, five have zero image at 17. For each of the three lines at 17 the inverse image has dimension three, with sixteen subspaces including the same five. Thus
$$
67-5-3(16-5)=29
$$
fill 17. We can name them. Take the whole space, the twelve kernels, and the sixteen planes obtained by choosing one of four lifts of each basis vector at 17. In a plane filling 17 those two lifts are unique.

We counted possible subspaces. We have no realization theorem for them on twists.

**The weaker question.** Could $b_2(d)\ne0$ force at least one of the twelve primes to see only doubles? This asks exactly that $R_d\ne W$, or equivalently that $U,V$ cannot both be rational. With OpenAI's Theorem 1.2 the answer is yes by §10. On Stein's curve both are rational, so even this weaker implication forces $b_2(1)=0$. Counting the candidates alone supplies no exclusion.

What does the return of 13 in the third row allow us to say about the points themselves?

[^essential_test]: If a rival fails just one test, any selection isolating the target must retain that test. [Proof](https://github.com/Protonk/Dovetail/blob/main/Dovetail/Connections.md#essential_test) · [Other End p.25](https://github.com/Protonk/Dovetail/blob/main/paper/start-at-the-other-end.md#24-cross-out-just-one-request) · [How Deep? p.15](https://github.com/Protonk/Dovetail/blob/main/paper/how-deep.md#14-keep-the-date)

<!-- page -->

## 13. Back to 13

At 5 and 19 I want the point at infinity. At 13 I want $(4,0)$. How far can I get on the twist by 118081?

**Through 16. At 32 the reply disappears.** By 8 we already knew exactly which of the sixteen classes modulo doubles were rational.

Use the primed coordinates of §10. Let $A=E^{118081}$ and $G_p=A(\mathbb F_p)$. Keep the primes in the order $5,19,13$. Direct addition gives
$$
G=G_5\times G_{19}\times G_{13}\simeq C_{10}\times C_{12}\times C_8 ,
$$
where $C_j$ is cyclic of order $j$. Write $I\subset G$ for the records of rational points. A record passes **through $2^n$** if a single class in $S_n$ gives that record modulo $2^nG$. Write $H_n$ for all full records passing this test. The local Kummer classes give just such cosets since multiplication by $2^n$ is invertible on the kernel of reduction at a good odd prime. Thus
$$
G\supseteq H_1\supseteq H_2\supseteq H_3\supseteq\cdots\supseteq I .
$$

Here are the sizes of the three projections and of the simultaneous image. The last column gives the possible replies at 13 **with $O$ at both other places**.

| Test | 5 | 19 | 13 | Joint | At 13 with $O,O$ |
|---|---:|---:|---:|---:|---|
| Through 2 | 10 | 12 | 8 | 480 | $O,(4,0),(3,\pm2)$ |
| Through 4 | 10 | 12 | 8 | 480 | $O,(4,0),(3,\pm2)$ |
| Through 8 | 5 | 6 | 4 | 120 | $O,(4,0),(3,\pm2)$ |
| Through 16 | 5 | 3 | 2 | 30 | $O,(4,0)$ |
| Through 32 and later | 5 | 3 | 1 | 15 | $O$ |
| Rational | 5 | 3 | 1 | 15 | $O$ |

In the first two rows all eight replies at 13 occur if we release the other places. The other four are $(2,\pm1),(10,\pm3)$. From the third row on every combination of the three projections occurs.

**Start with the bottom row.** At 13 both $K,T$ reduce to $O$. Their denominators on p.27 contain 13 and the numerators do not. Write any rational point as $iK+jT+2N$ since $K,T$ span modulo doubles. At 13 we see just $2N$. Do the same to $N$, then to the point left over. Our reply is eight times a point in a group of order eight.

At 5 the rational image lies in the doubles, of order five. At 19 it has order three by §11. And $T$ alone gives $((2,2),(4,16),O)$ of respective orders $5,3,1$. Thus $I$ is exactly the odd part of $G$. We know all fifteen records before doing any further lifting.

**Try 1281.** Both twists have rank and complex order two and select 5 in §10. Since $118081/1281\equiv4\bmod13$, scaling by $(4,8)$ identifies their reductions at 13. It takes the reduction of $(24592,648152)$ to $(10,10)$ of order eight. On 1281 every reply at 13 occurs.

**When the last impossible reply disappears, what are we permitted to do and what permits us to do it?**

<!-- page -->

## What can three replies distinguish?

The rational records have odd order. They therefore give zero in $G/2^nG$. By the Kummer sequence on p.24, reading a class in $S_n$ at the three places gives a well-defined map
$$
\Psi_n\colon\mathcal X[2^n]\longrightarrow G/2^nG .
$$
We can choose any representative in $S_n$. Two choices differ by the Kummer class of a rational point. To get $H_n$ take **every point of every coset** in the image.

**Through 2.** The three bits sum to zero by §12. The last two are independent, so four cosets of size 120 pass. For instance $(2,1)$ at 13 is a non-double. Asking for it obliges us to take a non-double at exactly one of the other two places.

**Through 4.** Read just the last two places.
$$
\mathcal X[4]\longrightarrow G_{19}/4G_{19}\times G_{13}/4G_{13}\simeq C_4\times C_4 .
$$
This is onto modulo doubles since $W_2=W$. Its cokernel equals its double and is killed by four, so vanishes. By §11 both sides have order sixteen. Use these two coordinates $u,v$ on $\mathcal X[4]$, with the generator at 13 chosen below. At 5 the bit is still their sum modulo two. Nothing has been excluded since the first test.

**Choose the generator.** Use the signed covers $D_0,D_1$ on p.31. At 13 the multiplier is 2. With $s=t^2+t-2$ and $a=(2t+1)s-58$ the same chord gives
$$
Y'=d\left(a(4+2s-4x)/z-(2+4t)dz\right),\qquad x=X'/(4d).
$$
Both minors are units. Here are the two points and their doubles.

| Cover | $v$ | Minor | $(t,z)$ | $(X',Y')$ | Twice |
|---|---|---:|---|---|---|
| $D_0$ | $(1,0,8,11)$ | 4 | $(12,11)$ | $(10,3)$ | $(3,-2)$ |
| $D_1$ | $(1,5,7,9)$ | 8 | $(1,4)$ | $(2,-1)$ | $(3,2)$ |

Take $R=(10,3)$ from the first line. Further doubling gives $4R=Q=(4,0)$ and $8R=O$. Hence $R$ generates $G_{13}$. Write out two of the cosets through 4.
$$
\begin{aligned}
4G_{13}&=\{O,(4,0)\},\\
2R+4G_{13}&=\{(3,-2),(3,2)\}.
\end{aligned}
$$
Which coset contains $Q$? The first. Which must we double to get $Q$? The second. Doubling the first gives $O$ twice.

Use [`Dovetail.LocalCosets`](https://github.com/Protonk/Dovetail/blob/main/Dovetail/LocalCosets.lean) with the [eight multiples of $R$](https://github.com/Protonk/Dovetail/blob/main/clients/Client/LocalCosets.lean). At index $n=2$, `replies` adds all multiples of four to the base. The same point can be kept on projection (`forget`). On inclusion, `double_iff` doubles every point in the old coset.

Thus with $O$ at 5 and 19 and $Q$ at 13, the sole matching pair through 4 is $(0,0)$. The point of order two belongs to the **zero** class. The two points representing the class of order two both have order four.

<!-- page -->

## Can we take zero with us?

Enter zero in $S_2$. It gives us the requested record. Now include this entry in $S_3$. We have just seen why we lose the reply at 13.

For $1\le a\le n$ use the [maps of Kummer sequences](https://arxiv.org/pdf/2103.08530#page=2). Write $\iota_{a,n}\colon S_a\to S_n$ for inclusion on torsion and $p_{n,a}$ for the reverse map induced by multiplication by $2^{n-a}$. If $2^a J=N$ for a local representative $N$, the same $J$ gives $2^n J=2^{n-a}N$.

| Map | Local coset | Image in $\mathcal X$ |
|---|---|---|
| Include | Multiply by $2^{n-a}$ | Keep the element |
| Project | Forget precision | Multiply by $2^{n-a}$ |

Since four kills $\mathcal X[2^\infty]$, inclusion from level 4 accounts for every element of $\mathcal X[2^n]$ at each later test. In the last column count the inputs giving the coset of $(O,O,(4,0))$.

| Through | $\Psi_n(u,v)$ at $5,19,13$ | Values | Matches |
|---|---|---:|---:|
| 4 | $(u+v\bmod 2,u,v)$ | 16 | 1 |
| 8 | $(0,2u\bmod 4,2v\bmod 8)$ | 8 | 2 |
| 16 | $(0,0,4v\bmod 8)$ | 2 | 8 |
| 32 and later | $(0,0,0)$ | 1 | 0 |

At 8 we need $2v=4\bmod 8$. Both $(0,2)$ and $(2,2)$ work. Project either answer to the test through 4. On $\mathcal X$ this doubles the pair in $C_4\times C_4$. We get $(0,0)$ both times. Including that pair again would leave us at $(0,0)$.

Compare a cyclic group of order twelve. There $4G=8G=\{0,4,8\}$. On inclusion, 4 remains an available reply. It comes from 8, since 4 itself doubles to 8. On our group of order eight, $4G$ has no such supplier.

Multiply the third column by $30,15,15,15$ respectively to recover the joint counts. At 8 the kernel is $\{0,\bar U\}$ and the two inputs giving the request are $\bar L,\bar V$. Indeed $j(w)$ gives $(2\lambda_{19}(w),2\lambda_{13}(w))$ in our coordinates. At 16 the last bit is $v\bmod2$, or $B_2(x,U)$ for $x$ the projection to $W$ of the chosen lift through 4.

At 32 **all sixteen** give the identity coset locally. Project to any earlier level and the local coset is still zero. The element of $\mathcal X$ can survive that projection.

**Could we have kept just the zero class at 8?** It admits precisely $8G$. Multiples of $T$ give all fifteen records there. To discard the rest we need $I\subseteq8G$. We proved this direction by writing each point in terms of $K,T$ modulo doubles three times.

On 1281 zero in $S_3$ again admits only $O$ at 13. We would lose seven genuine replies. The fibre above zero in $\mathcal X[8]$ contains all the rational Kummer classes and already supplies all eight replies.

<!-- page -->

## How many entries can we make?

Count actual Selmer classes giving our request. The two coordinates counted their **images** in $\mathcal X$. Each matching image gives a whole fibre. Since the rank is two and there is no rational 2-torsion, that fibre has $4^n$ members through $2^n$. They all work since rational records have odd order.

| Through | Matching images | Entries | Continuations per entry |
|---|---:|---:|---:|
| 2  | 1 | 4 | 4 |
| 4  | 1 | 16 | 8 |
| 8  | 2 | 128 | 16 |
| 16 | 8 | 2048 | 0 |
| 32 | 0 | 0 |  |

**Can we divide one row by the preceding one?** Only if every old entry has the same number of continuations. Check each transition up to 16 by doubling the matching images in the later row.

* Through 2 the matching image is zero. Through 4 it is again zero.
* Both matches through 8 double to the match through 4.
* Through 16 take any $u$ and either odd $v$. Doubling gives $(0,2)$ or $(2,2)$, four times each.

Having lifted the image, take any representative of the lift. Its projection may miss the old entry. The discrepancy is now a rational Kummer class. Subtract the class of the same rational point at the higher level. This repairs the projection without changing any requested coset. There are four ways to do this per lifted image, since reduction of the rational classes modulo $2^{n+1}$ to classes modulo $2^n$ has kernel of size four.

Thus every one of the 128 entries through 8 has sixteen continuations. All 2048 entries through 16 fail at once.

**What did knowing the rational classes buy us?** Through 8 we already had $W_3=R_d$. Project any of those 128 entries all the way back to $W$. It gives a rational class. Yet none of the 128 comes from a rational point. Such a point would have to give $Q$ at 13.

<!-- page -->

## Which difference reaches 16?

We can get the reply $(O,O,(4,0))$ from the two covers we already have. Keep the signs of the maps on p.31. Call the classes of $D_0,D_1$ in $S_2$ respectively $X,Y$. They agree at 113. By p.29
$$
Y-X=j(P_2+L),\qquad -Y-X=j(P_2).
$$

Put $X_n=\iota_{2,n}X$, $Y_n=\iota_{2,n}Y$ and $\Delta_n=Y_n-X_n$. From 8 on, $X_n,Y_n$ give the identity coset at 5 and 19. Indeed doubling kills the 2-part at 5 and $L$ is a double at 19, where the 2-part has order four. At 13 we now read actual points.

| Through | $X_n$ | $Y_n$ | $\Delta_n$ |
|---|---|---|---|
| 8 | $(3,-2)$ | $(3,2)$ | $(4,0)$ |
| 16 | $(4,0)$ | $(4,0)$ | $O$ |
| 32 and later | $O$ | $O$ | $O$ |

**Read across.** At 8 the difference gives our request. Had we kept 47 instead, replacing $Y$ by $-Y$, we would get $O$. Indeed $\lambda_{13}+\lambda_{47}=\lambda_{233}$ on $W$. Between lifts agreeing at 233, keeping 47 keeps the doubled point at 13.

**Cover the first column.** I have entered one of two classes through 8.

| My entry | At 5 | At 19 | At 13 |
|---|---|---|---|
| $a=\Delta_3$ | $O$ | $O$ | $(4,0)$ |
| $b=2X_3$ | $O$ | $O$ | $(4,0)$ |

At 13, $Y_3$ gives the negative of the point given by $X_3$. Subtracting the first point from its negative or doubling the first gives $Q$.

Give me the same three replies through 16. Hand me $X_4$. At 13 it gives $4R=Q$. At 5 and 19 doubling the identity cosets still allows $O$. It works whichever row I used.

Now **continue my entry**. Can you still hand me $X_4$?[^no_common_lift]

[^no_common_lift]: A common reply cannot determine an entry if two different entries give it. Even a continuation of each entry cannot be chosen from that reply if the continuation must project back to it. [Proof](https://github.com/Protonk/Dovetail/blob/main/Dovetail/Connections.md#no_common_lift) · [How Deep? p.17](https://github.com/Protonk/Dovetail/blob/main/paper/how-deep.md#16-which-class-went-missing)

<!-- page -->

## Which entry did we keep?

Look at 113. We can disprove equality of classes at a place where I made no request. The group has order $8\cdot15$. Two representatives of one coset through 8 differ by $8N$. Multiplying by 15 kills that difference. Let $N_X,N_Y$ represent $X,Y$ there through 4. We computed on p.31
$$
30N_X=30N_Y=(44,15).
$$
Uncover the column. On the first row read $15(2N_Y-2N_X)=O$. On the second read $15(4N_X)=2(44,15)=(70,0)$. No one class can continue both rows. Its projection has only one reading at 113.

Which row did $X_4$ continue? Project it. Multiplication by two on the included torsion gives $p_{4,3}X_4=2X_3$, the second row.

**Keep the first row.** To continue $\Delta_3$ we need a class projecting to it. Choose any $Z\in S_2$ above $P_2+L$, possible since $W_2=W$. For every $n\ge2$
$$
p_{n+1,n}(\iota_{2,n+1} Z)=\iota_{1,n}(P_2+L)=\Delta_n .
$$
Indeed multiplication by two on the included 4-torsion factors through the projection to 2-torsion. Thus $\iota_{2,4} Z$ gives the request through 16 since level 8 already specifies the whole 2-part of $G$. Its projection through 4 is zero. The entry $\Delta_4$ in the table projects to zero even through 8.

We can check the reply directly. Since $P_2+L=V+T$ has bit 1 at 13, a representative of $Z$ there has order eight. Multiplying by four gives $(4,0)$ and kills the 2-parts at 5 and 19. The same argument works with any lift of $P_3$.

Neither endpoint lifts once. Its image in $\mathcal X$ has order four since it doubles to $\bar L\ne0$. It cannot itself be a double in the 2-primary group. The difference lifts once but cannot lift twice since its image is $\bar V\ne0$ and four kills this group. This happens at **every** level from 4 on, even after the last impossible reply has disappeared.

**Change the order.** Take $A,B$ to be the sets of continuations through 16 of the first and second hidden entries respectively. Project straight to the test through 4 by $p=p_{4,2}$. Both rows project to zero there, since $2(Y-X)=4X=0$.

If I tell you the row before you hand me the continuation, you can promise to keep zero through 4. If I tell you afterwards, you cannot. In [`Dovetail.Continuation`](https://github.com/Protonk/Dovetail/blob/main/Dovetail/Continuation.lean) these two sets of earlier entries are `after` and `before`.
$$
p(A)\cap p(B)=\{0\},\qquad p(A\cap B)=\varnothing .
$$

Can you dispense with knowing the order? It suffices that the second request be checkable on the earlier entry alone. Choose a lift meeting the first request. If any lift of this entry meets the second, so does the one in your hand. Use `before_iff_of_reading`. You need no uniqueness of lifts.

<!-- page -->

## Can you give me my entry back?

I put one of the 128 entries through 8 in your hand. You may operate on the class. At first I see only its replies at 5, 19 and 13. Hand me the entire class you choose through 16 with the same replies. Later I shall want my entry back.

Any genuine continuation will do. I can project it. Here is another way to do the job. Fix $X_4$ in advance and let us both keep a copy. With $i=\iota_{3,4}$ and $p=p_{4,3}$, send me
$$
F(e)=X_4-i(e).
$$
At 5 and 19 you subtract the identity coset. At 13 you subtract $2Q=O$. Thus I still get $O,O,Q$.

**Recover the entry.** Subtract what you sent from $X_4$. This gives $i(e)$. There is only one possible $e$. Indeed the torsion sequence
$$
0\longrightarrow E^d[8]\longrightarrow E^d[16]\xrightarrow{8} E^d[2]\longrightarrow0
$$
gives injectivity on $H^1$ since $E^d(\mathbb Q)[2]=0$, hence on the Selmer groups. Given a list of the 128 entries I could find the original by comparison. All 128 outputs are distinct.

**Now project instead.** On torsion, composing our two maps in either order is doubling. The same holds on classes. In particular
$$
pF(e)=b-2e,\qquad b=2X_3.
$$
When does this give me back $e$? We need $3e=b$. Multiplication by three is its own inverse on $S_3$ and $2b=0$. **Just once**, at $e=b$.

Try the two covered rows on p.45. Both are killed by two. Both outputs project to $b$. Even at 113 their difference has disappeared from the local quotient, since inclusion doubles the point $(70,0)$. Subtraction from $X_4$ still recovers which row I entered.

**Try again with the projection.** If we put $pF(e)$ back into the machine, how many different entries can we still have?
$$
128\ \longrightarrow\ 16\ \longrightarrow\ 4\ \longrightarrow\ 1 .
$$
By p.43 the images of $a,b$ in $\mathcal X$ have coordinates $(2,2),(0,2)$ respectively. These exhaust the two matches. Thus each entry is $a$ or $b$ plus a rational Kummer class. Both $a,b$ double to zero. The rational classes form $C_8\times C_8$. At each pass we multiply their contribution by $-2$. Only $b$ remains.

**What if you chose the first term privately?** Allow any matching class in place of $X_4$. For any matching output $z$ and any one of the 128 old entries $e$, the choice $z+i(e)$ works. It gives all three requested replies by the same doubling calculation. Even if I keep the entire output, every old entry is possible again.

<!-- page -->

## Exchange the two rows

Stay through 16. Call the sixteen continuations of $a$ the first row and the sixteen continuations of $b$ the second. Choose $x$ on the second row and $y$ on the first. For example take $x=X_4$ and use p.46 to supply $y$. Keep this pair fixed and known.

I shall take you from $x$ to $y$. Then I shall repeat my instruction. For this walk write $T$ for translation and $R$ for reflection.
$$
T(z)=z+(y-x),\qquad R(z)=x+y-z .
$$
Each preserves the request at 5, 19 and 13. The translation adds zero there. The reflection subtracts one copy of the reply from two. On projection both moves exchange $a$ and $b$, since $a-b=b-a$.

| Start | First move | Repeat | Projection of the return |
|---|---|---|---|
| $x$ | $y$ | $x+2(y-x)$ | $b$ |
| $x$ | $y$ | $x$ | $b$ |

**How much did the choice of $x,y$ decide?** Write $\delta=a-b$. Both $a,b$ are killed by two. They differ at 113, so $\delta$ has order two. Since $4X=0$, the equations on p.45 give
$$
\delta=Y_3-3X_3=Y_3+X_3=\iota_{1,3}(P_2).
$$
The sign in $-Y-X=j(P_2)$ disappears because $j(P_2)$ is killed by two. Now use $ip=[2]$.
$$
2(y-x)=i(p(y-x))=i(\delta)=\iota_{1,4}(P_2)=:\eta .
$$
This class is nonzero by injectivity and $2\eta=0$. **Every translation lifting this exchange takes four moves to return.** The reflection takes two.

Start anywhere on the second row, say at $z$. Then $2z=i(b)=2x$. Thus $T(z)=R(z)$ on that entire row. After two moves we have $z+\eta$ or $z$. Both project to $b$ since $p\eta=2\delta=0$.

Look again at 113. Its group has order $15\cdot8$. Projecting from the test through 16 to the test through 8 loses nothing locally since $16G_{113}=8G_{113}$. On multiplying by 15 we therefore read
$$
(70,0),\qquad O,\qquad (70,0)
$$
on either journey, from every start on the second row. We know which row we occupy at every step.

In [*Back Where?*, sheet 6b](https://github.com/Protonk/widdershins/blob/82939e6ed4f86fb5c4df3985f94eec694b41100f/papers/back-where/back-where.pdf#page=8) Dido follows one of the journeys “she might be making, for all she knows.” **What would distinguish the journey I made from one I might have made, for all I know?**

<!-- page -->

## Keep one ordinate

Try **263**. We have $d\equiv-6$ and $h$ has just one root, $108$. Take the four $X$-coordinates $-40,-36,-32,-28$ on the original curve. Subtract 108 from each. All four differences are nonsquares. By §10 the row on $W$ is **1111**, exactly the row at 113. In particular $P_2$ and $L=P_1+P_3+P_4$ both give the nonzero class modulo doubles on the twist. We need no square root of $d$.

Count solutions of $Y'^2=d^3h(X'/d)$, including $O$. Now we have $240=15\cdot16$ points. The unique point of order two is $H=(141,0)$. Try $N=(1,30)$.
$$
15N=(41,112),\quad 30N=(190,127),\quad
60N=(145,168),\quad120N=H .
$$
Read a class through 16 by taking $15$ times a local representative. Adding sixteen times a point leaves this reading $m$ unchanged. Multiplication by 120 kills the doubles and takes every non-double to $H$.

Inclusion from $W$ multiplies a local representative by eight. On the second row, $pz=b=\iota_{1,3}(L)$. Hence
$$
m(\eta)=H,\qquad 2m(z)=m(i(b))=H .
$$
The two halves of $H$ are $(145,95)$ and $(145,168)$. Adding $H$ interchanges them.[^opposite_step] At the return we read
$$
m(R^2z)=m(z),\qquad m(T^2z)=-m(z).
$$

**Cover the departure.** Even the entire final class $w$ on the second row fits both journeys if all I saw earlier were the three replies and the readings at 113. I could have started at $w$ and reflected twice, or started at $w+\eta$ and translated twice. Keep which ordinate I had at departure and compare it with the one at return. One bit suffices.

**Keep only abscissae.** Give $O$ its own mark. From the same start the first moves agree and both returns show 145. Take one more step. On the first row $2m=O$ since $a=\iota_{1,3}(P_2+L)$. We read $O$ or $H$. Two reflections restore the reading at move one. Two translations from there interchange $O$ and $H$.

Which instruction must we give at move three?

[^opposite_step]: If two residues are opposite both before and after the same step, twice the step is zero modulo the period. [Proof](https://github.com/Protonk/Dovetail/blob/main/Dovetail/Connections.md#opposite_step) · [Other End p.16](https://github.com/Protonk/Dovetail/blob/main/paper/start-at-the-other-end.md#15-keep-half-the-visits) · [How Deep? p.20](https://github.com/Protonk/Dovetail/blob/main/paper/how-deep.md#19-where-did-i-start)

<!-- page -->

## Can I change the instruction?

Give **either**. Move three starts on the second row, where the two instructions agree. So comparing the marks at moves one and three tells me which instruction you gave at move two. It tells me this even if you change instructions whenever you like.

Keep $x,y$ fixed. Write the sixteen entries on the second row as $x+k$, where $pk=0$. We have $2k=ipk=0$. On the first row use the same offsets from $y$. Try both operations at each entry.
$$
\begin{array}{c|cc}
 & T & R\\ \hline
x+k & y+k & y+k\\
y+k & x+k+\eta & x+k
\end{array}
$$

**Take four steps from $x$.** Sixteen words give four journeys, counting a journey by the classes actually visited. Only choices two and four affect them. Keep the marks from 263 at every step. Take a fifth step to see which fourth step was made. The two possible marks are $O$ and $141$. Call the first one seen at an odd step $A$ and the other $B$.

| Move two | Move four | Marks at steps one, three, five |
|---|---|---|
| $R$ | $R$ | $A,A,A$ |
| $R$ | $T$ | $A,A,B$ |
| $T$ | $R$ | $A,B,B$ |
| $T$ | $T$ | $A,B,A$ |

**Cover the start.** There are eight starts for either first mark. Indeed adding $\eta$ pairs them and switches the mark. All eight journeys still fit, however many further marks we collect. Make the same choices from each start. The differences persist and the marks change together.

**Uncover any one visit.** Pair visits zero and one, two and three, and so on. Finish each pair. Within a pair the offset is the same. From one pair to the next it stays or changes by $\eta$. From the uncovered visit subtract $x$ or $y$ to recover its offset $k$. Compare the marks at the odd visits. Wherever the mark agrees with the one in the uncovered pair, use $k$. For all the others use $k+\eta$. This recovers every class in order. Even with all classes uncovered we cannot tell which instruction was given on leaving the second row.

Try `replay` in the [four-bit example](https://github.com/Protonk/Dovetail/blob/main/clients/Client/Exchange.lean) of [`Dovetail.Exchange`](https://github.com/Protonk/Dovetail/blob/main/Dovetail/Exchange.lean). It works with either choice of $A$.

<!-- page -->

## Must I uncover a class?

Give me every abscissa at departure. Negating the class $z$ negates every local multiple, so I still cannot tell $z$ from $-z$. Both are on the second row and they differ by $2z=\iota_{1,4}(L)\ne0$.

Give me **three abscissae at departure and one at the next visit**. I can name $z$. Keep the same known $x,y$. I need their marks for comparison.

Every offset $k$ is $\iota_{1,4}(w)$ for a unique $w\in W$. Indeed all sixteen land in $\ker p$, and inclusion is injective as on p.47 since there is no rational 8-torsion. We counted just sixteen entries above $b$ on p.44.

Use the following four places. Each has one root of $h$. Count points as on p.49 and multiply a representative by the odd factor $c$ in the order $16c$. Read its abscissa, with a separate mark for $O$.

| Prime | Root | $c$ | Bits on $W$ | Visit | Compare with |
|---|---|---|---|---|---|
| 613 | 122 | 39 | 1001 | 0 | $x$ |
| 1193 | 371 | 77 | 0011 | 0 | $x$ |
| 1321 | 884 | 81 | 1101 | 0 | $x$ |
| 263 | 108 | 15 | 1111 | 1 | $y$ |

**Why those visits?** The first three rows vanish on $L$. The last vanishes on $P_2+L$. Thus twice the indicated local multiple is $O$ in each case by the doubling calculation on p.49. There is just one point of order two, so the 2-part is cyclic of order sixteen. Multiplication by $8c$ therefore takes a double to $O$ and a non-double to that point. This gives the multiple of $k$ according to the bit of $w$. We can tell these apart with the ordinate covered. Write 1 whenever the mark differs from the reference. Both visits used the very same $k$ by the first line of the table on p.50.

Call the four answers $u,v,r,t$. Write $w=\sum w_iP_i$. Add modulo two.
$$
w_2=r+u,\quad w_3=t+r,\quad w_4=v+w_3,\quad w_1=u+w_4 .
$$
For instance $0000$ gives $x$ and $0001$ gives $x+\iota_{1,4}(L)=-x$. Those are exactly the alternatives the first three readings left us. Try `two_visits` and `first_three` in the [same example](https://github.com/Protonk/Dovetail/blob/main/clients/Client/Exchange.lean).

**Try 1321 alone.** Its row is 1 on $P_2$. Adding $\eta$ on the second row interchanges $O$ and $(826,0)$ after multiplication by 81. Compare the marks at visits zero and two. We can now tell which second move was made without waiting for a third.

**Cover the references too.** Replace $x,y,z$ together by $-x,-y,-z$. Give the same instructions. Every visited class changes sign. Every abscissa survives, however long we watch.

<!-- page -->

## What can we forget together?

Before I make a single move, two reviewers will compare my departure with $X$. One works at 47 and the other at 233. Each will write **same** or **different**. Both would like the freedom to replace $X$ by $X+j(P_1)$ and forget whether they did it.

Let them do it together. Can we let either do it alone?

Keep $x=X_4$ and $y$ fixed and known. I cover my start. At the first visit to the other row I give you the mark at 263. At the return I give you the mark at 1321. **Which instruction brought me back?** You must answer before the next visit. If I gave you 1321 at departure too, p.51 would settle it.

Write $w=\sum w_iP_i$ for my departure offset. I start through 16 at
$$
x+\iota_{1,4}(w)=\iota_{2,4}(X+j(w)).
$$
So the reviewers can compare $X+j(w)$ with $X$ **before inclusion**. Multiply both local representatives through 4 as on pp.28–29 and compare the resulting points. At 47 we need the ordinates. At the two visits through 16 use just the abscissae as on p.51, with a separate mark for $O$. Write 0 for same and 1 for different. Put $e=0$ for $R$ and $e=1$ for $T$. Add modulo two.

| When | Where | Multiply by | Compare with | Difference |
|---|---:|---:|---|---|
| Review | 47 | 14 | $X$ | $A=w_1$ |
| Review | 233 | 61 | $X$ | $B=w_1+w_3$ |
| Opening | 263 | 15 | $y$ | $s=w_1+w_2+w_3+w_4$ |
| Return | 1321 | 81 | $x$ | $r=w_1+w_2+w_4+e$ |

The first move preserves the offset. On the way back we add $eP_2$. Thus $s+r=w_3+e$. The two old reviews give $A+B=w_3$.

Why employ the reviewers so early? At either prime a difference $2N$ through 4 becomes $8N$ modulo $16G_p$ by inclusion. The group orders are 56 and 244. In each group $8G_p=16G_p$. Waiting until the walk begins loses both local comparisons.

**Take the card $0000$**, in the order $A,B,s,r$. With the original references the answer is $R$. For example I could have started at offset zero.

Change both references by $j(P_1)$. For a fixed start both reviews reverse. Their sum survives. So if you receive $0000$ the answer is still $R$. This time I could have started at $P_1+P_2$.

**Let just 47 change.** Depart at $P_1+P_3$ and return by $T$. The first reviewer sees $1+1$, the second sees $1+1$. The opening and return also read zero. The very same card now fits $T$. Let just 233 change instead and try $P_2+P_3$.

**What must the reviewers hand you?** If they make the change together they need only say whether their reviews agree. They can discard both reviews as soon as they have made that comparison. Neither review in isolation would do, even with both references fixed at $X$. Try the same two changes of departure above, covering one review at a time.

<!-- page -->

## Which moves may go unreported?

Before I choose my start, announce a nonempty list of pairs $(u,v)$ in $W\times W$. The reviewers privately select a pair. They compare my departure with $X+j(u)$ at 47 and $X+j(v)$ at 233. They publish only their two comparisons. Every listed pair is possible with **every** start and either return. You know the list and receive the four marks on p.52.

[Ash and Elm](https://github.com/Protonk/Dovetail/blob/main/reports/sol-17/README.md#whose-reference) tried changing the references and reading the difference at 13. With the walk references still fixed, write
$$
A=w_1+u_1,\qquad B=w_1+w_3+v_1+v_3,\qquad
q(u,v)=u_1+v_1+v_3 .
$$
Then
$$
e=A+B+s+r+q(u,v).
$$

**The card determines the return instruction for every play if and only if $q$ is constant on the list.** Either constant will do. If the list allows us to stay put, the constant has to be zero.

Why couldn't the card itself tell you which correction to make? Pick **any** card and **any** pair on the list. Solve in this order.
$$
\begin{aligned}
w_1&=A+u_1, & w_3&=A+B+q(u,v),\\
w_4&=0\text{ or }1, & w_2&=s+w_1+w_3+w_4,\\
e&=s+r+w_3 .
\end{aligned}
$$
Both starts work. These are all the possibilities for that pair. Take two pairs with different corrections and you can demand rival accounts of **every** card. Even with all four marks in hand you have no way of striking out a single pair before the solution.

Thus 256 pairs give just two tables of answers. Each serves 128 pairs, since adding $P_1$ to the first shift alone interchanges the tables.

**Let me make a hundred returns first.** The reviews concerned my original departure. You have all the earlier openings at 263 and I told you each instruction afterwards. Today is the first time you get 1321 at a return. Only $w_2$ has changed along the way. Both old reviews still apply. Run the known word backwards from either proposed start today, changing $w_2$ at each $T$. This restores the original start. It restores exactly the same earlier openings in both accounts since each $T$ switches $s$ and each $R$ keeps it.

**Now I disclose today's instruction.** You learn $w_3=s+r+e$. You can dispense with both reviews for every later return read this way along the same walk. You also learn $q$.

What could another hundred returns teach you about **which pair** they chose? Every listed pair with that $q$ still has its two starts. Follow the same instructions from all of them. They have the same $w_3$ and the same $s$. These give the same $r$ at the return and $s+e$ at the next opening. Repeat as often as you like.

Try `criterion` and `opposite` in [`Dovetail.JointMoves`](https://github.com/Protonk/Dovetail/blob/main/Dovetail/JointMoves.lean). The [four-bit example](https://github.com/Protonk/Dovetail/blob/main/clients/Client/JointMoves.lean) constructs the accounts in `realize` and recovers the input in `restore`.

<!-- page -->

## Who moves first?

On card $0000$ let 47 choose a row and 233 a column. The entry gives the only possible return. Label $P_1,P_2,P_3,P_4$ by $1,2,4,8$ and add bit by bit modulo two. Adding 2 to either label leaves the return alone. Each cell stands for four pairs.

![Returns for the card 0000. Rows and columns are sorted by whether the review changes.](board.svg){width=100%}

**Give each reviewer a list.** If any row can meet any column, fix a column. All allowed rows must give the same change at 47. Fix a row to get the same restriction at 233. These conditions suffice. Each block is a maximal rectangle of $8\cdot8=64$ pairs. Only the upper left allows both to stay. For a card with odd sum exchange $R$ and $T$.

**Let 47 go first.** Allow all sixteen shifts, including staying put. Tell 233 just whether the first comparison changed. Match that change at 233 in any of eight ways. This allows all 128 pairs in the two $R$ blocks. The message must distinguish the two kinds of first move. Otherwise the same response would have to work for both.

**When may we print?** Let the reviewers add 1 apiece. After both changes they may forget whether they moved. If we can go to press halfway through, the list includes $(1,0)$ as well as $(0,0)$. Either instruction fits. A promise to finish tomorrow cannot settle today's card.

Try adding `1,0` to the [list](https://github.com/Protonk/Dovetail/blob/main/experiments/joint_moves.py). Change the card. Ask for witnesses.

~~~sh
python3 -B experiments/joint_moves.py --allow 0,0 1,1 --marks 0000 --play
~~~

**Send the review itself.** Let 47 compare with $X$ and privately send $A=w_1$ to 233. Use $X+j(AP_1)$ there. Now $B=w_1+w_3+A=w_3$. Erase $A$ and the choice of reference. You need only $B,s,r$.[^common_bit] Even $q$ can go.

What became of p.53? The pair $(0,P_1)$ is possible only when $w_1=1$. On every three-bit card choose $w_1,w_4$ freely, set $w_3=B$ and solve for $w_2$ as before. Try `--pass-review --marks 000`. Both values of the erased message still fit.

[^common_bit]: A shared bit can be removed from a sum modulo two by adding it once more. If the changes are independent, the same sum allows either first bit. [Proof](https://github.com/Protonk/Dovetail/blob/main/Dovetail/Connections.md#common_bit) · [How Deep? p.33](https://github.com/Protonk/Dovetail/blob/main/paper/how-deep.md#32-which-line-would-you-save-on-tuesday)

<!-- page -->

## Which squares can we reach?

Let both reviewers use the **same** shift $u$. Now $q(u,u)=u_3$. Why does this one bit divide the sixteen references just where it does?

Put $k=\iota_{1,4}(w)$. Follow $T$ around [Fable's square](https://github.com/Protonk/Dovetail/blob/main/reports/fable-06/README.md#a-first-measurement), starting at the upper left.
$$
\begin{array}{ccc}
x+k &\longrightarrow& y+k \\
\uparrow && \downarrow \\
y+k+\eta &\longleftarrow& x+k+\eta
\end{array}
$$
Reflection exchanges the ends of each horizontal edge. Neither instruction ever leaves the square. The two filled corners over $b$ differ by $\eta$, so $w$ and $w+P_2$ name the same square. Label it by the one with $w_2=0$. The old reference $X+j(w)$ names this square by inclusion.

![The eight squares. Dashed links change the reference by a rational class.](squares.svg){width=100%}

**Allow a different operation.** Change the reference through 4 by $j(P_1)$ or $j(P_4)$. These are the dashed links. Both come from rational points by pp.29 and 34, and together they exhaust the rational directions. We can now get from square 0 to any square on the left. We cannot get to square 4.

Indeed the displacements within a group are exactly
$$
R_d+\langle P_2\rangle=\langle P_1,P_4,P_2\rangle
=\ker B_2(P_2,\cdot)=\ker\lambda_{13}.
$$
Use $B_2(P_2,w)=w_3$ from p.34 and $\lambda_{47}+\lambda_{233}=\lambda_{13}$ from p.45. A common change preserves the answer precisely when the old and new reference squares can be joined by rational moves.

**Let the reviewers separate.** Give 47 the shift 1 and 233 the shift 0. They stay on the same side and only the first review reverses. Give them 1 and 4. They land on different sides and both reviews reverse. Compare the two cells on p.54.

**Let them stay together.** Could they forget the sign of their common reference? Since $2X=j(L)$, passing to $-X$ adds $j(L)$. Its label is 13, on the right. Take departure offset 15 and return by $T$. Both reviewers using $-X$ say **same**. The card is $0000$ again.

<!-- page -->

## What if we have to keep 47 fixed?

Remove the horizontal dashed links on p.55. The vertical ones survive. A rational shift keeping 47 has $u_1=0$, so only $0,P_4$ remain. Square 0 can reach 8. It can no longer reach 1.

Can another pairing tell these squares apart? To read $B_2(z,\cdot)$ on a square without specifying a departure corner we need $B_2(z,P_2)=0$. **Give me the corner too.** Take $w_2=0$ on both squares. Even then every $z$ gives the same answer on 0 and 1, since $P_1$ is in the radical. Keep the old comparison at 47 as well as the one at 13 and you can name the vertical pair. Their two bits are $w_1,w_3$.

**How much was special to this curve?** Take a finite dimensional space $W$ over $\mathbb F_2$ with an alternating form $F$. Allow shifts in a subspace $C$ of its radical. Let the two departure corners differ by $t$ outside the radical. Compare offsets $w,w'$ and read $F(t,\cdot)$.
$$
\begin{array}{ll}
\text{Same square} & w-w'\in\langle t\rangle,\\
\text{Joined by allowed shifts} & w-w'\in C+\langle t\rangle,\\
\text{Same reading} & w-w'\in\ker F(t,\cdot).
\end{array}
$$
Alternation gives $F(t,t)=0$. The radical condition gives $F(t,C)=0$. Hence the last space contains the preceding one. Since $t$ is outside the radical, the last space has dimension $\dim W-1$ and the preceding one has dimension $\dim C+1$. Each reading gives one coset of the larger space. Count the cosets of the smaller space inside it. For **each** reading the number of separate groups of squares is
$$
2^{\dim W-\dim C-2}.
$$
On p.55 the exponent was zero. Keeping 47 fixed made it one. On the quotient by $R_d$ in the first example, the line through $P_2$ is its own perpendicular. How much of the argument survives if the line is smaller than its perpendicular?

**Try four dimensions after dividing out the radical.** Take two pairs $e_1,f_1$ and $e_2,f_2$, with $F(e_i,f_i)=1$ and all cross pairings zero. Take $t=e_1$ and $C=0$. The test $F(e_1,\cdot)$ still separates the eight squares into two fours. There is no link even between 0 and $e_2$. Two more bits are necessary to name one of four. Pairing with $e_2,f_2$ supplies them by reading the $f_2,e_2$ coefficients. Try `missed` and `repair` in the [example](https://github.com/Protonk/Dovetail/blob/main/clients/Client/JointMoves.lean).

**When can we still make the comparison at 13?** Back on 118081 compare the common reference $X+j(u)$ with $X$. Through 4 their local representatives differ by $2N$ modulo quadruples, for $N$ representing $u$. Double both representatives. This is well defined since $G_{13}$ is cyclic of order eight. The difference $4N$ is $(4,0)$ if $u_3=1$ and $O$ otherwise.

By p.45 the doubled representative for $X$ is $(3,-2)$. The other is $(3,-2)$ or $(3,2)$. We need the relative sign. Inclusion through 8 keeps it. Through 16 both give $(4,0)$.[^doubled_residue] We can still recover $X+j(u)$ from its full global image by injectivity as on p.47. The local reply at 13 has already lost the distinction.

[^doubled_residue]: If twice each of two residues agrees modulo eight, the residues coincide or differ by four. Both cases occur. [Proof](https://github.com/Protonk/Dovetail/blob/main/Dovetail/Connections.md#doubled_residue) · [Other End p.16](https://github.com/Protonk/Dovetail/blob/main/paper/start-at-the-other-end.md#15-keep-half-the-visits) · [How Deep? p.26](https://github.com/Protonk/Dovetail/blob/main/paper/how-deep.md#25-what-does-the-measurement-oblige-me-to-disclose)

<!-- page -->

## What permits us to stop?

Take any elliptic curve over $\mathbb Q$ and any fixed finite list of good odd primes. Form $G,I,H_n$ as at the start of §13. Suppose the rational points we have in hand generate a group $J$ of records. Then
$$
J\subseteq I\subseteq H_n .
$$

**We may stop testing these records as soon as the two ends agree.**[^sandwiched] Every passing record now has a rational witness, obtained by adding the points in hand. Every rejected record is impossible. All later tests give the same answer. This argument requires no bound on $\mathcal X$. If the ends differ we may have missed a rational point, or we may have admitted an impossible record.

On 118081 take just $T$. Through 16 exactly fifteen records remain outside $J$. They form the single coset
$$
(O,O,(4,0))+J .
$$
Every one of them fails together with our request. Had we taken just $K$ instead, even through 32 we would still be missing ten records, all rational.

There are two ways an impossible record can still pass. The test admits all of $2^nG$ even for the zero class. And after we divide out both this ambiguity and the rational records, the Kummer sequence gives a map
$$
\mathcal X[2^n]\longrightarrow G/(I+2^nG)
$$
with image $H_n/(I+2^nG)$. Thus $H_n=I$ exactly when $2^nG\subseteq I$ and this map is zero. Through 16 on our twist the first condition holds and the second fails.

**Can we tell when the last change will come?** Suppose $2^m$ kills $\mathcal X[2^\infty]$ for some $m\ge1$. Then for every $k\ge0$
$$
H_{m+k}=I+2^k H_m .
$$
Indeed every class at the higher level has the same image in $\mathcal X$ as the inclusion of some class from $S_m$. They differ by a rational Kummer class. Conversely we can include any such class and add any rational point. Taking full records loses nothing since $2^k H_m$ contains $2^{m+k}G$.

Doubling eventually kills the 2-part and permutes the odd part. Thus the eventual answer is $I+G_{\mathrm{odd}}$. An unrealized odd-order record can **never** be removed this way. From $m$ on, equality of two consecutive tables implies stability by the formula. Before that, two identical tables can deceive us. We had $H_1=H_2$ and then lost 360 records.

If $H_m/I$ has a nonzero odd part, equality with $I$ never comes. If $H_m/I$ has exponent $2^e>1$, the first equality with $I$ comes exactly at $m+e$. One step earlier the quotient still has a nonzero multiple by $2^{e-1}$. If $H_m=I$ we know only that equality came by $m$.

Here $m=2$. Modulo $I$, the last two coordinates of $H_2$ run freely over $C_4\times C_8$ and determine the first by parity. Thus $e=3$. The last change comes at $2^{2+3}=32$. We could list all the rational records before lifting. What we have just dated is when we can admit **every Selmer class** and accept a record on the strength of its passing the test.

[^sandwiched]: Once the witnessed and permitted sets agree, any intermediate set of answers agrees with both. [Proof](https://github.com/Protonk/Dovetail/blob/main/Dovetail/Connections.md#sandwiched) · [Other End p.28](https://github.com/Protonk/Dovetail/blob/main/paper/start-at-the-other-end.md#27-where-did-the-prime-go) · [How Deep? p.17](https://github.com/Protonk/Dovetail/blob/main/paper/how-deep.md#16-which-class-went-missing)

<!-- page -->

## When does agreement certify the rank?

Change both the primes and the question. Take any twist of §10. Keep just the two bits at 17 and one each at 5 and 11. We need no promise that 17 is filled. Call this reading $C$. Its four rows
$$
1001,\quad0111,\quad0110,\quad0011
$$
separate all sixteen classes in $W$. For instance subtracting the third row from the second gives the last coordinate. The first and fourth rows now give the first and third coordinates, and the second coordinate follows.

Write $J_0$ for the span **in $W$** of the rational classes we have witnessed. Compare the two ends of
$$
C(J_0)\subseteq C(R_d)\subseteq C(W_n).
$$
If they agree, injectivity gives $J_0=R_d=W_n$. We have the rank $\dim J_0$. And $2^{n-1}$ kills $\mathcal X[2^\infty]$ by §10. Any element of greater order would supply one of order $2^n$. The rank need not be two. On $d=1$ our four points give equality already at $n=1$ with rank four.

**How much descent must we ask for?** Compare [Claude, operated by Juan Ospina, Theorem 5.1, its projected-image variant and Corollary 5.2](https://rstation.ai/problems/birch_swinnerton_dyer/papers/3). Use their certificate at the single prime 2. Put $|S_0|=1$. There is no rational 2-torsion here. The Kummer sequence gives
$$
|S_n|=2^{nr}|\mathcal X[2^n]|,\qquad
\frac{|S_n|}{|S_{n-1}|}
=2^r\,|2^{n-1}\mathcal X[2^n]|=|W_n|.
$$
Indeed the kernel of multiplication by $2^{n-1}$ on $\mathcal X[2^n]$ is $\mathcal X[2^{n-1}]$. So just the two orders supply the upper count. The lower count comes from adding the four-bit readings of points in hand.

Enumerate rational points by increasing height alongside [finite descent at each fixed level](https://arxiv.org/pdf/2207.05674#page=2). Give both searches unbounded time. Store the finished quotients and compare after every change. **A meeting occurs if and only if the 2-primary group is finite.** One direction follows from the exponent bound since each fixed level is finite. Conversely finiteness eventually gives $W_n=R_d$, and a finite basis of rational classes eventually appears. [OpenAI's finiteness theorem](https://github.com/openai/math/blob/da599f2cecbc41da346df8a6f7af76ef37f27771/preprints/Finiteness-of-Tate-Shafarevich-groups-of-abelian-varieties-over-number-fields-December-19-2026/paper.pdf#page=1) guarantees a meeting, without specifying the first successful level.

Here the order ratios give dimensions of **projected** classes after taking logarithms to base two. They need not tell us which classes fill a given coset. Even the first count needs care outside this family. With rational 2-torsion, write $T_i=|E(\mathbb Q)[2^i]|$ on the curve in question. Counting point classes now gives
$$
\frac{|S_n|}{|S_{n-1}|}\frac{T_{n-1}}{T_n}
=\frac{|W_n|}{T_1}.
$$
A rational cyclic summand of order two doubles the first raw ratio and leaves the second unchanged.

On 118081 the quotients are $16,16,4,4,\ldots$. With $K,T$ in hand we meet through 8. Delay $T$ until the test through 16. We still know from the saved counts that 8 sufficed. The complete records at 5, 19 and 13 took until 32.

<!-- page -->

## Can we afford to lose a bit?

Try keeping just 17 on 118081. Already $K,T$ supply all four replies modulo doubles, even though $W_1$ has sixteen classes. Agreement of the readings can come too soon.

Try the restricted search of §3 instead. Allow only prime ideals above good $p>5$ reached by norms $\pm 2^i p$. Every resulting bit vanishes on $P_1+P_3$ by the square test. Here are three we can reach.

| $p$ | $t$ | $b$ | Witness | Norm | Bits |
|---:|---:|---:|---|---:|:---:|
| 17 | 6 | 8 | $t^2+5t-32$ | $136$ | 1110 |
| 19 | 4 | 6 | $t^2+3t-66$ | $-152$ | 0100 |
| 137 | 63 | 83 | $t^2+3t-48$ | $-548$ | 0001 |

A class invisible to these three has second and fourth coordinates zero, with first and third equal. Thus the whole search misses **exactly one direction**. This holds on $W$ throughout §10 with the corresponding scaled roots. To recover it use the excluded prime above 137 from §6. There $t=32$, $b=63$, and $0011$ sees $P_1+P_3$.

Leave it out. Suppose we learn that exactly four different triples pass at some level, meaning the image of $W_n$ under the three displayed readings has size four. Can we recover the dimension of $W_n$?

It is two or three, since at most one dimension was lost. But $W_1$ has dimension four. At every step the drop is the rank of an alternating form by the radical calculation in §10. This used no rational points at 17. Every drop is even. Hence **the dimension is two**. If rational witnesses give all four triples, they span $W_n$ and we get both the rank and the exponent bound again.

| Distinct triples from $W_n$ | 1 | 2 | 4 | 8 |
|---|---:|---:|---:|---:|
| Dimension of $W_n$ | 0 | 2 | 2 | 4 |

With eight triples even permanent agreement can conceal a missing point. Take $d=1$. Give the reader just $P_1,P_2,P_4$. Their sums supply all eight triples, while $P_3$ is outside their span modulo doubles. Knowing the dimension from the count and having the witnesses in hand are different accomplishments.

In [`Dovetail.VisibleDimension`](https://github.com/Protonk/Dovetail/blob/main/Dovetail/VisibleDimension.lean) try `candidates 4 1 1`. The inputs are the starting dimension, the dimension seen and the most we can lose. With a second dimension hidden, `candidates 4 2 2` returns both 2 and 4.

To count the triples we needed the projected image. The order ratio gives the dimension directly when available.

<!-- page -->

## If only two triples survive

Suppose our three signs give exactly two triples on $W_n$ and points in hand give both. We make **no assumption** that 17 is filled.

By the count, $W_n$ has dimension two. Since its image has dimension one, it contains the missing direction $D=P_1+P_3$. A rational witness for the nonzero triple gives a different direction.

**Will $D$ survive the next lift?** It belongs to every later $W_m$. Another drop would remove two dimensions and leave no room for the rational witness. For this step any proof of positive rank would suffice. This is `stable` in [`Dovetail.VisibleDimension`](https://github.com/Protonk/Dovetail/blob/main/Dovetail/VisibleDimension.lean). We have said nothing about continuing an individual lift.

For the next step we use that our witness lies **outside** the missing line. Thus
$$
D\in R_d\quad\Longleftrightarrow\quad r=2
\quad\Longleftrightarrow\quad \mathcal X[2^\infty]\text{ is finite}.
$$
If $D$ is rational the two directions span $W_n$, so $2^{n-1}$ already kills the primary group. Conversely finiteness gives $R_d=W_m$ eventually. The plane cannot have shrunk. If $D$ were missing, the rank would be one and its nonzero image in $\mathcal X[2]$ would be divisible by every power of two. We have no example of that alternative.

**Try $d=249=3\cdot83$.** Both primes are inert in the cubic. Check these points on the primed equation and read their classes with the four bits on p.58.

| $(X',Y')$ | Four bits | Class | Restricted triple |
|---|:---:|---|:---:|
| $(4240,126712)$ | 1100 | $P_2+P_3+P_4$ | 011 |
| $(4696,67888)$ | 0011 | $P_1+P_2+P_4$ | 011 |

They span $W_2$. To see the upper bound repeat the chord calculation of §10 for $P_1,P_2$. The line from $-P_1=(-10,3)$ to $P_2$ has slope 16. At slope $t$ put $x=-10+u$, $y=3+tu$. Remove the factor $u$. The quadratic has sum of roots $t^2+t+31$ and product $238+4t$, giving
$$
F_1(t)=(t^2+t+31)^2-4(238+4t),\qquad F_1(16)=301^2 .
$$
Use the cover $249z^2=F_1(t)$ and divisor $(P_2)-(O)$ as in §10. Its norm is the divisor of $16-t$. At 3 and 83 the unique roots are 0 and 45 with derivatives 1 and 68 respectively. Thus $16-r_p$ gives a square at 3 and a nonsquare at 83. At 7 and 43, the factors of 301, $F_1'(16)=19982$ is a unit. If 249 is a nonsquare unit and $16-t$ vanishes modulo the prime, its valuation equals that of $301^2-249z^2$, which is even. All other places contribute plus as in §10. Thus $B_1(P_1,P_2)=1$, leaving at most two dimensions.

Cover either point but keep the projected triples. The other point and $O$ suffice for every visible answer from $W_2$ onwards. Even the successive order ratios will only keep telling us that the plane has four elements. Uncover the point and add the two. We have recovered $D$ without changing a single visible answer.

<!-- page -->

## What may we do with the fifteen replies?

Return to the twist by 118081. Someone gives us a record passing through 32 and asks for a rational point. Find $i$ between 0 and 14 by matching the first reply against multiples of $(2,2)$ modulo 5 and the second against multiples of $(4,16)$ modulo 19. These determine $i$ modulo 5 and 3 respectively. Return $iT$. For instance
$$
(O,(4,16),O)\quad\longmapsto\quad 10T .
$$

What became of the class that passed the test? We never used it. Every element of $\mathcal X[32]$ gives the same coset. We have supplied a point for the record. Only a class with zero image in $\mathcal X$ could itself have come from a rational point.

Write $\rho\colon A(\mathbb Q)\to G$ for our three reductions. We can replace every point by the indicated multiple of $T$ in a question exactly when the answer is constant on the fibres of $\rho$. To ask whether **some** point gives a specified pattern of these replies, we can try just fifteen points.

**Did the replies determine a class?** By 8 we knew the four rational classes modulo doubles. Now, even with all three replies specified, **all four remain possible**. Indeed prescribe any rational class modulo $2^k$ and take a representative $P$. We can give it the record of $iT$ by adding $2^k jT$. Just solve
$$
2^k j\,\rho(T)=\rho(iT)-\rho(P)
$$
in the cyclic group of order fifteen. This works for every $k\ge1$. For example $O$ is a double and $15T$ is not. They give identical replies.

**Can we make the replacement respect addition?** Adding the records of $14T$ and $T$ gives the record of $O$. Adding the chosen points gives $15T$. No choice can work. Since 15 kills $I$, an additive choice would take values in $A(\mathbb Q)[15]$. This group injects at the good prime 13 into a group of order eight, so is trivial.

**Put 17 back.** For any further reduction $\psi$, the possible replies above the record of $iT$ are precisely
$$
\psi(iT)+\psi(\ker\rho).
$$
How much do we lose at 17 if we keep only our chosen point? Try the following two changes.

| Point | 5 | 19 | 13 | 17 | Order at 17 |
|---|---|---|---|---|---:|
| $K$ | $(0,1)$ | $O$ | $O$ | $(10,4)$ | 6 |
| $T$ | $(2,2)$ | $(4,16)$ | $O$ | $(15,13)$ | 4 |
| $K-12T$ | $O$ | $O$ | $O$ | $(10,4)$ | 6 |
| $15T$ | $O$ | $O$ | $O$ | $(15,4)$ | 4 |

At 17 the last two cyclic subgroups have distinct points of order two, $(0,0)$ and $(9,0)$. Their intersection is trivial. Their $6\cdot4$ sums exhaust $G_{17}$. Thus **every one of the fifteen records admits all 24 replies**. Even at the earlier tests we can change just this reply by adding rational points.

At 5, 19 and 13 we may replace every rational point by one of fifteen multiples of $T$. To put 17 back we used two points the replacement sends to $O$.

<!-- page -->

## A reply that never disappears

Keep $O$ at 5, 19, 13 and 17. At 113 I want $(74,52)$. On the same twist by 118081, **how long can I get away with it?**

Through every power of two. At 113 the point has order three. Doubling exchanges it with its negative, so it belongs to $2^nG_{113}$ for every $n$. Enter zero at every level. You can even keep the entry.

| Point | 5 | 19 | 13 | 17 | 113 |
|---|---|---|---|---|---|
| $O$ | $O$ | $O$ | $O$ | $O$ | $O$ |
| $40K$ | $O$ | $O$ | $O$ | $(13,5)$ | $(74,52)$ |
| $40T$ | $O$ | $(4,16)$ | $O$ | $O$ | $(74,52)$ |

Remove any one request at 17, 19 or 113. A rational point in the table now works. Why can no point give all five replies?

**Read modulo triples.** Rational 3-torsion injects at 13 into a group of order eight. Hence the rational quotient by triples has dimension two by our rank proof. At 17 the orders of $K,T$ are 6 and 4 in a group of order 24. Only $K$ survives modulo triples. At 19 the orders are 1 and 3 in a group of order 12. Only $T$ survives. These two readings therefore separate the entire rational quotient.

A rational point giving $O$ at both places must be a triple. At 113 direct addition gives a cyclic group of order 120 generated by the reduction of $K$, with $T=34K$. Our request is $40K$. It cannot be a triple.

**Count what remains.** Any passing class projects to a class of $W$ reading zero at the first four places. The bits at 5, 19 and 13 leave just the plane of $K,T$, and 17 separates that plane. Hence the reply at 113 must be a double.

Use $P=K-12T$ again. It gives $73K$ at 113, a generator. Multiples of $6P$ keep all four identity replies and supply all twenty multiples of six. These are precisely the rational replies since we also need triples. At any test the zero class admits the whole odd part, $8G_{113}$. Adding it to $6G_{113}$ gives $2G_{113}$, all sixty doubles.

So there are forty impossible replies left. For each we can keep a compatible chain forever by using the Kummer classes of one fixed rational point and changing its reply by an odd-order point. Above any other rationally realized record at the first four places, translate by a point giving that record. The counts stay twenty and sixty.

To refuse $(74,52)$ we used the **rational** quotient by triples. We have made no computation of the 3-Selmer group.

<!-- page -->

## 14. Who wrote the zero?

I have a zero in my book. Somebody compared my departure with $X$ through 4 and found that they agreed. I have lost the signature.

It could have been 47 or 233. Give me one more comparison before the walk. I shall give you the opening at 263 and the return at 1321. Which instruction brought me back?

Use the twist by 118081 and the fixed references of p.52. Either reviewer can write on any of the sixteen starts. Either return is possible. Here are the four readings again, added modulo two.
$$
A=w_1,\quad B=w_1+w_3,\quad s=w_1+w_2+w_3+w_4,\quad r=s+w_3+e.
$$
The reviewers at 47 and 233 get $A,B$ respectively. Use the ordinates when comparing points. At opening and return we get $s,r$. We want $e=A+B+s+r$, zero for $R$ and one for $T$.

**Whoever didn't write, please write now.** Stay through 4. If each remembers whether they wrote, we can have both bits without either signature. Add them in either order.

**Start again and wait until inclusion through 8.** Keep just the original zero. Neither reviewer saved the unused comparison. We get only fresh comparisons at the new level. Ask 47 and suppose we get a one. Through 4 we multiplied by 14. Inclusion doubles the representative and now we multiply by 7. This is the very same point. So $A=1$. It was 233 who wrote the zero.

Suppose we get a zero instead. Ask 233 as well. On p.29 the two possible marks were $O,(48,0)$. The multiplier stays 61 and inclusion doubles both to $O$. Take $s=r=0$. Here are all the possibilities, with the labels of p.54.

| Writer | Possible offsets | Return |
|---|---|---|
| 47 | 0, 10 | $R$ |
| 47 | 6, 12 | $T$ |
| 233 | 0, 10 | $R$ |

**Tell me I came back by translation.** Then 47 wrote. We had to get the comparison at 233 through 4.

**Tell me instead that I came back by reflection.** Uncover the start too. It was zero. Had we kept the name, could we still have guaranteed the answer through 8 using just these two reviewers? If 233 wrote, yes. If 47 wrote, the first two lines defeat us. Through 16 both comparisons disappear by p.52. Even the whole journey leaves us unable to say whether we missed our last opportunity on passing from 4 to 8 or from 8 to 16.

<!-- page -->

## What else will fit in one bit?

Let me consult 13 through 8. With the ordinates, p.56 gives $C=w_3=A+B$. I can tell you $e=s+r+C$ without looking in the book.

Could we have made better use of that one bit? Give the reporter even the writer's name and the solution. Let the reader see the original entry $m$, now either zero or one, the marks $s,r$ and just one bit from the reporter. Any choice of speaker visible to the reader must fit in the bit.

Fix $m,s,r$. Choose either instruction and either writer. Put
$$
w_3=s+r+e,\qquad
w_1=\begin{cases}m&\text{for 47},\\ m+w_3&\text{for 233}.\end{cases}
$$
Choose $w_4$ freely and solve for $w_2$ from $s$. Both choices work.

The replies for $R$ and $T$ must be disjoint if the reader can always tell the instruction. Each needs at least one reply. Each therefore uses up one whole reply. **Both writers still fit every answer**, even after the solution.[^four_in_two]

**Allow three replies.** Through 8 consult 13 and, if necessary, 47. Report which comparisons could have supplied the entry.

| Reply | How to make it | Instruction bit |
|---|---|---|
| Both | $C=0$ | $s+r$ |
| 47 alone | $C=1$ and $m=A$ | $s+r+1$ |
| 233 alone | $C=1$ and $m\ne A$ | $s+r+1$ |

We learn the name whenever the comparisons differed. On agreement either writer can have used the very same start.

**Choose the writer in advance of the walk.** Withdraw 13. Announce a rule assigning a writer to each start. Whoever writes must enter their own comparison through 4. The reader gets just $m,A,s,r$, with $A$ obtained afresh through 8.

Keep every start and both returns. **Every successful rule leaves $B$ in the book.** Suppose 47 writes on a disagreement. Add $6=P_2+P_3$ to the offset. This preserves $A,s$ and reverses $B$. On the new start either reviewer must write the old $A$. Exchange the instructions and even $r$ agrees. Conversely $m=B$ suffices. See `owes` in the [example](https://github.com/Protonk/Dovetail/blob/main/clients/Client/Anonymous.lean) for [`Dovetail.Anonymous`](https://github.com/Protonk/Dovetail/blob/main/Dovetail/Anonymous.lean).

[^four_in_two]: If two possible authors can each give either answer with the same visible record, one further bit cannot identify both the author and the answer. [Proof](https://github.com/Protonk/Dovetail/blob/main/Dovetail/Connections.md#four_in_two) · [Other End p.24](https://github.com/Protonk/Dovetail/blob/main/paper/start-at-the-other-end.md#23-the-editor-has-both-sheets) · [How Deep? p.37](https://github.com/Protonk/Dovetail/blob/main/paper/how-deep.md#36-three-messages-while-the-desk-is-open)

<!-- page -->

## You write

You are 47. You got zero and sent it privately to 233. Two envelopes come back. One contains the other comparison. One says who will write. Both arrive on every start. The rule gives you the job on agreement and 233 the job on disagreement.

At 233 keep the original $B$. Compare my departure again, this time with $X+j(AP_1)$ as on p.54. This reads $A+B$. The temporary change for $A=1$ is the rational move $2(T-K)$ on p.29.

**Open the instruction.** It says “You write.” What's in the other envelope?

Zero. A moment ago you could have had either of these starts.

| Offset | $A$ | $B$ | Opening $s$ | Writer |
|---|---:|---:|---:|---:|
| 0 | 0 | 0 | 0 | 47 |
| 6 | 0 | 1 | 0 | 233 |

**Open the comparison first instead.** The zero tells you already who will write. Give me both envelopes open, the start, the journey and the solution. How could I tell which envelope first taught you that you agreed?

Under *every* successful rule for the book without signatures, a request to you establishes agreement, since $m=A$ and we proved $m=B$. It first teaches you this precisely when a disagreement still fitted everything you had seen before the request.

**Could 233 make the request without first learning your comparison?** Allow any finite conversation. You know just $A$ and 233 knows just $B$. Earlier messages specify the next speaker. Each message depends only on those earlier messages and the speaker's bit. Include every visible signal. At the end 233 decides whom to ask.

Stop just before 233 asks you. Suppose $(a,b)$ and $(a',b')$ fit the conversation. All four input pairs are available, even with $s=0$, at offsets $0,3,5,6$. Try $(a',b)$. At every step you can give your answer from the second account and 233 theirs from the first. Each speaker sees the same preceding messages.

Take $(a,b)$ to be the actual pair. On $(a',b)$ the reviewer at 233 issues the same request. Thus $a'=b=a$. Anyone who heard the conversation already knows your bit. Try `cross` and `before` in [`Dovetail.Request`](https://github.com/Protonk/Dovetail/blob/main/Dovetail/Request.lean).

<!-- page -->

## Put the name back

Let the reader see the signature too. We can change the rule. Let 233 ask 47 to write if $B=0$ and write personally otherwise. The name gives $B$. The reader can always call $e$.

Try starts 0 and 5. In both cases 233 sees zero and asks you to write. You agree on 0 and disagree on 5. Now 233 can make the request without knowing which.

How long can **you** remain uncertain? Given the request, your $A$ and the opening $s$, you must know $B$ under every successful rule. If two starts still fit and differ in $B$, bring both back with $r=0$. They need opposite instructions, yet the reader sees your name, your entry $A$ and the same $A,s,r$.

**Let 1321 choose.** Give the job of choosing to a third reviewer. Compare the departure with $X$ through 4. The bit from p.51 is
$$
D=w_1+w_2+w_4=s+A+B.
$$
Ask 47 on zero and 233 on one. The name gives the reader $D$, hence $e=D+r$. On starts 0 and 4 you have $A=0$ and the same request. Did you agree with 233? The opening settles it. Here $A+B=s$.

**Try 809.** Put $F=D+A$. The signature can give $F$ instead, since the reader also gets $A$. Again ask 47 on zero. You still receive the same request on 0 and 4. See [the signed trials](https://github.com/Protonk/Dovetail/blob/main/paper/request.md#was-it-the-prime-that-mattered).

| Prime | Root of $h$ | Row | Multiply by | Marks through 4 |
|---:|---:|:---:|---:|---|
| 1321 | 884 | 1101 | 324 | $O,(826,0)$ |
| 809 | 665 | 0101 | 210 | $(492,150),(492,659)$ |

Subtract 665 from $-40,-36,-32,-28$ modulo 809. Only the second and fourth differences are nonsquares. This gives $F$. At 1321 inclusion through 16 followed by multiplication by 81 gives the same mark as multiplication by 324 here.

By p.28 doubling the mark gives $O$ at 1321 and the point of order two at 809, since $D(L)=0$ and $F(L)=1$. Cover the ordinates. At 1321 we can still choose the writer. At 809 we get 492 either way.

<!-- page -->

## Can we keep them both?

I should like to cover the ordinates at 809. I will uncover them at 1321 in exchange. You may keep the entire point at 47. Or, if you prefer, at 991.

**Can you have both?**

Take a copy of $X$ and all sixteen departures through 4. Add the same rational point $Q$ to everything in the copy. The gap $j(w)$ from the reference stays put. We still get $D(w),F(w)$ if we compare the points. What can we see with the ordinates covered?

To keep a place, choose any local representative there. I must leave that very reduction unchanged. This amounts to $Q$ reducing to $O$, whichever representative you chose.

Call the class of $Q$ modulo doubles $q$. The copy now lies above $L+q$. At either prime, twice the mark of the new reference is the point of order two or $O$ according to the bit on $L+q$. In the former case the marks are negatives with one abscissa. In the latter they are $O$ and the point of order two. To exchange the need for an ordinate we require
$$
D(q)=F(q)=1.
$$
Insist that the copy remain above $L$ and we cannot even begin. Adding $j(q)$ as on p.54 would keep it there.

Use the points $K,T$ of §11. From now on $T$ is the point. By p.34, $K=P_4$ and $T=P_1+P_4$ span modulo doubles. Applying this twice gives
$$
Q=iK+jT+4N,\qquad D(q)=i\bmod2,\qquad F(q)=(i+j)\bmod2 .
$$
Here $j$ is an integer. The exchange requires $i$ odd and $j$ even. Thus **every exchange has class $K$**.

Try $K-34T$. It reduces to $O$ at 47 by p.28. The marks at 809 become $O,(707,0)$ and at 1321 they become $(988,190),(988,1131)$. To keep 991 try $13K$ instead. There $K=(382,917)$ has order thirteen.

At 47 and 991 the row is $1000$, so they agree on every offset. Measure the marks of the movement through 4 in units of the mark of $T$, of order four.

| Prime | Root | Multiplier | Mark of $T$ | Mark of $K$ | Mark of $Q$ |
|---:|---:|---:|---|---|---|
| 47 | 41 | 14 | $(42,32)$ | $(39,0)$ | $2i+j$ |
| 991 | 340 | 234 | $(259,30)$ | $O$ | $j$ |

For an exchange the two answers are even and differ by two modulo four. Exactly one is zero. Keeping the whole point at both places would already require both marks to be zero.

Keeping a mark alone costs less. At 47 try $K+2T=36T$ locally. Its mark is $O$. The point has order fourteen.

<!-- page -->

## Which movements are forbidden?

Can I repair $K$ by subtracting twice some rational point? Its marks are $(2,0)$ in the units just used. We need a half of 2 at 47 and a half of 0 at 991. The first must be odd and the second even. Yet $2i+j$ and $j$ always have the same parity.

**Both marks have halves. No pair of halves occurs.**

Let $\rho$ record any list of reductions and $I$ be the image of the rational points. A movement of class $q$ can leave all the reductions fixed if and only if
$$
\rho(Q)\in 2I
$$
for one representative $Q$ of $q$. Indeed $Q-2N$ works precisely when $\rho(Q)=2\rho(N)$. We can use marks in place of full reductions. In the last table every equal-parity pair occurs. Take $j$ from the second entry of the pair and solve for $i$. Doubling that image gives only $(0,0),(2,2)$.

**Suppose I haven't chosen the class yet.** Take two binary linear comparisons $f,g$ on rational classes modulo doubles. I want a movement with zero record that reverses both.

For $f$, find two rational points with the same record and different answers. Do the same for $g$. The second pair may have an entirely different record.

This suffices. Subtract within each pair. Both differences have zero record. If either reverses both comparisons use it. Otherwise add the differences. Conversely a successful movement and $O$ supply both pairs.

Thus we cannot make the exchange precisely when the record determines at least one of the two comparisons. In the last table, write $u=2i+j$ and $v=j$ modulo four. It determines both.
$$
D(q)=[u\ne v],\qquad F(q)=[u\ne -v].
$$
Reverse both units and both formulas survive. Reverse just one and they exchange jobs.

Try three comparisons. With no protected places, $K,T,K+T$ give $011,101,110$ in the order $A,D,F$. Any two can be reversed together.[^flip_two] All three cannot, since $A+D+F=0$.

Try `criterion` and `clear` in [`Dovetail.Interchange`](https://github.com/Protonk/Dovetail/blob/main/Dovetail/Interchange.lean). The [longer calculation](https://github.com/Protonk/Dovetail/blob/main/paper/interchange.md#how-many-comparisons-may-we-change-together) tests any number of comparisons and changes the twist.

[^flip_two]: Knowing three bits whose sum modulo two is fixed, one can flip any two together and preserve the sum. Flipping all three reverses it. [Proof](https://github.com/Protonk/Dovetail/blob/main/Dovetail/Connections.md#flip_two) · [How Deep? p.31](https://github.com/Protonk/Dovetail/blob/main/paper/how-deep.md#30-can-you-write-the-review-before-i-choose-again)

<!-- page -->

## 15. Keep one more prime

I made the exchange at 809 and 1321. I promised to leave two reductions alone. I have kept both promises.

I kept one of these pairs. I have rubbed out the tick beside it.
$$
(991,12413),\quad(47,5333),\quad(2467,4253),\quad(4931,14699).
$$

Now you ask me to keep **23081** as well. I may begin again with any rational movement, provided I still keep both old promises. Can I do it?

I kept the class of my movement. It was $K$.

I even kept the list of **all** classes that could have left those two reductions alone. It was $0,K$.

Here are the figures. At each prime $p$ write $8h_p$ for the order of the group. Each $h_p$ is odd. The parenthesis gives the unique root of $h$ before twisting, then $h_p$. Try any of the four new primes against any of the four old pairs.

| First old prime | Second old prime | New prime | $b$ |
|---|---|---|---:|
| 991 (340, 117) | 12413 (10259, 1553) | 15139 (1738, 1889) | 0 |
| 47 (41, 7) | 5333 (5156, 675) | 23081 (16740, 2899) | 1 |
| 2467 (1196, 303) | 4253 (2991, 519) | 16001 (10854, 1985) | 2 |
| 4931 (2756, 627) | 14699 (11063, 1831) | 15013 (1670, 1861) | 3 |

All twelve primes give $1000$ by the square test of §10. Thus each reads the same bit on every one of the sixteen departures. On rational movements $T$ gives one and $K$ gives zero. The 2-primary part is cyclic, so $h_pT$ has order eight and $h_pK$ is an even multiple of it.

**Find that multiple.** Reduce the two points on p.27 and add. The last column records the answer for all three primes on its line.
$$
h_pK=2b\,h_pT .
$$
At 47 we already have $K=34T$. At 5333 the multiples of $K,T$ by 675 are $(3073,1467),(3940,1798)$. At 23081 the multiples by 2899 are $(2008,8362),(22457,643)$. Double the second point in each pair.

<!-- page -->

## What should I have written?

Write $Q=iK+jT+8N$. Apply the spanning assertion on p.34 three times. For an exchange $i$ is odd and $j$ is even. If the reduction of $Q$ at $p$ is $O$, then
$$
0=2bi+j\pmod8,\qquad b=-i(j/2)\pmod4 .
$$
We divided by two before working modulo four. Every odd number is its own inverse modulo four.

**A single movement gives a single answer.** All the primes we keep must be on one line. Conversely choose a line and take $H$ to be any common odd multiple of its three $h_p$. Then
$$
H(K-2bT)
$$
keeps all three reductions. Multiplication by $H$ preserves the class $K$. This also verifies the old list $0,K$. Each protected prime already excludes $T,K+T$.

So 23081 can be added just to 47 and 5333. Of sixteen requests four succeed.

**Keep the point.** One movement keeping 47 and 5333 is
$$
Q=14175K+9450T=4725(3K+2T).
$$
At 23081 it gives $(20700,1670)$. It fails. But $2899Q$ works. Indeed for *any* old witness on this line the congruence gives $2899Q=O$ at the new place. Both old zeros survive the multiplication.

**Put the point away.** Before you name the next prime I may leave one entry. You know the table, the rules and that I succeeded. All you get about the earlier calculation is that entry. You must always give the right answer.

Any two lines require different entries. Name the new prime from the first of the two. The answer has to be yes there and no on the other. **Four values are necessary.** The two bits of $b$ calculated from any successful witness suffice.

**Build the point too.** Even if we destroy the witness, you can use the formula above. Take $H$ from the whole public table if you like. If you tell me which prime you want *before* I write, a single yes or no will settle the question. On yes, you can supply the point yourself.

So far my two bits give away both old names. Let me promise **any nonempty selection** of the eight old primes. I still have to succeed. Of the 255 selections only twelve work. I can keep the first prime on a line, the second, or both. The same two bits still do both jobs. You need never learn which of the three promises I made.

Try `needs_four` and `read` in the [four-line example](https://github.com/Protonk/Dovetail/blob/main/clients/Client/Promises.lean).

<!-- page -->

## I kept the point. I lost the addition.

How can I write the entry without knowing how many copies of $K$ and $T$ went into $Q$?

Go back to 47 and 991. We can use them to inspect $Q$ even if I never promised to leave either one alone. At 47 take $7Q$, at 991 take $117Q$. In units of the corresponding multiples of $T$ we get
$$
2i+j,\qquad j\pmod8 .
$$
Indeed $K=34T$ at 47 and $13K=O$ at 991. We can recover $i$ modulo four by subtracting and halving. That is all we need of $i$.[^paired_residues]

**Cover both ordinates.** Write down just the abscissae, giving $O$ its own mark. Put $j=-2bi$ modulo eight. The two multiples now read $2(1-b)i$ and $-2bi$ in their respective units. Multiplication by odd $i$ leaves 0 and 4 alone and takes 2 to either 2 or 6. Those last two are negatives.

| Entry $b$ | 47 | 991 |
|---:|:---:|:---:|
| 0 | 42 | $O$ |
| 1 | $O$ | 259 |
| 2 | 42 | 148 |
| 3 | 39 | 259 |

Neither column suffices. Together they give exactly the four entries.

**Try a single prime.** At 2833 the three roots are $820,2249,2600$. The order is $2880=45\cdot64$. Take
$$
U=45K=(724,1317),\qquad V=45T=(2385,857).
$$
Now $4U=(1223,0)$ and $4V=(1582,0)$. Thus $U,V$ have order eight. Their cyclic groups intersect only at $O$, since a nontrivial intersection would contain an element of order two.

No exchange can keep 2833 fixed. In $45Q=iU+jV$ the first coefficient is odd. Can we use this very prime to read the entry?

**Ask for the abscissa of $45Q$.** We have $45Q=i(U-2bV)$. For each $b$ form the point in parentheses and triple it. Up to sign this exhausts the odd multiples.

| $b$ | 0 | 1 | 2 | 3 |
|---|---|---|---|---|
| Possible abscissae | 724, 1731 | 2358, 785 | 1767, 2361 | 2553, 338 |

[^paired_residues]: Knowing $2i+j$ and $j$ modulo eight determines $i$ modulo four. Adding four to $i$ preserves both readings. [Proof](https://github.com/Protonk/Dovetail/blob/main/Dovetail/Connections.md#paired_residues) · [How Deep? p.26](https://github.com/Protonk/Dovetail/blob/main/paper/how-deep.md#25-what-does-the-measurement-oblige-me-to-disclose)

<!-- page -->

## Could one cyclic group have done it?

At 2833 no two lines can give the same abscissa. Equal abscissae give equal or opposite points. Compare the coefficients of $U,V$ modulo eight. We recover $i,j$ up to a simultaneous reversal. That reversal leaves $-i(j/2)$ unchanged modulo four.

Suppose we use one prime where the 2-primary part of the reduction group is cyclic. Let us have the **entire reduction** of $Q$, including the ordinate. Can we always write the entry?

Choose the prime before seeing the witness. Write $h$ for the odd part of the order and $U=hK,V=hT$ there. One of $U,V$ generates their joint group. Indeed the subgroups of a cyclic group of order a power of two are nested.

**Suppose $V=aU$.** Try
$$
K,\qquad (1-2a)K+2T .
$$
After multiplication by $h$ both give $U$. Their entries are zero and $2a-1$ modulo four.

**Otherwise $U=2aV$.** An odd multiple would have generated the same group. Try
$$
K+2(1-a)T,\qquad -K+2(1+a)T .
$$
After multiplication by $h$ both give $2V$. The entries are $a-1$ and $a+1$ modulo four.

So far these are candidate movements. **Make them witnesses.** Multiply both by $h$ and by all eight old odd factors on p.69. Their full reductions at the chosen prime agree. Their entries remain different, since multiplying both coefficients by an odd number multiplies the formula for $b$ by an odd square. Each movement now keeps the old pair on its own line.

Give either witness to the writer. We can follow the same reduction with every multiple we like. Ask for the new prime from the first line of the two. We still owe different answers.

**Name the new prime first.** Now its own cyclic group suffices. Multiply the old witness by the odd part of the new order there. We get $O$ precisely when the lines agree. In that case we have even made the required movement.

The [calculation](https://github.com/Protonk/Dovetail/blob/main/experiments/another.py) takes the abscissa from 2833. Try 1767, then 2361.

~~~sh
python3 -B experiments/another.py --read 1767 --add 16001
~~~

<!-- page -->

## How many promises must I remember?

Leave the table. Give me **any finite list of good odd primes** on 118081. I must keep each whole reduction and exchange the need for the ordinate at 809 and 1321. Whenever I succeed you may add a prime. I may choose a fresh witness.

Write $\#G_p=2^{e_p}h_p$ with $h_p$ odd. At each prime ask for all integers $z$ satisfying
$$
h_pK=2z\,h_pT\qquad\text{in }G_p .
$$
Start at $O$ and add $2h_pT$ until you return to $O$. Did you meet $h_pK$? If you missed it, refuse. If you met it at step $a$, counting from zero, the whole answer is
$$
z\equiv a\pmod m,\qquad m=\operatorname{ord}(2h_pT).
$$
Even if the group has several points of order two, the walk follows one cyclic subgroup.

**Try 2833.** Add $90T$ at each step. From the points on p.71 we get
$$
O,\quad(2300,2266),\quad(1582,0),\quad(2300,567),\quad O .
$$
We missed $45K=(724,1317)$. I can refuse before consulting any old promise.

**Try 1787.** Here $\#G_p=16\cdot111$ and $111K=O$. We met the target at step zero. At the fourth step we have $8(111T)=(855,0)$ of order two. So we return every eight steps. Can I refuse? If I promised 2467, yes. It needs $2$ modulo four (p.69). No multiple of eight will do.

**One integer must serve throughout.** Take $e\ge1$ at least as large as every $e_p$. Repeatedly using the basis modulo doubles, write a successful movement as $Q=iK+jT+2^eN$. The exchange requires $i$ odd and $j$ even. Choose $u$ with $ui\equiv1\pmod{2^e}$. At each place $2^eh_p$ kills the group. Multiply the zero reduction by $uh_p$.
$$
O=uh_pQ=h_pK+ujh_pT .
$$
Thus $z=-u(j/2)$ serves everywhere.

Conversely any common $z$ supplies $H(K-2zT)$ with $H=\operatorname{lcm}_p h_p$. It has class $K$ and reduces to $O$ throughout.

**Keep a single congruence.** Begin with $0$ modulo one. All moduli are powers of two. Compare the two residues modulo the smaller modulus. If they differ, refuse. No further requirement can repair either refusal. Otherwise keep the congruence with the larger modulus.

One requirement of largest modulus now answers every later question about existence.[^nested_promises] To build the point also keep $H$, initially one, taking the least common multiple with each new odd factor. The twelve selections on p.70 all start at modulus four. Two bits remember their requirement for every later question. A new promise can cost more.

Use `merge_iff` and `keep_iff` in [`Dovetail.Promises`](https://github.com/Protonk/Dovetail/blob/main/Dovetail/Promises.lean) once the congruences have been supplied.

[^nested_promises]: In a list of integer requirements, one residue modulo a multiple of every modulus suffices if its representative meets every requirement. [Proof](https://github.com/Protonk/Dovetail/blob/main/Dovetail/Connections.md#nested_promises) · [How Deep? p.38](https://github.com/Protonk/Dovetail/blob/main/paper/how-deep.md#37-when-is-it-safe-to-forget)

<!-- page -->

## Did I promise you 883?

Here is the very point I used.
$$
Q=2883045(K-4T).
$$
I made two promises. The first was to keep 2467. The other was to keep either 4253 or 883. I have forgotten which.

I can give you every addition I made. I can give you the reduction of $Q$ at every good prime. Can I take on 1877?

| $p$ | $\#G_p$ | $h_p$ | $h_pK$ | $h_pT$ | Required $z$ |
|---:|---:|---:|---|---|---|
| 2467 | 2424 | 303 | $(1461,0)$ | $(116,2177)$ | 2 mod 4 |
| 4253 | 4152 | 519 | $(2645,0)$ | $(1723,507)$ | 2 mod 4 |
| 883 | 880 | 55 | $(746,791)$ | $(399,719)$ | 2 mod 8 |
| 1877 | 1888 | 59 | $(985,460)$ | $(885,588)$ | 6 mod 16 |

Check the last column by doubling the point in the preceding one, then adding until it returns. The orders of the doubled points are $4,4,8,16$.

The coefficient $2883045$ is the least common multiple of $303,519,55$. We have $z=2$. Thus **the point keeps all three old reductions**, including the one I never promised to keep.

At 1877 it gives $(373,1195)$. The old point fails in either account.

If I promised 4253, take $z=6$. Both old congruences hold. The point
$$
3092721(K-12T),\qquad 3092721=\operatorname{lcm}(303,519,59)
$$
works at all three places now required. It moves 883.

If I promised 883, we need 2 modulo eight and 6 modulo sixteen. No rational point of class $K$ can do it.

~~~sh
python3 -B experiments/another.py --keep 2467 4253 --add 1877
python3 -B experiments/another.py --keep 2467 883 --add 1877
~~~

We can tell that I kept 883. Did I have to?

<!-- page -->

## What did the denominator keep?

I saved two numbers. From $Q$ I took **just the denominator** of $X'(Q)$ in lowest terms. From the promises I took their largest modulus $m$ on p.73. Use one for an empty list.

These two numbers suffice to decide any further finite list of requests and, on success, to supply a rational movement.

**Try $K$.** Its abscissa is $3073803620/247^2$. The denominator gives us 13 and 19. At 13 both $K,T$ reduce to $O$. At 19 we have $K=O$ and $T$ of order three. The old modulus can only be one.

Ask to keep 47 as well. We need $z=1$ modulo four. Try $7(K-2T)$. It works at 47 since $K=34T$ there. At 19 we get $(4,16)$. Had I promised to keep 19?

Multiply by three. Now $21(K-2T)$ works in either case.

~~~sh
python3 -B experiments/another.py --denominator 61009 --modulus 1 --add 47
~~~

**In general** $Q\ne O$ since it has class $K$. A good odd prime divides the denominator precisely when $Q$ reduces to $O$ there. An integral abscissa forces an integral ordinate by the equation. A pole puts the reduction at the unique point at infinity.

List the good odd prime divisors. We have every promised place and possibly others. Keeping this entire list was possible. I did it. Apply p.73 to the list and get $z\equiv a\pmod M$.

**Which part may I use?** The promised list gave one congruence of modulus $m$ dividing $M$. Since $a$ satisfies it, the promised list allows **all** $z\equiv a\pmod m$. Test the next request against this congruence. When constructing a point, keep the odd factors from the entire list. They clear the odd parts even at places whose names we lost. Try `recover` in [`Dovetail.Promises`](https://github.com/Protonk/Dovetail/blob/main/Dovetail/Promises.lean).

On p.74 we can spare ourselves the work of writing out the denominator. We already know $a\equiv2\pmod8$. May I reduce that answer modulo four? The point cannot tell me.

**What if I also forgot the precision?** Say I kept a reduction through $p^r$. A pole of order $2k$ in $X'$ gives a pole of order $3k$ in $Y'$. Thus $t=-X'/Y'$ has valuation $k$ and $r\le k$. Multiplication by $p$ takes a point reducing to $O$ at least one level deeper (p.35). Multiply the replacement by $p^{k-1}$ as well. It now works through $p^k$. All these extra factors are odd.

**Try $13K$.** Since $K$ keeps 13, this point keeps $13^2$. I promised that much and one more place, either 19, 127 or 991. The point keeps all three. At 19 we already know $K=O$. At 991 use p.67. At 127 we have
$$
\#G_{127}=143=11\cdot13,\qquad K=(91,85),\qquad T=(66,102),\qquad 13K=O .
$$
Now you ask for 47. Try multiplying $21(K-2T)$ by 13. Which promise did you need me to remember?

<!-- page -->

## May I keep 273?

On p.67 we used $13K$ precisely to keep 991. **If that was the promise, refuse.** We need $z=0$ modulo four at 991 and $z=1$ modulo four at 47. No rational exchange can keep both.

I find the number I saved. It was $m=1$. That rules out 991, which would give four. Either 19 or 127 gives one, so I can say yes to 47 without learning which I promised.

**Give me the point.** Try the suggestion on the last page.
$$
S=273(K-2T),\qquad 273=13\cdot21 .
$$
At 13 the first coefficients $t/13$ of $K,T$ are 3 and 9 modulo 13. The group law adds them. Before the last multiplication we had $21(3-18)\equiv10\pmod{13}$. Multiplying by 13 clears that coefficient. We have kept $13^2$.

The point still works at 19 and 47. Try it at 127 before going on.

~~~sh
python3 -B experiments/another.py --try-z 1
~~~

Since $13K=O$ there, we get $S=-546T=26T$ in the group of order 143. Here is a short check. Add
$$
6T=(52,7),\qquad 7T=(62,34).
$$
Even before adding, their different abscissae tell us they cannot be negatives. Thus $13T\ne O$. Their sum is $(26,114)$. Double it to get $S=(29,91)$.

How many copies of $S$ do we need? Eleven suffice since $143$ divides $11\cdot273$. As $S\ne O$ at 127 it has order eleven there. Thus $11S$ works whichever promise I made.

**Keep the multiplier instead.** Which integers $z$ let $273(K-2zT)$ do the whole job without learning whether I promised 19 or 127?

Every $z$ works through $13^2$ because $K,T$ both reduce to $O$ at 13. Every $z$ works at 19 since three divides 273. The movement still has class $K$.

At 127 we have $273K=O$. So there the new point is just $zS$. We need $11\mid z$.

At 47 we have $K=34T$. The order of $T$ is 56 since $28T=(39,0)$ and $8T=(41,33)$ are both nonzero. Thus we need $56\mid273(34-2z)$, or $z\equiv1\pmod4$. Of the multiples of eleven that leaves exactly
$$
z\equiv -11\pmod{44}.
$$
When we could choose the multiplier, 127 placed no condition on $z$. Fix it at 273 and we owe a multiple of eleven. Fix it at 3003 and every $z\equiv1\pmod4$ works. Try `keep273` and `keep3003` in [`Client.Promises`](https://github.com/Protonk/Dovetail/blob/main/clients/Client/Promises.lean).

<!-- page -->

## Which place needed the thirteen?

[Two readers](https://github.com/Protonk/Dovetail/tree/main/reports/opus-sol-03) gave me $33$ and $-11$. The same answer modulo 44. Stop them both **before** multiplying by 273. Write $P_z=K-2zT$.

| $z$ | At 19 | At 47 |
|---:|---|---|
| $33$ | $O$ | $(13,4)$ |
| $-11$ | $(4,16)$ | $O$ |

At 19 the first reader has already finished. At 47 the other has $K+22T=56T=O$. Can we arrange to finish at both places? Could we leave out the multiplication altogether?

Keep all four promises, through $13^2$ and at 19, 127 and 47. I may choose any odd multiplier $H$ and any integer $z$.

**We need $13\mid H$.** At 127 check that $55T=(91,85)=K$. Since $K$ has order thirteen, the order of $T$ is divisible by thirteen. For $iK+jT$ to vanish there we need $55i+j\equiv0\pmod{13}$. Now put the first coefficient at 13 beside it.
$$
\begin{aligned}
3i+9j&\equiv0\pmod{13} &&\text{to keep }13^2,\\
3i+j&\equiv0\pmod{13} &&\text{to keep }127.
\end{aligned}
$$
Subtract. Both $j$ and $i$ must be multiples of thirteen. For $HP_z$ we have $i=H$.

Try `need13` and `before13` in [`Client.Promises`](https://github.com/Protonk/Dovetail/blob/main/clients/Client/Promises.lean) for this subtraction and the next calculation.

**Try just thirteen.** For $P_z$ itself to keep 19 and 47 we need $3\mid z$ and $z\equiv17\pmod{28}$. For $13P_z$ to keep 127 we need $11\mid z$ since $13T$ has order eleven. Thus $z=33s$ and $5s\equiv17\pmod{28}$. Take $s=9+28b$. We have
$$
z=297+924b .
$$
Now $13P_z$ keeps all four promises. Before multiplying, which place is still waiting?

Reduce $z$ modulo thirteen. We have $z\equiv11+b$. At 13 the first coefficient of $P_z$ is $3-18z\equiv-5b$. At 127 we have $P_z=(55-2z)T$. Eleven already divides $55-2z$. Modulo thirteen this integer is $-2(b+3)$. Try $b=0$ and $b=-3$.

| $b$ | $z$ | $t(P_z)/13$ modulo 13 | $P_z$ at 127 |
|---:|---:|---:|---|
| $0$ | $297$ | $0$ | $(37,96)$ |
| $-3$ | $-2475$ | $2$ | $O$ |

~~~sh
python3 -B experiments/another.py --try-z 297 -2475 --multiplier 1
~~~

Change 1 to 13. In the first row I needed the thirteen at 127. In the second I needed it at 13.

<!-- page -->

## 16. Can eight marks replace forty rows?

Take the original curve $y^2+xy=x^3-x^2-79x+289$ again. Set $R=P_3-3P_2$, $S=-5P_1-10P_3$, and $J=84S$. At 5, 11, 13, 17 and 19 the movement $J$ is zero. We are allowed to inspect 13 and 53 before choosing to stay or add $J$. We owe no promise at 53.

| Prime | $R$ | Order | $J$ |
|---:|---|---:|---|
| 13 | $(1,11)$ | 20 | $O$ |
| 53 | $(17,13)$ | 8 | $(27,12)=2R$ |

As $n$ runs from 0 through 39, the common multiples $nR$ give forty different pairs of replies. Call this table $F$. Move if the arrival is on $F$, otherwise stay. Since $J$ has indices 0 and 2, which disagree modulo four, the final pair always lies outside $F$. This is [the earlier table](https://github.com/Protonk/Dovetail/tree/main/reports/fable-08). It needs just one yes/no mark if someone else looks up the entry for us. A single bit can give the choice directly, whether or not the rule reports membership of $F$.

Can we keep marks that add when the author adds two arrivals? On the two clocks read the difference of the indices modulo four. The movement adds two. Move on zero. A reading of the parity alone leaves these two possibilities together.

**An arrival outside the clock.** All twenty points at 13 are on our clock. At 53 there are sixty-four, of which only eight belong to the clock. Even the four original rational points give replies at 53 outside it. Take two new hands, $Q=(5,50)$ and $W=(0,17)$ at 53. Their orders are sixteen and four. Their $16\cdot4$ sums are distinct, and $2Q=R$.

The actual replies give coordinates $a$ modulo 20 at 13 and $(b,c)$ modulo $(16,4)$ at 53, multiplying $R$ and $(Q,W)$ respectively. Keep just
$$
L=b-2a\pmod8.
$$
The reading adds because both 16 and twice 20 are divisible by eight. Adding $R$ changes $(a,b)$ by $(1,2)$ and leaves $L$ unchanged. Every entry of $F$ has $L=0$. Adding $J$ changes the reading by four. Move on zero and the final reading is always nonzero.[^paired_exchange]

[^paired_exchange]: For integer coordinates $a,b$, keep the residue of $b-2a$ modulo eight and add four to $b$ precisely when this reading is zero. The reading is unchanged by adding one to $a$ and two to $b$, and after the choice it is nonzero for every arrival. [Proof](https://github.com/Protonk/Dovetail/blob/main/Dovetail/Connections.md#paired_exchange) · [Other End p.16](https://github.com/Protonk/Dovetail/blob/main/paper/start-at-the-other-end.md#15-keep-half-the-visits) · [How Deep? p.23](https://github.com/Protonk/Dovetail/blob/main/paper/how-deep.md#22-may-i-keep-the-half-step-secret)

The conclusion applies to arbitrary local pairs, hence to all rational arrivals. It allows more moves than the forty-row test. For example, the rational point $M_0=P_1+P_2+5P_4$ has coordinates $(0,0,1)$. Adding $M_0$ to any rational arrival changes only the forgotten $W$ coordinate.

<!-- page -->

## Can you make the marks add?

The coordinates can be found by successive additions.

| Rational point | $a$ at 13 | $b,c$ at 53 | $L$ |
|---|---:|---|---:|
| $P_1$ | 14 | 1, 2 | 5 |
| $P_2$ | 16 | 13, 2 | 5 |
| $P_3$ | 9 | 9, 2 | 7 |
| $P_4$ | 18 | 10, 1 | 6 |

In fact all 1,280 pairs arrive. In the first two coordinates $P_1$ has order eighty. Neither $P_3$ nor $2P_3$ belongs to its cyclic group: the first coordinate forces an even multiple of $P_3$, while for the double the second coordinate forces an even multiple of $P_1$, which disagrees in the first coordinate modulo four. Also $4P_3=4P_1$ in these two coordinates. Thus $iP_1+jP_3+kM_0$ gives every pair for $0\le i<80$, $0\le j,k<4$. All eight marks already arrive on $kP_1$ for $0\le k<8$. Suppose we read an additive mark $f$ from the paired local replies of any rational arrival, in an abelian group. We may choose to stay or move by a rule on that mark alone.

If $f(J)$ equals $f(kR)$ for any integer $k$, compare the rational departures $-J$ and $-kR$. Their marks agree. Staying at $-kR$ leaves an entry on $F$, and moving from $-J$ gives $O$, also on $F$. No common choice can guarantee escape.

Regard two marks as equivalent when their difference is a multiple of $f(R)$. Denote the resulting marks by bars. The paired local coordinates give
$$
8P_1=12R,\qquad J=4P_1+24R
\quad\text{at both primes.}
$$
The first gives $8\overline f(P_1)=0$. The second gives $4\overline f(P_1)=\overline f(J)\ne0$. Hence $\overline f(P_1)$ has order eight.[^eight_distinct] Its eight multiples are all distinct, so the ordinary marks on the eight rational arrivals $kP_1$ must differ. Eight are necessary and the preceding reading suffices.

[^eight_distinct]: Suppose a reading on the integers has period eight, equality of readings persists under every common integer translation, and the readings at zero and four differ. Then the eight readings at integers zero through seven are pairwise distinct. [Proof](https://github.com/Protonk/Dovetail/blob/main/Dovetail/Connections.md#eight_distinct) · [Other End p.15](https://github.com/Protonk/Dovetail/blob/main/paper/start-at-the-other-end.md#14-which-two-visits-could-have-the-same-gap) · [How Deep? p.18](https://github.com/Protonk/Dovetail/blob/main/paper/how-deep.md#17-which-way-did-i-go)

**Delete a mark.** Parity, or even the reading modulo four, identifies $O$ and $-J$. Staying at one and moving from the other would leave $O$. If we just keep the zero flag of $L$, both $P_1$ and $-P_1$ have nonzero labels. The flag of $P_1+P_1$ is nonzero and the flag of $P_1-P_1$ is zero. The two input flags agree across these two additions. Thus one bit suffices to give the instruction while failing the addition test.

~~~sh
python3 -B experiments/paired.py
python3 -B experiments/paired.py --point 1 1 0 5
python3 -B experiments/paired.py --coords 0 0 0
~~~

Try the last two arrivals. The reader gets the additive mark, the chosen instruction and the final mark. The author supplies either point coefficients or local coordinates. The program checks the orders, the local group tables, both rational witness equalities and every one of the 1,280 arbitrary local pairs.

<!-- page -->

## Did we prevent a tie?

At departure $A$ compare the full canonical logarithmic $x$-heights of $A+iD$ and $A+jD$, with $D=2R$ and distinct integers $i,j$. Set $C=H(D)>0$ and
$$
e(A)=\frac{2\langle A,D\rangle}{C}.
$$
Using the bilinear form of the canonical quadratic height, their signed difference is
$$
H(A+iD)-H(A+jD)=(i-j)C\big(e(A)+i+j\big).
$$
As any integer is a sum of two distinct integers, a tie occurs exactly when $e(A)$ is an integer. Also $e(R)=1$ by $D=2R$. So the departures at which a tie can occur are exactly $nR+Z$ for integers $n$ and rational points $Z$ with $e(Z)=0$.

**A condition on all rational departures.** The eight-mark rule will avoid every tie exactly when every rational $Z$ with $e(Z)=0$ has $L(Z)=0$. Indeed, under that condition, any point admitting a tie must have label zero, by additivity and invariance under $R$. The rule always produces a nonzero final label. Conversely, if a perpendicular rational point $Z$ has nonzero label, the rule stays there and the opposite steps $-1,1$ tie.

We have yet to establish the condition on rational perpendicular points. The forty-row test would require every such point to land on $F$, which implies this condition because every entry of $F$ has label zero.

The lower bound of eight marks applies even if the requested guarantee is height separation on all rational departures. In the earlier collision between $-J$ and $-kR$, moving from the former produces $O$ and staying at the latter leaves an integer multiple of $R$. Both admit height ties. Thus an additive reader giving this guarantee must again separate the mark of $J$ from the subgroup generated by the mark of $R$. This lower bound leaves the guarantee open.

**Try a gap greater than five.** Take $P=-3P_1$. Both $P$ and $P+R$ have label 1, so this rule stays on either. At five doublings the six full heights give $-4<B<-3$ and $125<C<128$, where $B=2\langle P,D\rangle$. For a gap with $i+j\le-1$ the factor $|B+C(i+j)|$ is at least $C-B$. For $i+j\ge1$ it is at least $C+B$. At sum zero the step difference is even and at least two, so the gap is at least $2|B|$. Hence at $P$ every gap exceeds five. But the linear coefficient at $P+R$ is $B+C$, and the gap between $-1$ and zero is $|B|<4$. This defeats the particular rule's stronger promise. It leaves the question about ties open. The bounds use 64 leading bits and 18 logarithm terms with their positive tails bounded, rounding half-heights out at twelve decimals and doubling. The full-height omitted tail is bounded by $8/4^5$. Replay with [the gap tests](https://github.com/Protonk/Dovetail/blob/main/experiments/test_gaps.py).

<!-- page -->

## Could a different rule on the full pair succeed?

Keep both $L$ and the forgotten coordinate $c$. Write $q(A)=(L(A),c(A))$ for a rational point $A$. We add these readings modulo eight and modulo four respectively. All 32 readings arrive. The forty rows of $F$ give $(0,0)$ under this reading. Each of the 32 readings has forty full paired records, so the records giving $(0,0)$ are exactly $F$.

Let $K$ be the group of rational points $Z$ with $e(Z)=0$. Keep the set of readings $B=\{q(Z):Z\in K\}$. This is a subgroup. The shift has reading $s=q(J)=(4,0)$.

**Which full records can admit a tie?** Precisely those whose new reading belongs to $B$. If $e(A)$ is integral, subtract $e(A)R$ to obtain a point in $K$ with the same new reading. Conversely suppose a full record has the new reading of some $Z\in K$. Its difference from the full record of $Z$ belongs to $F$. Thus the record is attained by a rational point $Z+nR$, which admits a tie.

**Can any choice on the full replies work?** Exactly when $s$ lies outside $B$. If that condition holds, move on readings in $B$ and stay otherwise. Every resulting reading lies outside $B$, for otherwise $s$ would belong to this subgroup too.

If $s\in B$, then so is $-s$. Choose a rational perpendicular $Z$ with $q(Z)=-s$. The full replies of $-J$ and $Z$ differ by an entry of $F$. Consequently some rational point $Z+nR$ has exactly the full replies of $-J$. On the former departure staying admits a tie. On the latter moving produces $O$ and also admits a tie. We cannot give these two departures opposite answers using their identical replies.

This obstruction concerns actual rational departures. We have yet to decide whether such a perpendicular exists.

<!-- page -->

## Which of four readings shall I keep?

If $s$ lies outside $B$, its only element with second coordinate zero must be $(0,0)$. Indeed, every nonzero subgroup of the first clock contains four. Hence the second coordinate distinguishes all elements of $B$. There are only three cases.

* If $B$ has order four it is generated by some $(u,1)$ with $u$ even.
* If $B$ has order two it is generated by $(u,2)$ with $u=0$ or $4$.
* Otherwise $B$ consists of zero alone.

Give the reader one of four instructions for making a mark,
$$
L_k=L-2kc\pmod8,\qquad k=0,1,2,3.
$$
In the first case choose $2k=u$ modulo eight. In the second choose $4k=u$ modulo eight. In the third choose any $k$. The chosen reading vanishes on every element of $B$.[^four_marks] Each reading adds, is unchanged by adding $R$ and takes the shift $J$ to four. Moving on zero always produces a nonzero final reading. This rule avoids all ties exactly when the chosen reading vanishes on $B$.

[^four_marks]: For a decidable subgroup $H$ of $(\mathbb Z/8)\times(\mathbb Z/4)$, the element $(4,0)$ lies outside $H$ if and only if some integer $k$ with $0\le k<4$ satisfies $l=2kw$ modulo eight for every $(l,w)$ in $H$. [Proof](https://github.com/Protonk/Dovetail/blob/main/Dovetail/Connections.md#four_marks) · [How Deep? p.26](https://github.com/Protonk/Dovetail/blob/main/paper/how-deep.md#25-what-does-the-measurement-oblige-me-to-disclose)

Thus if **any rule using the full pair can avoid all ties, some additive eight-mark rule can too**. Conversely these readings are all obtained from the full pair, so success with any one gives a rule using the full pair. The finite subgroup has a membership table in classical mathematics. Determining membership for the actual group $B$ requires arithmetic evidence that we do not yet have.

**Try all four.** In the finite group take $B$ generated by $(0,1),(2,1),(4,1)$ or $(6,1)$, one generator at a time. The shift lies outside each resulting group, but only one of the four readings vanishes on each. Taking $B$ generated by $(4,0)$ defeats every rule. These are finite group tests of the argument.

Could a different additive reading with eight marks do better? The earlier lower bound gives eight distinct marks even after identifying marks differing by a multiple of the mark of $R$. If there are just eight marks, the mark of $R$ must be zero. The group of marks is cyclic of order eight, and the reading is determined by the pair $(L,c)$. Normalize the mark of $(1,0)$ to one, since its fourth multiple must be nonzero. The mark of $(0,1)$ is even since four times it is zero. This leaves precisely the four displayed readings. If a reading has a nonzero value on $B$, the image of $B$ contains four, so the tied-departure collision defeats any choice on that reading. This exhausts the possible successful eight-mark additive readings up to choice of cyclic generator.

All four zero-trigger rules stay at the two departures of the preceding example. Their $L$ is 1 and the correction $-2kc$ is even, so the reading is never zero. Every one of these rules also fails the promise of a gap greater than five there.

<!-- page -->

## What if I do not tell you the subgroup?

Suppose the author promises a subgroup from a list of individually feasible subgroups of the two clocks, without telling you which. Treat these as possible finite models of the perpendicular readings. A common rule on the full replies exists exactly when the list is a chain under inclusion.

If two subgroups contain elements with the same second coordinate and different first coordinates, multiply both by an integer so that their difference is $(4,0)$. A record with the new reading of the first resulting element requires a move in the first model and a stay in the second. The full replies cannot help because every full record with that new reading admits ties in the corresponding model. Thus any common rule requires the union to assign just one first coordinate to each second coordinate. Since the possible domains are nested subgroups of the order-four clock, the original subgroups must be nested too. Conversely, a chain has a largest member. Use any of the four readings vanishing on that member and hence on every member of the chain.

For instance the groups generated by $(0,1)$ and $(4,1)$ separately admit rules. At the record with reading $(0,1)$ they require opposite choices. The obstruction uses two models, and we have identified neither model as the actual perpendicular image of this curve.

~~~sh
python3 -B experiments/four_marks.py
~~~

<!-- page -->

## May I use your working rule twice?

Suppose you hand me a rule that works on the full paired replies. I still have no list of all perpendicular points. Can I discover which of the four additive readings will work by asking your rule only two questions? Fix one full record for each of the 32 readings. The rule's answers on these fixed records define a rule on the 32 readings. On $B$ it must move, and on $B+s$ it must stay. At the remaining records its choice may vary between full records with the same new reading, which does not affect those two obligations.

An answer of move at the new reading $v$ excludes $v+s$ from $B$. An answer of stay excludes $v$ itself. Ask first at the full record of $2M_0$, whose new reading is $(0,2)$. If your rule moves there, $(4,2)$ cannot be in $B$, and some even $k$ works. If it stays, $(0,2)$ cannot be in $B$, and some odd $k$ works.

| First answer | Second departure | If move | If stay |
|---|---|---:|---:|
| move | $M_0$, reading $(0,1)$ | $k=0$ | $k=2$ |
| stay | $2P_1+M_0$, reading $(2,1)$ | $k=1$ | $k=3$ |

If $B$ has order four, its generator has first coordinate $2k$. The first answer rules out two of the four possibilities and the second rules out one of the remaining two. If $B$ has order two, either label of the chosen parity works and the second answer can be arbitrary. If $B$ consists of zero alone, all four labels work.[^read_four_marks]

[^read_four_marks]: Let $H$ be a subgroup of $(\mathbb Z/8)\times(\mathbb Z/4)$. Suppose a rule moves on $H$ and stays on $H+(4,0)$. Read the rule at $(0,2)$. If it says move, take $k=0$ or $2$ according as the rule at $(0,1)$ says move or stay. Otherwise take $k=1$ or $3$ according as the rule at $(2,1)$ says move or stay. Then $l=2kw$ modulo eight for every $(l,w)$ in $H$. [Proof](https://github.com/Protonk/Dovetail/blob/main/Dovetail/Connections.md#read_four_marks) · [How Deep? p.26](https://github.com/Protonk/Dovetail/blob/main/paper/how-deep.md#25-what-does-the-measurement-oblige-me-to-disclose)

Two successive answers are necessary in the worst case for extracting a valid label from an arbitrary supplied successful rule among the four cyclic abstract models, since each model requires a different label. Two queries fixed in advance cannot suffice in those models. At a reading with odd second coordinate, at least two of the four models leave the answer free. Four different labels require four disjoint nonempty sets of answer strings, so neither fixed query could leave any model a free answer. The readings with even second coordinate distinguish at most the parity of $k$. Three fixed questions at the three displayed departures suffice.

The calls above consume only values of a supplied successful rule. The construction gives no way to certify such a rule from a finite transcript alone. Its hypothesis on all rational departures remains open on this curve.

<!-- page -->

## Must a false answer come along when I double?

Keep the same rational arrivals and quotient $G=(\mathbb Z/8)\times(\mathbb Z/4)$. Write $(l,w)=(L,c)$ for its two coordinates, $s=(4,0)$ for the shift, and $B$ for the still unknown forbidden subgroup. Let $x=q(M_0)=(0,1)$, so $2x=q(2M_0)=(0,2)$. Imagine two possible subgroups of forbidden readings, $H_0=\langle(0,1)\rangle$ and $H_2=\langle(4,1)\rangle$. Neither contains $s=(4,0)$. I give you the first answer at $M_0$. Before you read the second, decide what each model requires at $2M_0$.

| Model | At $M_0$ | At $2M_0$ |
|---|---|---|
| $H_0$ | move | move |
| $H_2$ | stay | move |

The second arrival is twice the first. The opposing actions have become the same. What happens at $3M_0$? At $-M_0$?

Here is the general obligation. If one forbidden subgroup $H$ contains a class $x$ and another $H'$ contains $x+s$, then $nx$ belongs to $H$ for every integer $n$. Also $nx+ns$ belongs to $H'$. Since $2s=0$, the second subgroup requires a stay at $nx$ for odd $n$ and a move there for even $n$. The first always requires a move. Each of these actions is forced because neither subgroup contains $s$.[^exclusion_multiples]

[^exclusion_multiples]: Let two subgroups $H,H'$ of $(\mathbb Z/8)\times(\mathbb Z/4)$ omit $s=(4,0)$. If $x\in H$ and $x+s\in H'$, then for every integer $n$ we have $nx\in H$ and $nx+(n\bmod2)s\in H'$, and their respective translates by $s$ lie outside those subgroups. [Proof](https://github.com/Protonk/Dovetail/blob/main/Dovetail/Connections.md#exclusion_multiples) · [Other End p.20](https://github.com/Protonk/Dovetail/blob/main/paper/start-at-the-other-end.md#19-can-every-reading-be-false) · [How Deep? p.26](https://github.com/Protonk/Dovetail/blob/main/paper/how-deep.md#25-what-does-the-measurement-oblige-me-to-disclose)

**Will any two opposing answers do?** Take the subgroup consisting of zero alone. The speaker can say move at $x=(0,1)$ and stay at $2x$. Both answers are permitted because both choices there avoid zero. Another successful speaker can say stay at $x$ and also stay at $2x$. Opposite reports at $x$ have given us no forced answer at its double. Even adding $s$ to a free arrival need not reverse the answer.

A move says the translated arrival is safe. It is silent about whether staying would also have been safe. A stay says the present arrival is safe, with no obligation on the other choice. The multiplication argument used two subgroup memberships. It cannot infer those memberships from bare reports.

**Reverse the words.** If you change every move to a stay and every stay to a move for one speaker at every departure, the relation of agreement or disagreement between two answers survives. At $M_0,2M_0$, the words from the $H_0$ model would now be stay, stay. Both are false as actions for that model. They still agree.

<!-- page -->

## What must the two answers carry together?

Return to the two adaptive questions. I allow the speaker to answer arbitrarily. After each answer keep the class the speaker claims is safe. On move, keep the class translated by $s$. On stay, keep the class just read. Write $a$ for the first such class and $b$ for the second. Keep the selected instruction $k$ too.

| First | Second | $k$ | $a$ | $b$ |
|---|---|---:|---|---|
| move | move | 0 | $(4,2)$ | $(4,1)$ |
| move | stay | 2 | $(4,2)$ | $(0,1)$ |
| stay | move | 1 | $(0,2)$ | $(6,1)$ |
| stay | stay | 3 | $(0,2)$ | $(2,1)$ |

Read across each row. In $G$, for every possible pair of answers, $a=2b+s$ and $b=(2k+4,1)$.

Suppose $B$ is the actual forbidden subgroup. The chosen label $L_k=l-2kw$ vanishes on $B$ exactly when $s,b,a$ all lie outside $B$.[^exclusion_certificate] Each of these three classes has label four. To see sufficiency, suppose an element of $B$ has a nonzero label. Multiply it by an integer making its label four. The second coordinate of this multiple is 0, 1, 2 or 3. If it is 3, take its negative, which still has label four and has second coordinate 1. At second coordinates 0, 1 and 2, the only points with label four are $s,b,a$ respectively. So one of the three supposedly safe classes belongs to $B$.

[^exclusion_certificate]: For a subgroup $H$ of $(\mathbb Z/8)\times(\mathbb Z/4)$, put $s=(4,0)$ and $b=(2k+4,1)$ for an integer $k$. The label $l-2kw$ modulo eight vanishes on all of $H$ if and only if $s$, $b$ and $2b+s$ all lie outside $H$. [Proof](https://github.com/Protonk/Dovetail/blob/main/Dovetail/Connections.md#exclusion_certificate) · [Other End p.18](https://github.com/Protonk/Dovetail/blob/main/paper/start-at-the-other-end.md#17-keep-just-one-radius) · [How Deep? p.26](https://github.com/Protonk/Dovetail/blob/main/paper/how-deep.md#25-what-does-the-measurement-oblige-me-to-disclose)

Suppose we already know $s\notin B$. The two answers need only give true exclusions at the classes they actually claim are safe. If $b$ and $a$ both belong to $B$, subtraction gives $a-2b=s\in B$. This is impossible.[^exclusion_at_most_one] Arithmetic rules out two false exclusions even when the speaker is entirely arbitrary. When a witness shows the selected $k$ fails, it follows from the preceding argument that precisely one exclusion is false. The relation alone cannot tell us which.

[^exclusion_at_most_one]: If a subgroup $H$ of $(\mathbb Z/8)\times(\mathbb Z/4)$ omits $s=(4,0)$, then it cannot contain both $b$ and $2b+s$ for any $b$. [Proof](https://github.com/Protonk/Dovetail/blob/main/Dovetail/Connections.md#exclusion_at_most_one) · [How Deep? p.26](https://github.com/Protonk/Dovetail/blob/main/paper/how-deep.md#25-what-does-the-measurement-oblige-me-to-disclose)

**Try move, move.** The classes claimed safe are $(4,2),(4,1)$. Both exclusions hold in the model $H_0$. In $H_1=\langle(2,1)\rangle$ the first exclusion is false. In $H_2$ the second is false. Thus either one alone is insufficient. More strikingly, in the subgroup generated by $s$ both reported exclusions hold, whichever two answers we get. No rule on the full pair succeeds there. The first condition $s\notin B$ is essential.

~~~sh
python3 -B experiments/exclusions.py move move
python3 -B experiments/exclusions.py move move --model 1
~~~

The program displays the exclusions, and for a chosen abstract model tells which have failed. It knows no heights of rational points. No finite transcript by itself entitles us to assert these exclusions on the actual curve.

<!-- page -->

## Have you changed the meaning of move?

There is a difference between two exclusions failing and two words being reversed. Use the genuine zero-trigger rule for the abstract subgroup $H_0$. Now suppose that every answer from this rule is reversed.

Our first question is at $(0,2)$. Its genuine answer is move, but we receive stay. We therefore ask at $(2,1)$. Here the genuine rule stays because its label is 2. After reversal we receive move. The selected $k=1$ fails. The first claimed safe class $(0,2)$ belongs to $H_0$. The second claimed safe class $(6,1)$ does not. At $(2,1)$ the original rule could have chosen either action successfully. The wrong first word sent us to a free second question.

**Can I recover the instruction when all words may have been reversed together?** Promise that the speaker is reporting a single successful rule with a fixed but unknown convention, either its true answers or their simultaneous reversal. At the origin a successful rule must move, because zero belongs to every subgroup. Ask at the origin once. Use that answer to decode the remaining two adaptive questions. Three calls suffice.

Given $s\notin B$, the convention picked at the origin needs to hold only on the forced questions actually asked. At either a free or an unvisited site no obligation is needed. Indeed each decoded action succeeds precisely when its claimed safe class lies outside $B$. The two exclusions are together equivalent to success of the selected label. This exact obligation still requires evidence about $B$.

Three are necessary in the worst case among the four maximal subgroup models. For any first question each model permits either reported word by choosing its convention. A branch after that one answer must still be able to distinguish all four required labels. One further bit cannot do so.

What if the questions must be fixed in advance? Four suffice. Use the origin and the three sites from the two-question procedure. Three fixed bits offer eight strings. Each maximal model allows at least two complementary strings, so to distinguish all four models each must allow exactly two. A free answer at any of the three distinct sites would give at least four strings for that model. Every query would therefore have to be forced in all four models. The sites with this property have second coordinate 0 or 2 and first coordinate 0 or 4. At second coordinate 0 the actions are the same in all models. At second coordinate 2 they distinguish only the parity of $k$. Thus three fixed questions cannot distinguish all four models. Asking the same full record again yields the same word. Distinct full records in a free quotient class may give independent answers. Neither repetition repairs the fixed-query deficit.

**May I check the speaker's consistency instead?** Suppose the actual model is $H_0$, but the speaker gives a rule for $H_2$. Say move when the residue $L_2$ is 0, 1, 2 or 3, and stay otherwise. This rule has a correct origin word and complementary answers across $s$. It is repeatable, and is successful for $H_2$. It fails on $H_0$ at $(0,1)$, whose $L_2$ is 4. The same answers are entirely sound in the rival model. Arithmetic checks of the speaker's rule alone cannot certify its success for the unknown subgroup. The promise of one common reversal permitted us to repair a convention. It cannot make such a counterfeit into a successful rule.

<!-- page -->

## Can you change the journey before you count?

Let the speaker say whatever they please. I want to find out which movements were made. I can have the resulting points put through a machine. It will compare two numbers of decimal digits for me. I never see the numbers.

Keep $R=P_3-3P_2$, $S=-5P_1-10P_3$ and call the movement $U=J=84S$. With $D=2R$, take the full canonical logarithmic $x$-height $H$ and set
$$
 c=H(D),\qquad g(P)=\frac{H(P+D)-H(P-D)}2=2\langle P,D\rangle.
$$
Then $g$ adds and $g(R)=c$. Start from two rational points $A,B$ with the promise $g(B-2A)=nc$ for some hidden integer $n$. For instance take $B=2A+nR$. At either departure one may stay or move. The apparatus has the genuine final points $A'=A+\epsilon U$, $B'=B+\eta U$ for bits $\epsilon,\eta$. Have it form
$$
 X=B'-2A',\qquad g(X)=nc+ku,\qquad k=\eta-2\epsilon,\qquad u=g(U).
$$
Doubling the first point before subtracting matters. Subtract it just once and we cannot distinguish two stays from two moves. With the doubling, the choices $(0,0),(0,1),(1,0),(1,1)$ give $k=0,1,-2,-1$ respectively. The measurement costs us access to the actual points. Five local replies alone do not supply them.

**Try it.** For a reduced abscissa $(a:b)$ count the decimal digits of $\max(|a|,|b|)$, taking $(1:0)$ at infinity. At any integer $j$ compare the count at $X-jR$ with the next one at $X-(j+1)R$. Call an increase *up*. Introduce the rational point $W=U+133R$ and write
$$
 v=g(W)=u+133c,\qquad m=n-133k,\qquad g(X)=mc+kv .
$$
The integer 133 is the nearest integer to $-u/c$. The readings fall strictly to $m$ and rise strictly thereafter. Take $A=O$, $B=nR$. With $n=-133,k=-1$ we get $X=-W$. With $n=-266,k=-2$ we get $X=-2W$. Both walks turn at zero. The entire sequence of replies is the same.

**Change the departure.** Have the apparatus start at $8X$ and keep the step $-R$. Now the turn is at $M=8m+k$. The two answers become $-1$ and $-2$. Reduce $M+2$ modulo eight to the least nonnegative remainder, then subtract two.[^retune_recover] The result is $k$. Move at the first departure if it is negative, at the second if it is odd.[^retune_movements_recover] We even recover $n=(M-k)/8+133k$.

[^retune_recover]: For every integer $n$ and movement coefficient $-2\le k\le1$, the centre $M=8(n-133k)+k$ recovers $k$ as $(M+2)\bmod8-2$. [Proof](https://github.com/Protonk/Dovetail/blob/main/Dovetail/Connections.md#retune_recover) · [Other End p.23](https://github.com/Protonk/Dovetail/blob/main/paper/start-at-the-other-end.md#22-move-the-marks-by-half-a-step) · [How Deep? p.31](https://github.com/Protonk/Dovetail/blob/main/paper/how-deep.md#30-can-you-write-the-review-before-i-choose-again)

[^retune_movements_recover]: For bits $\epsilon,\eta\in\{0,1\}$ and any integer transport $n$, the centre for $k=\eta-2\epsilon$ recovers the ordered pair $(\epsilon,\eta)$ by the sign and parity of the decoded coefficient. [Proof](https://github.com/Protonk/Dovetail/blob/main/Dovetail/Connections.md#retune_movements_recover) · [How Deep? p.31](https://github.com/Protonk/Dovetail/blob/main/paper/how-deep.md#30-can-you-write-the-review-before-i-choose-again)

<!-- page -->

## Will a digit go the wrong way?

Why eight? At the point $W$ the signed reading $v$ comes close to an eighth of $c$. The [calculation](https://github.com/Protonk/Dovetail/blob/main/experiments/tuning.py) gives
$$
 126.479254<c<126.483894,\qquad -8.410<8v-c<-1.035 .
$$
Expand $g(8W-R)$ first in the heights of $P_1,P_2,P_3,P_1+P_2,P_1+P_3,P_2+P_3$. Their coefficients in order are
$$
 (-13440,-9456,-43472,20160,-6720,27564).
$$
For each use nine doublings with full-height tail at most $8/4^9$. Enclose each logarithm with 70 leading bits, 21 odd terms and a geometric bound on the positive tail. Round the half heights out to 15 decimal places before doubling.

Put $P=8X-MR$. The unknown transport drops out because
$$
 g(P)=8(mc+kv)-(8m+k)c=k(8v-c)=p,\quad\text{say}.
$$
Since $H(R)=c/4$, the height at $M+t$ and its next change are
$$
 H(P-tR)=H(P)+ct^2/4-pt/2,\qquad c(2t+1)/4-p/2.
$$
The odd integer $2t+1$ cannot vanish. The change has its sign and magnitude at least $c/4-|p|/2>23.09$. With one copy, take $P=X-mR$ instead. Then $p=kv$ and $c/4-|p|/2\ge c/4-v>15$.

**The price of counting.** Let $h(P)=\log\max(|a|,|b|)$ with natural logarithms. The [quartics and two Bézout rows](https://github.com/Protonk/Dovetail/blob/main/reports/third-direction/calculation.md#a-bound-valid-at-every-step) give
$$
 -\log C_0\le h(2P)-4h(P)\le\log9579,\qquad C_0=12364186100.
$$
For the upper bound take just the two quartic sums of absolute coefficients. Divide successive differences by powers of four and sum. Thus $H-h$ lies between $-\log C_0/3$ and $\log9579/3$. The digit count times $\log10$ exceeds $h$ by at most $\log10$. Hence the absolute error in any difference of these scaled counts relative to the height difference is at most
$$
 e=\log(C_0\cdot9579)/3+\log10<13.105 .
$$
Every adjacent comparison survives.[^tuned_minimum]

**Find the turn.** Ask at zero. If up, ask at $-1,-2,-4,\ldots$ until down. If down, ask at $1,2,4,\ldots$ until up. Bisect the bracket. The first up starts at the bottom. This search halts for every integer $n$ under our promises.

[^tuned_minimum]: Let $T=nc+ku$, $v=u+133c$ and $k=\eta-2\epsilon$ for bits $\epsilon,\eta$ and integer $n$. If $c>126$, $|8v-c|<9$ and the errors in all reported differences on $a+cj^2/4-4Tj$ are at most 14 in magnitude, the unique strict local minimum on the integers is $M=8(n-133k)+k$ and decodes to those bits. [Proof](https://github.com/Protonk/Dovetail/blob/main/Dovetail/Connections.md#tuned_minimum) · [Other End p.23](https://github.com/Protonk/Dovetail/blob/main/paper/start-at-the-other-end.md#22-move-the-marks-by-half-a-step) · [How Deep? p.29](https://github.com/Protonk/Dovetail/blob/main/paper/how-deep.md#28-can-the-bottom-survive-the-rounding)

<!-- page -->

## Which part did you multiply by eight?

Read the five changes from site $-3$ to site 2. Try to recover the movements from each of the two columns. Each row starts with $A=O$, $B=nR$ and $n=133k$, so $X=kW$. Write D for down and U for up.

| $X$ | $n$ | $X-jR$ | $8X-jR$ | First up from $8X$ |
|---|---:|:---:|:---:|---:|
| $-W$ | $-133$ | DDDUU | DDUUU | $-1$ |
| $-2W$ | $-266$ | DDDUU | DUUUU | $-2$ |
| $O$ | $0$ | DDDUU | DDDUU | $0$ |
| $W$ | $133$ | DDDUU | DDDDU | $1$ |

~~~sh
python3 -B experiments/tuning.py demo
~~~

The [replay](https://github.com/Protonk/Dovetail/blob/main/experiments/tuning.py) computes each change by enclosing a height difference on the curve. For $q$ copies it uses
$$
 4[H(qX-jR)-H(qX-iR)]=(j-i)g((i+j)R-2qX).
$$
Expand both sides by the height law. This calculation uses neither a prediction of the turn nor the decimal expansions of the abscissas. For $X=-W$, $q=8$, try comparing sites $-2$ and 0. The error allowance leaves this comparison unresolved. They are equally far from the turn. We never need it.

**Try to spoil the experiment.** Multiply each point of the old walk by eight. You still start at $8X$, but your step is now $-8R$. For $X=-W$ and $X=-2W$ you cannot distinguish the two histories even if you may compare *any* two digit counts on the same walk.[^both_scaled_order]

Indeed, the same calibration gives $14<v<16$, so $e<v$ and $v+e<c/4$. Before scaling, the difference between heights at $j$ and $i$ for $i<j$ is
$$
 (j-i)\big(c(i+j)/4-kv/2\big).
$$
If $i+j\ne0$ its sign is that of $i+j$ and its magnitude is at least $c/4-v$. If $i+j=0$, then $j-i\ge2$. The difference is positive for either of these two codes and at least $v$. Multiplying both departure and step multiplies every height difference by 64 while the error allowance stays put. All signs survive. Both walks give the same ordering as before.

The changed walk reveals which movements took place. It cannot tell us that following those instructions on every arrival would prevent a tie.

[^both_scaled_order]: Let $0\le e<v$ and $v+e<c/4$. For any real $s\ge1$, two rulers $K+sc t^2/4+svt/2$ and $K'+sc t^2/4+svt$ at integer sites have identical complete order of reported readings, provided the errors in all differences of each set of reports have magnitude at most $e$. [Proof](https://github.com/Protonk/Dovetail/blob/main/Dovetail/Connections.md#both_scaled_order) · [Other End p.22](https://github.com/Protonk/Dovetail/blob/main/paper/start-at-the-other-end.md#21-will-the-error-follow-us) · [How Deep? p.30](https://github.com/Protonk/Dovetail/blob/main/paper/how-deep.md#29-both-neighbours-are-higher)

<!-- page -->

## Can you hear where the count turned?

Keep the step $-R$ and start at $8X$. I send you four successive changes.

$$
 \text{down}\qquad\text{down}\qquad\text{up}\qquad\text{up}
$$

The third change begins at the bottom. Which movements did I make?

In any of the four cases I could have begun the recording two steps before the turn. I owe you something about where I pressed record. Instead of numbering the whole walk, count off the sites in a repeating cycle $0,1,2,3$. I tell you that the recording began on beat 1.

Two down steps bring you to beat 3. Since $M=8m+k$, the turn has the beat of $k$. The only possibility is $k=-1$. Both moved. You can no longer tell which $m$ it was. Try changing $n$ by one and taking a fresh recording two steps before the new turn.

**Would six beats do as well?** Put $n=-265$, $k=-2$. The turn is at 6. Put $n=0$, $k=0$. The turn is at zero. Begin at sites 4 and $-2$ respectively. The four changes agree. Both start on beat 4 of a six-beat cycle. The four-beat starts are 0 and 2.

~~~sh
python3 -B experiments/tuning.py play -265 1 0 --start 4 --stop 8 --phase
python3 -B experiments/tuning.py play 0 0 0 --start -2 --stop 2 --phase
~~~

For any positive period $d$, the beat of the turn determines the movements for every possible transport exactly when four divides $d$.[^turn_phase] If it does, recover the beat modulo four. Otherwise $d$ or $2d$ is two modulo four. Call that multiple $z$. It equals either $8h+2$ or $8h+6$. In the first case $8h$ and $-2$ differ by $z$. In the second $8(h+1)-2$ and 0 differ by $z$. Either pair gives two possible turns with distinct codes on the same beat. Every such turn is realized by taking $n=m+133k$ and $B=2A+nR$.

**Then why take eight copies?** For a turn at $qm+k$, four copies would suffice for the integer calculation.[^retune_general_residue] At three, $3\cdot0+1=3\cdot1-2$. Try four on the actual walk with $k=-2$. At $4m+k$ we get $p=-2(4v-c)$. The next height change is $c/4-p/2=4v-3c/4<-30$ since $v<16$ and $c>126$. Even the digit count still goes down. Four beats suffice to report the turn. Four copies fail to put it there.

[^turn_phase]: For any positive integer $d$, the residue of $8m+k$ modulo $d$ determines $k$ for every integer $m$ and $-2\le k\le1$ exactly when $4$ divides $d$. [Proof](https://github.com/Protonk/Dovetail/blob/main/Dovetail/Connections.md#turn_phase) · [Other End p.23](https://github.com/Protonk/Dovetail/blob/main/paper/start-at-the-other-end.md#22-move-the-marks-by-half-a-step) · [How Deep? p.31](https://github.com/Protonk/Dovetail/blob/main/paper/how-deep.md#30-can-you-write-the-review-before-i-choose-again)

[^retune_general_residue]: If $q\ge4$ is an integer, then $M=q m+k$ recovers every coefficient $k$ from $-2$ through $1$ as $(M+2)\bmod q-2$. [Proof](https://github.com/Protonk/Dovetail/blob/main/Dovetail/Connections.md#retune_general_residue) · [How Deep? p.31](https://github.com/Protonk/Dovetail/blob/main/paper/how-deep.md#30-can-you-write-the-review-before-i-choose-again)

<!-- page -->

## 17. A critic and the next opening

**22 December 2026.** [Kit's first account](https://github.com/Protonk/Dovetail/blob/main/reports/sol-22/return/first.md) used just the question, rules and four-row instrument. Book two opened with 0 and closed with 1. The critic's entire review was “6 T fitted all the printed marks in book one.” The words *fitted all* matter.

Use the classes of pp.50–52 on the twist by 118081. Start at $x+\iota_{1,4}(w)$, with $w=\sum w_iP_i$ in $W$. Label this offset by $w_1+2w_2+4w_3+8w_4$. One common step goes to the row of $y$. The return replaces the offset $w$ by $w+eP_2$, with $e=0$ for $R$ and $e=1$ for $T$. On every book print the 263 comparison at the odd visit and the 1321 comparison at the return, with the same references. Call them $s,r$. Put $c=w_3$. Modulo two,
$$
r=s+c+e,\qquad s_{\rm next}=s+e,\qquad r_{\rm next}=r+e_{\rm next}.
$$

To check the critic, add the four departure bits at 263. At 1321 add the first, second and fourth bits of the returned label. These are the abscissa comparisons after multiplication by 15 and 81 respectively. Score agreement by zero and keep $O$ distinct.

The proposed start $P_2+P_3$ and return by $T$ give the offset $P_3$. Both comparisons are zero. Trusting the report of fit therefore fixes the first printed pair at $(0,0)$. The proposed next opening is 1. When book two opens at 0, that history is out. We now know the first return was $R$ and $c=0$. At the second close we can call $T$. The critic's claim of fit remains true.

Had the critic said only “I tried 6 T”, compare these complete accounts.

| Start | Returns | First pair | Second pair |
|---|---|---|---|
| $0$ | $RT$ | $0,0$ | $0,1$ |
| $P_2+P_3$ | $RR$ | $0,1$ | $0,1$ |

Neither is excluded. See [Kit's subsequent test](https://github.com/Protonk/Dovetail/blob/main/reports/sol-22/return/test.md). The fit claim gave the value of a mark even after its witness was discarded. Once we have the next opening, the first closing mark gives $c$ for the actual journey. Keep that bit and skip any number of books. It determines the return from the two printed marks when we resume.

**When was the next opening known?** [Hazel's original review](https://github.com/Protonk/Dovetail/blob/main/reports/sol-18/sitting.md#when-did-we-know) also supplied the first solution $R$. With the first opening already printed, that reader could predict the next opening. The critic here published only the fit. Until the next opening either $0\ R$ or $6\ T$ was possible.

<!-- page -->

## What must the publisher reveal?

In [the third printing](https://github.com/Protonk/Dovetail/blob/main/reports/third-printing/the-third-printing.md), Cedar proposed publishing just $r_1$, the first closing mark. Publish after the first solution, before choosing a continuation. Readers know the method. The first receives review and first pair, leaving both answers possible. The second receives review and second pair, and must deduce the second return for every history.

Cedar's offer works. Changing both $w_2,w_3$ and the first instruction preserves the first pair. The second reader subtracts $r_1$ from $r_2$. Kit also proved the **converse**. Every such review by itself determines $r_1$.[^reprint_close_necessary]

Fix an attained review $m$. Two first histories with this review and the same second opening must have the same $c$. Otherwise we can independently choose each second return to give closing mark zero, requiring opposite answers on identical pages. The first reader's right supplies a rival for every first history with the same review and first pair but opposite return. This changes both the second opening and $c$. Consequently both second openings occur under $m$, and they have opposite $c$. The sum $s_2+c=r_1$ must be constant under $m$. If the publication method is computable and reviews are finite strings, try all sixteen starts and both letters against the printed text.

**Try an invented page.** Feed the promised second reader the review and $(0,0)$. For each compatible first pair we can choose the first letter to give second opening zero without changing the review. Then choose the second letter to close at zero. The second reader must answer $R$ if $r_1=0$ and $T$ if $r_1=1$. One call reads the closing mark out of the review.

**Replace book two by book three.** The host of the third printing proposed a reprint. Whatever my first instruction was, I may give it twice more. Two identical instructions restore the original offset, so book three prints the same pair as book one. Anyone with the first pair and review can therefore call the procedure for book three on that very pair. It would solve book one, against the publisher's promise.[^reprint_third_impossible] Both continuations are permitted at publication. I need never write the other books.

[^reprint_close_necessary]: Any public first review that preserves both first answers and lets the second reader recover the return for every continuation determines the first closing mark. [Proof](https://github.com/Protonk/Dovetail/blob/main/Dovetail/Connections.md#reprint_close_necessary) · [Other End p.24](https://github.com/Protonk/Dovetail/blob/main/paper/start-at-the-other-end.md#23-the-editor-has-both-sheets) · [How Deep? p.32](https://github.com/Protonk/Dovetail/blob/main/paper/how-deep.md#31-could-you-send-a-different-review)

[^reprint_third_impossible]: A public first review preserving both first answers cannot let the third reader recover the return for every continuation. [Proof](https://github.com/Protonk/Dovetail/blob/main/Dovetail/Connections.md#reprint_third_impossible) · [How Deep? p.32](https://github.com/Protonk/Dovetail/blob/main/paper/how-deep.md#31-could-you-send-a-different-review)

<!-- page -->

## Let the bookseller change the binding

The publisher issues a correction after the opening of book two. Print $c=r_1+s_2$. Add it to both marks of any later book to read the return. The first reader still has only the original review and first pair, with both answers possible.

Now let the bookseller put the correction in every copy of book one. Its reader adds $c$ to $s_1+r_1$ and reads the first instruction. The new promise fails even if the correction does not report the second opening explicitly. Allow any correction computed solely from the first history and the second opening. Both are fixed independently of the second letter. If the combined publication promises success on book three for every continuation, the reprint argument applies to it unchanged.

**Which single mark of book two should we save?** [The turn reader's test](https://github.com/Protonk/Dovetail/blob/main/reports/sol-22/turn/test.md) concerned a different clock. On our curve the opening is enough, with Cedar's review, to handle every later gap. The second close alone gives the third return by comparison with the third close. Try giving the fourth reader just that second close along with the original review and fourth pair.

| Start | Returns | First pair | Second close | Fourth pair |
|---|---|---|---|---|
| $0$ | $RRRR$ | $0,0$ | $0$ | $0,0$ |
| $P_2+P_3$ | $TRTT$ | $0,0$ | $0$ | $0,0$ |

For an arbitrary review, privacy supplies a rival for the first row. The rival's first letter is $T$. Continue with $RTT$ as in the table. Both second letters stay put and both third letters undo the first movement. The fourth pairs thus duplicate the first pairs while the fourth letters disagree. No such review can serve the fourth reader.[^reprint_fourth_impossible] Insert stays between the second and third returns to extend the obstruction to any later book. With Cedar’s review the second opening supplies $w_3$ for all later books.

**Kit asks for two lines from different books.** Keep just the second opening and the third close alongside the review. Try $0$ with $RRR$ or $RTT$. Both lines read zero in both histories. The same first history can have either continuation, so even giving the entire first file away would fail to settle the third return.

[^reprint_fourth_impossible]: Even giving the fourth reader the second closing mark in addition to the public first review and the fourth pair cannot guarantee the fourth return while preserving both first answers. [Proof](https://github.com/Protonk/Dovetail/blob/main/Dovetail/Connections.md#reprint_fourth_impossible) · [How Deep? p.33](https://github.com/Protonk/Dovetail/blob/main/paper/how-deep.md#32-which-line-would-you-save-on-tuesday)

<!-- page -->

## What if one critic gets all three files?

An editor receives three independent files. Take every combination. In the second file a move adds its code on a seven-position dial. In the third, a quadratic gap has first unit change $d$ and second difference $C$. Starting the unit change at $t$ gives $d+Ct$. Use rational numbers throughout this file.

| File | First reader sees | First mystery | Second reader sees |
|---|---|---|---|
| Return | $s,r$ modulo two | first letter $e$ | $s+e,r+f$ |
| Turns | $x,y$ modulo seven | first move $k$ | $x+k,y+j$ |
| Fifth gap | first change $d$ | is $C=0$? | $t,d+Ct$ |

The letters $e,f$ are bits. The moves $k,j$ belong to $K=\{-2,-1,0,1\}$. The second reader must find $f,j$ and decide whether $C=0$. One public review goes to both readers. The editor knows everything about the first files. Only afterwards are $f,j$ and the nonzero rational site $t$ chosen freely.

Give the first reader the right to **all sixteen combinations**. For every review and set of first readings that occur, either curvature verdict must fit with every letter and every move. Publishing $(r,y,d)$ works. Subtract to read the new letter and move. Subtract and divide by $t$ to recover even the curvature. Can a review conceal any of those three published numbers?

**Can I always prepare the files?** Fix $s,r,e$. Set $w_1=w_4=0$, $w_2=r+e$ and $w_3=s+r+e$. On the seven-beat instrument take transport $x$ and offsets $0,y-x-k$. For either verdict choose $C=0$ or 1, then take linear coefficient $d-C/2$. These choices show why publishing the three numbers leaves every first answer available.

Fix two first records under the same review. Make both next binary marks zero by taking $e=s,f=r$ in each. Make the two new seven-beat openings agree by intersecting the two translates of $K$, then do the same for the closes. These choices fix both first moves and both new moves.

If the first changes differ, use a straight sheet at $d$ and a curved sheet at $d'$ with curvature $C'\ne0$. The promised combinations supply them with our chosen first letters and moves. At $t=(d-d')/C'$ all the second observations now agree.[^meeting_site] The curvature verdicts disagree. Hence $d=d'$. Take two straight sheets at $t=1$ instead. Success forces equal $f$ and equal $j$, hence equal $r$ and equal $y$.

The review alone determines $(r,y,d)$. No finite list of reviews suffices.

[^meeting_site]: A straight and a curved change $d$ and $d'+Ct$ with $d\ne d'$ and $C\ne0$ meet at a nonzero request. [Proof](https://github.com/Protonk/Dovetail/blob/main/Dovetail/Connections.md#meeting_site) · [Other End p.24](https://github.com/Protonk/Dovetail/blob/main/paper/start-at-the-other-end.md#23-the-editor-has-both-sheets) · [How Deep? p.31](https://github.com/Protonk/Dovetail/blob/main/paper/how-deep.md#30-can-you-write-the-review-before-i-choose-again)

<!-- page -->

## May I promise you any two answers?

You can still demand any letter and move together, any letter and curvature verdict, or any move and verdict. I withdraw only the right to choose all three together. How many different reviews must I print?

**Twenty-eight suffice.** Let $h=1$ for nonzero curvature and $0$ otherwise. Take $P$ to be the parity of the representative from 0 to 6. Print $r,y$ and the bit
$$
 z=h+(s+e)+P(x+k)\pmod2 .
$$
The two new openings are already determined. At publication the editor can form this bit. The second reader gets both openings on paper, recovers $h$ and uses the two closes as before.[^masked_bit] We need no fifth gap measurement from the second reader!

Fix all the first readings and the review. Choosing $e,k$ leaves one required $h$. Choosing $k,h$ leaves one required $e$. Choosing $e,h$ prescribes a parity in $x+K$. Four consecutive positions on the seven-beat circle always include both parities, even across the join from 6 to 0. The first reader retains every promised pair. For either verdict at any $d$, take $C=h$ and linear coefficient $d-h/2$.

Try first readings all zero, with $z=0$. The table gives the required $h$. Every row and column contains both verdicts. Cover a cell and try to change just that entry while keeping the review.

| First letter | $k=-2$ | $k=-1$ | $k=0$ | $k=1$ |
|---|---:|---:|---:|---:|
| $R$ | 1 | 0 | 0 | 1 |
| $T$ | 0 | 1 | 1 | 0 |

**Try twenty-seven.** Take $s=x=0$ with $e=k=0$. Let $r,y,h$ vary freely. Use the two sheets $d=C=h$. At $t=-1$ the later change is zero on both. These are twenty-eight possible first histories.

If two get the same review, put $f=r$ in each and choose new moves giving a common seven-beat close. Both second openings are zero. Now identical evidence requires identical $f,j,h$. This forces the original $r,y,h$ to agree. Any two of the twenty-eight histories therefore need different reviews. The common close may depend on the pair being tested.

~~~sh
python3 -B experiments/printing.py
~~~

The [calculation](https://github.com/Protonk/Dovetail/blob/main/clients/Printing.v) lets the editor vary three files independently. It supplies no such freedom on one elliptic curve.

[^masked_bit]: Given the sum modulo two of three bits, knowing the last two recovers the first. If either added bit is free, both original bits fit. [Proof](https://github.com/Protonk/Dovetail/blob/main/Dovetail/Connections.md#masked_bit) · [Other End p.24](https://github.com/Protonk/Dovetail/blob/main/paper/start-at-the-other-end.md#23-the-editor-has-both-sheets) · [How Deep? p.32](https://github.com/Protonk/Dovetail/blob/main/paper/how-deep.md#31-could-you-send-a-different-review)

<!-- page -->

## 18. Which count can I rub out?

At 5 I have written down how many points there are, including $O$. At 7 I have done the same. You may look at **one** of the two numbers. Which will tell you the other?

Here are the rules. I used the curve on the first page. You may know both numbers already. Hand the question to a reader with no equation. Give the reader the conductor $234446$, the three traces
$$
 a_{13}=-6,\qquad a_{17}=-6,\qquad a_{19}=-8
$$
and some intervals on the positive half of the critical line. Each interval contains at least one zero of the original completed function $g$ of p.3, at $i\gamma$ with $\gamma$ in the interval. I have hidden all the other factors and everything at the centre. I can leave gaps anywhere.

**What is on the reader's desk?** Use the [file of intervals](https://github.com/Protonk/Dovetail/blob/main/reports/zero-editor/positive.txt). Line $i$ gives an integer $k$ for the open interval $(k,k+1)/10^6$. The line number is for choosing the paper to send. It supplies no zero count.

Start with lines 1 through 36. Keep every formal assignment passing the tests on the next page. We have not constructed a curve for each row. Only three trace columns vary. Every row has $a_2=-1$ and $a_3=-3$.

| Row | $a_5$ | $a_7$ | $a_{11}$ | Points at 5 | Points at 7 |
|---|---:|---:|---:|---:|---:|
| A | $-4$ | $-5$ | $-6$ | 10 | 13 |
| C | $-4$ | $-4$ | $-6$ | 10 | 12 |
| D | $-4$ | $-4$ | $-5$ | 10 | 12 |
| B | $-3$ | $-4$ | $-6$ | 9 | 12 |
| E | $-3$ | $-4$ | $-5$ | 9 | 12 |

Cover the first four columns. Suppose the number you uncovered at 5 was ten. What do you owe me at 7? Suppose you uncovered thirteen at 7 instead. Would your choice of column work on **every** row?

**One more line.** Supply 37. Cross out C, D and E. Try the two questions again. There is a number you can already write down without lifting either cover.[^population_shift]

[^population_shift]: For fixed primes, shifting two traces by the same amount preserves the difference of their point counts, and this is the only way to preserve it. [Proof](https://github.com/Protonk/Dovetail/blob/main/Dovetail/Connections.md#population_shift) · [Other End p.27](https://github.com/Protonk/Dovetail/blob/main/paper/start-at-the-other-end.md#26-can-i-make-the-signal-run-backwards) · [How Deep? p.35](https://github.com/Protonk/Dovetail/blob/main/paper/how-deep.md#34-can-i-leave-you-my-answer)

<!-- page -->

## How much did the thirty-seventh line say?

At 36 learning **the actual thirteen** singled out A. Seeing twelve instead would have left both nine and ten possible at 5. Neither column was a rule for reading the other on the whole table.

At 37 we have $(10,13)$ and $(9,12)$. The difference is three.[^population_pair] Either column now does the job on every surviving row. A reader trying to recover the difference alone can let me rub out both. At 36 row C still gave two.

**How to cross out rows.** Use arithmetic traces. At good primes through 19 try every integer with $a_p^2\le4p$. At 2 try $\pm1$ since the conductor has valuation one there. Fix the three disclosed entries. For $w=j/20$ with $j=1,\ldots,49$ use both signs in
$$
 F_\pm(t)=(t/9)^2\left(\frac{\sin(t/9)}{t/9}\right)^6(1\pm\cos wt).
$$
Set $F_\pm(0)=0$. For each row compute the total it would give in [Bober's explicit formula, Lemma 2.1](https://msp.org/obs/2013/1-1/obs-v1-n1-p07-s.pdf#page=4). The Fourier support ends before $\log 23$ in angular units. Thus these eight columns give all prime contributions, including their powers in range. Assume modularity and GRH for each curve considered. Every omitted ordinate contributes a nonnegative amount. Spend twice a lower bound for each printed interval, once for each sign of the ordinate. Reject a row if this sum exceeds its upper allowance on **any** test.

The [precise arithmetic](https://github.com/Protonk/Dovetail/blob/main/reports/zero-editor/arithmetic.md) rounds outwards in units of $10^{-12}$. In those units here is the smallest remaining allowance over the 98 tests after line 37. The sign names the test.

| | A | B | C | D and E |
|---|---:|---:|---:|---:|
| Test | $-6$ | $-26$ | $+40$ | $+48$ |
| Balance | $73123755503$ | $6396526521$ | $-59582218653$ | $-592665476$ |

Run `python3 -B experiments/zero_seven.py` for the enumeration. The sign checks on the producing curve use the even completion, 1024 fractional bits, step $1/48$ and both tails. There are no unresolved endpoints. For a curve satisfying these hypotheses, a failed test excludes the entire row.

[^population_pair]: The trace pairs $(-4,-5)$ and $(-3,-4)$ at 5 and 7 give different counts at both primes. Both give three more points at 7. [Proof](https://github.com/Protonk/Dovetail/blob/main/Dovetail/Connections.md#population_pair) · [Other End p.28](https://github.com/Protonk/Dovetail/blob/main/paper/start-at-the-other-end.md#27-where-did-the-prime-go) · [How Deep? p.36](https://github.com/Protonk/Dovetail/blob/main/paper/how-deep.md#35-were-the-receipts-really-that-expensive)

<!-- page -->

## Will you give me the factor or the interval?

Keep lines 1 to 37 and the three traces at 13, 17, 19. Of the remaining pairs $(a_5,a_7)$, A is $(-4,-5)$ and B is $(-3,-4)$. Give the reader $a_5=-4$ or $a_7=-5$. Either gives A. Now withhold both. Send just the interval
$$
 (19.348916,19.348917).
$$
This is line 38. On the plus test at $32/20$ it costs 61052504461 units of $10^{-12}$. The two allowances were 286518193750 and 55788433282. Only A can pay. It passes all the other tests too.[^trade_entry]

**What exactly did we exchange?** On this file the interval buys the same list as either true trace. I cannot promise to obtain the other possible row by sending you a different interval. In fact A pays for every interval in the file together. Direct counting on the equation gives the same answer. Try summing the numbers of square roots of $4x^3-3x^2-316x+1156$ over the two fields and adding one.

**Leave 38 at home.** Give the reader a choice of 39 and 44. Either alone leaves A and B. Together they leave A. Here are the two accounts you would keep if you wrote only the names of the rows.

| Sent after 37 | At closing | After I add 44 |
|---|---|---|
| Nothing | A, B | A, B |
| 39 | A, B | A |

A correct report of the names at closing can be insufficient for continuing the calculation.[^later_choice] Try 40 alone instead. It disposes of B. This time the plus test at $32/20$ would have let it through.

**Return to 13 and 17.** Withhold even the three traces used to make the table. On the first 168 intervals the same reader has just one vector, in increasing order of primes,
$$
 (-1,-3,-4,-5,-6,-6,-6,-8).
$$
At 167 the tests still admitted $-7$ in the last place. Its realization by a curve is open here. The group orders at 13 and 17 are 20 and 24. In the two lists of ten on p.1, was the traveller at $(7,7)$ or $(8,2)$ at 17? Both starts use precisely these counts. They even use the same curve. The missing instruction still matters.

[^trade_entry]: If two observations differ between the only two rows, retaining either value of the first determines the second. A test accepting just the first row selects the same row as its first value. [Proof](https://github.com/Protonk/Dovetail/blob/main/Dovetail/Connections.md#trade_entry) · [Other End p.29](https://github.com/Protonk/Dovetail/blob/main/paper/start-at-the-other-end.md#28-what-can-one-interval-pay-for) · [How Deep? p.35](https://github.com/Protonk/Dovetail/blob/main/paper/how-deep.md#34-can-i-leave-you-my-answer)

[^later_choice]: Two histories with the same present answer need different messages if one common later choice gives different answers. [Proof](https://github.com/Protonk/Dovetail/blob/main/Dovetail/Connections.md#later_choice) · [Other End p.30](https://github.com/Protonk/Dovetail/blob/main/paper/start-at-the-other-end.md#29-may-i-keep-just-two-frequencies) · [How Deep? p.37](https://github.com/Protonk/Dovetail/blob/main/paper/how-deep.md#36-three-messages-while-the-desk-is-open)

<!-- page -->

## Could both answers belong to curves?

Change the experiment. I will give you the conductor, the sign, the order of vanishing and the **exact** number of critical-line zeros with ordinate between 1 and 3. I want the factor at 2.

My report is $307,+1,0,1$. Here are two equations that can pay for every entry.

| Equation | $a_2$ | $a_3$ | $a_{307}$ |
|---|---:|---:|---:|
| $y^2+y=x^3-8x-9$ | 0 | 0 | 1 |
| $y^2+y=x^3+x-1$ | 2 | 0 | 1 |

For $y^2+y=x^3+ax+b$ the discriminant is $-64a^3-27(1+4b)^2$. Both give $-307$. The invariant $c_4$ is a unit there. Counting on each singular cubic gives split multiplicative reduction. The real and bad local signs are both negative. At 2 the left hand side vanishes for either ordinate. Try both abscissae in each equation. The group orders are three and one. The factors differ even if I let you see those at 3 and 307.

**Did I really count the zeros?** Use the real function $g(it)$ of p.3 with the new conductor and coefficients. It is positive at zero in both calculations. On $(1,3)$ the first equation has one simple zero in $(191/128,3/2)$ and the second one in $(559/256,35/16)$. Bisect my original interval at 2.[^split_count]

Here are details for checking the word *one*. With $Q=\sqrt{307}/(2\pi)$ and $v=e^u/Q$ the Fourier integrand before the oscillation is $H(u)=v\sum a_n e^{-nv}$. Reflection and the coefficient bound $|a_n|\le2n$ give $|H(u)|\le24e^{-|u|}$. Thus the second derivative in $t$ has magnitude at most 96. On a cell of length $h$ the chord misses by at most $12h^2$ and the derivative differs from the secant slope by at most $48h$. Certify one sign or strict monotonicity, subdividing as needed. No cell remains unresolved and no endpoint at 1, 2 or 3 is a zero.

The [replay](https://github.com/Protonk/Dovetail/blob/main/reports/zero-editor/which/README.md) uses 1024 fractional bits, mesh $1/32$, Fourier series through at most 1950, with series, grid and alias errors included. These are counts on the line without GRH. Bisection distinguishes these two curves. The larger question of who else might fit stays open.

[^split_count]: Equal total counts in two bins joined together and unequal counts in the first bin force unequal counts in the second. [Proof](https://github.com/Protonk/Dovetail/blob/main/Dovetail/Connections.md#split_count) · [Other End p.27](https://github.com/Protonk/Dovetail/blob/main/paper/start-at-the-other-end.md#26-can-i-make-the-signal-run-backwards) · [How Deep? p.35](https://github.com/Protonk/Dovetail/blob/main/paper/how-deep.md#34-can-i-leave-you-my-answer)

<!-- page -->

## 19. Can these two answers come from one pair?

I have taken two points $P,Q$ from a free abelian group of rational points. I will give you both $S=P+Q$ and $T=P-Q$, in that order. I have lost the two slips with the names of the points.

Try $S=(1,1)$ and $T=(1,-1)$ in a basis of the group. My clerk refuses to halve either answer. Can you give me back the slips?

**Add the answers before dividing.** Work one coordinate at a time. You have met the test on the clocks of lengths 18 and 20.[^clock_halves]

$$
\forall s,t\in\mathbb Z,\quad
(\exists p,q\in\mathbb Z,\quad s=p+q\land t=p-q)\iff 2\mid(s-t)
$$

Take $q=(s-t)/2$, then $p=t+q$. The answers force both choices. We get $(1,0),(0,1)$. If you had only the two replies modulo eight, you could still have found both slips modulo four.[^halves_mod]

Try the two replies 5 and 3 modulo eight. The slips $(4,1)$ and $(0,5)$ both work. In general changing a representative by eight changes a half by four.

**Am I entitled to two directions?** Put the coordinates of the slips down two columns. Find two rows giving a nonzero determinant. Call the two columns on those rows $(i,j)$ and $(k,l)$. Any relation must survive on the two rows.

$$
\begin{gathered}
\forall i,j,k,l,r,s\in\mathbb Z,\\
(il-jk\ne0\land ri+sk=0\land rj+sl=0)\Rightarrow(r=0\land s=0)
\end{gathered}
$$

Multiply the first equation by $l$ and the second by $k$. Subtraction kills $s$. Interchange the jobs to kill $r$. You can even start with the columns $S,T$. The determinant there is $-2$ times the one you want.[^minor_pair]

Now let the clerk send the first answer twice. Both coordinate tests still pass. We recover $(1,1)$ and the identity.

**Give me real points.** On $y^2+xy=x^3-30x+41$ take $P=(1,3)$ and $Q=(31/25,231/125)$. The sum has no denominator at all. The difference does.

| Reply | Abscissa | Ordinate |
|---|---:|---:|
| $S$ | $16$ | $53$ |
| $T$ | $22171/36$ | $3235273/216$ |

[Try the chords](https://github.com/Protonk/Dovetail/blob/main/reports/split/first.txt). Would you still use parity if I gave you just the two abscissas? The coordinates we halved above were **multipliers in a basis**. Who vouched for the basis?

[^clock_halves]: The sum and difference of two integers are exactly the pairs of readings compatible on clocks of lengths 18 and 20. Each compatible pair has unique halves. [Proof](https://github.com/Protonk/Dovetail/blob/main/Dovetail/Connections.md#clock_halves) · [Other End p.32](https://github.com/Protonk/Dovetail/blob/main/paper/start-at-the-other-end.md#31-which-difference-did-you-keep) · [How Deep? p.39](https://github.com/Protonk/Dovetail/blob/main/paper/how-deep.md#38-did-i-use-the-right-ruler) · [String p.3](https://github.com/Protonk/Dovetail/blob/main/paper/lift-the-string.md#2-the-courier-brings-two-arrows)

[^halves_mod]: The two replies modulo eight determine both halves modulo four. Adding four to both halves preserves both replies modulo eight. [Proof](https://github.com/Protonk/Dovetail/blob/main/Dovetail/Connections.md#halves_mod) · [Other End p.32](https://github.com/Protonk/Dovetail/blob/main/paper/start-at-the-other-end.md#31-which-difference-did-you-keep) · [How Deep? p.40](https://github.com/Protonk/Dovetail/blob/main/paper/how-deep.md#what-bills-can-i-bring-back)

[^minor_pair]: A nonzero two-row minor rules out every nontrivial integer relation. Passing from two columns to their sum and difference multiplies that minor by $-2$. [Proof](https://github.com/Protonk/Dovetail/blob/main/Dovetail/Connections.md#minor_pair) · [Other End p.34](https://github.com/Protonk/Dovetail/blob/main/paper/start-at-the-other-end.md#can-the-two-zeros-make-different-requests) · [How Deep? p.39](https://github.com/Protonk/Dovetail/blob/main/paper/how-deep.md#38-did-i-use-the-right-ruler) · [String p.3](https://github.com/Protonk/Dovetail/blob/main/paper/lift-the-string.md#2-the-courier-brings-two-arrows)

<!-- page -->

## Was the point in my list?

Return to $y^2+xy=x^3-x^2-79x+289$. Write down these four points in order.

| $Q_1$ | $Q_2$ | $Q_3$ | $Q_4$ |
|---|---|---|---|
| $(6,-1)$ | $(4,3)$ | $(5,-2)$ | $(8,7)$ |

In their group take $S=Q_1+Q_2$ and $T=Q_1-Q_2$. Put two zeros at the end of each column on the preceding page. I will give you the old four points $P_1,\ldots,P_4$ from the opening calculation. Which of my two answers can you make with them?

[Addition on the curve](https://github.com/Protonk/Dovetail/blob/main/reports/scale/points.md#how-much-of-the-group-did-we-have) gives
$P_1=-Q_1+Q_2-Q_4$, $P_2=Q_2+Q_4$, $P_3=Q_1+Q_3$ and $P_4=-Q_1-Q_2$. Independence of the four old points therefore gives independence of the new ones.

Test membership by asking for the four old multipliers $a,b,c,d$.[^third_lattice]

$$
\begin{gathered}
\forall i,j,k,l\in\mathbb Z,\quad 3\mid(i-j-k+l)\\
\iff(\exists a,b,c,d\in\mathbb Z,\quad
i=-a+c-d\land j=a+b-d\land k=c\land l=-a+b)
\end{gathered}
$$

Substitution gives $-3a$. In the other direction divide $i-j-k+l$ by three to get $t$. Take $a=-t$, $b=l-t$, $c=k$, $d=l-2t-j$.

So $S=-P_4$ is available and we can make $3T$ but cannot make $T$. Indeed the two tests give zero and two modulo three. The two replies agree modulo doubles.[^third_hidden]

**Try another two slips.** Every vector $V$ in the new group has the same class modulo doubles as $3V$, which belongs to the old group. Every reply you can give me at that precision can be made with the old points.

I can recover both original slips exactly from the full columns. Neither slip is in your list of combinations.

**Does the old list miss something in every plane?** Keep $S$ and put $U=Q_3+Q_4$ beside it. In the first two coordinates the test on $(i,j,0,0)$ asks whether three divides $i-j$. In the new plane every column has the form $(i,i,j,j)$. Both differences cancel before I divide.

In fact $S=-P_4=(-7,-18)$ and $U=P_2+P_3+P_4=(0,17)$. I can make every integer combination of the two with the old list. They are independent. Use rows one and three.

An index in four dimensions told me exactly how many classes the clerk was missing. He could still fill a whole plane with one class. Can I tell whether a column belongs to the old group if the clerk gives me only the last few marks on each dial?

[^third_lattice]: The four displayed old rows span precisely the integer vectors satisfying $3\mid(i-j-k+l)$. [Proof](https://github.com/Protonk/Dovetail/blob/main/Dovetail/Connections.md#third_lattice) · [Other End p.32](https://github.com/Protonk/Dovetail/blob/main/paper/start-at-the-other-end.md#31-which-difference-did-you-keep) · [How Deep? p.40](https://github.com/Protonk/Dovetail/blob/main/paper/how-deep.md#what-bills-can-i-bring-back)

[^third_hidden]: In the two cases $(1,\pm1,0,0)$ the second coordinates have the same parity. No function of that parity can tell which sign occurred. [Proof](https://github.com/Protonk/Dovetail/blob/main/Dovetail/Connections.md#third_hidden) · [Other End p.34](https://github.com/Protonk/Dovetail/blob/main/paper/start-at-the-other-end.md#can-the-two-zeros-make-different-requests) · [How Deep? p.42](https://github.com/Protonk/Dovetail/blob/main/paper/how-deep.md#what-if-the-next-arrow-is-very-long)

<!-- page -->

## Which marks can the clerk rub out?

**First change the replies.** Let $n$ be a positive integer. Send a sum as before. For the other reply subtract $n-1$ copies of the second slip from the first.[^any_difference]

$$
\begin{gathered}
\forall s,t,n\in\mathbb Z,\\
(\exists p,q\in\mathbb Z,\quad s=p+q\land t=p-(n-1)q)
\iff n\mid(s-t)
\end{gathered}
$$

In any abelian group $G$ ask whether $S-T$ belongs to $nG$. Given $nQ=S-T$, take $P=S-Q$. That does the job. If $n$ kills a nonzero point $D$, the slips $P-D,Q+D$ will do just as well. If two choices work, their difference is killed by $n$. For uniqueness it is enough that only zero is killed.

**Now change the dials.** Suppose we have an additive test $f$ on a lattice $L$ taking every value modulo $n$. The clerk reports $v$ only modulo $mL$, for a positive integer $m$. He shows me a representative. I read $r$ on the test, lifting the reading to an integer. Could the original have read $s$?

Call the representative $v$. Every possible original has the form $v+mw$. Its test reads $r+mk$ modulo $n$. Every $k$ is available because $f$ is onto.[^cyclic_reading]

$$
\begin{gathered}
\forall m,n,r,s\in\mathbb Z,\\
(\exists k\in\mathbb Z,\quad n\mid(s-r-mk))
\iff \gcd(m,n)\mid(s-r)
\end{gathered}
$$

The common divisor divides both terms in $mk+nl$. Conversely write it as $ma+nb$ by Bézout. If $s-r$ is $u$ copies of this, take $k=ua$. The report saves exactly the reading modulo the common divisor.

Take four marks on the dials and six on the test. Starting at one, I can get one, five or three. I lose the choice among them and keep the parity. For our four points $m=2$ and $n=3$. The first coordinate alone can supply every increment. Nothing of the class survives.

**Where did we use every value?** Double an integer and read it modulo six. Blank the dial completely, taking $m=1$. I still cannot have read an odd number. In general I must add $m$ times the actual image of the test to $r$. That is the whole list of possible readings.

[^any_difference]: The reports $s=p+q$ and $t=p-(n-1)q$ come from integer slips exactly when $n$ divides $s-t$. [Proof](https://github.com/Protonk/Dovetail/blob/main/Dovetail/Connections.md#any_difference) · [Other End p.33](https://github.com/Protonk/Dovetail/blob/main/paper/start-at-the-other-end.md#i-lost-the-spacing-on-both-strips) · [How Deep? p.40](https://github.com/Protonk/Dovetail/blob/main/paper/how-deep.md#what-bills-can-i-bring-back)

[^cyclic_reading]: There is an integer $k$ with $n\mid(s-r-mk)$ exactly when $\gcd(m,n)\mid(s-r)$. [Proof](https://github.com/Protonk/Dovetail/blob/main/Dovetail/Connections.md#cyclic_reading) · [Other End p.34](https://github.com/Protonk/Dovetail/blob/main/paper/start-at-the-other-end.md#can-the-two-zeros-make-different-requests) · [How Deep? p.40](https://github.com/Protonk/Dovetail/blob/main/paper/how-deep.md#what-bills-can-i-bring-back)

<!-- page -->

## 20. Bring me the point

I have a commission for you. I have chosen a rational point on the curve on page one. It comes home at 5. I have put the other three local signs in envelopes.

**How many minus signs have I put at 13 and 17?** Give me an estimate. I shall pay if its distance from the answer is at most one, whichever point I chose.

One is a very good estimate. I shall ask for one more thing. Bring me a rational point which comes home at 5 and gives your estimate. You need only bring a point I might have chosen. If I show you a sign later, you may bring a different point. Save each of your answers.

Here are three slips for the counter. The multipliers refer to $P_1,P_2,P_3,P_4$ on page one. At 5 all three give $O$.

| Multipliers | Sign at 11 | At 13 | At 17 | Count |
|---|:---:|:---:|:---:|---:|
| $(-5,0,-10,0)$ | $+$ | $+$ | $+$ | 0 |
| $(0,-3,1,0)$ | $-$ | $-$ | $+$ | 1 |
| $(3,-7,1,-5)$ | $+$ | $-$ | $-$ | 2 |

You can check the middle line without adding a point. Multiply the signs in §1 on $P_3$ by those on $P_2$ to the power $-3$. Hand me $P_3-3P_2$.

**I open the envelope for 11.** Plus. Do you want your point back?

Write a one for a minus and a zero for a plus. Call the two entries at 13 and 17 $i,j$. The product law of Theorem 1 now requires their sum to be even.[^even_slip]

$$
\begin{gathered}
\forall i,j,k\in\mathbb Z,\quad
(0\le i\land i\le1\land 0\le j\land j\le1\land i+j=2k)\\
\Rightarrow i=j
\end{gathered}
$$

The outside slips remain. Your estimate of one still passes the distance test against both. Try finding a replacement point for it, even if you are allowed to use the whole rational group.

[^even_slip]: Two bits $i,j$ have an even sum precisely when they agree. [Proof](https://github.com/Protonk/Dovetail/blob/main/Dovetail/Connections.md#even_slip) · [Other End p.36](https://github.com/Protonk/Dovetail/blob/main/paper/start-at-the-other-end.md#how-far-from-the-half-mark) · [How Deep? p.43](https://github.com/Protonk/Dovetail/blob/main/paper/how-deep.md#39-the-clerk-brings-back-my-slip) · [String p.17](https://github.com/Protonk/Dovetail/blob/main/paper/lift-the-string.md#did-the-run-end-here)

<!-- page -->

## Where can I put the pin?

Draw the line from zero to two on a strip of paper. Put a pin through the estimate. Take a pair of dividers open one unit. The pin must be within reach of both ends. Now put a slip under each place where you can actually put the pin.

We have taken away every slip at the one place the dividers permit. The two ends of the strip have stayed exactly where they were.

**A rule for any counter.** Write $l,h$ for the least and greatest possible readings. Keep the slips that attain them. The allowance is $c$ in the units of the strip. To cover all the readings from $x$ we need $h-x\le c$ and $x-l\le c$. They suffice, since every other reading lies between the two. The places for the pin form the closed interval from $h-c$ to $l+c$. If the left end overtakes the right, there is no place.[^slip_band]

Where is the charge for bringing a point? Put $u=2x-l-h$. Measure twice the displacement from the middle.[^slip_distance]

$$
\begin{gathered}
\forall l,h,x,c,u\in\mathbb R,\quad u=2x-l-h\\
\Rightarrow ((h-c\le x\land x\le l+c)\iff h-l+|u|\le 2c)
\end{gathered}
$$

For $u$ positive the left end is farther. For $u$ negative the right end is farther. At zero we can just halve the span. If the clerk asks for a point, we must also pay the distance from the middle to a nearest available reading, whenever there is one.

You can also read the price from the nearer end. Add the distance to that end to the charge for the farther one. You get the whole span. A slip one third of the way in costs two thirds of the span.[^allowance_depth]

At our counter the allowance of one still puts the pin through the middle, even after I show you 11. Neither of the remaining points can go under it. Widen the dividers to two and either point will do.

**Could we have settled this by looking at the three slips?** Their presence proves what you can bring. Their number proves nothing about what is missing. For the refusal we needed the sign law for *every* rational point on this fixed equation. If you may change the twist, read Theorem 2 before refusing.

[^slip_band]: With attained extremes $l,h$, a quotation $x$ meets error $c$ exactly when $h-c\le x\le l+c$. [Proof](https://github.com/Protonk/Dovetail/blob/main/Dovetail/Connections.md#slip_band) · [Other End p.36](https://github.com/Protonk/Dovetail/blob/main/paper/start-at-the-other-end.md#how-far-from-the-half-mark) · [How Deep? p.43](https://github.com/Protonk/Dovetail/blob/main/paper/how-deep.md#39-the-clerk-brings-back-my-slip) · [String p.16](https://github.com/Protonk/Dovetail/blob/main/paper/lift-the-string.md#which-piece-did-i-lose)

[^slip_distance]: Twice the required allowance for $x$ is the span $h-l$ plus the displacement $|2x-l-h|$, when both extremes are attained. [Proof](https://github.com/Protonk/Dovetail/blob/main/Dovetail/Connections.md#slip_distance) · [Other End p.36](https://github.com/Protonk/Dovetail/blob/main/paper/start-at-the-other-end.md#how-far-from-the-half-mark) · [How Deep? p.43](https://github.com/Protonk/Dovetail/blob/main/paper/how-deep.md#39-the-clerk-brings-back-my-slip) · [String p.16](https://github.com/Protonk/Dovetail/blob/main/paper/lift-the-string.md#which-piece-did-i-lose)

[^allowance_depth]: For $l\le x\le h$, the distance to the nearer end plus the worst error against the two ends is exactly $h-l$. [Proof](https://github.com/Protonk/Dovetail/blob/main/Dovetail/Connections.md#allowance_depth) · [Other End p.36](https://github.com/Protonk/Dovetail/blob/main/paper/start-at-the-other-end.md#how-far-from-the-half-mark) · [How Deep? p.43](https://github.com/Protonk/Dovetail/blob/main/paper/how-deep.md#39-the-clerk-brings-back-my-slip) · [String p.18](https://github.com/Protonk/Dovetail/blob/main/paper/lift-the-string.md#one-less-than-what)

<!-- page -->

## Which envelope will you open first?

Put the three slips back. This time I have written two true messages on separate cards. I choose the order of opening independently of the point. Until a card is open you may draw no conclusion from it.

* A gives the sign at 11. It is plus.
* B gives the sign at 17. It too is plus.

A single original choice will do for the whole sitting. I could have used the first line of the table. You are allowed to change your estimate and the point accompanying it at each visit.

| Cards seen | Possible counts | A point to bring, by line | Least allowance |
|---|---|---:|---:|
| Neither | $0,1,2$ | 2 | 1 |
| A alone | $0,2$ | 1 | 2 |
| B alone | $0,1$ | 1 | 1 |
| Both | $0$ | 1 | 0 |

B alone removes the two. It leaves your original choice of one available. Any point which survives a new restriction still covers all remaining replies at its former allowance.[^keep_slip] Once both messages arrive, the product law supplies the sign at 13 as well.

**Name your terms before I start.** Let $c$ be the fraction of the opening span which you will allow at every visit. The span was two. Keep paying $2c$ even when only one reading remains. Call the following occurrence $\mathcal{R}(c)$. The clerk can accept at the opening, must refuse after A alone and can accept after both. With B first he can accept throughout.

$$
\forall c\in\mathbb R,\quad
\mathcal{R}(c)\iff(1\le 2c\land c<1)
$$

Indeed the opening and B alone each need one. Refusal after A needs strictly less than two on the counter. A tie pays.

Keep the point you brought with your estimate of one. I will tell you only that the two signs at 13 and 17 are **different**. Do you need to replace it? Could that message and my open card A have come from the same author?

[^keep_slip]: If the quoted slip survives a restriction, its former allowance still suffices. [Proof](https://github.com/Protonk/Dovetail/blob/main/Dovetail/Connections.md#keep_slip) · [Other End p.37](https://github.com/Protonk/Dovetail/blob/main/paper/start-at-the-other-end.md#would-a-third-contrast-help) · [How Deep? p.44](https://github.com/Protonk/Dovetail/blob/main/paper/how-deep.md#in-which-order-shall-i-send-them) · [String p.17](https://github.com/Protonk/Dovetail/blob/main/paper/lift-the-string.md#did-the-run-end-here)

<!-- page -->

## Can I put back the names?

On the last page you knew which envelope came from 11. Suppose the clerk has a whole drawer of slips. He has lost the names in pairs.

Mark some of the integers from zero to seventeen, including both ends. For every pair of marks $i<j$ put a slip in the drawer. On it write the product of the multipliers on steps $i+1$ through $j$. Keep all copies and shake the drawer. **Which integers did I mark?**

If every multiplier is sixteen, I have given you the distances in disguise. You can take the exponent off each product. Look at [Bloom's example](https://doi.org/10.1016/0097-3165(77)90013-9).

~~~text
0   1   4   10   12   17
0   1   8   11   13   17
~~~

On either line you will find each distance from 1 to 13 once, then 16 and 17 once each. The second line starts with a step of one. Turn the first line round. It starts with five.

**I change one multiplier.** Before drawing any marks I announce that the first step pays 144. All later steps still pay sixteen. Try the drawer again.

$$
\forall m\in\mathbb Z,\quad 3\mid 9m\land(3\mid 16m\iff 3\mid m)
$$

Run through the drawer once. Take out the slips divisible by three. A pair starting at zero has crossed the first step, so a distance $d$ gives $9\cdot16^d$. Every other slip is a power of sixteen.[^origin_factor] Divide the slips you took out by nine and read the exponents. You have just written down every marked integer above zero. You can throw the other slips away.

The clerk could even have given you $(n-1)/n$ for each product $n$. In lowest terms the denominator gives you the product back.

What did the trick cost? I had to know that zero was a mark, to choose a special multiplier and to have the products made **before** the names came off. At 11 we did have the name. Who supplied it?

[^origin_factor]: For a block of $d$ visits the integers $9\cdot16^d$ at start zero and $16^d$ at positive starts are distinguished exactly by divisibility by three. [Proof](https://github.com/Protonk/Dovetail/blob/main/Dovetail/Connections.md#origin_factor) · [Other End p.38](https://github.com/Protonk/Dovetail/blob/main/paper/start-at-the-other-end.md#what-if-the-attendant-moves-the-zero) · [How Deep? p.47](https://github.com/Protonk/Dovetail/blob/main/paper/how-deep.md#turn-over-one-factor) · [String p.20](https://github.com/Protonk/Dovetail/blob/main/paper/lift-the-string.md#one-change-on-the-first-visit)

<!-- page -->

## 21. Shall I send nine?

The clerk has a second drawer. It is too late to change a multiplier. He has already taken the exponents off the slips. I get the following inventory.

~~~text
distance  1 2 3 4 5 6 7 8 9 10 11 12 13 14 15 16 17
copies    3 4 3 3 3 1 3 1 3  2  2  2  2  2  0  1  1
~~~

The clerk knows the marks. He must choose one and pay its greatest distance to any of the others. He chooses as cheaply as he can. **Shall I send him nine?**

The slips came from all pairs of distinct marks on a line. Thirty-six slips mean nine marks. Put the first at zero. The greatest distance puts the last at seventeen. Every mark after the first appears in the drawer as its distance from zero. We got the integers for nothing.

$$
\forall x\in\mathbb Z,\quad (x\le9\land17-x\le9)\iff(x=8\lor x=9)
$$

There are three nines and an eight in the drawer. I send nine. The clerk sends back his marks.

~~~text
0  1  3  4   5  10  12  14  17
~~~

He needs ten. His eight was the distance from 4 to 12. **Try to get my nine accepted.** You are free to put the eight somewhere else. You must spend every slip exactly once.

Here is a hint. Leave seven marks where they are. Move 4 to the right by four and 5 to the right by eight. Count the distances again. On this line you can pay nine at 8. List these two lines and their reflections in increasing dictionary order.[^turnpike_file_prices]

I should like to know whether I have now seen every possible bill. Checking two proposed sets of marks against the drawer will never tell me that by itself.

[^turnpike_file_prices]: The four rulers have least marked costs 10, 9, 9 and 10 respectively. [Proof](https://github.com/Protonk/Dovetail/blob/main/Dovetail/Connections.md#turnpike_file_prices) · [Other End p.40](https://github.com/Protonk/Dovetail/blob/main/paper/start-at-the-other-end.md#can-the-wrong-ruler-pay-the-right-bill) · [How Deep? p.48](https://github.com/Protonk/Dovetail/blob/main/paper/how-deep.md#40-how-long-a-strip-shall-i-buy) · [String p.22](https://github.com/Protonk/Dovetail/blob/main/paper/lift-the-string.md#15-may-i-cut-up-the-diary)

<!-- page -->

## How do I know when to shut the drawer?

Cross off the distance between the ends. Every time you enter a mark, cross off its distances to **all** the marks already entered. If a copy is missing, withdraw that entry.

Let $m$ be the largest distance left. Some pair $x<y$ giving it has at least one end still to enter. If $x$ is missing, its distance to the right end $l$ is still in the drawer.

$$
\begin{gathered}
\forall x,y,l,m\in\mathbb Z,\quad
(0\le x\land x\le y\land y\le l\land y-x=m\land l-x\le m)\\
\Rightarrow (y=l\land x=l-m)
\end{gathered}
$$

If $y$ is missing, it must be $m$. So try $17-m$ and $m$, skipping marks already entered. Here is my entire account after taking 1 in place of its reflection 16.

* Two copies of 14 remain. They force 3 and 14 in either order. Now $m=13$.
* Enter 4. Two twelves force 5 and 12. At $m=10$, entering 7 requires one more three than we have. Enter 10. The drawer is empty.
* Enter 13 instead. At $m=12$ try 5. Now $m=11$. Both 6 and 11 require an eight already spent. Take back 5.
* Enter 12 beside 13. At $m=10$ the 7 needs a six already spent. Enter 10. At $m=9$ the 9 needs an eight already spent. Enter 8. The drawer is empty.

Restore the reflections. We have all four lines.[^turnpike_file_exhaustive] The two bills survive. A clerk allowed to answer one question need only say whether a mark lies at 8 or 9.

The [exact enumeration theorem, 1.1](https://hexagonmath.org/pdf/2612.00321v2#page=2) gives a polynomial time bound in the binary length of the input for listing all normalized lines. Our little search makes no such promise. It gives a reader places to catch me if I leave one out.

[^turnpike_file_exhaustive]: Among seven strictly increasing interior marks from 1 through 16, the file of 36 distances with endpoints 0 and 17 admits precisely the four stated rulers, counting reflections. [Proof](https://github.com/Protonk/Dovetail/blob/main/Dovetail/Connections.md#turnpike_file_exhaustive) · [Other End p.40](https://github.com/Protonk/Dovetail/blob/main/paper/start-at-the-other-end.md#can-the-wrong-ruler-pay-the-right-bill) · [How Deep? p.49](https://github.com/Protonk/Dovetail/blob/main/paper/how-deep.md#what-else-could-be-in-the-drawer) · [String p.22](https://github.com/Protonk/Dovetail/blob/main/paper/lift-the-string.md#15-may-i-cut-up-the-diary)

<!-- page -->

## 22. Did the worst cut do it?

This time the clerk remembers the answers at the two ends. I must put the middle back. He drew a rising broken line through five stations, at $0,1/2,1,2,3$. It started at zero and finished at 123. He has kept the four rises, once each, in a bag.

~~~text
5     25     35     58
~~~

He covered up the station at a half. Through the four uncovered heights $y_0,y_1,y_2,y_3$ he drew the cubic of degree at most three. At a half he read $(5y_0+15y_1-5y_2+y_3)/16$. Try the polynomial $ax^3+bx^2+cx+d$.[^cut_cubic]

$$
\begin{gathered}
\forall a,b,c,d\in\mathbb Z,\quad
5d+15(a+b+c+d)-5(8a+4b+2c+d)\\
+(27a+9b+3c+d)=2a+4b+8c+16d
\end{gathered}
$$

The same expansion works over the reals. Four distinct abscissas determine the cubic. **It said 58.** He lifted the cover. The line itself said 58.

I am allowed one more question. I want to know which of the four rises made the largest contribution in magnitude to the error. A colleague laughs at me. There was no error.

Here is my account. Take the estimate less the truth, in sixteenths. Each time I cross a gap I add its rise to every subsequent height. Sum the weights to the right of each cut.

~~~text
station             0    1/2     1     2     3
weight              5    -16    15    -5     1
price of one rise         -5    11    -4     1
~~~

The second cut has the highest price for one unit. **Did it make the largest charge?** Try to answer either way. You must pay every charge with its sign and come out exactly even.

[^cut_cubic]: On the sites 0, 1, 2, 3 the weights 5, 15, minus 5 and 1 reproduce sixteen times the value at one half of any polynomial of degree at most three. [Proof](https://github.com/Protonk/Dovetail/blob/main/Dovetail/Connections.md#cut_cubic) · [Other End p.41](https://github.com/Protonk/Dovetail/blob/main/paper/start-at-the-other-end.md#34-read-the-weights-from-the-right) · [How Deep? p.51](https://github.com/Protonk/Dovetail/blob/main/paper/how-deep.md#41-how-far-apart-can-the-two-cuts-be) · [String p.25](https://github.com/Protonk/Dovetail/blob/main/paper/lift-the-string.md#16-which-piece-did-you-charge-me-for)

<!-- page -->

## How much did he put under the cover?

The cover fixes the first rise. It used up 58. Call the other rises $a,b,c$ in order. Here is the whole test.[^cut_receipts]

$$
\begin{gathered}
\forall a,b,c\in\mathbb Z,\quad
((a=5\lor a=25\lor a=35)\land(b=5\lor b=25\lor b=35)\\
\land(c=5\lor c=25\lor c=35)\land a+b+c=65)\\
\Rightarrow(-290+11a-4b+c=0\iff\\
((a=35\land b=25\land c=5)\lor(a=25\land b=5\land c=35)))
\end{gathered}
$$

To check it by hand eliminate $c$. You need $2a-b=45$. Try the three possible values of $a$. Here are both accounts in sixteenths.[^cut_winners]

| Rises | First | Second | Third | Fourth | Total |
|---|---:|---:|---:|---:|---:|
| 58, 35, 25, 5 | $-290$ | 385 | $-100$ | 5 | 0 |
| 58, 25, 5, 35 | $-290$ | 275 | $-20$ | 35 | 0 |

**Ask him for a hint.** Let him read the height at one, allowing him to miss by $e$ either way. Give him a chance to say 88.

$$
\forall x,e\in\mathbb R,\quad (93-x\le e\land x-83\le e)\Rightarrow10\le2e
$$

With error below five his answer picks a line. At five either line permits 88.[^cut_late] If he can answer just yes or no, ask whether the rise immediately after the cover was more than thirty.

There are two different prices for precision here. Suppose he estimates the **magnitudes of the first two charges** instead. The smaller lead is fifteen sixteenths. Errors strictly below half that lead preserve their order. At equality he could put both estimates at their midpoint.

The clerk knew his net error as soon as he lifted the cover. I can still be waiting for the evidence to say which rise cost the most.

[^cut_receipts]: With first rise 58 and the other three from the bag 5, 25, 35, zero signed error leaves precisely the orders 35, 25, 5 and 25, 5, 35. [Proof](https://github.com/Protonk/Dovetail/blob/main/Dovetail/Connections.md#cut_receipts) · [Other End p.42](https://github.com/Protonk/Dovetail/blob/main/paper/start-at-the-other-end.md#how-many-signals-must-i-try) · [How Deep? p.53](https://github.com/Protonk/Dovetail/blob/main/paper/how-deep.md#give-me-a-number-of-places) · [String p.26](https://github.com/Protonk/Dovetail/blob/main/paper/lift-the-string.md#she-paid-me-back-to-the-penny)

[^cut_winners]: For the two surviving orders, the largest absolute charges in sixteenths are respectively 385 at the second cut and 290 at the first. The unit charges have their unique largest magnitude at the second. [Proof](https://github.com/Protonk/Dovetail/blob/main/Dovetail/Connections.md#cut_winners) · [Other End p.42](https://github.com/Protonk/Dovetail/blob/main/paper/start-at-the-other-end.md#how-many-signals-must-i-try) · [How Deep? p.55](https://github.com/Protonk/Dovetail/blob/main/paper/how-deep.md#farther-by-count-nearer-by-distance) · [String p.26](https://github.com/Protonk/Dovetail/blob/main/paper/lift-the-string.md#she-paid-me-back-to-the-penny)

[^cut_late]: The two possible readings at one are 83 and 93. A common estimate with absolute error at most $e$ exists exactly for $e$ at least five. [Proof](https://github.com/Protonk/Dovetail/blob/main/Dovetail/Connections.md#cut_late) · [Other End p.41](https://github.com/Protonk/Dovetail/blob/main/paper/start-at-the-other-end.md#34-read-the-weights-from-the-right) · [How Deep? p.55](https://github.com/Protonk/Dovetail/blob/main/paper/how-deep.md#farther-by-count-nearer-by-distance) · [String p.26](https://github.com/Protonk/Dovetail/blob/main/paper/lift-the-string.md#she-paid-me-back-to-the-penny)

<!-- page -->

## Could he send me every coefficient?

Let the clerk draw a step instead. On $[-1,1]$ he writes zero to the left of the origin and one to its right. At the origin he may write either. He offers me the whole Chebyshev series before I have to name his answer.

Write $t=\cos\theta$ and $T_j(t)=\cos(j\theta)$. To get a coefficient integrate the step times $\cos(j\theta)$ from zero to $\pi$ in $\theta$, multiplying by $2/\pi$ and halving the constant coefficient. **Where would the clerk's choice enter?** The integrands can differ at only one point. Even the entire list leaves me two histories.

Now he interpolates from the $n+1$ equally spaced sites, ends included, with $n=2m$ positive. I want his polynomial's value at $1-1/n$. This time he used the origin. Let $w$ be its interpolation weight and $r$ his answer if he wrote zero there. My two candidates are $r$ and $r+w$.[^cut_one_site]

$$
\begin{gathered}
\forall r,w,z,e\in\mathbb R,\quad
(r-z\le e\land z-r\le e\land r+w-z\le e\land z-(r+w)\le e)\\
\Rightarrow (-2e\le w\land w\le2e)
\end{gathered}
$$

The midpoint works for $e=|w|/2$. Make me bring an answer from an actual history and I must pay $|w|$.

**How large can one entry be?** In grid units the sites are $0,\ldots,n$, the probe is $n-1/2$ and the hidden site is $m$. Give that site value one and the rest zero. The polynomial is the product of $(x-i)/(m-i)$ over $i\ne m$. At the probe the absolute numerator before omitting $m$ is $(2n)!/(2\cdot4^n n!)$. Divide by $m-1/2$ and by $(m!)^2$.

The result is $\binom{2n}{n}\binom{n}{m}/(4^n(n-1))$. At degree 64 the separation exceeds $2\cdot10^{15}$. I can wait for coefficients for ever. Or I can ask him which end of the jump owns the point.

[^cut_one_site]: If a reading uses weight $w$ at a site which can change by one, with everything else fixed, the two outputs are separated by $|w|$. A common numerical estimate costs exactly $|w|/2$ in worst absolute error. [Proof](https://github.com/Protonk/Dovetail/blob/main/Dovetail/Connections.md#cut_one_site) · [Other End p.43](https://github.com/Protonk/Dovetail/blob/main/paper/start-at-the-other-end.md#leave-the-jump-where-it-is) · [How Deep? p.51](https://github.com/Protonk/Dovetail/blob/main/paper/how-deep.md#41-how-far-apart-can-the-two-cuts-be) · [String p.25](https://github.com/Protonk/Dovetail/blob/main/paper/lift-the-string.md#16-which-piece-did-you-charge-me-for)

<!-- page -->

## 23. Would one more coefficient do it?

The clerk has made a concession. This time he wrote an even polynomial. Going out from the origin it decreases strictly from one to zero. Its degree is at most fourteen. He has sent me four readings.

~~~text
radius          0       1/2       3/4       1
reading         1     15/16   175/256       0
~~~

He has also sent the first six Chebyshev coefficients. He writes his polynomial as $\sum a_k T_k(t)$ with $T_k(\cos\theta)=\cos(k\theta)$. The first entry is the constant he actually uses.

~~~text
k               0       1       2       3       4       5
a             5/8       0    -1/2       0    -1/8       0
~~~

**Here is what I want back.** At each positive integer $m$ fit the polynomial of degree at most $2m$ to the readings at $i/m$, $-m\le i\le m$. Read it at $1-1/(2m)$. Give the probe weight $-1$ beside the interpolation weights. This prices prediction less truth.

Pair opposite sites. Start at the centre and add the weights going out. Before each gap multiply the sum so far by the **drop** across the gap. This is the signed charge. Each drop belongs to all the earlier heights, so the charges sum to the error. Include both gaps beside the probe.

Find the largest charge in magnitude. Keep every tie. At the inner end of that gap, of radius $x$, read the distance from the centre on the ruler $s=1-2x^2$. Magnify it $m$ times. At $x=j/m$ the answer is $2j^2/m$.[^near_ruler]

$$
\forall m,j,x,s\in\mathbb R,\quad
(mx=j\land s=1-2x^2)\Rightarrow m^2(1-s)=2j^2
$$

**First call.** Where will that answer settle? Write down one polynomial before you turn the page. The four readings include every sample and every probe for the first two rounds.

[^near_ruler]: If $mx=j$ and $s=1-2x^2$, then $m^2(1-s)=2j^2$. Measuring the folded distance in units of $1/m$ gives $2j^2/m$ for positive $m$. [Proof](https://github.com/Protonk/Dovetail/blob/main/Dovetail/Connections.md#near_ruler) · [Other End p.44](https://github.com/Protonk/Dovetail/blob/main/paper/start-at-the-other-end.md#35-leave-the-coefficient-file-open) · [How Deep? p.56](https://github.com/Protonk/Dovetail/blob/main/paper/how-deep.md#42-name-a-day-after-which-i-may-stop-counting) · [String p.28](https://github.com/Protonk/Dovetail/blob/main/paper/lift-the-string.md#17-which-pins-did-we-agree-to-meet-at)

<!-- page -->

## Suppose I had said twelve

I wrote $G(t)=1-t^4$. Expand $\cos^4\theta$. The three even coefficients come out right, and I have only to raise three quarters to the fourth power to check the awkward entry.

Put $z=t^2$. Subtract my sheet from another. The four zeros give me the factor

$H(z)=z(1-4z)(1-16z/9)(1-z)$.

The difference has degree at most seven in $z$. What remains after division by $H$ is $a+bz+cz^2+dz^3$. The clerk's six numbers give me three equations, since the odd coefficients vanish anyway. Here they are, multiplied by 4608.[^near_rank]

$$
\begin{gathered}
\forall a,b,c,d\in\mathbb R,\quad
(192a+144b+124c+108d=0\\
\land 192a+208b+184c+162d=0\\
\land 64a+32b+32c+35d=0)\\
\iff(61b=-1332a\land 61c=2400a\land 61d=-1088a)
\end{gathered}
$$

**Make one column.** For the third, multiply $H$ by $z^2$. In $z^r=\cos^{2r}\theta$ the constant is $\binom{2r}{r}/4^r$ and the coefficient at $2k>0$ is $2\binom{2r}{r-k}/4^r$, zero for $k>r$. Expand $(e^{i\theta}+e^{-i\theta})^{2r}/4^r$ to see this. The column should read $124,184,32$.

At degree twelve we must put $d=0$. The last equation on the right kills $a$, then the other two kill $b,c$. I can send back the whole sheet.

At fourteen try

$D(t)=H(z)(61-1332z+2400z^2-1088z^3)/61$.

The difference can be any multiple of $D$ as far as those seven readings are concerned. Have I kept the promise that the line goes down?

[^near_rank]: The three displayed rows vanish together precisely when $61b=-1332a$, $61c=2400a$ and $61d=-1088a$. [Proof](https://github.com/Protonk/Dovetail/blob/main/Dovetail/Connections.md#near_rank) · [Other End p.45](https://github.com/Protonk/Dovetail/blob/main/paper/start-at-the-other-end.md#put-zero-on-the-account-first) · [How Deep? p.60](https://github.com/Protonk/Dovetail/blob/main/paper/how-deep.md#what-would-a-twelfth-cost) · [String p.30](https://github.com/Protonk/Dovetail/blob/main/paper/lift-the-string.md#send-me-the-number-before-you-name-the-pin)

<!-- page -->

## It must go down all the way

Write the candidate as $G-\epsilon D$. Near zero its drop from one is $\epsilon z$ plus terms divisible by $z^2$. Negative $\epsilon$ would immediately take it above one.

**Give me a positive one.** Write $D=z+\sum_{i\ge2}d_i z^i$ and take $B=\sum_{i\ge2}i|d_i|$. Choose $\epsilon=1/(1+B)$. The negative derivative in $z$ is $2z+\epsilon(1+x)$ where $x=\sum_{i\ge2}i d_i z^{i-1}$. Each power in that sum is at most $z$ on $[0,1]$.[^near_drop]

$$
\begin{gathered}
\forall z,e,B,x\in\mathbb R,\quad
(0\le z\land 0<e\land eB\le1\land -Bz\le x)\\
\Rightarrow z+e\le2z+e(1+x)
\end{gathered}
$$

So the derivative has the required sign right to the rim. The end readings are unchanged. I can also take any smaller positive $\epsilon$. No minimum price for altering my sheet has been stipulated.

**What will one more coefficient buy?** Use the same column calculation at frequency six. It gives $47/1464$ for $D$ and zero for $G$. Thus asking whether $a_6=0$ tells me whether I start with a fourth power or a second power. An estimate of $a_6$ to any fixed positive allowance can still admit both answers. Just let the clerk send zero.

![The four marked radii miss the whole difference. On the right are all its even coefficients. The odd ones vanish.](near-difference.svg){width=96%}

I have found a difference. I have yet to show that it matters to the question on page 113. Indeed, by the seventh round every polynomial he was allowed to choose is reproduced exactly. The error is zero on all the remaining bills.

**Keep the charges.** If I can find where the largest individual one lies, I can still make a distinction after every total agrees.

[^near_drop]: If $z\ge0$, $e>0$, $eB\le1$ and $x\ge-Bz$, then $2z+e(1+x)\ge z+e$. [Proof](https://github.com/Protonk/Dovetail/blob/main/Dovetail/Connections.md#near_drop) · [Other End p.46](https://github.com/Protonk/Dovetail/blob/main/paper/start-at-the-other-end.md#is-this-the-last-matching-report) · [How Deep? p.59](https://github.com/Protonk/Dovetail/blob/main/paper/how-deep.md#where-did-the-half-come-from) · [String p.31](https://github.com/Protonk/Dovetail/blob/main/paper/lift-the-string.md#ask-the-string-for-one-bit)

<!-- page -->

## How much does a central interval cost?

Use grid units and put $a=m-1/2$. Divide all prices by the signed interpolation weight $w$ at zero. Page 112 gives its magnitude, with $n=2m$. This division preserves all comparisons of magnitudes.

Divide the Lagrange product at $i>0$ by the one at zero. The denominators supply the sign and the factorial ratio. The numerators differ by one omitted factor. The result is $(-1)^i p_i a/(a-i)$, where $p_i=\binom{2m}{m+i}/\binom{2m}{m}$. At $-i$ change the last denominator to $a+i$.

Write $d_i=a^2/(a^2-i^2)$ and $r_i=p_i d_i$. The pair adds $2(-1)^i r_i$. If the price through $j$ is $(-1)^j v_j$, then $v_0=1$ and $v_i=2r_i-v_{i-1}$ for $1\le i<m$.

Put $t_i=(1-i/m)p_i$. The ratio $p_i/p_{i-1}=(m-i+1)/(m+i)$ gives $t_{i-1}+t_i=2p_i$. If $v,w$ and $s,t$ are the old and new values of the two lists, the error changes as follows.[^near_local]

$$
\begin{gathered}
\forall v,w,s,t,d\in\mathbb R,\quad
w=(s+t)d-v\Rightarrow w-t=(s+t)(d-1)-(v-s)
\end{gathered}
$$

Fix $L$. Through $j\le L\sqrt m$ we have $0\le t_i\le1$ and $d_i-1=O_L(1/m)$. Starting even, we can lose only $O_L(1/\sqrt m)$ in all.

**Where does that put the price?** Set $x=j/\sqrt m$. In $\log p_j$ the $i$th term is $\log(1-(2i-1)/(m+i))$. For $0\le u\le1/2$, integrating gives $|\log(1-u)+u|\le2u^2$. Both the sum of these errors and the cost of replacing $m+i$ by $m$ are $O(j^3/m^2)$. The first $j$ odd numbers sum to $j^2$.

Consequently $|v_j|$ approaches $\exp(-x^2)$ uniformly on every bounded range of $x$. Now I must pay for looking beyond it.

[^near_local]: For $w=(s+t)d-v$, the new discrepancy $w-t$ equals $(s+t)(d-1)-(v-s)$. [Proof](https://github.com/Protonk/Dovetail/blob/main/Dovetail/Connections.md#near_local) · [Other End p.45](https://github.com/Protonk/Dovetail/blob/main/paper/start-at-the-other-end.md#put-zero-on-the-account-first) · [How Deep? p.57](https://github.com/Protonk/Dovetail/blob/main/paper/how-deep.md#a-price-good-at-every-cut) · [String p.28](https://github.com/Protonk/Dovetail/blob/main/paper/lift-the-string.md#17-which-pins-did-we-agree-to-meet-at)

<!-- page -->

## Could the last gap win?

Read the same price from the outside. The interpolation weights before the probe was inserted sum to one. So for $j<m$,

$(-1)^j v_j=1/w-2(-1)^m r_m-2\sum_{i=j+1}^{m-1}(-1)^i r_i$.

Through $m-1$ the $r_i$ decrease for $m\ge3$. Clear denominators in $r_i<r_{i-1}$. The difference in favour of the right side is $(2i-1)(a^2-i^2-(m-i+1))$. The last factor is smallest at $m-1$, where it is $m-11/4$. The alternating sum therefore costs at most its first magnitude, zero if empty.[^near_tail]

$$
\forall a,b,x\in\mathbb R,\quad
(0\le x\land x\le b\land b\le a)\Rightarrow(0\le a-x\land a-x\le a)
$$

Page 112 gives $1/|w|\le(4m+1)(2m-1)2^{-m}$ by taking the largest term in the binomial sum of order $4m$ and using $\binom{2m}{m}\ge2^m$. The outer pair costs at most $2m\,2^{-m}$. That also pays for the probe step, since only the outer pair is left beyond it.

In the product on page 116 use $m+i\le2m$ and $1-u\le e^{-u}$. Thus $p_i\le e^{-i^2/(2m)}$. Through halfway $d_i\le2$ for $m\ge8$. Farther out $d_i\le2m$ until the outer pair. The remaining cost is at most $4e^{-x^2/2}$ if $j+1\le m/2$, and $4m e^{-m/8}$ otherwise.

**Apply the drop.** Let its first term at the centre be $c t^p$, with $p=2$ or 4 and $c>0$. Multiply charges by $m^{(p+1)/2}$. The mean value theorem gives a scaled drop tending uniformly to $cp x^{p-1}$ on bounded ranges. Everywhere it is bounded by a constant times $(x+1)^{p-1}$, since the derivative is divisible by $t^{p-1}$. This includes the shortened gap. No distant cut can win against a fixed positive trial.

The limiting charge $cp x^{p-1} e^{-x^2}$ has its unique maximum at $2x^2=p-1$. Try the nearest grid point. Outside any neighbourhood there is a fixed loss on a large compact interval, and we have paid for the rest. Every winner goes there.

[^near_tail]: If an alternating remainder lies between zero and the next magnitude $b$, subtracting it from a leading magnitude $a\ge b$ gives a result between zero and $a$. [Proof](https://github.com/Protonk/Dovetail/blob/main/Dovetail/Connections.md#near_tail) · [Other End p.47](https://github.com/Protonk/Dovetail/blob/main/paper/start-at-the-other-end.md#now-start-with-the-missing-weights) · [How Deep? p.59](https://github.com/Protonk/Dovetail/blob/main/paper/how-deep.md#where-did-the-half-come-from) · [String p.29](https://github.com/Protonk/Dovetail/blob/main/paper/lift-the-string.md#they-have-both-come-back-to-my-hand)

<!-- page -->

## What would I charge for my answer?

The same distance measured three ways gives me three different answers. Count in cuts and the winner gets arbitrarily far from the centre. Use radius and the distance goes to zero. Multiply the distance on the folded ruler by $m$ and it tends to $p-1$.

~~~text
first drop      index divided by sqrt(m)      magnified distance
second power             1/sqrt(2)                     1
fourth power          sqrt(3/2)                        3
~~~

**Last call.** With the degree limit fourteen, I buy the bit on page 115. If $a_6=0$ I say three. Otherwise I say one. It is possible to know which limit to report while still having infinitely many possible sheets.

Suppose I decline the bit. What is the least allowance for which I can promise an answer? Give me two offers. On the second I must bring along a sheet on which my answer is right.[^near_quote]

$$
\forall x,e\in\mathbb R,\quad (x-1\le e\land3-x\le e)\Rightarrow1\le e
$$

I can say two with allowance one. I cannot bring a sheet to the counter with that answer. Any sheet I can bring may be wrong by two. Two is both necessary and sufficient on the second offer.

**Did the degree limit do any work?** I can ask the clerk how high a coefficient he is willing to send. This seems a very different question from asking how high a coefficient he could have used.

Give me time to name any finite number of coefficients, in any order. I can ask to see values of the polynomial between requests. I can even demand the signed charges on a finite collection of bills. I will let the clerk see my questions one at a time.

Will I be entitled to stop on $1-t^4$?

[^near_quote]: For possible values one and three the least common absolute allowance is one. If the estimate must be one of those two values the least allowance is two. [Proof](https://github.com/Protonk/Dovetail/blob/main/Dovetail/Connections.md#near_quote) · [Other End p.48](https://github.com/Protonk/Dovetail/blob/main/paper/start-at-the-other-end.md#who-moved-the-crest) · [How Deep? p.60](https://github.com/Protonk/Dovetail/blob/main/paper/how-deep.md#what-would-a-twelfth-cost) · [String p.31](https://github.com/Protonk/Dovetail/blob/main/paper/lift-the-string.md#ask-the-string-for-one-bit)

<!-- page -->

## Let me choose the questions

Run my questioning rule on $G=1-t^4$. Suppose I stop. Collect in $A$ the distinct positive radii of every sample I needed, including probes, and add 1. Let $N$ bound all the requested coefficient numbers. Choose an integer $L$ with $2L>N+2+2\,\#A$.

This time put

$P(t)=t^2\prod_{a\in A}(1-t^2/a^2)$, $\qquad D(t)=P(t)T_L(1-2t^2)$.

Every named point is safe. At $t=\cos\theta$ the extra factor is $(-1)^L\cos(2L\theta)$. Multiply each cosine in $P$ by this one. The sum and difference frequencies both miss every request.[^near_mask]

$$
\forall N,L,d,k\in\mathbb Z,\quad
(0\le k\land k\le d\land N+d<2L)
\Rightarrow(N<2L-k\land N<2L+k)
$$

At equality the highest frequency in $P$ can come down to the very coefficient I asked for. The strict inequality costs something.

Yet $D$ starts with $t^2$, since $T_L(1)=1$. Use the derivative test on page 115 again. It works for every finite list of coefficients in $D$. With a sufficiently small positive subtraction I have a second strictly decreasing sheet with the same end readings and the other limiting distance.

**He need never have changed his mind.** Hand the clerk this one polynomial before I start. The first answer will be the same. So will my second question and its answer, and so on through my decision to stop. I was right on at most one of the sheets.

Thus no deterministic rule using only these requests can always be right and stop on $G$ without a degree bound. With rational sites this construction uses rational arithmetic throughout. A question about the second derivative at zero would spoil it immediately.

Try [the column and sign calculations](https://github.com/Protonk/Dovetail/blob/main/experiments/near_packet.py). Which promise would you buy before you paid for an extra coefficient?

[^near_mask]: For integers $0\le k\le d$ and $2L>N+d$, both $2L-k$ and $2L+k$ exceed $N$. [Proof](https://github.com/Protonk/Dovetail/blob/main/Dovetail/Connections.md#near_mask) · [Other End p.44](https://github.com/Protonk/Dovetail/blob/main/paper/start-at-the-other-end.md#35-leave-the-coefficient-file-open) · [How Deep? p.61](https://github.com/Protonk/Dovetail/blob/main/paper/how-deep.md#thirteen-steps-out-and-ten-steps-back) · [String p.32](https://github.com/Protonk/Dovetail/blob/main/paper/lift-the-string.md#a-rehearsal-without-the-receipt)

<!-- page -->

## 24. Can you give me my point again?

I have an entry from the table on the first page. You may look at it once. Tomorrow I shall tell you which column it came from and the first coordinate at 13. If I had $O$ I shall say so. You may leave yourself **one mark on the step number**. Decide how to mark all ten steps before you know which column I shall use.

I keep my copy. I may check your answer. I cannot give you any help.

~~~text
step       0   1   2   3   4   5   6   7   8   9
left       O   6   4   3   8   7   8   3   4   6
right      5   5   9  12   0   1   1   0  12   9
~~~

Try odd and even. This works beautifully on the right. On the left you would still have to ask me whether the second coordinate above 6 was 8 or 12. Try leaving the remainder after division by five, at considerably greater expense. Now the left works. On the right both $(12,12)$ and $(12,2)$ send 3.

**Take a pencil.** Start with step zero. Draw a line to the other entry with the same first coordinate in the right column. Change columns at each turn and stop when you cannot go on.

![Above each link is the reading which joins the two steps.](again-path.svg){width=96%}

You have used every ambiguity in both columns. Put the letters $a$ through $j$ on the steps in **numerical** order. Use 0 and 1 for your marks. The ends of each line must add to one.[^again_path]

$$
\begin{gathered}
\forall a,b,c,d,e,f,g,h,i,j\in\mathbb Z,\\
(a+b=1\land b+j=1\land j+c=1\land c+i=1\land i+d=1\\
\land d+h=1\land h+e=1\land e+g=1\land g+f=1)\\
\Rightarrow (b=1-a\land c=b\land d=b\land e=b\land f=b\\
\land g=a\land h=a\land i=a\land j=a)
\end{gathered}
$$

Mark steps one through five. Your only freedom is which end of the pencil to use for yes.

[^again_path]: If adjacent marks on $0,1,9,2,8,3,7,4,6,5$ sum to one, rows one through five carry the complement of row zero and all the rest carry its mark. [Proof](https://github.com/Protonk/Dovetail/blob/main/Dovetail/Connections.md#again_path) · [Other End p.49](https://github.com/Protonk/Dovetail/blob/main/paper/start-at-the-other-end.md#36-could-you-do-it-again) · [How Deep? p.64](https://github.com/Protonk/Dovetail/blob/main/paper/how-deep.md#may-i-charge-for-looking-at-forty-four) · [String p.33](https://github.com/Protonk/Dovetail/blob/main/paper/lift-the-string.md#18-can-you-put-the-pin-back)

<!-- page -->

## Which day did you lose it?

Write a step above five as a negative number by subtracting ten. The ten names now run from $-4$ through 5. Call the left column zero and the right column one.

Two different names $j,k$ give the same first coordinate in column $t$ precisely when $j+k=t$. Check this directly on the two rows of figures. Equivalently I could tell you $|2j-t|$. The two instruments give the same partition of the ten names, though the numbers on their dials differ.

The mark you left tells you whether $j$ is positive. If both names are positive their sum is at least two. If neither is positive the only way to reach zero is for both to be zero.[^again_side]

$$
\begin{gathered}
\forall j,k,t\in\mathbb Z,\quad
((t=0\lor t=1)\land(j=k\lor j+k=t)\\
\land (1\le j\iff1\le k))\Rightarrow j=k
\end{gathered}
$$

Now I make a little sale of the contents of your drawer. Each day a different clerk takes over. He knows the column, the table and the terms of the sale. Here is everything else he may see. Count the steps he can guarantee in each column.

| Day | In the drawer | Left | Right |
|---|---|---:|---:|
| 0 | Step | 10 | 10 |
| 1 | First coordinate and mark | 10 | 10 |
| 2 | First coordinate | 2 | 0 |
| 3 and later | Nothing | 0 | 0 |

Day one is the last day I can bring **any** entry and be sure you can give it back. Suppose I privately wrote down $O$. I can say day two. So can the owner of $(7,3)$. Every other owner has a rival on day two. No sale can separate the rivals again.

I asked for my entry at 13. I should have had to pay for rather more to get back the rational point I used to write it down.

[^again_side]: For integers $j,k$ and $t=0$ or $1$, equality of $|2j-t|$ and $|2k-t|$ together with agreement on positivity forces $j=k$. [Proof](https://github.com/Protonk/Dovetail/blob/main/Dovetail/Connections.md#again_side) · [Other End p.50](https://github.com/Protonk/Dovetail/blob/main/paper/start-at-the-other-end.md#how-much-of-the-middle-do-you-need) · [How Deep? p.62](https://github.com/Protonk/Dovetail/blob/main/paper/how-deep.md#43-can-you-send-me-my-colour-again) · [String p.34](https://github.com/Protonk/Dovetail/blob/main/paper/lift-the-string.md#six-strips-from-the-station)

<!-- page -->

## He has given it back six times

Put the ten steps in a hat. Draw once, fairly, in a fixed column. Send the clerk what the sale allows. He writes the possible steps on fresh tickets and draws one fairly. Give him fresh independent tickets at every return.

What chance has my step? If the drawer admits $h$ steps, the chance of getting that drawer is $h/10$. Each step in it then has chance $1/h$. The clerk sends every step with probability $1/10$ every day, even after the last sale.

**Now put the two slips side by side.** A drawer with $h$ steps contributes $(h/10)(1/h)=1/10$ to the chance of a match. Count drawers.

| Day | Left | Right |
|---|---:|---:|
| 1 | $10/10$ | $10/10$ |
| 2 | $6/10$ | $5/10$ |
| 3 | $1/10$ | $1/10$ |

No clerk using just that information and independent coins can do better. Fix the coins. For each drawer his one reply is right on at most one of its steps. Now average over the coins. Drawing from the drawer attains the bound and preserves the old distribution as well.

On day two let $s$ be the fraction of steps the clerk could guarantee and $p$ his chance of a match with our fresh tickets. Every drawer holds one or two steps.[^again_matches]

$$
\forall s,p\in\mathbb R,\quad 2p=2s+1-s\Rightarrow s=2p-1
$$

So six in ten means only **two** guaranteed steps. Five in ten means none.

Can I tell which clerk I had? One wrong reply rules out faithful repetition on that visit. Six right replies are possible even on six visits after the last sale. They cost a chance of one in a million there. They do not settle what the clerk could have done for my neighbour.

**Try to catch me with a better test.** Give one clerk my original step, the other an empty drawer. Tell both to use the same rule, a fresh draw from all ten at each visit. With either clerk the chance of any particular list of $r$ returns beside my original is $10^{-r}$. You may choose when to stop by looking at the list. I can deal the very same fresh tickets to both clerks. You will stop on the same visit.

One clerk could have handed me my step on demand. The other could not. Have I offered to test the rule they used or the contents of their drawers?

[^again_matches]: With singleton mass $s$ and all other cells of size two, a uniform redraw in the cell has match rate $p=s+(1-s)/2$, so $s=2p-1$. [Proof](https://github.com/Protonk/Dovetail/blob/main/Dovetail/Connections.md#again_matches) · [Other End p.49](https://github.com/Protonk/Dovetail/blob/main/paper/start-at-the-other-end.md#36-could-you-do-it-again) · [How Deep? p.64](https://github.com/Protonk/Dovetail/blob/main/paper/how-deep.md#may-i-charge-for-looking-at-forty-four) · [String p.34](https://github.com/Protonk/Dovetail/blob/main/paper/lift-the-string.md#six-strips-from-the-station)

<!-- page -->

## Would two visits settle it?

Let me offer you two counts that really would settle something. Choose a day and column in advance by any lottery independent of the original uniform step. Keep the same drawer for both returns. Give the clerk two independent draws from it.

I supply the **exact** fraction $p$ of trials in which the first return matches the original and the fraction $q$ in which both do. You can have these by running through all the tickets with their proper weights if my lottery has rational weights.

Can you tell how often the original was forced?

The only drawer sizes are one, two and ten. Give them probabilities $a,b,c$, measured by the chance of landing in them. The chance of one match in a drawer of size $h$ is $x=1/h$. The chance of both is $x^2$. Write down a polynomial which is zero at a half and a tenth and one at one.

I get $(2x-1)(10x-1)/9$. Average it.[^again_twice]

$$
\begin{gathered}
\forall a,b,c,p,q\in\mathbb R,\quad
(a+b+c=1\land 10p=10a+5b+c\\
\land100q=100a+25b+c)\Rightarrow 9a=20q-12p+1
\end{gathered}
$$

**A wrong answer worth trying.** Keep just the parity of the step. Each drawer has five entries. The calculation would say the fraction forced was $-1/15$. That is what it cost me to forget to tell you which sales were allowed.

There is a second way to go wrong. I can hand you two actual slips on which the clerk has matched me twice. If you put $p=q=1$ you will certify a certainty I never bought. Ask instead to see the two names still possible in his drawer. A single such pair can do what another hundred good replies cannot.

[^again_twice]: For masses $a,b,c$ on sizes one, two and ten summing to one, set $p=a+b/2+c/10$ and $q=a+b/4+c/100$. Then $9a=20q-12p+1$. [Proof](https://github.com/Protonk/Dovetail/blob/main/Dovetail/Connections.md#again_twice) · [Other End p.49](https://github.com/Protonk/Dovetail/blob/main/paper/start-at-the-other-end.md#36-could-you-do-it-again) · [How Deep? p.65](https://github.com/Protonk/Dovetail/blob/main/paper/how-deep.md#one-account-for-the-two-evenings) · [String p.36](https://github.com/Protonk/Dovetail/blob/main/paper/lift-the-string.md#who-kept-the-fourth-slip)

<!-- page -->

## 25. Which twenty-four?

I have two clerks who agree on the fraction of the customers they have served. Ask them again tomorrow. They will agree tomorrow too. I should like the names of the people who have a complaint.

Give each customer a starting point $x$ on a circle of circumference one. On visit $j+1$ she puts her finger at $\{x+jz\}$, the fractional part, starting with $j=0$. One clerk serves her at the first reading in $[1-e,1)$. His colleague insists on $(1-e,1)$. Use ordinary length for the fraction served by a given day. The only possible disputes are at translates of a single end. A finite list of points costs nothing by this account.

Take $9/31<z<7/24$, $e=7z-2$ and $d=7-24z$. Then $0<d<e<1$. I can already put a name on anybody who might complain. On the disputed visit $j+1$ we have $x=-(j+7)z$ modulo one. There are infinitely many slips to examine if the desk never shuts.

Can you stop after twenty-four?

Give me a signed number $h$ of steps and a whole number $l$ of turns. I shall write the pair on two counters, one worth $(7,2)$ and the other $(24,7)$. I need no change. The determinant is $49-48$.[^seam_basis]

$$
\begin{gathered}
\forall a,b,p,r,h,l\in\mathbb Z,\quad ar-bp=1\Rightarrow\\
(a(rh-bl)+b(al-ph)=h\land p(rh-bl)+r(al-ph)=l)
\end{gathered}
$$

Keep the signs. A step back may be the next thing you want.

[^seam_basis]: If $ar-bp=1$, every integral pair $(h,l)$ is $u(a,p)+v(b,r)$ for integers $u,v$. [Proof](https://github.com/Protonk/Dovetail/blob/main/Dovetail/Connections.md#seam_basis) · [Other End p.54](https://github.com/Protonk/Dovetail/blob/main/paper/start-at-the-other-end.md#keep-the-little-interval-still) · [How Deep? p.66](https://github.com/Protonk/Dovetail/blob/main/paper/how-deep.md#44-how-many-floors-shall-i-order) · [String p.37](https://github.com/Protonk/Dovetail/blob/main/paper/lift-the-string.md#19-will-you-take-it-taut)

<!-- page -->

## The slip already in the drawer

Suppose the first clerk serves me on the edge on visit $j+1$. If $j\ge24$, look back twenty-four places. My reading was $1-e+d$, well inside. Both clerks had already served me. Cross out my complaint.

This leaves the names $x=-iz$ modulo one for $7\le i<31$. I owe you the converse. Perhaps I have left some more old slips in the drawer.

Count from the instant $i$ when the finger is at zero. For any visit with index $j$ write $h=j-i$. A reading in the left-closed strip means $-e\le hz-l<0$ for some whole number of turns $l$, signed as before. Let $u,v$ count the two sorts of counter. Then $h=7u+24v$ and $hz-l=ue-vd$.

$$
\begin{gathered}
\forall u,v\in\mathbb Z,\quad(-31<7u+24v\land7u+24v<24)\Rightarrow\\
((u<0\Rightarrow0\le v)\land(0\le u\Rightarrow v\le0))
\end{gathered}
$$

With $u$ negative I must pay at least $e$ going backwards. I can afford exactly one counter backwards and none of the other sort. With $u$ nonnegative I cannot get below zero. Indeed in the slightly larger window $-e\le hz-l<d$ the only additional possibility is to take neither counter.[^seam_lattice]

So long as $-31<h<24$ I can get service only at $h=-7$, and there only from the first clerk. What happens when the upper inequality gives way?

[^seam_lattice]: For $ar-bp=1$, positive denominators and $0<d=r-bz<e=az-p<1$, the only integer pairs with $-a-b<h<b$ and $-e\le hz-l<d$ are $(-a,-p)$ and $(0,0)$. [Proof](https://github.com/Protonk/Dovetail/blob/main/Dovetail/Connections.md#seam_lattice) · [Other End p.55](https://github.com/Protonk/Dovetail/blob/main/paper/start-at-the-other-end.md#start-with-the-dry-part) · [How Deep? p.67](https://github.com/Protonk/Dovetail/blob/main/paper/how-deep.md#take-the-top-floor-off) · [String p.38](https://github.com/Protonk/Dovetail/blob/main/paper/lift-the-string.md#would-a-lift-help)

<!-- page -->

## The two dates on each complaint

At $h=24$ the residual is $-d$. Both clerks will serve me. Since $7\le i<31$, the search from my first appearance at $h=-i$ has left nothing out. My receipts are dated $i-6$ and $i+25$. We count the initial placement.

![Read down a column for one name. The upper row starts at one. The lower starts at thirty-two.](seam-dates.svg){width=96%}

The first dates are different from column to column. That proves that the twenty-four names really do name twenty-four different people, even if you have given me a rational step.

I hand you just the two answers to “Have I been served yet?” after $n$ visits. For one of our names, how long can those two answers tell you which clerk you met?[^seam_difference]

$$
\begin{gathered}
\forall i,n\in\mathbb Z,\quad(7\le i\land i<31)\Rightarrow\\
(1\le i-6\land i+25\le55\land\\
(i-6\le n\land n<i+25\iff i-7<n\land n\le i+24))
\end{gathered}
$$

There are thirty-one evenings on which I can make the identification. If you call again after the second date, both answers will be yes. Ask for my first receipt and I can still tell you.

Keep taking readings after service and the clerks can disagree on a later reading even for a customer with no complaint about her first date.

[^seam_difference]: Under these strip hypotheses, through $n$ observations the two verdicts differ exactly at starts $-iz$ modulo one with $a\le i<a+b$ and $i-a<n\le i+b$. [Proof](https://github.com/Protonk/Dovetail/blob/main/Dovetail/Connections.md#seam_difference) · [Other End p.56](https://github.com/Protonk/Dovetail/blob/main/paper/start-at-the-other-end.md#what-comes-with-the-measurement) · [How Deep? p.68](https://github.com/Protonk/Dovetail/blob/main/paper/how-deep.md#buy-them-one-at-a-time) · [String p.39](https://github.com/Protonk/Dovetail/blob/main/paper/lift-the-string.md#a-receipt-for-a-single-pin)

<!-- page -->

## Did Eve ever join the queue?

In *Landfall*, There and Back Again, §12, Eve makes reports as the scale halves. Borrow the return step $z=2-1/\log_2(3/2)$. The inequalities $3^{53}>2^{84}$ and $3^{41}<2^{65}$ put it between $9/31$ and $7/24$. The step is irrational. A rational logarithm would give an equality of positive powers of three and two.

Let Eve start at $\{kz\}$ with $k$ a positive integer. I have just drawn up a list of customers for whom her two clerks will give different dates. **She cannot get on it.** Even an isolated disputed reading would make $(k+j+7)z$ an integer.[^seam_forward]

Try $k=25$. Since $3^{94}<2^{149}$ we have $z<16/55$. Put $t=16-55z$. Then $0<t<d$ by $31z>9$. Eve is $t$ short of our last name $-30z$. Both clerks serve her on visit 31. Indeed at index 30 she reads $1-t$. At an earlier index $j$, a hit would put $(j-30)z-l$ in $[-e+t,t)$ for some integer $l$. Neither pair on page 125 will do.

Now make a very good imitation of the step. Take $z=16/55$. We still have $e=2/55$ and $d=1/55$. All twenty-four pairs of dates stand. Can Eve get the last pair?

$$
\begin{gathered}
\forall k\in\mathbb Z,\quad(1\le k\land k\le55)\Rightarrow\\
(55\mid16(k+30)\iff k=25)
\end{gathered}
$$

At the very same twenty-five forward steps she is now at the name we wrote as thirty steps back. Give her the two slips dated 24 and 55.

If I tell you that every start is allowed I can use the same drawer for the two experiments. If I tell you that this woman came here by walking forward, keep the instructions for getting here with her name.

[^seam_forward]: For an irrational step and the stated strip, the two tests agree at every visit from every positive forward multiple of the step. [Proof](https://github.com/Protonk/Dovetail/blob/main/Dovetail/Connections.md#seam_forward) · [Other End p.53](https://github.com/Protonk/Dovetail/blob/main/paper/start-at-the-other-end.md#37-how-much-of-the-tower-got-wet) · [How Deep? p.69](https://github.com/Protonk/Dovetail/blob/main/paper/how-deep.md#the-floor-on-which-you-got-the-bill) · [String p.40](https://github.com/Protonk/Dovetail/blob/main/paper/lift-the-string.md#lay-the-string-along-the-gap)

<!-- page -->

## 26. How soon could you have told me ten?

On p.98 we kept both nine and ten at 5. I had given you thirty-seven lines and the traces at 13, 17 and 19. Here are three balances for the nine.

| Test | $-6$ | $+32$ | $-26$ |
|---|---:|---:|---:|
| B can still pay | 73123755503 | 55788433282 | 6396526521 |

Each line stands for a pair of zeros. Write $\theta=t/20$ at the positive one. Drop the factor $1\pm\cos(j\theta)$ from the weight on p.98 and call what remains $W$. Count the pair with mass $2W(t)$. Keep the assumptions there, including GRH for each curve being tried.

The total mass comes from the conductor alone. The Fourier support ends at $2/3<\log 2$. Subtract one lower mass for each of the 37 pairs, **at the actual angle of the pair**. I still have mass at least 224959978394 in units of $10^{-12}$. I never needed to know the angle to do this subtraction.

Put back the corresponding factor. The old debit on each line was rounded down even against this lower mass times the factor. Each balance therefore bounds the remaining integral from above. At $z=\exp(i\theta)$ twice the sum of the three factors less three is $|1-z^6+z^{32}|^2$. Add over what remains. Write $a,b,c$ for the balances and $l$ for the lower mass left.[^exact_nine]

$$
\begin{gathered}
\forall a,b,c,l\in\mathbb Z,\quad \\
(a=73123755503 \land b=55788433282\\
\land c=6396526521 \land l=224959978394)\\
\Rightarrow 3l-2(a+b+c)=404262504570
\end{gathered}
$$

B must pay $3l\le2(a+b+c)$. The clerk records what is left after paying, $2(a+b+c)-3l=-404262504570$. The positive number above is the shortfall. Cross out nine. The answer is ten, a line before 38.

**When could you have recovered all eight?** Use all 4,704 choices $|1\pm z^j\pm z^k|^2$, $1\le j<k\le49$. Together with the first tests they leave A alone at 33. Put back the three covers at 13, 17 and 19. It takes 112 lines. In each trial the [account](https://github.com/Protonk/Dovetail/blob/main/reports/zero-editor/joint.md) keeps a second row through the preceding line.

[^exact_nine]: With balances $a,b,c$ on B, the shortfall from $3l$ is exactly 404262504570 in the stated units. [Proof](https://github.com/Protonk/Dovetail/blob/main/Dovetail/Connections.md#exact_nine) · [Other End p.57](https://github.com/Protonk/Dovetail/blob/main/paper/start-at-the-other-end.md#38-can-the-unmeasured-part-do-that) · [How Deep? p.70](https://github.com/Protonk/Dovetail/blob/main/paper/how-deep.md#45-would-you-have-had-to-leave-a-message) · [String p.41](https://github.com/Protonk/Dovetail/blob/main/paper/lift-the-string.md#20-how-much-calculation-does-the-string-need)

<!-- page -->

## How many of the eight did you need?

There are fifty places from 0 to 49. Write any real numbers $h_i$ in them and charge the square of the length of $\sum h_i z^i$. The products use only differences of place numbers. We already have every cosine we need.

Read the intervals of §18 in file order. The [nine lists of integers](https://github.com/Protonk/Dovetail/blob/main/experiments/zero_square_reader.py) were found after the event. Hand them to the reader in advance. Here are the numbers of rows after the old tests and then after each extra square. Each debit is good throughout its open interval.

| Traces given | Lines | Old | Successive row counts |
|---|---:|---:|---|
| 13, 17, 19 | 14 | 18018 | 12043, 3293, 830, 1 |
| None | 44 | 124 | 79, 59, 57, 25, 1 |

Either way we recover $(-1,-3,-4,-5,-6,-6,-6,-8)$. At 7, for instance, we get thirteen.

**Could you improve the lists?** At 13 lines try $(1,-3,-4,-4,-5,-6,-6,-8)$. At 43 change just the last entry of the true row to $-7$. Put each observed pair at its midpoint at full weight. Write $r_j$ for the remaining cosine totals, including mass $r_0$. Every proposed square has balance $\sum_{i,k}h_i h_k r_{|i-k|}$.

The [interval check](https://github.com/Protonk/Dovetail/blob/main/reports/zero-editor/joint.md) takes the midpoint matrix and subtracts the sum of the entry radii in each row from its diagonal. For an error $e$ of size at most $d$, use this on opposite entries.[^exact_pair]

$$
\begin{gathered}
\forall d,e,x,y\in\mathbb R,\quad \\
(-d\le e \land e\le d)\\
\Rightarrow -d(x^2+y^2)\le 2exy
\end{gathered}
$$

All fifty pivots are positive on both rivals. Earlier prefixes add back squares. Even letting you choose the coefficients after seeing the file will not exclude these rivals by positivity. This dates recovery of the whole row by this method. It leaves open whether either rival comes from a curve.

[^exact_pair]: Opposite matrix errors of size at most $d$ cost at most $d(x^2+y^2)$ on coordinates $x,y$. [Proof](https://github.com/Protonk/Dovetail/blob/main/Dovetail/Connections.md#exact_pair) · [Other End p.58](https://github.com/Protonk/Dovetail/blob/main/paper/start-at-the-other-end.md#charge-the-square-before-rounding) · [How Deep? p.71](https://github.com/Protonk/Dovetail/blob/main/paper/how-deep.md#may-i-have-the-equation-back) · [String p.42](https://github.com/Protonk/Dovetail/blob/main/paper/lift-the-string.md#the-fifth-appointment)

<!-- page -->

## How much of the winning place do I need?

Keep just the scoring rule on p.113. Withdraw the degree limit, samples and coefficient file. On each sale allow one of three sheets. The maker must use $1-t^2$, $1/(1+25t^2)$ or $1-t^4$. Give me just $u=2j^2/m$ for a winning place. Write $j=m$ for the extra probe cut. The maker may choose any tie. On each sale I must return the destination, one for the first two sheets and three for the last.

At $m=4$ both powers give $j=2$. At $m=5$ their answers are $2/5$ and $18/5$. Five is the first day from which a single current reading always suffices. A sale at three also works. I have promised you no diary of earlier sales.

| Every sale from five on | Lowest $u$ | Highest $u$ |
|---|---:|---:|
| One | $0$ | $8/7$ |
| Three | $2$ | $18/5$ |

Try $m=5,7,9$ for the four ends. For $5\le m<100$ these are [finite comparisons of all the charges](https://github.com/Protonk/Dovetail/blob/main/reports/exact-cuts/README.md). Here is what we need from the calculation beyond that range. The magnitudes of the ordinary charges decrease strictly on entering $2j^2\ge cm+2B$ and rise strictly up to $2j^2\le cm-2C$. The two shortened gaps lose. Use $(c,B,C)=(1,2,0),(1,2,25),(3,4,1)$ respectively.

Thus $2j^2<cm+2B$ and $2(j+1)^2>cm-2C$. At $m\ge100$ the upper ends follow at once. On the fourth power $j^2\le m$ would give $2(j+1)^2\le 2m+4\sqrt m+2<3m-2$.

**Rub out the date.** Allow an error $e$ on either reading. If the same slip $x$ could fit both, I would have this bill.[^exact_gap]

$$
\begin{gathered}
\forall u,v,x,e\in\mathbb R,\quad \\
(7u\le 8 \land 2\le v \land x-u\le e \land v-x\le e)\\
\Rightarrow 3\le7e
\end{gathered}
$$

At $e=3/7$ send $11/7$ for $m=7$ on the square and $m=9$ on the fourth power. A smaller error leaves the destination certain. No twelfth was required.

[^exact_gap]: Readings at most $8/7$ and at least $2$ can share a report of error at most $e$ only if $7e\ge3$. [Proof](https://github.com/Protonk/Dovetail/blob/main/Dovetail/Connections.md#exact_gap) · [Other End p.60](https://github.com/Protonk/Dovetail/blob/main/paper/start-at-the-other-end.md#a-drawing-with-a-price-for-every-ray) · [How Deep? p.74](https://github.com/Protonk/Dovetail/blob/main/paper/how-deep.md#how-much-room-is-there-for-a-tie) · [String p.42](https://github.com/Protonk/Dovetail/blob/main/paper/lift-the-string.md#the-fifth-appointment)

<!-- page -->

## Two visits without drawing lots

Go back to the ten steps on p.121. On day two in the right column every drawer contains two names. The clerk is to give me my step back. He gets two numbered tickets, one for each side of the drawer. I try **every step with both tickets**. On a given ticket he must return the corresponding side.

I count two copies of each name. There are twenty trials. How much can I learn if I have already destroyed the pairings between names and returns?

Write one on the smaller name in each drawer and two on the larger. The clerk always stays in the drawer, so a wrong number means precisely a wrong name. Before destroying the pairings let a second counter take each trial once for an original one and twice for an original two. The clerk sees neither the counter nor the original number.

| Count of ones and twos | Originals | Returns |
|---|---:|---:|
| Once each | $10,10$ | $10,10$ |
| With copies | $10,20$ | $15,15$ |

Put $a$ for the number of changes from one to two and $b$ for changes back. The excess of returned ones was $s=b-a$ on the first account and $t=2b-a$ on the second.[^exact_errors]

$$
\forall a,b,s,t\in\mathbb Z,\quad (s=b-a \land t=2b-a)\Rightarrow a+b=2t-3s
$$

The ten wrong returns are recoverable from those two excesses. If the **reply** settles the number of copies of the whole trial instead, $t=b-2a$ and $3s-2t$ still counts the mistakes. But copy each original by its own number and each reply by its own number. Both columns now read $10,20$. We lost the pairing before we used it.

**Could two visits ever tell me whether I was forced?** Give the clerk another rule. Arrange every compatible name once in a circle. Read two neighbours, going round again if necessary. They agree precisely in a drawer of size one. No lottery is needed and even the drawer of five on p.123 causes no trouble.

I had to be sure of the list and of the move. Put a second copy of my name beside the first and I can bring back the same two slips from a drawer of ten.

[^exact_errors]: For $a$ changes up and $b$ down the two excesses of ones recover the error count as $2t-3s$. [Proof](https://github.com/Protonk/Dovetail/blob/main/Dovetail/Connections.md#exact_errors) · [Other End p.59](https://github.com/Protonk/Dovetail/blob/main/paper/start-at-the-other-end.md#keep-the-totals-and-lose-the-pairings) · [How Deep? p.75](https://github.com/Protonk/Dovetail/blob/main/paper/how-deep.md#47-did-i-need-a-fair-coin) · [String p.43](https://github.com/Protonk/Dovetail/blob/main/paper/lift-the-string.md#the-attendant-hands-back-ten-pins)

<!-- page -->

## Verification and provenance

**Draft of 23 December 2026.** The [Dovetail working files](https://github.com/Protonk/Dovetail) include inputs and corrections. With Python 3.9+ replay the finite arithmetic, descent and interval calculations.

~~~sh
for name in directions cover_primes parents parent_character half_ideal \
            which_descent descent_audit fourteen prescribe
do
    python3 -B "experiments/$name.py"
done
python3 -B experiments/dovetail_check.py notes/euler-more-run.txt
python3 -B experiments/which_ten.py
python3 -B experiments/strip.py
python3 -B experiments/twist_graphs.py
python3 -B experiments/one_pair.py
python3 -B experiments/another.py
./scripts/check.sh
~~~

The last command requires Lean 4.33.1. No private text, external table, network or Git history is needed. For the [six twist intervals](https://github.com/Protonk/Dovetail/blob/main/paper/README.md#checking-the-six-twists) run two further commands. The second requires GMP and a C compiler supporting 128-bit integers.

~~~sh
python3 -B experiments/twist_moments.py --three
python3 -B experiments/one_grid.py
~~~

For the chord picture, run `python3 -B experiments/chords.py` for the exact points and residues. Add `--svg` to draw the real locus. The plot uses separate scales for the two axes. Only the horizontal separations are compared.

**One more prime.** The question came from [the two cuts, Theorem 6](https://github.com/Protonk/underhand/blob/c69eaa2eb7c180082600a93f8e328518caab34f1/paper/one-bit-is-all-you-need-and-you-aint-got-it.md#15-the-two-cuts). Three pieces joined at once always permit a move. To admit a fourth we can need a comparison that the first three never required. See the [fourth piece and the prime searches](https://github.com/Protonk/Dovetail/blob/main/paper/another-inputs.md). [Sol and Opus](https://github.com/Protonk/Dovetail/tree/main/reports/opus-sol-03) returned to the promise at 991 and tried the fixed multiplier at 127.

The scripts replay particular descents and local computations. The rank search using a ratio assumes exact finite Selmer orders at any fixed depth. We have no general implementation of that operation here.

To try a Lean operation in a file of your own, build the library with `lake build Dovetail`. For example the clock with twelve positions on p.43 can be run directly.

~~~lean
import Dovetail.LocalCosets
open Dovetail.LocalCosets

#eval (replies 2 (0 : Fin 12) (List.finRange 12)).eraseDups
#eval (replies 3 (0 : Fin 12) (List.finRange 12)).eraseDups
~~~

Run `lake env lean Clock.lean` from the repository root. Change both occurrences of 12 in each line to 8. Which reply have we lost? Compare the sets even when the two lists print in different orders.

<!-- page -->

## Which arguments did we use?

**Two calculations.** The [returning reader](https://github.com/Protonk/Dovetail/tree/main/reports/which-ten) supplied the opening, multipliers, Jacobi identity, equal-order comparison and first program after reading `714eb78`. It reconstructs forty rows by subgroup growth and primary projection in transformed coordinates. Our [second program](https://github.com/Protonk/Dovetail/blob/main/experiments/which_ten.py) checks the original equation, resultants, isolated moves and local additions, regenerating points with the earlier twist constructor. For $k$ binary columns stack the point rows above $2I_k$. The gcd of the maximal minors is the image index by Smith normal form.

For the Jacobi checks put $s=m^2$ and $A=ks+1$. Clearing by $(2s)^2$ gives $2(5A^2+113As-5238s^2)$. The second check uses $s^2$ and inverts 2 instead. Neither needs a factorization of $J$.

**Descent.** [Fable](https://github.com/Protonk/Dovetail/tree/main/reports/fable-02) asked us to finish the descent. [The earlier calculation](https://github.com/manolosake/open-math-agents/blob/f53463daf511392325c5a84f3338bfde8f5be1cc/research/bsd/ArithmeticAndPadic234446.lean#L34-L47) uses 44 relations on 46 prime ideals. Our [first proof](https://github.com/Protonk/Dovetail/blob/main/reports/fable-02/audit-run.txt) uses 38 linear witnesses and induction. [Sol and Opus](https://github.com/Protonk/Dovetail/tree/main/reports/opus-sol-02) tested the shorter proof. One check avoids naming roots and another lists every root. [Fable's return](https://github.com/Protonk/Dovetail/tree/main/reports/fable-03) led to the square test.

**Antecedents.** The [Mordell–Weil sieve, Bruin–Stoll §3.2](https://arxiv.org/pdf/0906.1934#page=8) treats common inverse images of finite restrictions. The same equation appears in [Cremona's slide 28](https://johncremona.github.io/papers/bsd50.pdf#page=133) as 234446b1 and in [the current LMFDB record](https://www.lmfdb.org/EllipticCurve/Q/234446/a/1) as 234446.a1. [Submission 140030](https://github.com/lefttosolve2/open-math-agents/pull/140030) uses the same four primes with a different root at 17. [Submission 159036](https://github.com/lefttosolve2/open-math-agents/pull/159036) classifies zeros of an even series with explicit coefficient hypotheses. See [the comparison](https://github.com/Protonk/Dovetail/blob/main/notes/which-ten-sources.md) for overlap. We make no claim of priority.

**The two covers.** [Fable](https://github.com/Protonk/Dovetail/tree/main/reports/fable-05) suggested the comparison of rulings and residual points. See the [local calculations](https://github.com/Protonk/Dovetail/tree/main/reports/cancellation) and [tangent checks](https://github.com/Protonk/Dovetail/tree/main/reports/keep47).

**Back to 13.** A [ChatGPT reader's note and program](https://github.com/Protonk/Dovetail/tree/main/reports/back-to-13) suggested the twelve primes, the request, the counts, the comparison with 1281 and the formula dating the last change. The [further calculations](https://github.com/Protonk/Dovetail/blob/main/reports/sol-13/README.md) include the branches, a missing bit and the request at 113. Replay [the two exchanges](https://github.com/Protonk/Dovetail/tree/main/reports/return) with the references fixed.

**Two searches.** The primary finiteness certificate, including its version using projected images, appears in [Claude, operated by Juan Ospina, §§4–5](https://rstation.ai/problems/birch_swinnerton_dyer/papers/3), v1, 5 December 2026, an unreviewed AI manuscript. We gave the argument at 2 from the Kummer sequence. Our four readings implement the comparison on the family of §10. The comparison of complete records uses different data.

**Lean.** For the placement of reusable declarations compare [Meng Tong's guide, p.15](https://hexagonmath.org/pdf/2612.01664v1#page=15). Each import in the argument links to a source file. The [clients](https://github.com/Protonk/Dovetail/tree/main/clients/Client) apply the operations to new inputs. The equivalence in §9 assumes attainment of both numbers. We check polynomial identities for chords, finite observations and the stated conditional implications in Lean. The curve descents, reciprocity, pairings and analytic bounds remain mathematical inputs. We did not build the external submissions.
