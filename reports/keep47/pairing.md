# Two tangent planes on the cover for 118081

19 December 2026 · [The question](README.md) · [Checks](../../experiments/test_keep47.py) · [Prior descent](../cancellation/eight.md)

We compute a nonzero second pairing. The proof needs one of the eight covers and two rational points on **different quadrics** containing it. Neither point has to lie on the intersection. We will deduce the whole second form without having to name the class represented by either family of lines on a quadric.

## Fixed inputs

Work on $d=118081$ in the [original coordinates and twist convention](../three/descent.md#the-common-space). Write $W=\operatorname{Sel}_2(E^d)$ with masks $1,2,4,8$ and $L=13=U+V$. Use the following established inputs.

* The twist and original curve have the same 2-torsion module and local 2-Selmer conditions. In particular each original rational point gives a label in $W$. The original four labels are a basis. There is no rational 2-torsion.
* The [first pairing and point certificates](../one/pair.txt) show that every label lifts through 4 and that labels 8 and 9 are rational. They already fill 17.
* Put $F(t)=t^4+2t^3-3t^2-120t+256$, $F(\tau)=0$, $\xi=36\tau^3+174\tau^2+384\tau-3241$. In the power basis write $v=\sum_{i=0}^3 v_i\tau^i$. The curve $D$ cut out by requiring $\xi v^2$ to have degree at most one in $\tau$ is a smooth everywhere locally soluble 4-cover of $E^d$ over label $L$. See [the covering map](../cancellation/eight.md#sixteen-lifts-and-eight-classes) and [local proof](../cancellation/eight.md#local-existence). In particular the right norm and the local check at 2 alone would not suffice.

Write $Z$ for either sign of the lift and $z$ for its image in the Tate–Shafarevich group. Thus $\left[D\right]=z$ with the corresponding identification and $2z$ is the image of $L$. We use the elliptic curve's canonical principal polarization. Changing the sign of $z$ will have no effect on a pairing against a class killed by two.

## A pencil of quadrics

Let $Q_\infty$ be the coefficient of $\tau^3$ in $\xi v^2$ and $Q_t$ that in $(t-\tau)\xi v^2$. If $u_i$ are the power coefficients of $\xi v^2$ then
$$
Q_t=(t+2)u_3-u_2.
$$
Hence $D$ is the complete intersection of $Q_\infty=Q_6=0$. Write the forms as $v^{\mathsf T} A v,v^{\mathsf T} B v$, respectively. Here are the integer matrices.
$$
A=\begin{pmatrix}
36&102&288&809\\
102&288&809&2270\\
288&809&2270&6335\\
809&2270&6335&17492
\end{pmatrix},\qquad
B=\begin{pmatrix}
114&324&919&2584\\
324&919&2584&7285\\
919&2584&7285&20518\\
2584&7285&20518&55635
\end{pmatrix}.
$$
Their determinants are $d$ and $34^2d$. More generally $\det Q_t=dF(t)$, checked at five arguments for polynomials of degree at most four. For each member take a primitive rational zero $P$ and the linear form with coefficient vector $M P$, omitting the common derivative factor 2.

| Member | $P$ | Coefficients of the tangent $\ell$ |
|---|---|---|
| $\infty$ | $(12,-1,-1,0)$ | $(42,127,377,1103)$ |
| $6$ | $(-253,-57,57,0)$ | $(5073,12933,35450,100529)$ |

Use $f=\ell_6/\ell_\infty$ on $D$ and $k=\mathbb Q(\sqrt d)$.

## Why these planes compute a pairing

For each matrix split off a hyperbolic plane using its isotropic vector $P$. In coordinates the form becomes $2ab+g(c,e)$ with $P$ on the $a$ axis and tangent equation $b=0$. The binary form $g$ has negative determinant in square class $d$ in the sense that $-\det g\in d\mathbb Q^{\times2}$. Its two zeros on the projective line are conjugate over $k$. Thus the tangent section of the quadric is a pair of conjugate lines. Each line cuts a degree-two divisor on $D$ by the other quadric. The curve is geometrically integral and contains no line.

Choose one line in each section, and call its divisor $D_t$ for $t=\infty,6$. For $\sigma$ the nontrivial automorphism of $k$ we have
$$
\Delta=D_6-D_\infty,\qquad
\Delta+\sigma\Delta=\operatorname{div}_D(f).
$$
This identity counts intersections with multiplicity. It also explains why a ratio is needed. Each numerator and denominator individually gives a hyperplane section of degree four.

Let $P_\Delta$ be the class of $\Delta$ in $\operatorname{Pic}^0(D)(k)=E^d(k)$. It satisfies $\sigma P_\Delta=-P_\Delta$. Under the twist isomorphism over $k$ it is therefore a rational point on the **original** $E$. Call its class modulo doubles $w$.

The cyclic cocycle with value $P_\Delta$ at $\sigma$ represents precisely the image $\alpha$ of $w$ in $\operatorname{Sha}(E^d)[2]$. Indeed, take a half $J$ of the original point. In the untwisted coordinates its Kummer cocycle $gJ-J$ differs from the twisted coboundary $\chi_d(g)gJ-J$ by zero when $\chi_d(g)=1$ and by $2gJ=P_\Delta$ under the identification when $\chi_d(g)=-1$. The common local conditions above put this class in $\operatorname{Sha}$ at **every** place. No assumption about which point on $E$ we obtained has entered.

Apply [Fisher, Lemma 5.1, p.8](https://antsmath.org/ANTSXV/papers/ANTS-XV_fisher.pdf#page=8) [QPAIR@8] to the divisor norm. The associated Brauer class is the quaternion algebra $(d,f)$ up to a constant. By [equation (10), p.6](https://antsmath.org/ANTSXV/papers/ANTS-XV_fisher.pdf#page=6) [QPAIR@6] we have
$$
\exp(2\pi i\langle z,\alpha\rangle_{\rm CT})
=\prod_v(d,f(R_v))_v .
$$
Here $R_v$ is any local point of $D$ away from the zeros and poles in this formula. There are infinitely many points at each place by smoothness and local solubility. A constant algebra disappears in the product. The signs $+1,-1$ correspond to $0,1/2$ respectively.

## Every place

The only possible contribution is at $d$. At infinity, 2 and 17 the factor $d$ is a square, being positive, $1\bmod8$ and $16\bmod17$. At any split place both symbols are trivial.

Take any remaining odd $p\ne d$ where $d$ is nonsquare. Both matrices have unit determinant. Choose primitive integral coordinates for $R_p$. Each of the two tangent values has even valuation. To see this, carry out the hyperbolic splitting over $\mathbb Z_p$. Primitivity of $P$ and unimodularity supply a vector pairing to 1 with $P$. Subtract half its quadratic value times $P$ to make it isotropic. In this basis $\ell=b$ and $g$ has anisotropic reduction because $-\det g$ is a nonsquare unit. If $b$ is a nonunit, both remaining coordinates vanish modulo $p$, hence $a$ is a unit. In
$$
2ab=-g(c,e)
$$
the valuation on the right is twice the minimum valuation of $c,e$. This proves the assertion, including the case where a tangent value vanishes on reduction. The unramified norm criterion gives sign $+1$. The argument uses unimodularity of the two quadrics and does not require good reduction of their intersection. See [Shastri, §§5–8](https://www.bprim.org/sites/default/files/rlmain.pdf#page=6) [HILBERT@4–7].

At $p=d$ use
$$
v_*=(18110,45860,1,0).
$$
The two quadratic values are $6665110d,21244945d$. The minor of $A v_*,B v_*$ in the first two coordinates is $85102\bmod d$. Hensel lifting therefore gives a local point in this residue class. The tangent values are units.

| Form | Value mod $d$ | Quadratic character |
|---|---:|---:|
| $\ell_\infty$ | 90762 | $-1$ |
| $\ell_6$ | 26979 | $+1$ |

The uniformizer $d$ against their ratio gives $-1$. Thus
$$
\boxed{\langle z,\alpha\rangle_{\rm CT}=1/2.}
$$

## Consequences for the rational points

In the notation of [the lifting argument](../one/README.md#what-happens-if-we-keep-lifting) the last calculation says $B_2(L,w)=1$. Indeed $Z$ lifts $L$ and every $w$ lifts through 4. The first pairing vanishes, so changing the chosen lift cannot affect this measurement. For a lift $Y$ of $w$ we have $\alpha=2\bar Y$. The second form reads the bit of $2\langle z,\bar Y\rangle_{\rm CT}$, hence inherits [alternation](https://antsmath.org/ANTSXV/papers/ANTS-XV_fisher.pdf#page=1) [QPAIR@1]. It kills the independent rational labels 8 and 9. Its nonzero rank on the four-dimensional space $W$ must be two. Consequently
$$
R_d=\operatorname{rad} B_2=\langle 8,9\rangle=\{0,1,8,9\}.
$$
The first equality follows because the rational image lies between the exhibited plane and the radical. With no rational 2-torsion this proves **rank two**. It excludes $U,V,L$ and proves that among 5, 47, 113 and 227 precisely 5 sees only doubles. The [previous complex order two](../one/README.md#why-the-coefficient-cannot-be-asked-to-force-this-sign) agrees with this answer. No complex coefficient was used here.

By [Morgan–Smith, (1.5), p.2 and Example 1.4, p.5](https://arxiv.org/pdf/2103.08530#page=2) [PAIRING@2] [PAIRING@5], the image through 8 in $W$ is precisely this radical. Write $S=\operatorname{Sha}(E^d)$. The Kummer sequences give
$$
\dim_{\mathbb F_2} S[2]=2,\qquad 2 S[4]=S[2],\qquad 4 S[8]=0.
$$
The last equality excludes elements of order eight or higher 2-power order. The first two then give $S[2^\infty]\simeq(\mathbb Z/4)^2$. No finiteness conjecture enters.

## What the unit changes

Write $x_i$ for the coordinates of a mask $x$ in order of weights $1,2,4,8$. There is only one nonzero alternating form on $W/\langle8,9\rangle$. Thus
$$
B_2(x,y)=x_2y_3+x_3y_2,\qquad B_2(x,L)=x_2,\qquad B_2(x,V)=x_2+x_3 .
$$
The last two are exactly the old rows at 19 and 5 respectively.

Take any two signed lifts $X,Y$ of $L$, with $Y-X=j(u)$ for the [kernel inclusion](../cancellation/eight.md#sixteen-lifts-and-eight-classes). On passing to $S$, the image of $j(u)$ is the same as the image of $u$. Alternation gives
$$
\langle \bar X,\bar Y\rangle_{\rm CT}
=\langle\bar X,\bar u\rangle_{\rm CT}
=\tfrac12 B_2(L,u)
=\tfrac12\big(c_{19}(X)+c_{19}(Y)\bmod 2\big)\quad\text{in }\mathbb Q/\mathbb Z.
$$
The last equality uses the [effect of a kernel translation](../cancellation/eight.md#the-three-readings) on the reading at 19. It holds for every pair of the eight classes. Each individual sign may be reversed in this formula since the value is killed by two.

In particular the two normalized classes $\xi,\epsilon\xi$ pair to $1/2$ in **either** matching. Identifying their representatives up to global units would identify two classes with a nonzero mutual pairing. On the normalized rows we can read that pairing from the change of relative sign at 47 and 113 because 31 has been held fixed.
