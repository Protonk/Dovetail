# Reading the same equation

18 December 2026 · [Manuscript](../paper/which-ten.md) · [First reading and audit](../reports/which-ten/README.md) · [Reader's program](../experiments/dovetail_check.py)

We compared the specified sources and searched by conductor, both historical labels, the four primes, simultaneous reduction, reciprocity and quadratic twists. The comparisons below concern specific passages. We make no priority claim. Private copies are optional. Editions and exact checksums are in [the manifest](../sources/manifest.json).

## Check all five coefficients

[Cremona, Cambridge 2011, slide 28, PDF 133](https://johncremona.github.io/papers/bsd50.pdf#page=133) [CREMONA50@133] calls $[1,-1,0,-79,289]$ **234446b1**. He reports rank four by descent, $|L''(1)|<10^{-21}$ numerically, and the unresolved possibility of analytic order two. The current [LMFDB record](https://www.lmfdb.org/EllipticCurve/Q/234446/a/1) [STEINDB] labels these coefficients **234446.a1** and shows Cremona label **234446a1**. The neighbouring historical slide uses that last name for a different equation. The equation in [Stein (1.4.1)](https://wstein.org/books/bsd/bsd.pdf#page=16) [STEIN@16] and §4.5 of Mazur–Stein–Tate is the same one we used. None of the estimates in our working file was taken from the database.

## One prime can ask two different questions

[Submission 140030](https://github.com/lefttosolve2/open-math-agents/pull/140030) by manolosake [OMA140030] is a set of proposed calculations. The [opening of ArithmeticAndPadic234446.lean](https://github.com/manolosake/open-math-agents/blob/f53463daf511392325c5a84f3338bfde8f5be1cc/research/bsd/ArithmeticAndPadic234446.lean#L12-L47) supplies the cubic field, element $b$ and even-valuation argument. The equation change and polynomial identity have declarations. The local valuation argument and the passage from the principal relations to the class group bound are mathematical commentary. The submitted finite declarations check a minor and character tests. The [final equivalence](https://github.com/manolosake/open-math-agents/blob/f53463daf511392325c5a84f3338bfde8f5be1cc/research/bsd/ArithmeticAndPadic234446.lean#L346-L357) explicitly takes rank four, a modular form, summability, matching coefficients, Fricke eigenvalue, bounds, a finite prefix and central vanishing as hypotheses.

[Their point and prime tables](https://github.com/manolosake/open-math-agents/blob/f53463daf511392325c5a84f3338bfde8f5be1cc/research/bsd/ArithmeticAndPadic234446.lean#L208-L236) replace our $P_4$ by $(0,17)$ and choose $t=6$ at 17. That gives $r=8$. Our multiplier selects $t=0$, hence $r=12$. Holding **either** list of points fixed, changing only this character changes the binary image size from 16 to 8. The first character sees an independent direction. The second reads the sum of the other three. Both conclusions can hold at the same prime.

## The ordinary series and the regulator

Compare [the submitted moments](https://github.com/manolosake/open-math-agents/blob/f53463daf511392325c5a84f3338bfde8f5be1cc/research/bsd/ArithmeticAndPadic234446.lean#L282-L331) with [Charles's calculation](charles.md). In both cases the generator is $1+p$. The submitted [symbol program](https://github.com/manolosake/open-math-agents/blob/f53463daf511392325c5a84f3338bfde8f5be1cc/research/bsd/modular_symbols_234446.py#L138-L181) isolates $z=2\operatorname{Re}\lambda/\Omega^+$ using the least positive period. It uses $z/2$ for the ordinary series. The real period of both components used here is $2\Omega^+$, giving $z/4$. The sign of the partner cusp disappears under the real part. At 7 the submitted coefficients through degree six are $(0,0,0,0,42,14,29)$ modulo 49. These are precisely twice ours $(0,0,0,0,21,7,39)$ modulo 49. Their other window uses 11. Ours uses 5. The factor two is a unit at these primes.

[Mazur, Stein and Tate, p.579](https://ems.press/content/book-chapter-files/27479?nt=1#page=3) [MST@3] use $h=p^{-1}\log_p(\sigma/d)$ and the pairing $h(P)+h(Q)-h(P+Q)$. In [Stein–Wuthrich (4.1)](https://wstein.org/papers/mcom2649-iwasawa-alg.pdf#page=14) [IWASAWA@14] the height is $2\log_p(d/\sigma)=-2ph$. Polarizing by half the difference gives $p$ times the first pairing. Thus in rank four the regulator for the series variable $T$, by [§4.4](https://wstein.org/papers/mcom2649-iwasawa-alg.pdf#page=18) [IWASAWA@18], is
$$
R_\gamma=\left(\frac p{\log_p(1+p)}\right)^4 R_{\mathrm{MST}} .
$$
This rescales by a unit congruent to 1 modulo $p$. The [§4.5 table, p.597](https://ems.press/content/book-chapter-files/27479?nt=1#page=21) [MST@21] starts with $2\cdot5^{-2}$ and $6\cdot7$. Why is Charles's first coefficient at 5 integral and a unit?

For this **comparison only**, insert these printed leading digits in the factors of the conjectural formula (5.1) [IWASAWA@18]. Omit the unknown group order. Torsion is trivial. Multiplicative reductions of type $I_2$ and $I_1$ contribute $2\cdot1$. For the unit root $\alpha$ the multiplier is $(1-\alpha^{-1})^2$ [IWASAWA@9].

* At 5 the trace is $-4$ and $\alpha=16\bmod25$. Dividing $1-\alpha^{-1}$ by 5 gives 3 modulo 5. Its square restores the two powers of 5. The leading unit is $2\cdot3^2\cdot2=1\bmod5$.
* At 7 the trace is $-5$ and $\alpha=2\bmod7$. The multiplier is 2 modulo 7. This gives $2\cdot2\cdot6\cdot7=21\bmod49$.

The displayed factors suffice to match the observed leading digits. This comparison establishes neither a group order nor a leading term formula. Charles's cap uses the inequality in [IWASAWA@20] [IWASAWA@22], independently of this calculation. See `test_conventions` and `test_changed_character` in [the controls](../experiments/test_which_ten.py).

## Which series has the small zero?

The first submission's [fourth-moment declaration](https://github.com/manolosake/open-math-agents/blob/f53463daf511392325c5a84f3338bfde8f5be1cc/research/bsd/FourthMoment234446.lean#L704-L744) concerns the Mellin completion with the factor $1/c=\sqrt N/(2\pi)$ relative to ours. The [higher moments file](https://github.com/manolosake/open-math-agents/blob/f53463daf511392325c5a84f3338bfde8f5be1cc/research/bsd/HigherMoments234446.lean#L157-L175) uses two sign changes in a density. Our [single crossing](area.md) concerns its integrated tail. The separate Python calculation requires an input array of Fourier coefficients and tests $|L''|<5\cdot10^{-208}$.

In [submission 159036](https://github.com/lefttosolve2/open-math-agents/pull/159036) [OMA159036], [the specialization](https://github.com/manolosake/open-math-agents/blob/94e839eeebded10869545099513c7fee9cb56dbb/research/bsd/LocalCentralZeros.lean#L267-L319) takes an even series $z^2(a+cz^2+\cdots)$ with hypotheses on the coefficients. In their normalization the quadratic coefficient has magnitude $|L''|/(2(2\pi/\sqrt N))$ under central vanishing. Their stated hypothesis $|a|\le195\cdot10^{-208}$ uses $\sqrt N/(2\pi)<78$. The other hypotheses include $c\ge1300/24$ and an explicit uniform bound on the higher coefficients. Contraction in $z^2$ classifies the pair in the disc of radius $10^{-103}$ by the sign of $a$. Their theorem assumes these inequalities. We did not compile either submission. Our [new calculation](strip.md) uses the same step size, bounds the strip directly and applies Rouché with our earlier fourth derivative. All three central alternatives survive.
