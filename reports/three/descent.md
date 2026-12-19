# Which four of the sixteen come from rational points?

19 December 2026 · [Three questions](README.md) · [Selection](plan.md) · [Integer certificates](classes.txt) · [Replay](../../experiments/twist_graphs.py)

This calculation uses no Taylor coefficient. The [complex bounds](bounds.md) use the exhibited points to settle the lower coefficients and require none of the exclusions below.

## The common space

Use the original equation $E:y^2+xy=x^3-x^2-79x+289$ and the twist model
$$
E^d:Y'^2=d^3h(X'/d),\qquad h(X)=X^3-3X^2-1264X+18496.
$$
For $d=1$ the change is $X=4x$, $Y=8y+4x$. Identify the 2-torsion by taking each root $r$ to $dr$. Recall [the original descent](../../paper/which-ten.md#how-many-directions-can-the-cubic-allow) and the [comparison of local conditions](../direction/README.md#how-the-twist-comparison-is-checked). The four original points give a basis of $W=\operatorname{Sel}_2(E)=E(\mathbb Q)/2E(\mathbb Q)$ under Kummer. An integer from 0 to 15 records their coefficients, with weights $1,2,4,8$. Addition of masks is exclusive or. In particular $U=11$, $V=6$.

All the twists below are positive squarefree, $1\bmod8$ and prime to $234446$. For $201,249,409,849,1281,1561,3049,4201$ every dividing prime is inert in the cubic. At such a prime both local Kummer images are zero. At 2 and infinity the twist is trivial. At the multiplicative prime 117223 the discriminant has odd valuation and the twist is unramified. At all other places the two good unramified conditions agree. Thus **every** local 2-Selmer condition agrees and $\operatorname{Sel}_2(E^d)=W$, by [Mazur–Rubin, Lemmas 2.10–11](https://arxiv.org/pdf/0904.3709#page=7) [LOCAL2@7].

For 177, 577 and 921 there is one completely split prime among the factors, respectively 59, 577 and 307. The three row masks there are respectively $(3,11,8)$, $(4,11,15)$ and $(1,9,8)$. Each set has rank two. [Proposition 3.3](https://arxiv.org/pdf/0904.3709#page=8) gives precisely the common kernel as in the previous comparison. The two exhibited classes already exhaust it in these cases.

## Points and cosets

Here are the rational images $R_d$ inside $W$. In the last column each $i/j$ means to test the representative of mask $i$ using a line to the **point** $P_j$. The three numerators meet three distinct nonzero cosets of the exhibited plane. Where a dash occurs the Selmer cap already suffices.

| $d$ | Two masks from points | $R_d$ | Representatives and lines |
|---:|---|---|---|
| 177 | 4, 3 | 0, 3, 4, 7 | — |
| 201 | 4, 3 | 0, 3, 4, 7 | 1/4, 8/1, 14/2 |
| 249 | 14, 11 | 0, 5, 11, 14 | 1/2, 2/1, 8/1 |
| 409 | 11, 6 | 0, 6, 11, 13 | 1/2, 2/1, 8/1 |
| 577 | 3, 9 | 0, 3, 9, 10 | — |
| 849 | 1, 11 | 0, 1, 10, 11 | 2/3, 4/4, 7/2 |
| 921 | 4, 6 | 0, 2, 4, 6 | — |
| 1281 | 14, 1 | 0, 1, 14, 15 | 2/4, 4/4, 8/2 |
| 1561 | 3, 15 | 0, 3, 12, 15 | 1/3, 4/1, 5/1 |
| 3049 | 14, 4 | 0, 4, 10, 14 | 1/2, 2/1, 7/1 |
| 4201 | 4, 7 | 0, 3, 4, 7 | 1/4, 8/1, 14/1 |

For each [point certificate](classes.txt) the printed integers $X,Y,e$ mean $(X',Y')=(X/e^2,Y/e^3)$. Set $c=de^2$, $f(t)=t^3-t^2-64t+170$ and $b=46-6t-t^2$. Verify the curve equation after clearing denominators and check
$$
(X-cb)\prod_{k\in I}(4x(P_k)-b)=z^2\pmod{f(t)}
$$
for the set $I$ of nonzero bits. The three entries of $z$ give the coefficients of $t^2,t,1$ in order. We obtained candidates by interpolation at the three real roots, trying the signs, then checked the identities in integers. This gives the asserted Kummer classes by [the cubic map](../../paper/which-ten.md#how-many-directions-can-the-cubic-allow).

For masks $1,2,4,8$ use $P_1,P_2,P_3,P_4$ on the original model. For $5,7,14$ use $(27,118),(5,-2),(0,17)$ respectively. Their four bits at 17, 5, 11 identify them since these separate $W$. The [screen](narrower.txt) also gives the other representatives tried.

It remains to exclude one mask in each indicated coset. If any member of that coset were rational on the twist then adding a known rational class would give the representative. This is why three exclusions suffice. No assumption on the size or divisibility of the Tate–Shafarevich group enters.

## From a rational class to a line

Fix such a representative $P=(x,y)$ on $E$. Let $F=\mathbb Q(\sqrt d)$ with conjugation denoted by a bar, and let $\chi$ be its character. Under the isomorphism $(X',Y')\mapsto (X'/d,Y'/(d\sqrt d))$ to the $h$ model, a rational twist point becomes $T$ with $\bar T=-T$.

**Trace criterion.** The twist represents the Kummer class of $P$ precisely when there is $Q\in E(F)$ with $Q+\bar Q=P$.

Indeed take halves $2A=P$, $2B=T$ over the algebraic closure. Equality of Kummer classes lets us adjust a half by a 2-torsion point so the cocycles agree,
$$
\sigma A-A=\chi(\sigma)\sigma B-B .
$$
Since these values are killed by two, $Q=A+B$ is fixed over $F$ and $\bar Q=A-B$. Conversely given $Q$, put $T=Q-\bar Q$ and $B=Q-A$. The same cocycle identity follows for both values of $\chi$.

Our $P$ is a nonzero class, so $Q$ cannot be rational. The line through $Q,\bar Q,-P$ is rational and nonvertical. Write a point on it as $(x+u,wu-y-x)$. After removing the intersection at $-P$, the remaining equation is
$$
u^2+(3x-1-w^2-w)u+3x^2-x-79+y+w(2y+x)=0.
$$
Its discriminant is
$$
F_P(w)=(w^2+w+1-3x)^2-4(3x^2-x-79+y+w(2y+x)).
$$
The two roots are distinct conjugates, so $F_P(w)=d z^2\ne0$ for some rational $z$. Conversely this condition gives the two conjugate points with trace $P$. A line through $-P$ and an ordinary rational point of $E$ gives a **square** discriminant, since the remaining intersection is rational.

## A reciprocity test for this quartic

Use the étale algebra $L=\mathbb Q[\theta]=\mathbb Q[w]/F_P(w)$, taking products over field factors throughout. For primitive integers $a,b$ with $b>0$ write
$$
N(a-b\theta)=b^4 F_P(a/b).
$$
For a putative trace take $\alpha=a-b\theta$ of norm $d$ times a nonzero square. For a comparison line through $-P$ and $P_j$ write the primitive slope as $u/v$, $v>0$. Then $\beta=u-v\theta$ has nonzero square norm, checked in each certificate. The product of the Hilbert symbols $(\alpha,\beta)$ over all places of $L$ is $+1$ by [Shastri, §§5–8 and Theorem 4](https://www.bprim.org/sites/default/files/rlmain.pdf#page=7) [HILBERT@4–7].

**Odd primes.** Each quartic is monic with discriminant $2^{10}\cdot117223$ by resultant. Hence the order generated by $\theta$ is maximal at every odd prime, including 117223. Any prime above $p$ dividing $a-b\theta$ has $p\nmid b$ and $\theta=a/b$ in the residue field. Quotienting the order by $p,a-b\theta$ leaves at most $\mathbb F_p$. Thus there is at most one divisor above $p$ and its degree is one. Its valuation is the valuation of the norm. The same argument applies to $\beta$.

Consequently the valuations of $\beta$ are even at all odd primes. Those of $\alpha$ are even except once over each $p\mid d$. The [odd-place formula](https://www.bprim.org/sites/default/files/rlmain.pdf#page=6) then gives contribution $+1$ elsewhere. At each $p\mid d$ the program checks that $F_P$ has exactly one root $r_p$ modulo $p$. For the selected lines $u-vr_p$ is a unit there. The remaining sign is
$$
\left(\frac{u-vr_p}{p}\right).
$$
A zero residue gives no test with this line. The program skips it.

**Infinity.** Both norms are positive. Order the real roots of the quartic. Each of $\alpha,\beta$ is negative on a final segment of even size there. The intersection of these two segments also has even size. Thus the real product is $+1$, including when all four roots are real. Complex factors contribute $+1$.

**Above 2.** The following argument accounts for the whole product, even when the primitive slope has even denominator.

1. Multiplying $\alpha$ by a scalar in $\mathbb Q_2^\times$ leaves the product above 2 unchanged. In any such square class take $2^k s$ with $k=0,1$ and $s$ a positive odd integer prime to the discriminant and $N\beta$. Prescribe its odd part modulo 8 and use the Chinese remainder theorem. For this scalar the product at each odd $p\mid s$ is the residue symbol of $N\beta$ raised to $v_p(s)$, hence $+1$. This follows by multiplying the residue norms at the unramified places above $p$. At other odd primes the valuations give $+1$, and the scalar is positive. Reciprocity proves the assertion.
2. For a rational point on $E$ giving a finite slope and nonzero discriminant, the corresponding primitive $\alpha_0$ has square norm. The odd and infinite products are both $+1$ by the preceding arguments. So its product above 2 is $+1$.
3. Since $d=1\bmod8$, the proposed trace line has its two residual points over $\mathbb Q_2$. At least one gives a finite slope away from $-P$. Approximate it by rational points using the density proved below. Their slopes converge to $a/b$. By step 1 we may evaluate at slope minus $\theta$ throughout. The Hilbert symbols are locally constant away from zero, and $F_P(a/b)\ne0$. Step 2 therefore gives $+1$ at the proposed slope too.

We have proved the necessary condition
$$
\prod_{p\mid d}\left(\frac{u-vr_p}{p}\right)=+1.
$$
Every selected line in the [certificates](classes.txt) gives $-1$. This proves all the exclusions. A positive product makes no assertion of existence.

### One exclusion by hand

On 409 take $P=P_1=(-10,7)$ and use $P_2=(-9,19)$ for the comparison. The slope through $-P_1=(-10,3)$ is 16. The quartic is
$$
w^4+2w^3+63w^2+46w+9,\qquad F_{P_1}(16)=301^2.
$$
Its only root modulo 409 is 109. The number $16-109=-93$ is a nonsquare modulo 409. Thus the class of $P_1$ cannot come from a rational point on 409. The same line on 249 gives $+1$ at 3 and $-1$ at 83. For the test of $P_2$ with $P_1$ the signs are reversed. Omitting 3 in that test would lose the exclusion.

## Why rational points are dense here at 2

We only need the subgroup generated by $P_1,P_2$. Write $E_n$ for the points near infinity with $v_2(z)\ge n$, $z=-x/y$, including infinity. A nonintegral point has $v_2(x)=-2k$, $v_2(y)=-3k$, $k\ge1$, by the equation, and belongs to $E_1$.

For clarity, the local parameter calculation works even at this bad prime. Put $w=-1/y$ in this paragraph. At infinity
$$
w=z^3+zw-z^2w-79zw^2+289w^3 .
$$
Solving successively gives an integral series $w(z)$ starting with $z^3$, converging for $z\in2\mathbb Z_2$. The equation has a unique solution there with $w$ even by Hensel's lemma. The addition law in $z$ has linear part $z_1+z_2$ and integral higher terms. Indeed the line $w=mz+b$ through two such points has slope given by the divided difference of $w(z)$ of degree at least two and intercept of degree at least three. After substitution the cubic has unit leading coefficient and quadratic coefficient of degree at least two in the input parameters. The third root is $-z_1-z_2$ up to terms of degree at least two. Negating it uses $z\mapsto-z/(1-z)$. This also gives the tangent case.

It follows that $E_n/E_{n+1}$ has two elements for each $n\ge1$. For $n\ge2$, doubling a parameter of valuation $n$ gives valuation exactly $n+1$. Direct addition gives
$$
(v_2(x),v_2(y))(2P_1)=(-2,-3),\qquad
(v_2(x),v_2(y))(3P_2)=(-4,-6).
$$
So $2P_1$ reaches the first layer, and $3P_2$ and its successive doubles reach every layer starting at two. Subtracting the indicated point whenever a layer is occupied gives rational approximations to any depth. Starting with $2P_1$ alone would skip a layer. The parameter of $4P_1$ has valuation three.

Finally take an integral point $R$. For even $x(R)$ subtract $P_1$. If the slope is nonintegral the result has a pole, and if integral the new abscissa is odd by $x_{\rm new}=m(m+1)+1-x(R)-x(P_1)$. For odd abscissa subtract the one of $\pm P_2$ with matching ordinate modulo 2. The line for this subtraction has odd numerator and even denominator, so the result has a pole. When abscissas coincide the point is already one of the indicated rational points up to sign. Thus every point can be translated by a rational point into $E_1$. This proves the density used above.
