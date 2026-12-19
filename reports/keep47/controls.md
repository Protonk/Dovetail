# Which choices can change the sign?

19 December 2026 · [The two planes](pairing.md) · [Replay](../../experiments/test_keep47.py)

The curve, the two normalized classes, and the pencil member at slope six were fixed by the [earlier comparison](../cancellation/relative.md) and [§10](../../paper/which-ten.md#a-line-of-slope-six). The choice of a tangent point, its scale and the local point of evaluation are auxiliary. Changing a member of the pencil can change the class we pair against.

## First calculation

We used the power basis, with the first coordinate constant. The first trial used $(t-2)u_3-u_2$ for the second quadric. Its determinant was 4250916 at the requested 6. That is $6^2 d$ instead of $34^2d$. Since $\tau^4$ has cubic coefficient $-2$, the right formula is $(t+2)u_3-u_2$. The initial calculation had selected the member at 2. The replay retains the determinant mismatch.

For each corrected matrix fix the last three coordinates in the box $[-1,1]^3$ in lexicographic order, omitting zero. Solve the quadratic in the first coordinate over the rationals, taking the positive square root of the discriminant in the quadratic formula. Clear the denominator and divide by the common gcd. The first successes give the two points in [the table](pairing.md#a-pencil-of-quadrics). For the local point set the last two coordinates to $1,0$, eliminate the square of the first and try successive second coordinates starting at zero. The first nonsingular certificate is the point used in the proof. No external rank table was consulted.

## Choosing a tangent on the same quadric

Two lines in one family on a smooth quadric are linearly equivalent there. Restrict to $D$ and a change of tangent point has no effect on the ruling class when the same family is followed. Interchanging conjugate lines in just one section changes its divisor by $(\sigma-1)D_t$. The new choice still has the **same divisor norm**. Fisher's formula gives the same Brauer class and hence the same pairing.

A second run with bound 10 found the point $(7576,-285,-228,-171)$ on $Q_6$. Its polar form reads 26214 modulo $d$ at the same $v_*$. This is again a square. For an independent check on nonunits, the replay produces primitive isotropic vectors with tangent valuations 0 and 2 at 7 on each member. It uses $Q(u)P-2\ell(u)u$ as $u$ ranges over representatives modulo 7.

## Choosing one of the two lines

**The two line choices really do change the class in the Tate–Shafarevich group.** We can now compute the change using the rank proof. The catch in calling $(\sigma-1)D_t$ a coboundary is that $D_t$ has degree two. We want a coboundary in degree zero.

Keep the line at infinity fixed and replace $D_6$ by its conjugate. The difference of the two cocycles is represented on the absolute Galois group by
$$
g\longmapsto gD_6-D_6
$$
in the degree-zero Picard group. This is the connecting image of **2** in the degree sequence. The connecting image of 1 is the torsor class $z$ of $D$ by [Fisher, equation (12), p.7](https://antsmath.org/ANTSXV/papers/ANTS-XV_fisher.pdf#page=7) [QPAIR@7]. Hence changing one line adds $2z=\bar L$. Changing the other line has the same effect since $2z$ is killed by two. Changing both restores the class.

Now $\bar L$ is nonzero by the [rank calculation](pairing.md#consequences-for-the-rational-points). Of the four elements of $\operatorname{Sha}[2]$, only $\bar U,\bar V$ pair nontrivially with $z$. They differ by $\bar L$. Thus the two choices give exactly $\bar U$ and $\bar V$ in some order. These are also the differences for the two [matchings](../cancellation/relative.md#how-to-compare-the-rows) after passing to $\operatorname{Sha}$, since the point of label 9 is rational. This identifies the unordered pair without designating a line as first.

The reason the pairing cannot detect the switch is $\langle z,2z\rangle=0$. A reader who keeps only the product of local signs will give the same answer while the two matching classes are being exchanged.

## Choosing a scale

Multiply just $\ell_6$ by 7. At 118081 the ratio is now a square. The sign has moved. Since $d\equiv5\bmod7$ is a nonsquare, the extra valuation one at 7 supplies a minus. Omitting 7 in this normalization would predict zero pairing. The change in the quaternion algebra is the constant $(d,7)$ and its global product is one.

## Choosing a different member

Keep the first tangent and the same $v_*$. Here are two subsequent trials alongside the first. A parameter $t$ selects the member $Q_t$ of the pencil.

| $t$ | Point of $Q_t$ | $\det Q_t/d$ | Polar value at $v_*$ mod $d$ | Product with the first tangent |
|---:|---|---:|---:|---:|
| 6 | $(-253,-57,57,0)$ | $34^2$ | 26979 | $-1$ |
| $-5$ | $(-112,6,21,-3)$ | $34^2$ | 29571 | $+1$ |
| 3 | $(59,-1,-2,-1)$ | $2^2$ | 30000 | $-1$ |

The local proof is identical. All the primes dividing the extra square factors split in $\mathbb Q(\sqrt d)$. The first two determinants agree exactly. Yet the comparison with the member at infinity is nonzero in one case and zero in the other. Thus replacing the member at 6 by the member at $-5$ has changed the test. The positive product is particularly useful here because we know from the first test that $D$ has no rational point.

## The second twist

After the negative product we repeated the calculation with $\xi'=\tau^3+4\tau^2+5\tau-123$ on the [earlier control](../fable-04/local.md#a-rational-point-on-the-matching-twist) $d'=274481$. The cover has local points by the same argument as [for 118081](../cancellation/eight.md#local-existence). At each twisting prime the local algebra has degrees 1 and 3. At 2 the [unit comparison](../fable-04/local.md#all-places-over-2) gives $\xi'\sim\epsilon$ modulo a common scalar and squares, since $\xi$ for 118081 is trivial there. The slope $-17/5$ realizes that unit class. The odd primes outside $d'$ have the same unramified proof.

For $\infty,6$ the points are $(12,-1,-1,0)$ and $(15,-3,4,1)$. The two twisting primes give the following local residues with derivative factors 2 removed from the minors.

| Prime | Local point | Minor | First tangent | Second tangent |
|---:|---|---:|---:|---:|
| 83 | $(48,75,1,0)$ | 59 | 52 | 34 |
| 3307 | $(2234,2114,1,0)$ | 45 | 161 | 2501 |

All four tangent residues are nonsquares. The quotient is a square in each row. The sign product is positive, consistent with the [explicit rational translation](permission.md#a-case-where-the-complete-move-is-rational). Existence in that example is established by the points.
