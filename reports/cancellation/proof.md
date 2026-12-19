# Can we read the two ends at 2?

19 December 2026 · [The question](README.md) · [The eight classes](eight.md) · [Exact checks](../../experiments/test_cancellation.py)

Yes, relative to a fixed mark. Take the point $T$ of label 9 in the [question](README.md#keep-the-exact-sum) on the twist $d=118081$. Let $X,Y$ be any 4-Selmer lifts of $U,V$. We can evaluate the three readings on $X+Y,X+T,Y+T$ at 2. The calculation for $X+Y$ gives an independent explanation of the direction of the generator test. The other two identify the end that agrees with $T$.

## Three local slopes

For a lift $Z$ of label $i$ in the next table, put $c_i(Z)=0$ if its reading $[61]$ at 233 is $O$, and $1$ if it is $H=(48,0)$. Here the subscript denotes the **label**, with 233 fixed. The [row at 233](eight.md#the-three-readings) vanishes on all three labels.

| $i$ | Example of $Z$ | $B_i=(x,y)$ on $E$ | $F_i(t)$ |
|---:|---|---|---|
| 13 | $X+Y$ | $(1,14)$ | $t^4+2t^3-3t^2-120t+256$ |
| 2 | $X+T$ | $(-9,19)$ | $t^4+2t^3+57t^2-60t+16$ |
| 15 | $Y+T$ | $(13,30)$ | $t^4+2t^3-75t^2-368t-336$ |

At 2 and 233 the twist is split. Use either square root of $d$ to identify the twist with $E$. For a local point $D_v$ representing $Z$ modulo quadruples, solve $2R_v=D_v+B_i$ on $E$. This is possible by the local class of $D_v$. Take the slope $t_v$ of the line through $-B_i,R_v$. By the [residual equation](../one/quartic.md#the-curve-representing-a-class), $u=x(R_v)-x$ satisfies
$$
u^2-(t_v^2+t_v+1-3x)u+3x^2-x-79+y+t_v(2y+x)=0
$$
with discriminant $F_i(t_v)$. The associated cover is $d z^2=F_i(t)$.

Define $e(R)=1$ for $x(R)$ integral and even at 2, and $0$ otherwise, including infinity. Write $r_i(Z)=e(R_2)$. We will prove over $\mathbb F_2$ that
$$
c_{13}=r_{13},\qquad c_2=1+r_2,\qquad c_{15}=1+r_{15}.
$$
Since $s(T)=A$, a half agrees with $A$ exactly when adding $A$ gives $H$. Thus the $U$ end agrees with $T$ exactly for $r_2(X+T)=0$, and the $V$ end agrees exactly for $r_{15}(Y+T)=0$.

### Which choices affect this bit?

The function $e$ is additive. For integral points with integral chord or tangent slope $m$, use $x_{\rm sum}=m^2+m+1-x_1-x_2$. A nonintegral slope forces equal abscissa parities and a pole of the sum. A vertical line gives infinity. The poles and infinity form a subgroup by [the formal parameter calculation](../three/descent.md#why-rational-points-are-dense-here-at-2). In the mixed case apply the integral calculation to the sum and the negative of the integral summand.

The unique nonzero 2-torsion point over $\mathbb Q_2$ has odd $4x$ and hence $e=0$. Indeed $h$ has a simple odd root modulo two and its discriminant $2^{10}117223$ is nonsquare at 2. Changing $D_2$ by a quadruple changes $R_2$ by a double up to such torsion. Changing the splitting replaces $R_2$ by $B_i-R_2$ up to torsion, and $e(B_i)=0$ in every row. Thus $r_i$ is well defined.

For an integral slope the residual equation gives $x(R_2)\equiv y+t_2\bmod2$. If $v_2(t_2)=-k<0$, the two root valuations are $-2k,k$ by their sum and product, giving $e=0$ in either case. At the poles $O,B_i$ the bit is also zero. Writing $t_2=a/b$ with primitive 2-adic coordinates, $r_{13},r_{15}$ are 1 exactly for even $a$, and $r_2$ is 1 exactly for both coordinates odd.

## The comparison elements

Put $M_i=\mathbb Q[\tau]/(F_i(\tau))$. All three quartics have discriminant $2^{10}117223$. Modulo $5,5,13$ respectively they have no root and nonsquare discriminant, so are irreducible since two quadratic factors would give an even permutation. The following table specifies the auxiliary $\beta_i$ evaluated at $\tau$. The linear roots and remaining quadratic $G_i$ refer to reduction at 233.

| $i$ | Linear roots | $G_i(t)$ | $\beta_i(t)$ | Norm |
|---:|---|---|---|---:|
| 13 | 121, 137 | $t^2+27t+172$ | $3t^3-4t^2-42t+84$ | $932^2$ |
| 2 | 72, 210 | $t^2+51t+18$ | $11t^3-17t^2+10t-2$ | $932^2$ |
| 15 | 32, 205 | $t^2+6t+146$ | $-5t^2+20t+286$ | $466^2$ |

We sought small polynomials vanishing at the two linear roots, solving for the last two coefficients modulo 233 and testing the norm. In each row those two primes occur once each, exhausting the odd part of the norm. We also need trivial real symbols. $F_{13}$ has [no real roots](../fable-04/local.md#two-readings-and-the-unit-ambiguity). For $F_2$ use $(t^2+t)^2+56(t-1/2)(t-4/7)$. On the interval between the two indicated roots the first term is at least $9/16$ and the second at least $-1/14$. For $F_{15}$ the signs alternate at $-11/2,-21/4,-5,-1,491/50$. The concave $\beta_{15}$ is positive throughout this interval.

## One global condition

As in [the covering argument](eight.md#sixteen-lifts-and-eight-classes), the lift gives a single global $\alpha\in M_i^\times$ represented locally by the slope element $a-b\tau$ up to a common local scalar and squares. Use generic points of that same two-cover at each place. Its norm has square class $d$. Take
$$
P_v(\alpha)=\prod_{w\mid v}(\alpha,\beta_i)_w,\qquad
\prod_v P_v(\alpha)=1
$$
by [Hilbert reciprocity, Shastri §§5–8](https://www.bprim.org/sites/default/files/rlmain.pdf#page=7) [HILBERT@4–7].

Common local scalars disappear because the norm of $\beta_i$ is square. To see this directly, represent a given scalar square class at any finite place by a positive rational number which is a square at all other places among $2,233,117223$. This is possible by approximation. At all remaining odd places outside the chosen one, the algebra is unramified and $\beta_i$ is a unit. Multiplying the residue characters gives the quadratic character of its norm raised to the scalar valuation, hence 1. Reciprocity forces the product at the chosen place to be 1 as well.

At every odd $p$ take a primitive local slope element. The order generated by $\tau$ is maximal there by the discriminant. Any prime dividing $a-b\tau$ has $b$ a unit and residue $\tau=a/b$. There is at most one such prime, of degree one, so its valuation equals the norm valuation. Hence the valuation is even except over $d$. At that prime the unique root $u_i$ gives the sign $\sigma_i$ in the next table. At all remaining odd primes except 233 the product is 1. Infinity was handled above.

| $i$ | $u_i\bmod d$ | $\beta_i(u_i)\bmod d$ | $\sigma_i=(\beta_i(u_i)/d)$ | $[61]B_i$ as a bit $h_i$ at 233 |
|---:|---:|---:|---|---:|
| 13 | 24925 | 43311 | $-1$ | 1 |
| 2 | 103480 | 26033 | $+1$ | 1 |
| 15 | 105827 | 65867 | $-1$ | 0 |

At 233 the two linear factors of $\beta_i$ contribute the residue characters of the corresponding components of $\alpha$ with even valuations removed. The full norm of the slope element is a local square, since $d\equiv79^2\bmod233$. Thus their product is the character of the norm of the quadratic component, namely the Legendre symbol of the homogenized $G_i(a,b)$. This retains the answer at a linear root.

Write $e_{233}(R)$ for the bit $[122]R$ on the original curve, with $O$ read as 0 and the nonzero point killed by two as 1. The [exhaustive check](../../experiments/test_cancellation.py) on all 244 reductions of $R$ gives in each row
$$
\left(\frac{G_i(a,b)}{233}\right)=(-1)^{e_{233}(R)} .
$$
There are 122 of each sign. Use $(1,0)$ at the poles $O,B_i$ and $(79+x-3x^2-y,2y+x)$ for the tangent at $-B_i$. Each linear root occurs once. Under either splitting the nonzero point killed by two becomes $H$ on the twist.

## How to read the product over 2

Temporarily take a rational point $R$ on the **original** $E$, avoiding the poles and branch points. Its slope element has square norm. The same reciprocity calculation has no factor at $d$, so its product over 2 is $(-1)^{e_{233}(R)}$. On $E(\mathbb Q)$ the additive bits $e_{233}$ and $e$ agree. Both kill doubles and read $1,0,1,0$ on the [four basis points](../three/descent.md#the-common-space). The [density of this original rational group](../three/descent.md#why-rational-points-are-dense-here-at-2) and local constancy now give $P_2(t(R)-\tau)=(-1)^{e(R)}$ for every generic $R\in E(\mathbb Q_2)$.

Apply that local identity to $R_2$ from the lift. No density of rational points on the twist has been used. We obtain
$$
1=(-1)^{r_i(Z)}\sigma_i(-1)^{e_{233}(R_{233})},\qquad
c_i(Z)=e_{233}(R_{233})+h_i
$$
by $D_{233}=2R_{233}-B_i$. The two minus signs at $d$ are essential. Substitution gives exactly the three formulas above.

As a negative control, on label 13 both $t=3$ and $t=-2$ are locally possible at 2 and 233 since $F_{13}$ there takes the values $4,484$. Copying the **same** one of these slopes to the two places gives equal local signs, violating the required product with $\sigma_{13}=-1$. Merely choosing two soluble local inputs would give the wrong correspondence.

Finally $r_{13}=0$ is exactly the original local generator test. With even numerator the two linear roots at 2 are both zero modulo 8. The complementary quadratic at an even slope is $t^2+2t-3\equiv5\bmod8$. Since $F_{13}(t)$ is a local square, the ratio of the linear components has square class 5, whereas the generator and units give 1. For odd numerator and even denominator, scale to $1-j\tau$ with $j=0,2,4,6\bmod8$. For odd integral slopes the quartic residues at $1,3,5,7\bmod8$ are $8,4,8,20\bmod32$, so only $3\bmod8$ is possible. Multiply $t-\tau$ by $S_0^2/4$ from [the eight classes](eight.md#local-existence). Since $S_0^2=(-60,28,14,8)$ in the integral basis, $t=3,11\bmod16$ exhaust the corrected units modulo 8. The replay checks all six units against $\xi$ by the [full unit square test](../fable-04/local.md#all-places-over-2), including the third place over 2.
