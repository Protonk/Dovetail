# Which classes come from points?

18 December 2026 · [The question after the cut](component.md) · [Proof and inputs](layers.md) · [Ledger](../CLAIMS.md)

**We can replace “somewhere in the tower” by a question about two finite groups on these equations.** The decisive distinction is what accounts for a Selmer class. On the two curves at 5, even the dimensions of the 5-Selmer groups at every positive layer agree. One curve accounts for all four dimensions by points. The other accounts for two by points and two by Tate–Shafarevich classes.

## The general approach

Suppose a finite layer $K$ of the cyclotomic tower has been chosen. Kummer gives
$$
0\longrightarrow E(K)/pE(K)\longrightarrow\operatorname{Sel}_p(E/K)
\longrightarrow\mathrm{Sha}(E/K)[p]\longrightarrow0 .
$$
The local conditions are built into the middle group. To produce an element on the right, one has to get outside the image on the left. When there is no $p$-torsion, one more dimension than the rank suffices. [The earlier companion example](companions.md#borrowing-a-bound) did this over the rationals by transporting Selmer classes from another curve.

For a whole tower, [Greenberg, pp.7–8](https://arxiv.org/pdf/math/9809206#page=7) [GREENBERG@7] [GREENBERG@8] gives the general strategy under good ordinary reduction, Selmer cotorsion and finiteness of each layer's $p$-primary part. In degree $p^n$ its order eventually has exponent
$$
\mu p^n+(\lambda-r_\infty)n+\nu ,
$$
where $r_\infty$ is the maximum point rank in the tower. A positive difference $\lambda-r_\infty$ forces growth. Three questions precede its use.

1. How big is the Selmer group upstairs? Here the ordinary main conjecture lets us read $\lambda$ from the first unit coefficient, with $\mu=0$.
2. Can the points grow into those dimensions? Look for factors $\Phi_{p^i}(1+T)$ in the characteristic polynomial. A new point direction needs a finite-order character. A factor alone does not supply the point.
3. At which finite layer can the extra classes be seen? Local conditions can remove some of the invariants. The [calculation for these curves](layers.md#how-much-can-the-local-test-remove) handles that loss before using the alternating pairing.

These steps give arithmetic information. None takes a nonzero **complex second derivative** as its input. Compare [Stein–Wuthrich (8.1), p.1780, PDF 24](https://wstein.org/papers/mcom2649-iwasawa-alg.pdf#page=24) [IWASAWA@24]. In analytic rank zero, for a good ordinary prime satisfying their Theorem 7.5, interpolation at the trivial character evaluates the leading term using the complex central value divided by the real period. The ordinary multiplier cancels in the valuation comparison, giving the predicted order of the $p$-primary part with the local and torsion factors included. Here the same interpolation evaluates zero. Differentiating in the cyclotomic variable requires a separate justification for any comparison with differentiation in $s$.

## One success where the points grow

Look again at Stein and Wuthrich's 446d1, at 5. They give the equation and the two base points in [§3.3, p.1766, PDF 10](https://wstein.org/papers/mcom2649-iwasawa-alg.pdf#page=10) [IWASAWA@10]. Their [§7.1, p.1779, PDF 23](https://wstein.org/papers/mcom2649-iwasawa-alg.pdf#page=23) [IWASAWA@23] gives the characteristic series up to a unit as
$$
T((1+T)^5-1)=T^2\Phi_5(1+T).
$$
The rational rank is two. The four other dimensions could all be occupied by new points in the first layer. The authors report finding points by search. Here is one we can check by hand.

Let $\zeta$ be a primitive 25th root of unity, $H=\{1,7,18,24\}$ and $t_i=\sum_{h\in H}\zeta^{2^i h}$. These are in the fixed field of $H$, the degree-five field $K_1$. On
$$
y^2+xy=x^3-x^2-4x+4
$$
take
$$
P=(1-t_1,\ 1-t_0-t_1).
$$
Substitution with $a=t_0,b=t_1$ leaves $2-7b+b^3-3a+3ab+a^2$, which reduces to zero modulo $\Phi_{25}(X)=1+X^5+X^{10}+X^{15}+X^{20}$ at $X=\zeta$. The [exact check](../experiments/layer.py) verifies all five conjugates and their distinct first coordinates. I found the point by screening small integer combinations of the periods in the real embeddings. The proof uses integer polynomial arithmetic.

The good primes 7 and 151 split completely since their classes mod 25 belong to $H$. The [counts](layer-run.txt) are 12 and 163. Their coprimality, with 7 absent from 163 and 151 absent from 12, excludes torsion over $K_1$ by reduction. Thus the nonrational point gives a nontrivial rational representation of the cyclic group of order five on the point space. Its nontrivial irreducible representation has dimension four by irreducibility of $\Phi_5$. This brings the rank to at least six. The authors' characteristic series caps it at six. The entire increase is accounted for.

## A failure on our own curves

I tried freeing the prime in [the proposed implication](component.md). If the two extra complex zeros separate, could we demand a class of order $p$ in a finite layer at a good ordinary prime $p$? **This fails on 53771 at 7.** The equation, the complex disc, and the separated pair are unchanged. The [new run](switch-run.txt) makes the quadratic coefficient a unit at 7. The points exhaust the two dimensions. The failure persists through the entire tower.

Here $K_1$ always denotes the degree-$p$ layer for the indicated column. The complex disc is the same one in [both computations](disc.md). The entries refer only to $\mathrm{Sha}[p^\infty]$.

Curve | Complex pair after removing two central zeros | At 5 in $K_1$ | At 7 in $K_1$
---|---|---|---
Stein | Unresolved within $1/30000$ | Trivial | $(\mathbb Z/7)^2$
53771 | Separated, heights $1.23$ to $1.24$ in absolute value | Order 25 times its base order | Trivial

There is a second failure even if we stay at 5. Let $F_E$ denote the ordinary series. The [five exact masses](row.md#what-the-match-buys) give, for each nontrivial fifth root of unity $\xi$ and common unit root $\alpha$ of $X^2+4X+5$,
$$
F_E(\xi-1)=-5\xi^3/\alpha^2,\qquad
\prod_{\xi\ne1,\ \xi^5=1} F_E(\xi-1)=5^4/\alpha^8.
$$
These are **the same four values**, down to the units. By [interpolation](https://wstein.org/papers/mcom2649-iwasawa-alg.pdf#page=9) [IWASAWA@9] the corresponding complex twist values are nonzero. In the complex product over characters, quotienting out the base factor cancels the very zero whose order we need. The valuation of the displayed product is four on both inputs. The [finite-layer proof](layers.md) accounts for it in two ways,
$$
4=a+\log_5\!\left(\frac{\# A_1}{\# A_0}\right)
=\begin{cases}4+0&\text{Stein},\\2+2&53771.\end{cases}
$$
This equality on the two curves uses $A_n=\mathrm{Sha}(E/K_n)[5^\infty]$. It follows from the independent arithmetic calculation. Substituting the complex order $b$ for $a$ would already assert what we want to prove.

## A finite question to take back

At 5 let the reader see only the dimensions of $\operatorname{Sel}_5(E/K_n)$ for $n\ge1$. Every reply is four on both inputs. Now give the reader the index of restriction
$$
\operatorname{Sel}_{125}(E/\mathbb Q)
\longrightarrow \operatorname{Sel}_{125}(E/K_1).
$$
It is **one on Stein and 25 on 53771**. The [proof](layers.md#parity-and-the-finite-test) works for all three remaining possibilities for the base order on 53771. The raw groups at 5, the marked point images and this higher-precision restriction are different observations.

> For either of the two equations in the table at 5, would a split complex pair force a class in the first layer's 125-Selmer group which does not descend from the rationals?

On these two inputs the new arithmetic test is equivalent to the existence of a class killed by 5 somewhere in the tower, by the table and the index calculation. There is no general descent assertion here. On Stein this implication would cost the missing vanishing theorem. A proposed proof has two controls to survive. It must use what singles out 5, and it must distinguish the source of the four dimensions at 5. An argument that uses only the common masses to force a class would give a false answer on Stein.
