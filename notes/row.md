# The same five integers on a curve of order two

18 December 2026 · [Input](row-input.md) · [First run](row-run.txt) · [The surviving component](component.md) · [Ledger](../CLAIMS.md)

What happens if we keep **everything** in [Astra's unweighted row](paths.md#five-columns)? I selected a match by a floating point search and fixed the equation and first calculation at `67a70f4`. The intervals below are independent of the screen. No table entries were used.

$$E'\colon y^2+xy=x^3-30x+41.$$

Quantity | Stein (1.4.1) | $E'$
---|---:|---:
Conductor | 234446 | 53771
Sign, $a_5$, $N\bmod 25$ | $+1,-4,21$ | $+1,-4,21$
$z_5(1),z_5(2)$ | $16,-16$ | $0,0$
Grouped $Z$ at 25 | $(4,4,4,-16,4)$ | $(4,4,4,-16,4)$
$L''(1)/4$ | within $3.4\cdot10^{-9}$ of zero | $[2.875946,3.126679]$
Rational rank | $4$ | $2$
Complex order | $2$ or $4$ | $2$

For Stein see [the integers](../reports/fable-01/first-run.txt), [the rank bound](charles.md) and [the sharper interval](contrast.md#what-can-be-signed). The rank cap on $E'$ uses [the fifth digit](segments.md). The positive derivative on $E'$ needs none of that calculation.

## What the match buys

Use $z_m(a)=2\operatorname{Re}\lambda(a/m)/\Omega^+$, the least real period and the same five classes $C_j$ as [before](paths.md). With $Z_j=\sum_{x\in C_j}z_{25}(x)$, even the two independent equalities $Z_0=Z_2$ and $\sum Z_j=0$ and the full scale of the row agree. All translate determinants computed from this row agree. So do the reflection $j\mapsto1-j$ and the coefficients $4,12,4$ in [the shift identity](join.md#what-remains).

More is true. Let $\alpha$ be the unit root of $X^2+4X+5$ in $\mathbb Z_5$. The four residues in each $C_j$ run through all the units mod 5 upon reduction, so their lower symbols sum to zero on either curve. By [the ordinary measure formula](charles.md#from-integers-to-coefficients) [IWASAWA@6] [IWASAWA@7] the mass on class $j$ is **exactly** $Z_j/(4\alpha^2)$ on both. Thus every integral against a function constant on those five classes agrees, to every digit. The common reduction of the series is $T^4\bmod(5,T^5)$.

This puts a genuine nonzero $x$ in [the one-message family](recognition.md#try-one-message-at-5). It rules out deducing a zero from the common data alone. It gives no sequence of nonzero $x$ approaching zero. The individual symbols, the conductor, the points and finer masses remain available to a reader who asks for them.

## Checks on the equation

The [local calculation](../experiments/row.py) gives $\Delta=914107=17^2\cdot3163$ and $c_4=1441$ coprime to it. Both bad primes are multiplicative on a minimal model. Thus $N=17\cdot3163$, $j$ is nonintegral and the curve has no CM. Use
$$u=4x,\qquad v=4(2y+x),\qquad v^2=u^3+u^2-480u+2624,\qquad du/v=dx/(2y+x).$$
Counts at 3 and 5 including infinity are 3 and 10. Reduction away from the residue characteristic excludes rational torsion. The two points $(-5,11),(1,3)$ reduce respectively outside and inside the doubles at 5, with roles reversed at 7. A relation would have both coefficients even. Divide by two using absence of rational 2-torsion and repeat. This certifies independence.

Counting at 2 on the original equation and at odd primes on the cubic gives
$(a_2,a_5,a_7,a_{17},a_{3163})=(-1,-4,2,1,-1)$, counting also the singular point for each bad trace. Use the [Euler recurrence](arithmetic.md) [STEIN@12]. The [optional accelerator](../experiments/traces.c) now also handles this cubic. Its successive differences at zero start with $2624,-478,8,6$. Direct counts check the odd primes through 3163 and selected larger primes.

For the Galois hypothesis at 5, good Frobenius at 41 has trace $-4$, discriminant $2\bmod5$ and hence no invariant line over $\mathbb F_5$. At $331\equiv1\bmod5$ the count is 340, divisible by 5 just once. This supplies the transvection in [the surjectivity argument](charles.md#why-a-nonzero-coefficient-caps-rank). Thus the residual image is full and [Proposition 7.2](https://wstein.org/papers/mcom2649-iwasawa-alg.pdf#page=22) [IWASAWA@22] gives the full 5-adic image.

## Sign and error budget

* Use the [period calculation](charles.md#computing-the-integers) [AGM@18] with initial root brackets $(-25,-24),(5,6),(17,18)$, 50 bisections and six AGM steps. It gives $\Omega^+\in[1.296386,1.296387]$. The positive discriminant gives two real components. The semistable denominator bound [NUMSYM@4] makes every $z_m(a)$ integral.
* With $c=2\pi/\sqrt N>1/40$ enclose $q=e^{-c}$ by alternating degrees 9 and 8 at the rational endpoints, rounding outwards at $10^{-16}$. Take $M=1200$, $T=2q^{M+1}/(1-q)$ using the upper $q$ and rounding the power up. Charge $T(M+1+q/(1-q))$ at the Fricke fixed point. The form there lies in $[-9.923031,-9.923030]$. The fixed point relation forces even sign. Charge $T$ for $L(1)/2$, enclosed in $[-1,1]10^{-6}$. Already $24|L(1)|<\Omega^+$ forces exact zero [NUMSYM@4]. Even sign gives the first derivative too.
* Keep the [same completion and moment bounds](four.md#try-to-spend-it-again). Take 448 cells from 1 with ratio $65/64$ up to $Y\ge1024$. For each order charge $T+80e^{-cY}/(1-e^{-cY})$ with the exponential rounded up. The included tails cost at most $10^{-6}$. In addition to the second derivative above, $\widetilde\Lambda^{(4)}(1)/48\in[4.604746,5.100447]$.
* For the cusp sums at 5 and 25 take 25000 coefficients, sign $+1$ and [the two Fourier sums](charles.md#computing-the-integers) [NUMSYM@9]. The charged radius per half before scaling is at most $4\cdot10^{-9}$. Each interval contains exactly one integer. For the next denominators see [the edge calculation](segments.md).

Replay with `python3 -B experiments/row.py` and `./scripts/check.sh`. The [controls](../experiments/test_component.py) also check that ten terms fail to isolate the integers at 25.
