# What does a common sign hide?

18 December 2026 · [First layer](first-layer.md) · [Frozen input](common-sign-input.md) · [First run](common-sign-run.txt) · [Ledger](../CLAIMS.md)

**Even all four ordered pairwise tensor products of our two curves leave the central zero undecided.** We can keep those products, the signs of both functional equations and both local curves at 5 and 7, and lose both central zeros. The new input is a single quadratic character.

## What to take from the paper

For the later attempt to do the selection in Lemma 5.5 without a coin, start with [the two sums on 8 and 9](signs.md).

[Gu's v1, Theorems 1.3–1.4, p.2](https://hexagonmath.org/pdf/2612.02573v1#page=2) [GU1@2] starts with a degree-101 pair with opposite coefficients on a sparse set of primes. The statement about primitive factors is separate. [Gu and Iskander's v4, pp.2–3](https://hexagonmath.org/pdf/2612.02573v4#page=2) [GU4@2] [GU4@3] changes the scope substantially. All page numbers here are the same in print and PDF.

* **What is observed?** Write $w_p$ for the column of prime coefficients of several functions in unitary normalization. The matrix in Theorem 1.3 sums $w_p w_p^*/p$. A common sign $w_p\mapsto\epsilon_p w_p$ is invisible term by term. In every integer degree at least five, under their local parameter condition, the authors characterize the possible leading matrices for distinct primitive functions. [Definition 4.1 and the calculation on pp.8–9](https://hexagonmath.org/pdf/2612.02573v4#page=8) [GU4@8] [GU4@9] separate the common signs from small corrections. Those corrections do affect the summands. Their cost in the leading-matrix argument is summable.
* **What did the coin decide?** In [Lemma 5.5, pp.15–16](https://hexagonmath.org/pdf/2612.02573v4#page=15) [GU4@15] [GU4@16] the proof uses independent equally weighted signs to obtain cancellation estimates (36)–(39) simultaneously, then fixes signs. This is an existence argument concerning a choice of coefficients. It supplies no probability distribution on curves. Our calculation below uses one prescribed character. It makes no claim to reproduce those bounds.
* **What else survives?** In Theorem 1.4, in integer degrees at least eleven the pair can even have primitive entire twists with all completed zeros on the critical line for every primitive Dirichlet character. The mixed sum still has the same leading term as the diagonal sums. This gives no equality of the individual twist values. For a separate comparison fix real $d>4$ and sufficiently large $Q$ in equation (105). [Theorem 14.1, p.50](https://hexagonmath.org/pdf/2612.02573v4#page=50) [GU4@50] gives only simple zeros on the line, and [Theorem 15.4, p.53](https://hexagonmath.org/pdf/2612.02573v4#page=53) [GU4@53] gives none there, with the same completion factor and even reflection. **Both** are nonzero at the center. An even function cannot have a simple central zero.

These are statements of the preprint. I have not audited its proof or run its separate Lean development. [Question 19.4, p.73](https://hexagonmath.org/pdf/2612.02573v4#page=73) [GU4@73] explicitly leaves the general degree-two orthogonality problem open. Our curves are modular of degree two. The authors distinguish the known automorphic results in §4.3 [GU4@9]. The following argument is independent of their theorems.

## Keep the tensor products on the two actual curves

Use [Stein and 53771](row.md). For a prime $\ell$, let $V_i$ be their rational $\ell$-adic Tate modules, $i=1,2$. Twist both curves by $D=-199$ and write $\chi=\chi_D$. For $v^2=u^3+Au^2+Bu+C$ take the [fixed twisted equations](common-sign-input.md). The change of coordinates $(u,v)\mapsto(Du,D\sqrt D\,v)$ from the original to the twist is defined over $\mathbb Q(\sqrt D)$. Conjugating it changes it by negation. Thus
$$
V_i^D\simeq V_i\otimes\chi,\qquad
V_i^D\otimes V_j^D\simeq V_i\otimes V_j
$$
for every $i,j$ because $\chi^2=1$. This includes the diagonal and hence the symmetric squares. It holds on restriction to every decomposition group.

For $p\ne199$, $a_p(E_i^D)=\chi(p)a_p(E_i)$. Consequently every individual product of the two prime coefficients is unchanged, including squares. In the paper's normalization $w_p=(a_p(E_1),a_p(E_2))^t/\sqrt p$. Even exact partial sums with 199 omitted agree. At 3 the traces change from $(-3,1)$ to $(3,-1)$. Changing only the first sign would reverse the mixed term.

At 199 both original curves have good reduction with traces $(-20,-7)$. The twisted traces are zero. For $\ell\ne199$ inertia acts by the same nontrivial quadratic character on both twisted modules, so the individual invariant spaces vanish while the tensor product is unramified. Multiplying traces on the two separate invariant spaces would give zero where the trace on the invariant tensor product is 140. This explains the finite exception in the prime sums.

## What changed at the center

The choice of $D$ preserves both local isomorphism classes at 5 and 7 since it is a nonzero square modulo each. For each original conductor $N$, the new conductor is $ND^2$, congruent to $N$ mod 25, and the new root number is $+1$ since $\chi(-N)=1$. Use [Radziwiłł–Soundararajan, p.2, PDF 2](https://www.math.mcgill.ca/radziwill/QuadraticTwists.pdf#page=2) [TWISTS@2] shifted back to center 1.

Original curve | Original $L(1)/2$ | Twisted conductor | Twisted $L(1)/2$
---|---:|---:|---:
Stein | $0$ | 9284296046 | $[0.908076,0.908078]$
53771 | $0$ | 2129385371 | $[0.148019,0.148020]$

The choice was recorded at `e18d7b2` before measuring the [two intervals](common-sign-run.txt). No table data. For each original coefficient list use $M=380000$, $q=\exp(-2\pi/(199\sqrt N))$ and the even-sign [split integral](arithmetic.md),
$$
\frac{L(E_i^D,1)}2=\sum_{n=1}^M \frac{a_n(E_i)\chi(n)}n q^n+R,\qquad
|R|\le\frac{2q^{M+1}}{1-q}.
$$
Use the existing rational square-root and $\pi$ bounds and alternating exponential degrees 9 and 8. Powers and summands are rounded outwards at $10^{-16}$. The reported intervals include the tails, at most $10^{-6}$ each. Replay with `python3 -B experiments/common_sign.py`. The [tests](../experiments/test_common_sign.py) check the record and direct point counts at small good primes.

A reader given the conductors, individual traces or the previously established double zeros can immediately distinguish these files. Neither twist stays in the double-zero family. Thus this test cannot settle the [125-Selmer question](first-layer.md#a-finite-question-to-take-back). It suggests an audit for any proposed proof using pairwise products. **At what step is the common quadratic character detected, and does that step still convey information after the double zero has been supplied?**
