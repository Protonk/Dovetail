# What is lost at a cut?

18 December 2026 · [Astra's five paths](paths.md) · [Interval proof and replay](contrast.md) · [Ledger](../CLAIMS.md)

**The twenty paths can be joined to twenty copies of the base path.** On Stein's equation the second moment of the joined paths tends to zero as the cut goes to infinity. There is a curve of conductor 997 on which exactly the same thing happens and Bob has to write two. At the fourth moment the limit detects the derivative we want. The error at the cut tends to zero in both cases.

## Three readings from Ricci flow

1. **Which component?** On normalized Kähler–Ricci flow, [Phong and Sturm, (3.4)–(3.7), p.8](https://arxiv.org/pdf/math/0412185#page=8) [PHONGSTURM@8] project the gradient $V$ of a Ricci potential onto the holomorphic vector fields. The spectral estimate controls $V-\pi_t V$. For what it misses they have $\|\pi_t V\|^2=\operatorname{Fut}(\pi_t V)$. The functional on the right is independent of the metric in the class. When it vanishes identically, that component vanishes at each time. The identity leaves room for a large complementary component. For us, writing the squared norm of the constant projection as $(\sum D_j)^2/5$ supplies no second way to evaluate it.
2. **What does one cut cost?** In [Perelman's surgery paper, §8.1, pp.20–21](https://arxiv.org/pdf/math/0303109#page=20) [PERELMAN@20] [PERELMAN@21] the relevant test function is a minimizer for the lowest eigenvalue $\lambda$ of $-4\Delta+R$ after surgery. Its mass is small on the cap. He compares an extension cost of order $h^4$ with a volume loss at least $h^3$ at cutoff radius $h$. For normalized initial data and a surviving component where scalar curvature is not strictly positive, the lemma allows the cutoff to be chosen for any prescribed positive continuous $\xi$ so that $\lambda^--\lambda^+\le\xi(V^--V^+)$. This allows a loss at an individual cut.
3. **Can the total error disappear?** [Yi Lai, (5.6), p.20](https://arxiv.org/pdf/2004.05291#page=20) [LAI@20] transfers the conjugate heat kernel backwards across surgeries on the approximating flows, keeping only the surviving part. This gives mass at most one. In the singular flow, under [Theorem 5.1 and Proposition 5.4](https://arxiv.org/pdf/2004.05291#page=25) [LAI@19] [LAI@25], one has normalized initial data and a curvature bound on a backward neighbourhood of the pole. [Theorem 5.5 and Corollary 5.6, pp.27–28](https://arxiv.org/pdf/2004.05291#page=27) [LAI@27] [LAI@28] control flux across the boundaries and mass outside the retained domains. With $m>1$ the loss per time interval is $O(\delta^{2m})$ and there are $O(\delta^{-2})$ intervals. Sending $\delta$ to zero recovers mass **exactly one** at each earlier time. The intervals in that proof need not be surgery times.

The last proof suggested a test. Move the cut until the error there disappears. What remains in the interior? The arithmetic below uses the [Euler factors and Fricke relation](arithmetic.md). It assumes no geometric flow on an elliptic curve.

## An actual join

Use a normalized weight-two newform $f$ with real coefficients, sign $+1$, good reduction at 5 and $L(E,1)=0$. Write $N$ for the conductor, $\Omega^+$ for the least real period. For each reduced $s=a/m$ take
$$
\ell_s(z)=\operatorname{Log}(-im\sqrt N(z-s)),\qquad
\omega_{s,k}=2\pi f(z)\ell_s(z)^k\,dz/i.
$$
Use the right-half-plane logarithm and set $m=1$ at $s=0$. On a vertical path $\ell_s$ is real. Take the twenty units $1\le a<25$ and $s=a/25$. Go from $s$ to $P=iY$, change the logarithm there and go back to 0. Define
$$
J_k(P)=\operatorname{Re}\sum_s\left(\int_s^P\omega_{s,k}+\int_P^0\omega_{0,k}\right),
\qquad C_k(P)=\operatorname{Re}\int_P^{i\infty}\sum_s(\omega_{s,k}-\omega_{0,k}).
$$
Take the paths vertical near the cusps. Holomorphy on the upper half-plane and cusp decay give path independence with fixed anchor. Thus $R_k=J_k(P)+C_k(P)$ is independent of the cut. It is the sum of the original twenty integrals to infinity less twenty base integrals. At $k=2$ the correction uses exactly $2\ell_0(\ell_s-\ell_0)+(\ell_s-\ell_0)^2$. On the common tail $f(iy)=O(e^{-2\pi y})$ and each logarithm is $O(1+\log y)$. Hence $C_k(iY)\to0$ as $Y\to\infty$ for every fixed $k$. This argument works for both equations.

In fact $C_k(iY)>0$ for $k=2,4$ and all sufficiently large finite $Y$. Put $L=\log(\sqrt N y)$. Then $\ell_s(iy)=L+\log25+\operatorname{Log}(1+is/y)$, so the leading term in the real part of $\ell_s^k-\ell_0^k$ is $k(\log25)L^{k-1}$. The normalized Fourier expansion starts with $e^{-2\pi y}$, hence $f(iy)>0$ high enough on this axis. Even when $R_2=0$ the finite join still owes the correction.

## What remains

Put $u=\log(\sqrt N y)$, $d=\log 5$, $A=a_5$ and
$$
H(u)=2\pi y f(iy),\qquad
G(u)=\frac{2\pi y}{25}\sum_{a\bmod25}^*\operatorname{Re}f((a+iy)/25).
$$
The vertical coordinate on each of the twenty paths is $y/25$. Thus $u$ is the centered logarithm on every path. With $\mu_k(H)=\int_{\mathbb R} u^k H(u)\,du$ we have $\mu_k(H)=\widetilde\Lambda^{(k)}(1)$, $R_k=\mu_k(G-20H)$, and $\mu_2(G)=(\Omega^+/2)\sum_j D_j^*$ in [Astra's normalization](paths.md). The lower vanishings give $\mu_2(H)=L''(E,1)=4x$.

Here the [two Euler factors](paths.md#what-the-component-measures) have a pointwise version. Summing cosines gives $25[25\mid n]-5[5\mid n]$. Writing $q=e^{-2\pi y}$, the sum for $G/(2\pi y)$ is
$$
\sum_{n\ge1} a_{25n}q^n-\tfrac15\sum_{n\ge1}a_{5n}q^{n/5}.
$$
Apply $a_{5n}=A a_n-5a_{n/5}$ twice, with nonintegral indices giving zero. This yields
$$
G(u)=(A^2-4)H(u)-A\{H(u-d)+H(u+d)\}.
$$
For Stein, $A=-4$. The three coefficients are $4,12,4$ and add to **twenty**. In particular
$$
G(u)-20H(u)=4\{H(u-d)-2H(u)+H(u+d)\}.
$$
The right side is a second difference. Its sum along $u+jd$ for $-K\le j\le K$ consists of the two end differences times four. They vanish in the limit by cusp decay at both ends. But inserting a weight changes what cancels. Move the shifts onto $u^k$ by change of variables. All integrals converge absolutely.

Weight | Result after moving the shifts | Integral against $H$
---|---|---
$1$ | $0$ | $R_0=0$
$u^2$ | $8d^2$ | $R_2=8d^2\mu_0(H)=0$
$u^4$ | $48d^2u^2+8d^4$ | $R_4=48d^2 L''(E,1)$

The second moment cancellation spends only the central zero. At the fourth moment the boundary still disappears, yet an interior term survives with a **nonzero multiplier**. Proving $J_4(iY)\to0$ independently would now suffice. Nothing in the estimate on $C_4$ proves it.

## Keep the five groups separate

I [fixed a control](join-input.md) with $a_5=-4$, $y^2+y=x^3-4x^2$. The [first run](join-run.txt) and [interval proof](contrast.md) give even sign, exact central zero and $x>0.87$. It has the same reflection $j\mapsto1-j$ as Stein. Thus the successful cut estimate, the full second-difference identity and $R_2=0$ coexist with $R_4>0$. On [389a1](paths.md#try-to-prove-a-false-zero) even the sum of the three coefficients was different, eleven.

One might try to retain the extra equality $Z_2=Z_0$ on Stein's curve. These are the $B,A$ entries on [Fable's board](../reports/fable-01/board.md). I tried carrying just this equality through the change of weight. Here are outward bounds from the [second calculation](contrast-run.txt).

Equation | Unweighted $Z$ | $\Omega^+(D_2^*-D_0^*)$ | $(\Omega^+/2)\sum D_j^*=80x$
---|---|---|---
Stein | $(4,4,4,-16,4)$ | $(185,186)$ | $[-270492,270484]10^{-12}$
Conductor 997 | $(-4,-4,8,-8,8)$ | $(183,184)$ | $(72,73)$

So the extra equality **fails** after weighting on the very curve that supplied it. In particular $D^*$ is substantial even though its constant component may vanish. The new interval gives $|x|<3.4\cdot10^{-9}$ on Stein's equation. Both orders 2 and 4 remain open.

**What could evaluate the constant component a second way, using information the twenty-path sum discards?** A useful answer should explain why it permits the large difference between groups 2 and 0, and where it would fail on 997. The three readings separate the work of shrinking the boundary from the work of recognizing a particular projection in the interior.
