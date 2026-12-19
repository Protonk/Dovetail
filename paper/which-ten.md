# Which Ten?

*Simultaneous reduction of rational points on an elliptic curve and its quadratic twists*

At 5 and 11 I want the point at infinity. At 13 I want $(5,10)$. At 17 may I have $(7,7)$? What if I ask for $(8,2)$ instead?

All four replies must belong to **one rational point** of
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

Start at $-5P_1-10P_3$. Its record is $(O,O,O,(7,7))$. Add $2R$. Only the reply at 13 changes. Keep going. The tenth step takes you back to $O$ at 13.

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

## 1. One sign at each prime

Use $X=4x$, $Y=8y+4x$. Then
$$
Y^2=h(X),\qquad h(X)=X^3-3X^2-1264X+18496.
$$
At each prime in $I=\{5,11,13,17\}$ select the indicated root $r$ of $h$ modulo $p$. Write $\chi_p$ for the quadratic character. Define
$$
s_p(O)=1,\qquad
s_p(x,y)=\begin{cases}
\chi_p(X-r)&\quad X\ne r,\\
\chi_p(h'(r))&\quad X=r.
\end{cases}
$$

| $p$ | Group order | $r$ | Signs on $P_1,P_2,P_3,P_4$ | Kernel size |
|---:|---:|---:|:---:|---:|
| 5 | 10 | 1 | $+--+$ | 5 |
| 11 | 18 | 10 | $++--$ | 9 |
| 13 | 20 | 2 | $++-+$ | 10 |
| 17 | 24 | 12 | $+---$ | 12 |

These characters are homomorphisms. See [Cremona, §§2.1–2.2](https://johncremona.github.io/papers/filter.pdf#page=3), or check all pairs using the addition law. At the first three primes the kernel is the subgroup of doubles. At 17 there are four classes modulo doubles. Call the classes of $P_1,P_2$ respectively $A,B$. The character reads the coefficient of $B$. Indeed $4\cdot7-12=16$ is a square modulo 17 while $4\cdot8-12=3\bmod17$ is a nonsquare. Both points are non-doubles.

At 13 the opening request has $X=7$ and $X-r=5$, a nonsquare. With $O$ twice we therefore need a minus sign at 17. The following theorem makes that necessary and sufficient.

**Theorem 1.** A record $(Q_p)_{p\in I}$ in the product of the four reduced groups is attained by one rational point of $E$ if and only if
$$
\prod_{p\in I}s_p(Q_p)=1.
$$
Exactly 43,200 of the 86,400 records occur. Every assignment at any three sites occurs and admits half the remaining group as completions.

**Theorem 2.** For any finite set of inspected primes and any of the forty records $(O,O,Q_{13},Q_{17})$ with $Q_{17}=(7,7)$ or $(8,2)$, there is a quadratic twist locally isomorphic to $E$ at every inspected prime, with identical reduced equations there, and a rational point realizing the record. For the construction in §5 the product of its four signs equals
$$
\left(\frac{(5u^2+113u-5238)/2}{J}\right)_{\mathrm{Jacobi}},
\qquad h(u)=J(c/m^3)^2 .
$$
Here $J$ is a positive odd integer coprime to all inspected primes and to $2m$. A negative product forces a negative local factor at a newly bad prime outside the inspected set.

<!-- page -->

## 2. A restriction on every rational point

The cubic and the valuation argument come from [manolosake, ArithmeticAndPadic234446.lean, lines 12–33](https://github.com/manolosake/open-math-agents/blob/f53463daf511392325c5a84f3338bfde8f5be1cc/research/bsd/ArithmeticAndPadic234446.lean#L12-L33). We give the details because the valuation at 2 and the choice of place at 17 matter.

On the original equation $\Delta=4\cdot117223$ and $c_4=3801$ is a unit at both bad primes. The model is minimal with multiplicative reduction at each, so the conductor is $N=234446$.

Let $K=\mathbb Q(t)$ with $g(t)=0$, where
$$
g(T)=T^3-T^2-64T+170,\qquad b=46-6t-t^2 .
$$
The cubic $g$ has no root modulo 3. Substitution gives $h(b)=0$, and $b$ is nonrational by the power basis. The two discriminants are
$$
\operatorname{disc}(g)=4\cdot117223,\qquad
\operatorname{disc}(h)=256\operatorname{disc}(g).
$$
The integer 117223 is prime by trial division. The only possible nontrivial index for $\mathbb Z[t]$ is two. It would give field discriminant $117223\equiv3\bmod4$, impossible for a number field. Thus $\mathcal O_K=\mathbb Z[t]$, and $\mathbb Z[b]$ has index 16.

**Even valuations.** For an affine rational point put $\alpha=X-b$. Its norm $h(X)=Y^2$ is nonzero. Every finite valuation of $\alpha$ is even.

* At a pole the leading term gives $2v_p(Y)=3v_p(X)$. Hence $v_p(X)$ is even. At every place above $p$, subtracting the integral element $b$ preserves the valuation of $X$.
* For integral $X$ at an odd prime, any divisor above $p$ must contain $b-X$. Since $b$ generates the local order, quotienting by $p,b-X$ leaves at most $\mathbb F_p$. Thus there is at most one such place and its residue degree is one, even at 117223.
* At 2, $g(T)\equiv T^2(T-1)$. The two primes have degree one and the residues of $b$ are 0 and 1. Again at most one can divide $\alpha$.

In the last two cases the valuation of the norm is the sum of the ideal valuations weighted by residue degrees. It is even, as required.

**The multiplier.** Take
$$
\beta=1-(2t+16)^2=-255-64t-4t^2
      = (5b^2+113b-5238)/2 .
$$
Its norm is $-5^3\cdot11\cdot13\cdot17$. The roots of $g$ lie in $(-8.7,-8.6),(2,3),(6,7)$ by endpoint signs. Hence $\beta$ is totally negative. Also $\beta\equiv1\bmod4\mathcal O_K$.

<!-- page -->

## 3. Exclusion and attainment

The norm is the resultant of $g$ and the multiplier polynomial. Their common roots give the whole support. A nonzero quadratic with a linear factor has no irreducible quadratic factor. The norm now gives each valuation.

| $p$ | $t\bmod p$ | $b\bmod p$ | $v_{\mathfrak p}(\beta)$ |
|---:|---:|---:|---:|
| 5 | 0 | 1 | 3 |
| 11 | 9 | 10 | 1 |
| 13 | 11 | 2 | 1 |
| 17 | 0 | 12 | 1 |

Apply the product formula $\prod_v(\alpha,\beta)_v=1$ for quadratic Hilbert symbols over $K$ [Shastri, §§5–8, Theorem 4](https://www.bprim.org/sites/default/files/rlmain.pdf#page=7).

* **Real places.** The factors multiply to $+1$ because $\beta$ is totally negative and $\operatorname{N}(\alpha)>0$. Two individual factors are negative for $P_1$.
* **Above 2.** The integral polynomial $z^2-z+(1-\beta)/4$ has unit discriminant $\beta$. It splits at $t=0$ modulo 2 and is irreducible at $t=1$. The quadratic algebra is split or unramified. In the latter case every unit is a norm, and a uniformizer squared is a norm. Even valuation suffices.
* **Odd places.** After removing squares from $\alpha$ we have a unit. Its symbol is trivial against a unit and is its residue character against an element of odd valuation. This follows by adjoining its square root, which gives a split or unramified algebra. The four places in the table remain.

At each of those four places the field is locally $\mathbb Q_p$. At an ordinary affine reduction the factor is $\chi_p(X-r)$. At the root write $h(X)=(X-b)h_1(X)$. The other factor is a unit reducing to $h'(r)$. The square $Y^2$ gives the asserted unit character. At a pole $h(X)/X^3$ and $(X-b)/X$ both reduce to 1, so the unit part of $X-b$ is a square. The rational identity gives four plus signs directly. This proves exclusion.

**Attainment.** The sign table generates all eight even words. The following sums of the $P_i$ are $O$ everywhere except the indicated prime. Each generates its entire local kernel there.

| Prime | Coefficients | Reduction | Order |
|---:|---|---|---:|
| 5 | $(2,2,4,-2)$ | $(0,3)$ | 5 |
| 11 | $(2,6,0,2)$ | $(0,6)$ | 9 |
| 13 | $(0,-6,2,0)$ | $(6,8)$ | 10 |
| 17 | $(5,0,10,0)$ | $(7,3)$ | 12 |

Choose the signs first, then correct the entries separately by these moves. This gives $8\cdot5\cdot9\cdot10\cdot12=43200$ records and proves Theorem 1.

<!-- page -->

## 4. Two groups of order 492

This comparison is exploratory. The returning reader inspected the columns of signs, then chose two fourth primes with cyclic groups of equal order. One column was required to be independent of the first three and the other to be their sum. The trace $a_p=p+1-\#E(\mathbb F_p)$ and the prime labels stay visible. Write a minus sign as 1.

| Prime | Order | $a_p$ | Root | Bits on the same four points |
|---:|---:|---:|---:|:---:|
| 5 | 10 | $-4$ | 1 | 0110 |
| 23 | 30 | $-6$ | 7 | 1011 |
| 167 | 154 | 14 | 34 | 0011 |
| 467 | 492 | $-24$ | 441 | 0100 |
| 487 | 492 | $-4$ | 427 | 1110 |

All five groups are cyclic. This can be checked by exhibiting an element whose multiple by $n/\ell$ is nonzero for each prime $\ell$ dividing the group order $n$. Each sign detects the non-doubles.

**Upper bound at 487.** Replace $\beta$ by $\eta=-28535+960t+484t^2$. Its norm is $-5\cdot23\cdot167\cdot487$. The selected residues of $t$ are respectively $0,2,42,30$. The multiplier is 1 modulo 4. It is negative on the first two isolating intervals by convexity and the endpoints. The norm then forces negativity at the third embedding. The proof of §3 applies verbatim. At 5 only the multiplier has a repeated root modulo 5. Its common factor with $g$ is simple.

**Lower bounds.** The product exponent is $L=189420$. Multiplication by $L/\ell$ isolates the order-$\ell$ directions in the table below. Each entry gives a point whose indicated multiple is nonzero only at the listed site. Write $q$ for the chosen fourth prime.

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

The odd primary parts are full. The last line supplies the kernel of reduction modulo 2 on $C_2^3\times C_4$. The binary columns give image sizes 16 and 8. Hence every triple occurs in either experiment. With 467 all 492 completions occur, giving 22,730,400 records. With 487 there are 246 per triple, giving 11,365,200. All proper projections agree after identifying the cyclic groups.

<!-- page -->

## 5. Preserving a finite list of answers

Enlarge the finite set $S$ of inspected primes by $2,3,5,11,13,17,117223$. We require $O$ at 5 and 11. Let $T$ consist of the primes among 13 and 17 where the target is affine. In the transformed coordinates call it $(U_p,V_p)$. Put
$$
m=8\prod_{p\in S\setminus(\{2\}\cup T)}p,\qquad
c=\prod_{p\in T,\ V_p=0}p,\qquad u=k+1/m^2 .
$$
Only the request $(7,3)$ at 13 gives $c=13$. Otherwise $c=1$.

Choose the least integer $k\ge40$ such that $u\equiv U_p\bmod p$ at each affine target. For the root at 13 also impose $h(u)\equiv13^2\bmod13^3$. Since $h'(2)\equiv10\bmod13$, the unique lift is $873\bmod2197$. The Chinese remainder theorem applies. Now put
$$
F=m^6h(u),\qquad J=F/c^2 .
$$
Then $F$ is a positive integer congruent to 1 modulo $m$. At ordinary targets $F\equiv m^6 V_p^2\bmod p$. At the exceptional target the lift gives $J\equiv m^6\bmod13$. Thus $J$ is a positive integer coprime to every prime in $S$.

Choose $d_0=c+jm$ with the least $j\ge0$ satisfying
$$
d_0m^3 V_p\equiv c\bmod p\quad(V_p\ne0),\qquad
d_0m^3\equiv1\bmod p\quad(V_p=0).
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

**Optional extra condition.** The least-$k$ rule allows the trivial square class. To force a nontrivial twist even for a permitted record, take $z=h(0)\prod_{p\in S}p$. The integer $h(z)/h(0)>1$ is 1 modulo every prime of $S$. At a prime divisor $q$ it supplies a simple root of $h$ outside $S$. In the choice of $k$, also require $u\equiv z\bmod q$ and avoid the unique lift that is a root modulo $q^2$. Then $v_q(J)=1$.

<!-- page -->

## 6. Where did the missing sign go?

Apply reciprocity in $K$ to $\alpha=u-b$ and the **same** multiplier $\beta$. The norm has changed.
$$
\operatorname{N}(\alpha)=h(u)=J(c/m^3)^2 .
$$

It remains positive. At places over 2 the pole has even valuation, so the unramified argument still applies. Outside $J$, the reasoning of §2 again gives even finite valuations. At the four inspected primes $J$ is a local square since $D=d_0^2J$ is one. Thus $h(u)$ is locally a square. On identifying the twist with $E$ the abscissa is $u$. The root, ordinary and pole calculations of §3 give exactly the four requested signs.

**A new factor.** Let $q\mid J$. This is an odd prime outside $S$. Since $m$ is a unit there, $u$ is integral. The same local order argument gives exactly one prime ideal dividing $u-b$ over $q$. Its residue degree is one, $b\equiv u$ there, and the valuation is $v_q(J)$. Now $\beta$ is a unit. By symmetry of the quadratic Hilbert symbol the factor at this place is
$$
\left(\frac{(5u^2+113u-5238)/2}{q}\right)^{v_q(J)} .
$$
All other places over $q$ contribute 1. Multiplication gives Theorem 2, since a sign is its own inverse. Denominators are inverted modulo $J$. For $J=1$ the empty product is 1.

**A square that must come out.** At the root over 13, leaving $13^2$ in the denominator preserves the twisting square class. It makes the Jacobi symbol zero because $5u^2+113u-5238$ vanishes modulo 13. The lift and division in §5 remove exactly that factor. Lifting only modulo $13^2$ is insufficient too. The value $u=1211$ gives $h(u)/169\equiv8\bmod13$, a nonsquare.

**A prime one can see.** In the first experiment take just the seven required primes and the forbidden opening record. Then $m=154734360$, $k=162$, $j=41$. The prime 137 divides $J$ exactly once. There $u\equiv63$, $h(63)\equiv0$, and the multiplier is a nonsquare. The negative factor is already visible at 137.

In general a forbidden record forces at least one negative factor at a prime of odd valuation in $J$. This prime divides the squarefree part of $D$. It was good for $E$ and is bad for the twist. With all primes through 14653 inspected, 137 can no longer play this role. All forty trials still work, twenty with each sign.

<!-- page -->

## 7. What a finite observer can certify

At coordinate $p$ record the reduced equation in the displayed coordinates and the local isomorphism class over $\mathbb Q_p$. Use the discrete topology on these replies and the product topology on the lists. At the four targets reductions use §5's identifications. We can also supply the global sign and the fact of central vanishing.

Let $d$ be the positive squarefree part of $D$. For a forbidden tuple $d>1$ by §6. It is 1 modulo 8 and a square locally at both original bad primes. It is a fundamental discriminant coprime to $2N$, $N=234446$. The [coprime twist formula](https://www.math.mcgill.ca/radziwill/QuadraticTwists.pdf#page=2) gives conductor $Nd^2$ and sign $w(E)\chi_d(-N)=+1$. The point is a non-double at 17. There is no rational 2-torsion since the good fibre at 3 has order seven. A torsion point would have odd order and be a double. Thus the point has infinite order. The [theorem for analytic orders zero and one](https://www.claymath.org/wp-content/uploads/2022/05/birchswin.pdf#page=4) forces central vanishing. The same reasoning applies to permitted rows, including a possible trivial twist.

**A sequence.** Fix one forbidden record. At step $n$ include in $S$ all primes through $n$ and all prime divisors of earlier squarefree parameters. These finite operations terminate, for instance by trial division. Every new parameter is nontrivial and supported away from all the preceding ones. The twists are pairwise distinct, have constant $j$-invariant and disjoint new ramification. Every fixed local reply eventually agrees with $E$. The record occurs on every member of the sequence and fails on the limit.

A deterministic reader restricted to those replies cannot certify the exclusion on $E$ at any finite stop. Include all its queries up to that date in $S$. The twist then reproduces even an adaptive conversation. The argument does not cover a reader given the rational coefficients, a conductor or intervals for $L''$.

**Give back the conductor.** With $N$ fixed, agreement of $a_p$ through 14653 and at 117223 suffices. Modularity gives integral weight-two newforms. Fixing both bad coefficients, [Sturm's bound, Theorem 9.21](https://wstein.org/books/modform/stein-modform.pdf#page=188) is $2\cdot3\cdot117224/(12\cdot4)=14653$. Apply it modulo every prime for equality. [Faltings–Tate](https://math.mit.edu/classes/18.783/2021/LectureSlides24.pdf#page=22) gives isogeny. There is no stable line in $E[\ell]$ by [Mazur, Theorem 4](https://www.math.columbia.edu/~goldfeld/Mazur-Goldfeld1978.pdf#page=3) for $\ell\ge11$, and by the rootless Frobenius polynomials $T^2+3T+3$ modulo 2, 5 and $T^2+4T+5$ modulo 3, 7. A least-degree isogeny to the candidate therefore has degree one, since otherwise it factors through multiplication by a prime dividing its degree. The identification is unique up to sign. Knowing both multiplicative local types and at most two bad primes already fixes $N$. Two coefficients of magnitude one alone supply no such promise.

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

Full image excludes rational 2-torsion, so $\dim V$ equals the rank. In dimension at least three choose three independent functionals and distinct realizing primes. In dimension at most two no three can be independent. This proves the corollary. On our curve the irreducible cubic and nonsquare discriminant verify the hypothesis. Even here, selecting three primes realizing the same functional would miss most triples.

<!-- page -->

## 9. The day the number stopped changing

Alice records the largest number of independent rational points she has certified. Bob records the least index at which he has certified a nonzero Taylor coefficient of the completed $L$-function at its centre. They can keep examining evidence after their two numbers first agree. When may they date the last revision?

Write $a$ for rational rank and $\rho$ for complex order. [The Clay rank conjecture](https://www.claymath.org/wp-content/uploads/2022/05/birchswin.pdf#page=2) asks for $a=\rho$ on every rational elliptic curve. Assuming sound, accumulating searches which attain both true values, this is equivalent to agreement on every input from some date onward. At a meeting at four the evidence gives only $\rho\le4\le a$.

On our example four points and the [ordinary rank inequality at 5 or 7](https://github.com/Protonk/Dovetail/blob/main/notes/charles.md) settle $a=4$. The sign is positive, the central value is zero and the fourth derivative of the completion is nonzero. Thus $\rho=2$ or 4. Our [interval calculation](https://github.com/Protonk/Dovetail/blob/main/notes/strip.md) gives
$$
|L''(E,1)/4|<1.51\cdot10^{-268}.
$$
It still contains zero.

**Remove the rank cap.** Both theorems of this paper survive. The earlier proof from counting the sixteen rational classes modulo doubles loses its upper bound. Alice can no longer rule out a fifth independent point. The analytic alternatives remain. Even without a cap, the four points and the bound $\rho\le4$ would suffice to force equality under the conjectural inequality $\rho\ge a$.

**Remove the complex estimates.** The joint image, the twist construction and the independent rational rank cap survive. Retaining the low-order theorem and the points still gives $\rho\ge2$. The certified fourth coefficient, the small disc and the quantitative bound on the second derivative disappear. The $p$-adic coefficient alone gives Bob no complex upper bound of four.

[Kezuka and Zagier, Conjecture 1](https://people.mpim-bonn.mpg.de/zagier/files/preprints/BSD_Dichotomy.pdf#page=4) propose a nonnegative defect $\rho-a$, the negative of our signed difference. Their [discussion on p.10](https://people.mpim-bonn.mpg.de/zagier/files/preprints/BSD_Dichotomy.pdf#page=10) distinguishes information at individual primes from finiteness of the whole group. We have no proof of their inequality.

On this equation, “$L''(E,1)>0$ forces a missing triple at 5, 11 and 13” is logically equivalent to $L''(E,1)\le0$, since all eight triples occur. The reciprocity argument has no derivative among its inputs. It gives no such implication. Even the negative sign would still mean order two.

We can now certify a genuine exclusion without knowing the rank. What evidence could do the same for a central zero and entitle Bob to date his last revision?

<!-- page -->

## Verification and provenance

**Draft of 19 December 2026.** The [Dovetail working files](https://github.com/Protonk/Dovetail) include the outputs, inputs and corrections. From a plain copy with Python 3.9+ these commands replay the two finite checks and the separate interval calculation.

~~~sh
python3 -B experiments/dovetail_check.py notes/euler-more-run.txt
python3 -B experiments/which_ten.py
python3 -B experiments/strip.py
./scripts/check.sh
~~~

The last command also requires Lean 4.33.1. The full suite compares the archived outputs and checks earlier experiments. A C compiler accelerates the longer point counts. No table, private text, network connection or Git history is required.

**Two calculations.** The [returning reader](https://github.com/Protonk/Dovetail/tree/main/reports/which-ten) supplied the opening, multipliers, Jacobi identity, equal-order comparison and first Python program after reading revision `714eb78`. That program grows the subgroup in the transformed coordinates, checks primary projections and reconstructs all forty archived rows. Our [second program](https://github.com/Protonk/Dovetail/blob/main/experiments/which_ten.py) uses the original equation, resultants, isolated moves and integer minors. For $k$ binary columns stack the point rows above $2I_k$. The gcd of the maximal minors is the image index by Smith normal form. We also check all local additions. The constructions share the specified data. The second check regenerates the points using the earlier twist constructor.

For the independent Jacobi calculations put $s=m^2$ and $A=ks+1$. Multiplying the numerator in Theorem 2 by $(2s)^2$ gives $2(5A^2+113As-5238s^2)$. The second program uses the square $s^2$ and inverts 2 instead. Neither needs a factorization of $J$. The sign at 137 can be checked directly.

**Antecedents.** The [Mordell–Weil sieve, Bruin–Stoll §3.2](https://arxiv.org/pdf/0906.1934#page=8) treats common inverse images of finite restrictions. The same equation appears in [Cremona's slide 28](https://johncremona.github.io/papers/bsd50.pdf#page=133) as 234446b1 and in [the current LMFDB record](https://www.lmfdb.org/EllipticCurve/Q/234446/a/1) as 234446.a1. [Submission 140030](https://github.com/lefttosolve2/open-math-agents/pull/140030) uses the same four primes with a different root at 17. [Submission 159036](https://github.com/lefttosolve2/open-math-agents/pull/159036) classifies zeros of an even series with explicit coefficient hypotheses. See [the source comparison](https://github.com/Protonk/Dovetail/blob/main/notes/which-ten-sources.md) for normalizations and overlap. We make no claim of priority.

**Scope of Lean.** Dovetail verifies conditional statements about monotone reports, finite observation, recognition, changes of verdict and some sign and recurrence identities. In particular the equivalence in §9 uses the assumed attainment of both numbers. The number field, product formula, finite images, twist construction, Galois argument and complex error analysis in this paper are mathematical proofs with executable checks. None is a Lean certification of Theorems 1 or 2 or of BSD. We did not build the two external submissions.
