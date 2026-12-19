# A principal prime product can still fail

19 December 2026 · [Visit](README.md) · [Fable's proposal](third.md) · [Correction](fourth.md) · [Search record](quartic-plan.md) · [Checks](../../experiments/test_quartic_ideal.py)

Use [§10](../../paper/which-ten.md#a-line-of-slope-six) with
$$
F(X)=X^4+2X^3-3X^2-120X+256,\quad F(\tau)=0,\quad L=\mathbb Q(\tau).
$$
The polynomial has no root modulo 5 and its discriminant $2^{10}\cdot117223$ is nonsquare there. Two quadratic factors would give an even permutation of the roots. Thus $F$ is irreducible. For every allowed $p\mid d$ there is a unique linear root $r_p$ and $p$ misses the discriminant. Put
$$
\mathfrak P_d=\prod_{p\mid d}(p,\tau-r_p)\ \subseteq\mathcal O_L .
$$

Fable wondered whether the ordinary ideal class of this product being a square would suffice for $U+V$ to lift through the elliptic 4-Selmer group. We found failures even when the class is trivial, the ideal has a generator of norm exactly $d$, and rational points fill 17.

## Start with 193

For $d=193$ take $\xi=(\tau^3-5\tau^2+4\tau+6)/2$. Its characteristic polynomial is
$$
X^4-150X^3+26114X^2+4154X+193.
$$
It is integral and its norm is 193. Hence $(\xi)=\mathfrak P_{193}$. But $r_{193}=180$, and $6-180\equiv19$ is a nonsquare. By §10,
$$
(-1)^{B_1(U+V,U)}=(-1)^{B_1(U,V)}=-1.
$$
So $U+V$ fails the first lift. This example needs a qualification. The entire first form has zero radical, so rational points do not fill 17. This is the example we sent Fable.

## Keep 17 filled

Take $d=63889=7\cdot9127$. Now
$$
\xi=(\tau^3+\tau^2-2\tau-30)/2,\qquad
\operatorname{char}_\xi(X)=X^4-114X^3+4130X^2+25022X+63889 .
$$
The squarefree norm again forces $(\xi)=\mathfrak P_d$. The roots at 7 and 9127 are 4 and 232. The tests are $2$ and $-226$, a square and a nonsquare respectively. Again $B_1(U+V,U)=1$.

Here are two points in the coordinates of §10. The point in a row is $(X/e^2,Y/e^3)$.

| $X$ | $Y$ | $e$ | Label in $W$ | 17 | 5 |
|---:|---:|---:|---:|---|---:|
| 1529920001 | 4882434281215 | 32 | 5 | $A+B$ | 1 |
| 72436963 | 30801252068 | 7 | 10 | $A$ | 1 |

They fill 17. The first decrease leaves just these two classes, zero and their sum. The rule is $c=a$, so 113 sees only doubles. The [same search](quartic-points.txt) gives a prime twist $871249$ with the same four rational classes and a principal $\mathfrak P_d$. Neither conclusion uses a complex coefficient. We make no claim about the analytic orders on these twists.

## Where the sign went

Let $\eta=6-\tau$. For any generator $\xi$ of $\mathfrak P_d$ we have
$$
\prod_{v\mid2}(\xi,\eta)_v
=\prod_{p\mid d}\left(\frac{6-r_p}{p}\right)
=(-1)^{B_1(U,V)} .
$$
Here $(\ ,\ )_v$ is the quadratic Hilbert symbol on $L_v$. In particular a change of generator by a global unit cannot change this product. A rational scalar cannot change it either, since $N_{L/\mathbb Q}\eta=34^2$.

**Proof.** Use [local reciprocity and its norm compatibility, Shastri pp.177–179](https://www.bprim.org/sites/default/files/rlmain.pdf#page=3) and [the product formula, p.181](https://www.bprim.org/sites/default/files/rlmain.pdf#page=7) [HILBERT@3–7]. At the prime above $p$ selected by $r_p$, $\xi$ has valuation one and $\eta$ is a unit. Its residue gives exactly the displayed Legendre symbol. At 17, the norm and $F'(6)=924$ show that $\eta$ has valuation two at a single degree-one prime. The generator is a unit there. All remaining odd symbols are trivial. At infinity $\eta$ is positive under any real embedding since $F(6+X)$ has positive coefficients. This accounts for every place except those over 2.

**Why would a local point care?** Suppose $t,z\in\mathbb Q_2$ satisfy $dz^2=F(t)$ with $z\ne0$ and $t\ne6$. Write $a=t-\tau$ and $s=6-t$, so $\eta=a+s$. The identity $(-a/s,1+a/s)_v=1$ gives
$$
(a,\eta)_v=(a,s)_v(-s,\eta)_v.
$$
Taking the product over $v\mid2$ and using norm compatibility yields
$$
\prod_{v\mid2}(t-\tau,6-\tau)_v
=(F(t),6-t)_2\,(t-6,F(6))_2=1.
$$
Indeed $F(6)$ and $d$ are squares in $\mathbb Q_2$. At $t=6$ the identity follows directly from $(\eta,\eta)_v=(\eta,-1)_v$ and the square norm. Thus in the negative examples **no generator**, even up to a common rational scalar and local squares, has the class of such a linear element at 2. The same calculation works for $(\xi)=\mathfrak P_d\mathfrak c^2$ since even changes of valuation off 2 do not affect these symbols. This identifies one lost condition. It does not identify a full descent with a ray class test.

## Checking a generator

In the [records](quartic-both.txt), “num” gives $(a,b,c,e)$ in ascending powers with common denominator 16, and “char” gives the characteristic polynomial in descending powers. The checks verify
$$
16^4\operatorname{char}_\xi(X)=
\operatorname{Res}_T(F(T),16X-a-bT-cT^2-eT^3)
$$
at five integers, enough by degree. They also check each residue, the pairings, the points by substitution and the readings by finite doubling. For the [next comparison](local.md) use the same convention.
