# What occupies the other two dimensions?

18 December 2026 · [The comparison](component.md) · [Fifth digit](segments.md) · [Ledger](../CLAIMS.md)

Let $K_n$ be the degree $5^n$ field in the cyclotomic $\mathbb Z_5$-extension $K_\infty/\mathbb Q$, starting with $K_0=\mathbb Q$. Put
$$S_n=\operatorname{Sel}_{5^\infty}(E/K_n),\qquad
A_n=\mathrm{Sha}(E/K_n)[5^\infty].$$

On the two specific [equations](row.md), the calculations and external theorems below give the following conclusions.

Curve | Rank at **every** $n$ | $A_n$ | $\varinjlim A_n$ under restriction
---|---:|---|---
Stein | 4 | zero for every $n$ | zero
53771 | 2 | finite for every $n$, order $5^{2n+\nu}$ for all sufficiently large $n$ | $(\mathbb Q_5/\mathbb Z_5)^2$ as a group

At this stage the integer $\nu$ and the starting layer for the formula were undetermined. [The subsequent local calculation](layers.md) gives the formula from $n=0$ and restricts $\nu$ to $0,2,4$. These assertions concern the 5-primary parts only. We do not assume finiteness of the full Tate–Shafarevich groups or complex BSD.

## From the series to a module

Write $\Gamma=\operatorname{Gal}(K_\infty/\mathbb Q)$, $\Lambda=\mathbb Z_5[\![\Gamma]\!]=\mathbb Z_5[\![ T ]\!]$, $\gamma=1+T$ with cyclotomic coordinate 6. Let $S=\varinjlim S_n$ and let $X=S^\vee$ be its Pontryagin dual. Use [Stein–Wuthrich §6, pp.1775–1776, PDF 19–20](https://wstein.org/papers/mcom2649-iwasawa-alg.pdf#page=19) [IWASAWA@19] [IWASAWA@20]. The ordinary Selmer dual is a finitely generated torsion $\Lambda$-module.

Use [Skinner–Urban as stated in Theorem 7.5, p.1778, PDF 22](https://wstein.org/papers/mcom2649-iwasawa-alg.pdf#page=22) [IWASAWA@22]. This is the additional input beyond [Charles's rank inequality](charles.md#why-a-nonzero-coefficient-caps-rank).

* Good ordinary at 5 follows from $a_5=-4$ on both. Both have nonintegral $j$ and full 5-adic image, by [the original counts](charles.md#why-a-nonzero-coefficient-caps-rank) and [the new counts](row.md#checks-on-the-equation).
* At 117223 on Stein and 17 on the control, reduction is multiplicative with minimal discriminant valuation respectively 1 and 2. Neither is divisible by 5. The ramification criterion just below Theorem 7.5 gives the extra prime in each case.

Thus the characteristic series of $X$ is the ordinary $F(T)$ up to a unit. By [the first five coefficients](segments.md) and Weierstrass preparation this gives $\mu=0,\lambda=4$. In the elementary decomposition up to finite kernel and cokernel there is no $\Lambda/(5^e)$ summand. Each remaining $\Lambda/(g^e)$ for $g$ distinguished contributes a free $\mathbb Z_5$-module of rank $e\deg g$ on which $T$ has characteristic polynomial $g^e$. Consequently $X$ is finitely generated over $\mathbb Z_5$ of rank four. On $V=X\otimes_{\mathbb Z_5}\mathbb Q_5$ the characteristic polynomial of $\gamma-1$ is exactly the distinguished degree-four factor of $F$. On Stein, Kato's divisibility alone suffices here since the four points already require a factor $T^4$.

A finite submodule would disappear upon tensoring. To deal with it use [Greenberg, Proposition 4.14, p.52, PDF 52](https://arxiv.org/pdf/math/9809206#page=52) [GREENBERG@52]. Cotorsion holds as above and $E(\mathbb Q)[5^\infty]=0$ by residual surjectivity. Hence $S$ has no proper $\Lambda$-submodule of finite index. Dually $X$ has no nonzero finite $\Lambda$-submodule. Its $\mathbb Z_5$-torsion would be such a submodule, so $X$ is free of rank four **over $\mathbb Z_5$**.

Here Greenberg's classical local conditions [GREENBERG@4] [GREENBERG@13] agree with the direct limit. Global and local cohomology with discrete coefficients commute with passage up the tower. A class at a finite layer has only finitely many possibly nonzero local obstructions. Each finite place has finitely many places above it in this tower, by total ramification at 5 and the infinite order of the pro-5 part of Frobenius elsewhere. Real places have no 5-primary obstruction. Thus vanishing of all local obstructions in the limit is witnessed at a common finite layer.

## From the module back to each layer

The [Kummer sequence](https://wstein.org/papers/mcom2649-iwasawa-alg.pdf#page=3) [IWASAWA@3] [GREENBERG@4] gives
$$0\longrightarrow M_n=E(K_n)\otimes\mathbb Q_5/\mathbb Z_5
  \longrightarrow S_n\longrightarrow A_n\longrightarrow0.$$
There is no 5-power torsion over $K_\infty$. A nonzero subspace of $E[5]$ fixed over this normal extension would be Galois stable, hence all of $E[5]$ by irreducibility. The full residual image cannot factor through a pro-5 group. Thus restriction $S_n\to S$ is injective by inflation–restriction.

Write $a$ for the rational rank, four or two as [already certified](segments.md). The eigenvalues of $\gamma-1$ on $V$ are
$$
(0,0,0,0)\quad\text{or}\quad (0,0,T_+,T_-)
$$
respectively, with $v_5(T_\pm)=2$ by [the calculation at 5](component.md#the-two-roots-at-5). In particular $1+T_\pm$ cannot have finite order. Dualizing $M_n\hookrightarrow S$ and tensoring gives a quotient of $V$ of dimension $\operatorname{rank}E(K_n)$ fixed by $\gamma^{5^n}$. It has dimension at most the algebraic multiplicity $a$ of the eigenvalue 1 of $\gamma$. Rational points supply the lower bound. This also proves semisimplicity at 1 because already the quotient for $n=0$ has dimension $a$.

The inclusions of point groups have finite index modulo torsion. They give surjections on the divisible $M_n$ and injections by the Selmer restriction just proved. Thus every $M_n$ has the **same image** $M_0$ in $S$. Now $A_n$ injects into $S/M_0$, and their increasing union equals that quotient. Its dual
$$Y=\ker(X\longrightarrow M_0^\vee)$$
is free over $\mathbb Z_5$ of rank $4-a$ as a submodule of a free module. This proves the last column and the assertion for every layer on Stein. A dimension count alone would allow, for instance, an extra $\Lambda/(5,T)$ summand in $X$. This is exactly where Proposition 4.14 matters.

On 53771 the dual of $A_n$ is a quotient of $Y/(\gamma^{5^n}-1)Y$. The latter is finite of order $5^{2n+4}$. Indeed its determinant has valuation
$$
\sum_{\pm} v_5((1+T_\pm)^{5^n}-1)=2(n+2)
$$
since taking a fifth power raises each initial valuation 2 by one at every step. This supplies finiteness and an upper bound, with no claim of surjectivity from $S_n$ onto all invariants. Apply [Greenberg, pp.7–8, Theorem 1.10](https://arxiv.org/pdf/math/9809206#page=8) [GREENBERG@7] [GREENBERG@8]. Good ordinary reduction, cotorsion and finite $A_n$ at **all** layers have now been checked. The growth coefficient is $\lambda-\max_n\operatorname{rank}E(K_n)=4-2=2$ and $\mu=0$, giving the eventual formula above.

The theorem inputs are external. Replay the finite inputs with `./scripts/check.sh`. For the two different steps read `./scripts/read GREENBERG 52` and `./scripts/read GREENBERG 8`.
