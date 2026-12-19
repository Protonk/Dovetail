# Why the first layer suffices here

18 December 2026 · [Report](first-layer.md) · [Earlier tower argument](tower.md) · [Ledger](../CLAIMS.md)

Use the [two fixed curves](row.md). For $p=5,7$ let $K_n/\mathbb Q$ be the degree $p^n$ field in the cyclotomic $\mathbb Z_p$-extension, $K_0=\mathbb Q$. Write
$$
S_n=\operatorname{Sel}_{p^\infty}(E/K_n),\qquad
A_n=\mathrm{Sha}(E/K_n)[p^\infty].
$$
For all $n\ge0$ the following are consequences of the recorded arithmetic and external theorems. The exponent zero denotes the trivial group. The isomorphisms here are of abelian groups.

Curve | $p$ | Rational rank $a$ | Weierstrass degree $\lambda$ | $A_n$
---|---:|---:|---:|---
Stein | 5 | 4 | 4 | $0$
Stein | 7 | 4 | 6 | $(\mathbb Z/7^n)^2$
53771 | 5 | 2 | 4 | $(\mathbb Z/5^{m+n})^2$ for one fixed $m\in\{0,1,2\}$
53771 | 7 | 2 | 2 | $0$

In particular the [previous eventual formula](tower.md) holds from the base with $\nu=2m$. The proof leaves $m$ undetermined. No finiteness of the full Tate–Shafarevich group is assumed.

## Four inputs

Use $\gamma$ of cyclotomic coordinate $1+p$, $T=\gamma-1$ and the ordinary series $F(T)=\sum c_j T^j$ on the trivial Teichmüller branch. Normalize $v_p(p)=1$. The coefficient $c_j$ here is unrelated to the Weierstrass invariant of the same name.

* [Stein at 5 and 7](charles.md) gives $\lambda=4,6$ respectively, with $c_4$ a unit at 5 and $c_4=21\bmod49$ at 7. The four points force all lower coefficients to vanish. At 7 the [first reading](../reports/fable-01/first-run.txt) gives $c_6=4\bmod7$. The [second reading](../reports/fable-01/second-run.txt) supplies the valuation one at index four.
* [53771 at 5](segments.md) gives $\lambda=4$, $c_2=625\bmod3125$ with valuation four. The first two coefficients vanish by the two points and the rank inequality.
* [53771 at 7](switch-input.md) was the remaining entry. The [run](switch-run.txt) gives $c_0,c_1,c_2\equiv0,0,5\bmod7$. The trace is 2. At 3 the good Frobenius polynomial has discriminant $3\bmod7$, a nonsquare. At $239\equiv1\bmod7$ the count is 224, divisible by 7 just once. The [same transvection proof](charles.md#why-a-nonzero-coefficient-caps-rank) gives surjectivity and hence the two exact lower zeros.
* For that run use sign $+1$, the [least period of the fixed model](row.md#sign-and-error-budget), $z_m(x)=2\operatorname{Re}\lambda(x/m)/\Omega^+$ and [the ordinary normalization](charles.md#from-integers-to-coefficients) [IWASAWA@6] [IWASAWA@7]. At denominators 7 and 49, take 50000 terms. Enclose each Fourier half as in [the first computation](charles.md#computing-the-integers) with directed rounding at $10^{-16}$ and omitted bound $2q^{50001}/(1-q)$, $q=\exp(-2\pi/(m\sqrt{53771}))$, rounding the power and base up. The respective costs are at most 1 and 4 billionths per half before scaling. Each interval isolates an integer. Finer classes preserve all binomial weights for indices $0,\ldots,6$ mod 7 because the factorials are units.

In all four cases $F=T^a h(T)u(T)$ with $u$ a unit and $h$ distinguished of degree $\lambda-a=0$ or 2. Thus $\mu=0$. No nontrivial finite character is a zero. Indeed $v_p(\xi-1)\le1/(p-1)$ for $\xi$ of nontrivial $p$-power order. The degree $\lambda\le p-1$ term has valuation at most 1, all nonzero lower terms have positive degree and valuation greater than 1, and higher terms have strictly larger valuation than the degree $\lambda$ term.

## The lattice before imposing local conditions

Use [the argument for the module](tower.md#from-the-series-to-a-module) at each prime. Both curves have good ordinary reduction and full $p$-adic image. The multiplicative prime 117223 on Stein or 17 on 53771 has discriminant valuation 1 or 2 respectively, prime to either $p$. Thus [Skinner–Urban as stated by Stein–Wuthrich](https://wstein.org/papers/mcom2649-iwasawa-alg.pdf#page=22) [IWASAWA@22] identifies the characteristic series up to a unit. [Greenberg, Proposition 4.14](https://arxiv.org/pdf/math/9809206#page=52) [GREENBERG@52] excludes a finite submodule. Consequently $X=(\varinjlim S_n)^\vee$ is free over $\mathbb Z_p$ of rank $\lambda$ with characteristic polynomial $T^a h(T)$ for $\gamma-1$.

As [before](tower.md#from-the-module-back-to-each-layer), $E(K_\infty)[p^\infty]=0$ by normality and surjectivity. Restriction on Selmer groups is injective. At each finite layer the point group gives a quotient of $X\otimes\mathbb Q_p$ fixed by $\gamma^{p^n}$. Since only the central roots can contribute, its dimension is at most $a$. The base points give $a$, so the rank stays $a$. The divisible point groups $E(K_n)\otimes\mathbb Q_p/\mathbb Z_p$ all have the same image $M$ in $S=\varinjlim S_n$. Indeed a finite-index inclusion induces a surjection on these tensor products, and the Kummer maps and restriction give injectivity [IWASAWA@3] [IWASAWA@19].

Put $Y=\ker(X\to M^\vee)$. It is free of rank $\lambda-a$ with characteristic polynomial $h$ for $T$. Since $A_n$ embeds into $S/M=Y^\vee$, the two rows with $\lambda=a$ are finished. Suppose now $\lambda-a=2$. Write
$$
W=TX,\qquad TY\subseteq W\subseteq Y,\qquad
e=\log_p[Y:W]\le \log_p[Y:TY]=v_p(h(0))=v_p(c_a).
$$
Here and below $\log_p$ of a finite index means its integer exponent. The upper bound is 1 on Stein at 7 and 4 on 53771 at 5. It would be an error to replace $TX$ by $TY$ without proof.

Let $\omega_n=(1+T)^{p^n}-1$. In fact $\omega_n X=p^n W$. On $W$ the operator $T$ has the same characteristic polynomial as on $Y$, so $T^2 W\subset pW$ by Cayley–Hamilton. Put $D=\gamma^{p^i}-1$ for $i\ge0$. Then $D^2 W\subset pW$ too. The norm factor
$$
\sum_{j=0}^{p-1}(1+D)^j
=p+\binom p2D+\cdots+D^{p-1}
$$
is $p$ times an automorphism of $W$. After division by $p$ the last term maps into $pW$ since $p\ge5$, and the reduction is identity plus a square-zero operator. Multiplying these factors starting at $\omega_0 X=W$ proves the assertion. For comparison at $p=3$, the rank-two block with polynomial $\Phi_3(1+T)$ has its whole first norm equal to zero.

Write $\Gamma_n=\operatorname{Gal}(K_\infty/K_n)$. The dual of $S^{\Gamma_n}/M$ is $Y/\omega_n X$. Thus
$$
\#(S^{\Gamma_n}/M)=p^{e+2n},\qquad
v_p(\# A_n)=e+2n-d_n,\qquad
p^{d_n}=[S^{\Gamma_n}:S_n].
$$
In particular $A_n$ is finite before appealing to any parity theorem.

## How much can the local test remove?

Use [Greenberg §3, pp.22–24, PDF same](https://arxiv.org/pdf/math/9809206#page=22) [GREENBERG@22] [GREENBERG@23] [GREENBERG@24]. In the restriction diagram the middle global cohomology map is an isomorphism by absence of $p$-power torsion over the tower and inflation–restriction. Hence $S^{\Gamma_n}/S_n$ injects into the product of local restriction kernels, **inside the image of global classes**. At good primes away from $p$ these kernels are zero. At the multiplicative primes the Tamagawa numbers have no $p$-part, since the discriminant valuations are at most 2 and the tower is unramified there. Real places give nothing. At the unique prime over $p$, totally ramified, Lemma 3.4 gives the kernel size
$$\#\widetilde E(\mathbb F_p)[p^\infty]^2.$$

On Stein at 7 the count is 13, so $d_n=0$. On 53771 at 5 the count is 10. The local kernel has order 25. The following extra step cuts the **possible global image** down to at most 5.

1. Let $F$ be the completion of $K_n$ at 5, and $L$ the next one. Choose a nonzero character $\widetilde E(\mathbb F_5)\to \tfrac15\mathbb Z/\mathbb Z$ and compose with reduction on $E(F)$. It is nonzero at the rational point $P=(-5,11)$ because its reduction has nonzero double. In the [cubic coordinates](row.md#checks-on-the-equation) the reduction and double are $(0,3),(4,2)$.
2. By local Tate duality this character gives an element of $H^1(F,E)[5]$. Restriction is adjoint to the point norm. Every norm from $L$ reduces to five times a residue point by total ramification, so the character vanishes on norms. This element dies already over $L$, hence belongs to the local kernel above.
3. Pairing with $P$ therefore maps that kernel onto a group of order at least 5. Yet every element in the global image under consideration pairs to zero with $P$. All other local obstructions vanish, and the sum of local pairings is zero. Thus $d_n\in\{0,1\}$ for every $n$, including zero.

For the duality in these steps, take multiplication by a sufficiently large $p$-power $q$. The local Kummer image $E(F)/q$ is its own orthogonal complement in $H^1(F,E[q])$ under the Weil cup product. This pairs it perfectly with the quotient $H^1(F,E)[q]$. The projection formula for cup products and corestriction of Kummer classes give the norm adjunction. For the sum, lift a global class of order dividing $q$ to $H^1(K_n,E[q])$ and cup with the Kummer class of $P$. Apply Brauer reciprocity. See [Morgan–Smith, Def. 3.1 and proof of Prop. 3.3, pp.10 and 12](https://arxiv.org/pdf/2103.08530#page=10) [PAIRING@10] [PAIRING@12] and [Prop. 6.1, p.40](https://arxiv.org/pdf/2103.08530#page=40) [PAIRING@40], PDF same.

## Parity and the finite test

The [Cassels–Tate pairing](https://arxiv.org/pdf/2103.08530#page=2) [PAIRING@2] on the finite $p$-primary part is perfect alternating. Different primary parts are orthogonal, and there is no divisible $p$-part here. Thus $e+2n-d_n$ is even. At 7 this forces $e=0$. At 5 it forces $d_n$ to be the same for every $n$, fixed by the parity of $e$. Without the point test the values 0 and 2 could alternate undetected.

Each $A_n$ embeds in $(\mathbb Q_p/\mathbb Z_p)^2$, so it needs at most two generators. The alternating pairing makes the two cyclic factors equal. Indeed an element of maximal order pairs with another to that full order, giving a nondegenerate pair and splitting it off. Consequently $A_n\simeq(\mathbb Z/p^{m+n})^2$ with $m=(e-d_0)/2$, giving exactly the bounds at the top.

Finally, finite Kummer [PAIRING@1] gives
$$
v_p(\#\operatorname{Sel}_{p^k}(E/K_n))=ka+2\min(k,m+n)
$$
in the two growing rows, and $ka$ in the other two. Restriction from the base is injective by absence of $p$-torsion upstairs. At 5 and $k=3$ the index from the base to $K_1$ on 53771 is $5^2$ for **each** allowed $m$. At $k=2$ the value $m=2$ could conceal the growth. On Stein the index at 5 is always one. This calculates the index from the module and the local conditions. We have no explicit covering representing a nonzero class on 53771.

Replay the new inputs with `python3 -B experiments/switch.py` and `python3 -B experiments/layer.py`. The [tests](../experiments/test_layer.py) include the zero norm, the missing parity constraint and the two inadequate precision controls. The two [records](switch-run.txt) and [finite checks](layer-run.txt) are compared by `./scripts/check.sh`.
