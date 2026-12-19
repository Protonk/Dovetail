# Where the one sign comes from

19 December 2026 · [Question and later lifts](README.md) · [Exact calculations](pair.txt) · [Program](../../experiments/one_pair.py)

On the [specified inert twists](README.md#a-single-test) the line test in the [previous descent](../three/descent.md) computes the Cassels–Tate pairing itself. This explains why so many exclusions arrived together. Here is a calculation directly over the rational field. In particular it does not require a density theorem at 2.

## The curve representing a class

Let $P=(x,y)$ be one of the [fifteen representatives](../../experiments/one_pair.py) on $E:y^2+xy=x^3-x^2-79x+289$. Their labels are the masks of the [common space](../three/descent.md#the-common-space) $W$. They are determined by the reductions at 17, 5, 11. Use the slope $t$ of the line through $-P$. The intersections left after removing $-P$ have abscissas $x+u$ with
$$
u^2-Su+3x^2-x-79+y+t(2y+x)=0,\qquad S=t^2+t+1-3x.
$$
Put $F_P(t)=S^2-4(3x^2-x-79+y+t(2y+x))$ and let $C_P$ be the smooth projective model of
$$
d z^2=F_P(t).
$$
This is a genus-one curve. The quartic has discriminant $2^{10}\cdot117223$ by the checked resultant. For $d=1$ the projection from $E$ by $t$ has involution $X\mapsto P-X$ on points of $E$. Its poles are $O,P$. The residual root difference supplies the square root of $F_P$.

For $d>1$ let $L=\mathbb Q(\sqrt d)$. Over $L$ identify $C_P$ with $E$ using $u=(S+z\sqrt d)/2$. Under this identification the nontrivial conjugation acts as $X\mapsto P-\bar X$. The Jacobian is $E^d$, with action $X\mapsto-\bar X$. The class of $C_P$ in $H^1(\mathbb Q,E^d)$ is represented by the cocycle zero over $L$ and $P$ on the other coset.

This is precisely the image of the original Kummer class of $P$ under $E[2]=E^d[2]\hookrightarrow E^d$. In fact for $2A=P$ the difference between $\sigma A-A$ and the twisted coboundary $\chi_d(\sigma)\sigma A-A$ is zero on the first coset and $2\sigma A=P$ on the second. Each class lies in the common Selmer space, so $C_P$ has points over every completion. This identification also works with a second point $Q$ in place of $P$.

## The pairing over a quadratic extension

Take two different representatives $P,Q$. Their abscissas are distinct. Write $a/b$ for the primitive slope of the line from $-P$ to $Q$, with $b>0$. The residual intersections at this slope are $Q$ and $P-Q$. They are distinct, since $P=2Q$ would contradict the class of $P$. Thus $b^4 F_P(a/b)$ is a nonzero integer square.

In the above coordinates on $C_{P,L}$ take the divisor $D=(Q)-(O)$. Its norm is
$$
(Q)+(P-Q)-(O)-(P)=\operatorname{div}(a-bt).
$$
The class of $D$ in the degree-zero Picard group is $Q$. The associated cyclic cocycle on the Jacobian therefore gives $[C_Q]$ by the same calculation. [Fisher, Lemma 5.1, p.8](https://antsmath.org/ANTSXV/papers/ANTS-XV_fisher.pdf#page=8) [QPAIR@8] gives the cyclic algebra $(d,a-bt)$ on $C_P$, up to a constant algebra. Hence by [equation (10), p.6](https://antsmath.org/ANTSXV/papers/ANTS-XV_fisher.pdf#page=6) [QPAIR@6] the sign of the first pairing is
$$
(-1)^{B_1(P,Q)}=\prod_v(d,a-bt_v)_v .
$$
The symbols on the right are quadratic Hilbert symbols. At each place we may choose any local point where the displayed expression is defined and nonzero. A change by a constant algebra leaves the product untouched. Compare [Shastri, §§5–8](https://www.bprim.org/sites/default/files/rlmain.pdf#page=5) [HILBERT@4–7].

### Which local factors can contribute?

* At infinity and at 2 the scalar $d$ is a square. The same observation disposes of every split place.
* At an odd prime $\ell\nmid d$ where $d$ is nonsquare, $t_v$ must be integral. A pole in the affine coordinate would make the monic quartic a square locally by its leading term. If $a-bt_v$ is a unit, the unramified norm test gives $+1$. Otherwise $b$ is a unit. Reduction forces $F_P(a/b)=F_P(t_v)=0\bmod\ell$, since the first is a square and the second is $d$ times a square. This root is simple. The only odd prime dividing the discriminant is 117223, and in every one of the 210 comparisons the square $b^4F_P(a/b)$ is prime to 117223. Hence
$$
v_\ell(a-bt_v)=v_\ell\big(F_P(t_v)-F_P(a/b)\big)
$$
is even. The difference is $d$ times a square minus a square and its terms of equal valuation cannot cancel modulo this nonsquare unit. Again the local sign is $+1$.
* At $p\mid d$ the reduced group $E(\mathbb F_p)$ has odd order. There is exactly one half of $P$ in it. The four fixed points of $X\mapsto P-X$ are the four geometric halves, and their slopes are the roots of $F_P$. Indeed the residual intersection is repeated exactly there. The projection and this description reduce at these good odd primes since the quartic is monic and separable and its smooth double cover is the good model of $E$ via the same residual equation. Equivalently, a root gives a repeated intersection and thus a half, and the unique rational half gives a root. The poles $O,P$ are distinct and exchanged. Hence there is a unique root modulo $p$ and a unique lift $r$ to $\mathbb Q_p$. Take the local point $(r,0)$ on $C_P$.

In the last case $a-br\ne0$ has even valuation $e$. If it is a nonunit, $b$ is a unit and simplicity gives $e=v_p(F_P(a/b))$. Since $v_p(d)=1$, the sign is the Legendre symbol of $(a-br)/p^e$ reduced modulo $p$. This proves the formula in [the program](../../experiments/one_pair.py) for all distinct nonzero classes. The diagonal vanishes by alternation. On $d=1$ all classes are rational and the product is empty.

## Why the same quartic tests both candidates

Use $U,V,U+V$ of masks $11,6,13$. The selected representatives are $(4,3),(38,207),(1,14)$ respectively. For $P$ of mask 13 and $Q$ of mask 11 the line has slope 6. We obtain
$$
F_P(t)=t^4+2t^3-3t^2-120t+256,\qquad F_P(6)=34^2.
$$
By alternation and bilinearity over $\mathbb F_2$,
$$
B_1(U+V,U)=B_1(U,V)=B_1(U+V,V).
$$
Thus the single sign $\epsilon(d)$ in the [proposition](README.md#a-single-test) gives $(-1)^{B_1(U,V)}$. When negative, the restriction to $\langle U,V\rangle$ is nondegenerate. Rational classes lie in the radical, so the intersection of the rational image with this plane is zero. Pairing against $V$ then identifies the prime as explained in the [general proof](README.md#what-happens-if-we-keep-lifting).

### A zero residue at 37

Reversing the pair gives the slope $-7$ and the quartic $t^4+2t^3-21t^2-62t+249$ with value $37^2$ at $-7$. Its root 30 modulo 37 lifts to 30111 modulo $37^3$. Thus
$$
-7-30111=-22\cdot37^2 .
$$
The unit $-22$ is a nonsquare modulo 37. The residue zero at the first precision cannot be used as a sign. On $d=37\cdot61$ the same line gives a minus at 61, so both factors together give a plus. The opposite order avoids this zero altogether.

There is a direct check on the order of the pair. At an inert prime take the unique local halves $H,K$ of $P,Q$ on $E$. Write $\ell_H$ for the tangent at $H$ normalized with coefficient 1 on $y$, and likewise for $K$. Then
$$
\ell_H(-K)^2\ell_H(Q)=\ell_K(-H)^2\ell_K(P).
$$
To see it, evaluate each of the lines at $H$ and $-K$ on the three intersections of the other with the cubic, counting multiplicity. The two products are negatives. Indeed if the lines are $y=l_1(x),y=l_2(x)$, their difference is linear. At its root the two monic intersection cubics have equal value, and reversing the difference negates the product of its three evaluations. For parallel lines the assertion follows immediately from the constant difference. Use $\ell_{-K}(-X)=-\ell_K(X)$ to obtain the identity. There is no common intersection, since the original classes are distinct and nonzero.

The two unscaled slope differences are $\ell_H(Q)/(x_Q-x_P)$ and $\ell_K(P)/(x_P-x_Q)$. Their ratio is minus a square. Here the two slopes are integral, so reversing the order changes the local signs by $(-1/p)$ even after removing square powers. At 3 alone they differ. Multiplication over $p\mid d$ cancels this discrepancy since $d\equiv1\bmod4$.

## Checking rational witnesses

For a primitive pair $(a,b)$ and $k>0$ with $b^4F_P(a/b)=d k^2$, set $t=a/b$, $z=k/b^2$. The conjugate residual points have sum $P$. Their difference is anti-invariant and gives a twist point in the indicated Kummer class by the [trace criterion](../three/descent.md#from-a-rational-class-to-a-line). Applying the addition law to that difference gives
$$
X'=\frac{((2t+1)S-2(2y+x))^2}{z^2}+d(3-8x-4S).
$$
Recover $Y'$ up to sign from $Y'^2=d^3h(X'/d)$. The [certificate file](pair.txt) prints $a,b,k$ followed by the numerators $X,Y$ and denominator root $e$, so the actual point is $(X/e^2,Y/e^3)$. Substitution and reduction at 17, 5, 11 check the point and identify the class independently of the slope derivation. The program also checks 47, 113 and 227, including poles and roots.

The [search](../../experiments/one_search.py) first computes the six off-diagonal entries on the basis, retaining twists with all six zero. For each mask the unique roots force $a\equiv b r_p\bmod p$ at each $p\mid d$. Combine these congruences and reduce a basis of this lattice using the norm $a^2+25b^2$. Try coprime integral combinations in the [recorded boxes](plan.md), with first coefficient nonnegative, using the first success per mask. The norm and box are choices for finding witnesses. Neither bounds the height of a possible rational point.
