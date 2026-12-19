# What does the third direction rule out?

19 December 2026 · [Which Ten?](../paper/which-ten.md) · [Auxiliary calculations](third-checks.md) · [First attempt](third-run.txt) · [Ledger](../CLAIMS.md)

Take the first three rows of [the four-point table](../paper/which-ten.md#how-many-directions-are-there). We can already get all four classes at 17. The paper now adds $U=3P_1+P_2+P_4$. Since $U$ differs by $2(2P_1+P_2)$ from the original witness below, their classes agree everywhere. For the original calculation add
$$
P_4-P_1-P_2 .
$$
Its class is zero at 17 and nonzero at 5. With the count at 3 excluding rational 2-torsion, this proves $r\ge3$. We can put away the fourth row, the prime 11, the exclusion at 13 and the upper bound for rank.

**The third direction forces an exact vanishing.** It kills a specified generalized Kato class for a family of auxiliary characters. On our comparison curve of conductor 53771 the corresponding class survives. The last step we would need is a reason that a nonzero *complex* quadratic coefficient produces a nonzero class.

## How does a count usually enter the argument?

For an elliptic curve $C/\mathbb Q$ write $r$ for rank and $\rho$ for complex order at 1. The [finite observation formula](../paper/which-ten.md#can-a-finite-set-of-primes-see-the-whole-rank) gives
$$
r=\max_S \log_2 |R_S(C)|-\dim_{\mathbb F_2} C(\mathbb Q)[2].
$$
It is enough to bound **every witnessed dimension** from above by $\rho$ after this correction. We need no test that a particular $S$ is maximal for this direction. In the other direction we must produce enough points to attain the threshold on some $S$.

One approach over $\mathbb Q$ works backwards. Assume the first nonzero coefficient occurs early. Produce a distinguished arithmetic object from that assumption and use it to bound the dimension available for points. For a simple zero, choose a suitable imaginary quadratic field with a nonvanishing companion value. A derivative of the product becomes a height by Gross–Zagier. Nonzero height gives a Heegner point of infinite order. Kolyvagin's theorem then bounds the rank by one. Producing one point alone would give an inequality in the wrong direction. See [Wiles pp.3–4](https://www.claymath.org/wp-content/uploads/2022/05/birchswin.pdf#page=4) [WILES@3] [WILES@4] and [Castella–Hsieh p.2](https://web.math.ucsb.edu/~castella/Kato.pdf#page=2) [KATOCLASS@2].

Consequently, in our first two rows it is the *second* direction that excludes the nonzero first derivative. It is natural to ask what the *third* direction can exclude in exactly the same way.

## A success with no rank cutoff

Take $F=\mathbb F_q(B)$ for a smooth projective geometrically integral curve $B$, and an elliptic curve over $F$ with its relatively minimal regular elliptic surface $X\to B$ and zero section. Write $m_v$ for the number of irreducible components of the fibre over the residue field at $v$ (count Frobenius orbits of geometric components). Put
$$
b=2+\sum_v(m_v-1).
$$
Let $D$ be the rank of the Néron–Severi group over $\mathbb F_q$, and $P$ the order of the **pole** of $\zeta(X,s)$ at 1, counted positively. The same correction occurs twice.
$$
\begin{aligned}
r_F &= D-b &&\text{by Shioda–Tate},\\
\rho_F &= P-b &&\text{by factoring the surface zeta function fibre by fibre}.
\end{aligned}
$$

In the first line a rational point gives a section. Restricting to the generic fibre removes vertical divisors. Subtracting the degree times the zero section gives degree zero there. In the second line the two base zeta factors and the singular fibres account for the same correction. Over a residue field of size $q_v$ a good fibre has zeta factor, in the variable $u=q_v^{-s}$,
$$
\frac{1-a_v u+q_v u^2}{(1-u)(1-q_v u)} .
$$
The numerator is the reciprocal of the local elliptic $L$-factor.

For $\ell$ different from the characteristic, the divisor class map and the cohomological formula for the zeta function give
$$
D\le \dim\ker(\mathrm{Fr}_q-q\mid H^2_{\mathrm{et}}(\overline X,\mathbb Q_\ell))
\le P .
$$
Here Frobenius is geometric. The last number is the algebraic multiplicity of $q$ in that same space. The first inequality is injectivity after tensoring. The second is the elementary inequality between eigenspace dimension and root multiplicity. A single two by two Jordan block shows why the latter alone need not give equality. This proves $r_F\le\rho_F$. One does not need to prove that all the relevant cohomology comes from divisors.

[Wiles, Remark 3](https://www.claymath.org/wp-content/uploads/2022/05/birchswin.pdf#page=2) [WILES@2] directs us to Artin and Tate. Compare [Tate §4](https://math.stanford.edu/~conrad/BSDseminar/refs/TateBourbaki.pdf#page=14) pp.427–429 (PDF 14–16) and [§5](https://math.stanford.edu/~conrad/BSDseminar/refs/TateBourbaki.pdf#page=23) pp.436–437 (PDF 23–24) [TATE@14] [TATE@15] [TATE@16] [TATE@23] [TATE@24]. Tate treats the stronger comparison of leading terms in §4 as conjectural. The rank argument above follows Ulmer, [Lecture 2 (9.3)](https://arxiv.org/pdf/1101.1939#page=33) pp.31–32 (PDF 33–34) and [Lecture 3 (5.2), (6.4), Theorem 8.1](https://arxiv.org/pdf/1101.1939#page=46) pp.43–46 (PDF 45–48) [ULMER@33] [ULMER@34] [ULMER@45] [ULMER@46] [ULMER@47] [ULMER@48].

The useful feature for us is that **one independent section contributes at least one to a multiplicity**. In this proof all the local counts enter a determinant of one global Frobenius. We have separate Frobenius elements at rational primes, with no such determinant here for the complex $L$-series over $\mathbb Q$.

## A rank-two result over the rationals

Use Castella and Hsieh, [Theorems A and B](https://web.math.ucsb.edu/~castella/Kato.pdf#page=4), pp.4–5 (PDF same) [KATOCLASS@4] [KATOCLASS@5], also [Forum Math. Sigma 10, e12](https://doi.org/10.1017/fms.2021.85). Fix the data verified in [the calculation](third-checks.md). For $C$ either of our two curves, let $f$ be its newform, $K=\mathbb Q(\sqrt{-31})$, $p=7$, and $g$ the auxiliary weight-one theta series, with dual $g^*$. Use the diagonal generalized Kato class $\kappa=\kappa_{\alpha,\alpha^{-1}}(f,g,g^*)$ and its elliptic component in the authors' notation. Here $\alpha$ is one of the two distinct roots at 7. Enlarge the coefficient field to contain the character values when necessary. Dimensions of the extended spaces are taken over that field.

Write $d_7(C)=\dim_{\mathbb Q_7}\operatorname{Sel}(\mathbb Q,V_7 C)$ for the dimension before extending scalars. Kummer injects $C(\mathbb Q)\otimes\mathbb Q_7$ into this space [KATOCLASS@2]. Theorem A gives
$$
\kappa\ne0\ \Longrightarrow\ d_7(C)=2\ \Longrightarrow\ r\le 2 .
$$
The converse from $d_7=2$ to $\kappa\ne0$ requires nonzero localization at 7. Positive rank suffices. A non-torsion point remains non-torsion locally, with nonzero formal logarithm after multiplication into a sufficiently small open subgroup.

**Where does the two come from?** In [§5.5, pp.24–25](https://web.math.ucsb.edu/~castella/Kato.pdf#page=24) [KATOCLASS@24] [KATOCLASS@25], let $h$ be the order of the anticyclotomic theta element $\Theta_{f/K}$ in its augmentation variable. The successive nonzero drops of the derived height filtration have sizes $d_i\ge2$ at even indices $2r_i$, with $1\le r_1<\cdots<r_t$. Their sum is $d_7$. Divisibility gives the first inequality below. A nonzero class surviving to step $h$ gives the second.
$$
\sum_i r_i d_i\ \le\ h\ \le\ 2r_t .
$$
The last summand is at least $2r_t$. Hence if $\kappa\ne0$ there is only one drop and its size is two. Any third independent rational direction forces $\kappa=0$ even without knowing the rank exactly.

**Which quadratic coefficient does vanish?** Only the upper bound (5.11) used $\kappa\ne0$. Equation (5.10) and the divisibility just below (5.11) still give
$$
\max_S\log_2|R_S(C)|-\dim_{\mathbb F_2}C(\mathbb Q)[2]
=r\ \le\ d_7(C)=\sum_i d_i\ \le\ \sum_i r_i d_i\ \le\ h .
$$
Thus we have the desired inequality for the order of this particular **7-adic anticyclotomic theta element** under the stated hypotheses. Each drop has even size because the pairing on its quotient is nondegenerate and alternating (§5.4). On Stein the third direction alone gives $d_7\ge4$, hence $h\ge4$. In particular the coefficient of $T^2$ vanishes exactly. This gives no upper bound on $h$ and makes no assertion that $h=2$ on the comparison curve.

**Same choices on two equations.** The following conclusions hold for every sufficiently high order finite character of the anticyclotomic $\mathbb Z_5$-extension in [the construction](third-checks.md#keep-the-field-and-change-the-character), using its unique square root of 5-power order to define $g$. The class is 7-adic. These are deductions from the published theorems. We have no numerical representative of the class or effective threshold for the character.

| Conductor | What the points and earlier work give | $\kappa$ | Complex order |
|---|---|---|---|
| 234446 | $r\ge3$ already from 17 and 5 with the torsion check | zero | 2 or 4 |
| 53771 | $r=d_7=2$ and localization is nonzero | nonzero | 2 |

For the second row, the [two points](row.md) and [ordinary calculation at 7](layers.md#four-inputs) give rank two and finite 7-primary Tate–Shafarevich group, so the rationalized Selmer group has dimension two. Its [complex quadratic coefficient](strip.md) is positive by a separate argument. The first row also has $d_7=4$ by [the ordinary calculation](charles.md). Its class vanishes in a space that is still four-dimensional.

## Which implication is missing?

Put $A_{C,\chi}(s)=L(C^K,s)L(C/K,\chi,s)$, where $C^K$ denotes the quadratic twist. The triple product factors as $L(C,s) A_{C,\chi}(s)$ [KATOCLASS@3] [KATOCLASS@4]. The two lower vanishings and the auxiliary nonvanishing give
$$
\left.\frac{d^2}{ds^2}L(s,f\otimes g\otimes g^*)\right|_{s=1}
=A_{C,\chi}(1)L''(C,1),\qquad A_{C,\chi}(1)\ne0.
$$
Thus the derivative we want survives this multiplication. The explicit reciprocity law (1.6) on p.3 takes the **value** at 1. This is zero on both rows. It gets the class into the Selmer group.

Theorem B gives $h=2\Rightarrow\kappa\ne0$ under these hypotheses and positive rank. As a useful check the authors' [Table 1, p.27](https://web.math.ucsb.edu/~castella/Kato.pdf#page=27) [KATOCLASS@26] [KATOCLASS@27] includes our [389a1](389.md), with $p=11$ and $K=\mathbb Q(\sqrt{-2})$. Their theta computation has quadratic coefficient 10 modulo 121. The variable there is anticyclotomic. Our earlier $p$-adic calculations used the cyclotomic variable. The complex derivative above is in yet a third variable.

**Question.** For an elliptic curve of positive rank with sign $+1$, central vanishing and auxiliary data as in Theorem A, would a nonzero complex second derivative force a nonzero diagonal class for even one admissible choice?

For Stein's curve a yes would suffice. The third direction excludes that class for every such choice. The [authors' Remark 1.3](https://web.math.ucsb.edu/~castella/Kato.pdf#page=4) explicitly invokes BSD in discussing the relation to complex order two. Using that relation as an input here would assume the disputed step. Once the classes on our two rows are known, testing this implication on the first row alone is as hard as proving its complex zero.
