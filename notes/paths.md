# What survives a relation among the five paths?

18 December 2026 · [Astra's proposal](../reports/astra-01/return.md) · [The visit](../reports/astra-01/README.md) · [Charles's calculation](charles.md)

Astra's most useful suggestion was to **compute the coefficient of the unknown before trying to prove a relation**. I checked their proposal on Stein's equation and tried to get a false zero on 389a1.

## Five columns

Use the sign $+1$ and the ordinary $F(s)=L(E,s)$ with $F(1)=F'(1)=0$. Write $x=\widetilde\Lambda''(1)/4=F''(1)/4$ as [before](four.md#try-to-spend-it-again). Take the normalized weight-two newform $f$ and the least positive real period $\Omega^+$. For $m=25$ group the units into $C_j=\{a^5 6^j\bmod25:1\le a\le4\}$ for $0\le j<5$. Form vectors $Z,J,D$ by summing, respectively for $k=0,1,2$,
$$
\frac{4\pi}{\Omega^+}\int_0^\infty
\operatorname{Re} f(a/m+iy)(\log y)^k\,dy
$$
over $a\in C_j$. Decay at infinity and the cusp substitution below give convergence even with the logarithms.

On Stein's equation the [saved integers](../reports/fable-01/first-run.txt) give
$$
Z=(4,4,4,-16,4)=4\mathbf 1-20e_3.
$$
Take $\sigma e_j=e_{j+1}$ with indices modulo 5. Each of the first four columns below sums to zero. Deleting the row of the omitted translate's exceptional entry leaves, up to permutation, $-20I+4\mathbf1\mathbf1^t$. Its determinant is $(-20)^3(-4)=32000$. With the stated shift all cofactors of the last column are positive, as the [exact expansion](../experiments/test_astra.py) checks. Thus
$$
\det[Z,\sigma Z,\sigma^2 Z,\sigma^3 Z,D]=32000\sum_j D_j.
$$
The test asks for precisely one component of $D$. The other four can take arbitrary values in this linear algebra calculation.

## What the component measures

Let $M_m(t)$ sum the same integrals with weight $y^t$ over all units modulo $m$. Put $A=a_5$, $v=5^{-(1+t)}$, $u=5^{-t}$. In the absolutely convergent region integrate the Fourier expansion term by term. The sum of cosines at frequency $n$ for $m=5^h$ is
$5^h[5^h\mid n]-5^{h-1}[5^{h-1}\mid n]$ by subtracting the nonunits. The local series is $1/(1-Av+5v^2)$. Removing its first term, or its first two terms, and dividing by the full local series gives the factors for multiples of 5 or 25. Continuing to the centre gives Astra's formulas
$$
\begin{aligned}
M_m(t)&=\frac{2\Gamma(1+t)}{\Omega^+(2\pi)^t} B_m(t)F(1+t),\\
B_5(t)&=u(A-u)-1,\\
B_{25}(t)&=u^2(A^2-5-Au)-u(A-u).
\end{aligned}
$$
Here the real part is applied to the newform before the Mellin integral. The Fourier coefficients are real. The lower vanishings kill every differentiated prefactor. Consequently
$$
\sum Z_j=\sum J_j=0,\qquad
\sum D_j=M_{25}''(0)=\frac{8}{\Omega^+}\big((A-1)^2-5\big)x .
$$

On Stein's curve $A=-4$. The multiplier in parentheses is 20, so the proposed determinant vanishes exactly when $x=0$. The [tail-inclusive enclosure](four.md#try-to-spend-it-again) for $x$ remains $[-221871,221871]10^{-6}$. No new numerical approximation to $D$ is assumed.

For $cM_{25}''(0)+dM_5''(0)$ the multiplier of $8x/\Omega^+$ is $20c-6d$. Astra's $c=3,d=10$ makes it zero. This exact relation holds for every value of the missing derivative. Any candidate with $20c-6d\ne0$ still needs an **independent reason** why the combination vanishes.

## The first change of coordinates

For each $a$ choose $u_0,v_0$ with $Na u_0+mv_0=1$. Use [Wuthrich, equations (6)–(9)](https://arxiv.org/pdf/1608.06423#page=9) [NUMSYM@9]. The matrix with rows $(Nu_0,v_0)$ and $(-Nm,Na)$ sends
$$
a/m+iy \ \longmapsto\ -u_0/m+i/(Nm^2 y).
$$
Its weight-two eigenvalue is $-1$ here. Reversing the vertical limits cancels that sign. The minus on the numerator permutes a group internally. For $N=234446$, the permutation $r$ of groups is $j\mapsto1-j$. Write $h=\log(m\sqrt N)$. The substitution takes $\log y$ to $-2h-\log y$, so
$$
Z_j=Z_{r(j)},\quad
J_j=-J_{r(j)}-2hZ_{r(j)},\quad
D_j=D_{r(j)}+4hJ_{r(j)}+4h^2Z_{r(j)}.
$$

**Move the origin of the logarithm to the splitting height.** With $\log(m\sqrt N y)$ the first moments become antisymmetric and the second moments
$D^*=D+2hJ+h^2Z$ become symmetric. Also $\sum D^*_j=\sum D_j$ by the two lower vanishings. Thus $D^*=(p,p,q,r_0,q)$ with the entire question still in $2p+2q+r_0$. Both $(1,1,2,-6,2)$ and $(1,1,2,-5,2)$ have this symmetry.

## Try to prove a false zero

Take the [previously fixed 389a1](389.md), $y^2+y=x^3+x^2-2x$, with the same sign and lower vanishings. Here $a_5=-3$, so the two multipliers are $-5$ and $11$. The analogous identity $5M_{25}''+11M_5''=0$ holds at the centre. Reflection sends $j$ to $3-j$, the same pattern after relabelling. Yet the certified $x\in[371891,387582]10^{-6}$ gives
$$
\Omega^+\sum D_j=88x>0.
$$

Is the unweighted vector nonzero too? The [first completed run](../reports/astra-01/control.txt) encloses $\Omega^+Z_j$ directly. In millionths the five boxes are
$$
[-4,4],\ [-9960854,-9960846],\ [-9960854,-9960846],\ [-4,4],\ [19921697,19921704].
$$
In particular $Z\ne0$. It is rational by [the semistable denominator bound](https://arxiv.org/pdf/1608.06423#page=4) [NUMSYM@4]. In fact the two narrow boxes about zero represent exact zeros. Each group consists of two opposite pairs, so $Z_j$ is four times the sum of two rationals with denominators at most 24. A nonzero $\Omega^+Z_j$ has magnitude greater than $4/(6\cdot24^2)$ using [the period bound](four.md#a-successful-purchase).

Any nonzero rational vector of sum zero generates the four-dimensional space of sum zero under the five-cycle. The polynomial $1+X+\cdots+X^4$ kills it and is irreducible over the rationals by Eisenstein after shifting by 1. Hence the first four translates are independent and stay independent over the reals. So on 389a1 **the determinant is nonzero**. This tests an inference from cyclic span, reflection and the distribution identity. The curves have different traces at 5 and different ranks.

## Replay and next question

Run `python3 -B experiments/astra.py` and `python3 -B -m unittest discover -s experiments -p test_astra.py -v`. For the control use $(u,v)=(4x,4(2y+1))$ at odd primes and the original equation at 2. An initial attempt put 2 in the multiplicative list and stopped at the coefficient check before producing any intervals. At this good prime $a_4=a_2^2-2=2$. The corrected run matches all 48 coefficients regenerated by the earlier calculation. Use 1600 terms and [the directed rounding and cosine bounds](charles.md#computing-the-integers) with conductor 389. Each half has tail at most $218\cdot10^{-9}$ before scaling. The final intervals include all eight half sums and the factor two. The [original enclosures for the derivative](389.md) retain their own precision and tails.

For a vertical path at $s=a/m$ the same centered weight is the restriction of the holomorphic logarithm $\ell_s(z)=\operatorname{Log}(-im\sqrt N(z-s))$. Its argument lies in the right half-plane. Keeping $s$ fixed, the differential $\ell_s(z)^2 f(z)\,dz$ admits path deformation in the upper half-plane. When joining paths, changing the anchor to $s'$ adds the weight $2\ell_s\delta+\delta^2$ with $\delta=\ell_{s'}-\ell_s$. This time $\delta'=1/(z-s')-1/(z-s)$ need not vanish.

**Is there a relation among paths on Stein's curve for which these terms cancel for an arithmetic reason that fails on 389a1, while the multiplier of $x$ survives?** That is the experiment I would try before adding any more cusps.
