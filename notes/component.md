# What survives the cut?

18 December 2026 · [Return](archive/return.md) · [The joined paths](join.md) · [Ledger](../CLAIMS.md)

The question from [Phong and Sturm](join.md#three-readings-from-ricci-flow) was whether we could compute the surviving component a second way, using an invariant defined independently of the cut. I found an arithmetic quantity that passes a much harder test than the earlier control. **The identity connecting it to the complex component is missing.**

I looked for a second curve with the entire unweighted row $(4,4,4,-16,4)$. The [curve of conductor 53771](row.md) even has the same five exact masses at 5. It has a strictly positive complex second derivative. The row therefore cannot be the invariant we want.

Now count four zeros on each side. On the complex side use the [disc of radius $7/5$ about 1](disc.md). At 5 use the open unit disc in the ordinary variable $T$. Remove the two central zeros already known on both curves in each disc, retaining multiplicities. Here is what remains.

Input | Complex pair in $s-1$ | Pair at 5 in $T$ | 5-primary Tate–Shafarevich groups in the cyclotomic tower
---|---|---|---
Stein | Both within $1/30000$ of zero, possibly zero | $0,0$ exactly | Zero on every finite layer
53771 | $\pm it$ with $1.23<t<1.24$ | Two distinct roots $T_\pm\equiv\pm50\bmod125$ | Finite, eventually growing by a factor 25 per layer

The last column comes from [the Selmer module and Greenberg's results](tower.md). It makes a smaller demand possible.

> If Stein's remaining complex pair separates, must **one** finite layer of its cyclotomic $\mathbb Z_5$-extension contain a nonzero Tate–Shafarevich class killed by 5?

A yes would suffice. Such a class is a torsor under the curve, soluble at every completion of that layer and without a point over the layer itself. We need no prescribed growth rate, layer or identification of a complex number with a 5-adic one. On 53771 the antecedent and consequent both hold. On Stein the consequent is already excluded. Proving the implication here would settle the remaining complex order. The calculation gives no construction of that class from a split pair.

## The two roots at 5

Normalize $v_5(5)=1$ and write $F(T)=\sum c_kT^k$ as in [the computation](segments.md). Both series have Weierstrass degree four, since $c_4$ is a unit and all lower coefficients are divisible by 5. The exact lower vanishings come from the points and the rank bound. Thus on Stein all four roots coincide at zero. On 53771 write $F(T)=T^2 H(T)$. The [last three coefficients](segments-run.txt) give
$$
(c_2,c_3,c_4)\equiv(625,1250,2401)\pmod{3125},\qquad
H(25z)/625\equiv 1+z^2\pmod5.
$$
Terms of $H$ of degree at least three contribute multiples of 5 after this scaling and tend to zero on the closed integral disc. Hensel lifts of $2,-2$ give the two asserted roots. The two roots have valuation 2. The comparison would look quite different after stopping at four digits.

For **every** $\xi$ of order $5^i$, $i\ge1$, both curves give
$$
v_5(F(\xi-1))=4v_5(\xi-1)=1/5^{i-1}.
$$
Indeed $v_5(\xi-1)\le1/4$. The term of degree four strictly dominates, using the two exact lower zeros and divisibility at degrees two and three. Higher coefficients are integral. The two series can differ in value. Even an infinite list of these valuations misses the split.

## An arithmetic scalar

The symmetry in the five paths extends to arbitrary $m=5^n$. By [the two Fourier sums](charles.md#computing-the-integers) the involution $x\mapsto(Nx)^{-1}$ preserves $z_m(x)$ and its lower term. On grouped exponents it acts by $j\mapsto\beta-j$, where $6^\beta=\langle N\rangle^{-1}$ and the brackets remove the Teichmüller factor. This follows by reducing at each level, or by solving $(N6^\beta)^4=1\bmod 5^n$ for $\beta\bmod5^{n-1}$. Pushing the measure through this reflection gives
$$
F(T)=(1+T)^\beta F((1+T)^{-1}-1).
$$
With $c_0=c_1=0$, comparison at degree three gives $2c_3=(\beta-2)c_2$. On 53771, $\beta\equiv2601\bmod3125$, predicting $c_3\equiv1250$ as observed. The tests also reject using the first reflection $1-j$ unchanged on Stein at denominator 125. Noncentral roots pair under inversion of $1+T$, whose only fixed point in this disc is $T=0$.

On the [four-dimensional space](tower.md#from-the-series-to-a-module) $V$ from the dual Selmer group set
$$
B=\frac{\log(\gamma\mid V)}{\log_5\kappa(\gamma)},\qquad
D_5=-\tfrac12\operatorname{Tr}(B^2),
$$
where $\kappa$ is the pro-5 cyclotomic character, $\kappa(\gamma)=6$. This definition uses only the Galois action. The matrix logarithm converges since $\gamma-1$ has all eigenvalues of positive valuation or zero. Replacing $\gamma$ by $\gamma^u$ for $u\in\mathbb Z_5^\times$ scales both logarithms by $u$, first for integer powers and then by continuity.

The theorem identifying the characteristic polynomial and the reflection give eigenvalues $0,0,\ell,-\ell$ for $B$, with $\ell=\log_5(1+T_+)/\log_5(6)$ or zero. Consequently $D_5$ is the product of the remaining two eigenvalues. Equivalently it is the determinant on the kernel of any two-dimensional trivial quotient, or $\operatorname{Tr}(\bigwedge^2 B)$. On Stein the entire action on $V$ is trivial by the four independent points. On 53771, $\log_5(1+T_\pm)\equiv T_\pm\bmod 5^4$ and $\log_5(6)\equiv5\bmod25$. Thus
$$
D_5(\text{Stein})=0,\qquad D_5(53771)\equiv25\bmod125.
$$
For these two inputs its nonvanishing is equivalent to the presence of the two dimensions coming from the Tate–Shafarevich groups in [the last column](tower.md). We have not assumed this equivalence on other curves.

## What it would have to measure

On the complex side the product is $D_\infty=-\zeta^2$ for the remaining roots $\pm\zeta$. It too is minus half the sum of squares of the four centered roots. There is a nonvanishing even holomorphic factor $U$ on the disc with
$$
\widetilde\Lambda(1+z)=z^2(z^2+D_\infty)U(z).
$$
In particular $L''(E,1)=2D_\infty U(0)$. The [fourth moment after joining](join.md#what-remains) is $96(\log 5)^2D_\infty U(0)$ and [Astra's sum](paths.md#what-the-component-measures) is $80D_\infty U(0)/\Omega^+$. Neither multiplier is zero.

This is where the analogy stops. The complex product has been computed from the very function in question. The arithmetic product has a separate definition, but no comparison theorem here. The missing direction is $D_\infty\ne0\Rightarrow D_5\ne0$. In particular, merely observing that the two calculations have four roots and a reflection cannot do it. Pair the complex calculation on 53771 with the arithmetic calculation on Stein. All the common row data and twist valuations survive this substitution and the implication fails. A proof has to use that both objects belong to **the same equation** in some further way.
