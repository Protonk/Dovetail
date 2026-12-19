# A common auxiliary field and a character that fails

19 December 2026 · [What the third direction rules out](third.md) · [Inputs fixed at 1941b69](third-input.md) · [Six intervals](third-run.txt) · [Controls](../experiments/test_third.py)

We check the assumptions of [Castella–Hsieh, §1.2 and §5](https://web.math.ucsb.edu/~castella/Kato.pdf#page=22) [KATOCLASS@4] [KATOCLASS@9] [KATOCLASS@22]. Printed and PDF pagination agree. For both curves take $K=\mathbb Q(\sqrt{-31})$ and the prime $p=7$ for the Selmer group. The conductor of the auxiliary character will be a power of 5. We first tried the quadratic character coming from 5. It fails on each curve. A different family of characters works simultaneously.

## The local conditions

Both displayed equations are minimal and semistable, have sign $+1$ and have $L(C,1)=L'(C,1)=0$. See [Stein](four.md#try-to-spend-it-again), [the comparison curve](row.md) and [the low-order argument](../paper/which-ten.md). Every discriminant in this table is the discriminant of the minimal elliptic curve model.

| Model | Conductor | Split part $N^+$ | Inert part $N^-$ | $v_{N^-}(\Delta)$ | $a_7$ |
|---|---:|---:|---:|---:|---:|
| $[1,-1,0,-79,289]$ | 234446 | 2 | 117223 | 1 | $-5$ |
| $[1,0,0,-30,41]$ | 53771 | 3163 | 17 | 2 | 2 |

The character of $K$ is $(\cdot/31)$. Both 5 and 7 split. The level and 7 are prime to $5\cdot31$. In both rows $N^-$ is a single prime and 7 is good ordinary. The full residual images at 7 follow from the [irreducible and unipotent elements on Stein](charles.md#why-a-nonzero-coefficient-caps-rank) and [the same check on 53771](layers.md#four-inputs). At $N^-$ the valuation is prime to 7. This gives ramification on $C[7]$ by [Stein–Wuthrich, after Theorem 7.5](https://wstein.org/papers/mcom2649-iwasawa-alg.pdf#page=22) p.1778 (PDF 22) [IWASAWA@22]. Indeed over an unramified extension giving split multiplicative reduction, a seventh root of the Tate parameter has nonintegral valuation.

## The quadratic character

Write $\epsilon_D$ for the quadratic character of a fundamental discriminant $D$. Start with $\chi_0=\epsilon_5\circ\mathrm{Norm}_{K/\mathbb Q}$. At a prime $\mathfrak p$ above 7 it has value $-1$, sufficient for the two roots to differ. It is a ring class character of conductor 5. One way to see the required form $\chi_0=\psi/\psi^\tau$ for complex conjugation $\tau$ is the following.

The class number is three. Minkowski's bound $(2/\pi)\sqrt{31}<4$ leaves the unit ideal and the two primes over 2, as 3 is inert. The norm $a^2+ab+8b^2$ takes neither the value 2 nor the value 4 away from $b=0$. The only solutions of norm 4 generate $(2)$. Thus the two classes over 2 are distinct and nonprincipal. For an ideal $\mathfrak a$ prime to 5 write $\mathfrak a^3=(z)$. Apply a character of order four of $\mathbb F_5^\times$ to the ratio of the two residues of $z$ at 5. This defines a character $\psi$ modulo 5 independent of the sign of $z$. Conjugation reverses the ratio and $\psi^2(\mathfrak a)=\epsilon_5(\mathrm{Norm}\,\mathfrak a)$ since the product of the two residues is the cube of the norm. Restricting to principal ideals verifies the conductor.

By quadratic base change,
$$
L(C^K,s)L(C/K,\chi_0,s)
=L(C^{-31},s)L(C^5,s)L(C^{-155},s).
$$
Indeed inducing the restricted character $\epsilon_5$ back to $\mathbb Q$ gives $\epsilon_5\oplus\epsilon_{-155}$, since inducing the trivial character gives $1\oplus\epsilon_{-31}$. This also accounts for the ramified factors. Use the full finite series with centre 1 throughout.

### What the six intervals say

For the three twists $D=-31,5,-155$ the conductors are $ND^2$ and the signs are all $+1$ since $\epsilon_D(-N)=1$ [TWISTS@2]. Below are the inclusive bounds on $10^6 L(C^D,1)/2$.

| Original conductor | $-31$ | $5$ | $-155$ |
|---|---:|---:|---:|
| 234446 | [2300743, 2300744] | [10635354, 10635355] | [−1, 1] |
| 53771 | [375028, 375029] | [−1, 1] | [335435, 335436] |

The first column supplies the nonzero companion value for both curves. The last two columns leave one interval containing zero in each row. In particular the [input note](third-input.md) was too optimistic about the evidence at 5. The old [53771 symbols](row-run.txt) at denominator 5 both read zero.

The [program](../experiments/third.py) uses the [same sum and error proof](common-sign.md#what-changed-at-the-center) with $M=300000$, $q=\exp(-2\pi/(|D|\sqrt N))$,
$$
L(C^D,1)/2 = \sum_{n=1}^M a_n\epsilon_D(n)q^n/n+R,\qquad
|R|\le \frac{2q^{M+1}}{1-q}.
$$
The original Euler coefficients use point counts and the local recurrences. We evaluate $\epsilon_{-31}$ and $\epsilon_5$ as residue symbols with denominators 31 and 5, and multiply them for $-155$. The initial exponentials use the rational square root and $\pi$ bounds and alternating degrees 9 and 8. Use directed rounding in units of $10^{-16}$ for powers and summands. Each omitted radius is at most $10^{-6}$, included in the endpoints. The [interrupted start](third-interrupted.txt) stopped before counting because the first primality predicate excluded 2. Replacing it by the all-primes predicate left the inputs fixed. The [first complete run](third-run.txt) is unchanged.

### Two exact zeros

On each equation put $U=4x,\ V=8y+4x$, giving $V^2=H(U)$ with $H$ respectively $U^3-3U^2-1264U+18496$ and $U^3+U^2-480U+2624$. After seeing the intervals we searched $U=u/v^2$ for which $v^6 H(U)/D$ is an integral square. Here are witnesses on $D V^2=H(U)$.

| Conductor before twisting | $D$ | $U$ | $V$ | Group orders at 3 and 13 |
|---|---:|---:|---:|---|
| 234446 | $-155$ | $184/9$ | $16/27$ | 7, 20 |
| 53771 | $5$ | $48$ | $136$ | 5, 11 |

Substitution checks the points. For the group orders use the monic model $Y^2=D^3 H(X/D)$ with $X=DU,\ Y=D^2 V$. Both primes are good. In each row the two orders are coprime, the first is prime to 13 and the second prime to 3. Prime-to-residue-characteristic torsion injects, so rational torsion is trivial. Each affine point has infinite order. The [low-order theorem](https://www.claymath.org/wp-content/uploads/2022/05/birchswin.pdf#page=4) [WILES@4] forces both disputed central values to be **exactly zero**. Consequently neither application of Theorem A with $\chi_0$ is available. More accuracy in the sums could never have verified that hypothesis.

Write $A_{C,\chi_0}(s)$ for the product of the three auxiliary factors above. Since $L(C,1)=L'(C,1)=0$, the product rule gives
$$
\left.\frac{d^2}{ds^2}\big(L(C,s)A_{C,\chi_0}(s)\big)\right|_{s=1}
=L''(C,1)A_{C,\chi_0}(1)=0
$$
on **both** curves. This operation loses exactly the distinction we hoped to test. On 53771 we know independently that [$L''(C,1)>0$](strip.md).

## Keep the field and change the character

Use the anticyclotomic $\mathbb Z_5$-extension of $K$, with group $\Gamma^-$. Its finite characters are ring class characters of 5-power conductor. The quadratic $\chi_0$ lies outside this family. In [Chida–Hsieh, Theorem D](https://arxiv.org/pdf/1204.2427#page=3) [CHIDA@1] [CHIDA@2] [CHIDA@3] [CHIDA@4] the notation is **$p=5,\ \ell=7$**, weight two. Here $5\nmid N$, $a_5=-4$ for both curves, $(31,N^-)=1$, $7\nmid5\cdot31N$ and the mod-7 representations are absolutely irreducible. The inert part and signs were checked above. Thus for each curve all but finitely many finite characters $\chi$ of $\Gamma^-$ have $L(C/K,\chi,1)\ne0$. We use only this consequence of their nonvanishing modulo 7. The union of the two exceptional sets is finite. No sampling law on characters enters this deduction. Their proof uses distribution results and a Galois average as described on p.4.

**Can the prime over 7 still distinguish the roots?** Put $\omega=(1+\sqrt{-31})/2$. Then $\omega^2-\omega+8=0$. The element $z=-11+6\omega$ has norm $7^3$ and does not belong to $(7)$, so $(z)=\mathfrak p^3$ for one of the primes over 7. The two roots modulo 25 are 7 and 19. The two residues of $z$ are 6 and 3. Their ratio is 2 and
$$
2^4=16\not\equiv1\bmod25 .
$$

In the ring class group of conductor $5^n$ the kernel of the map to the ordinary class group consists of principal ideals prime to 5 modulo those having a generator congruent to a rational unit modulo $5^n$. Thus the ratio of the two residues identifies the kernel with $(\mathbb Z/5^n)^\times$. The only global units are $\pm1$ and have ratio one. The quotient of order three makes no contribution to the 5-part. The inverse limit of the 5-parts is $\Gamma^-$ by the ring class description on pp.3–4. At every level $n\ge2$ the lifted ratio to the fourth power has order $5^{n-1}$, since raising a unit congruent to $1\bmod5$ but not $1\bmod25$ to successive fifth powers increases the valuation of its difference from 1 by exactly one at each step. Thus $\mathfrak p$ projects to a topological generator, as does its conjugate. Inverting reciprocity conventions only inverts the generator.

So every nontrivial such $\chi$ has $\chi(\mathfrak p)\ne1$. Take its unique square root $\psi$ in the group of 5-power order characters. Conjugation acts by inversion, hence $\psi/\psi^\tau=\chi$. These characters are ramified only over the split prime 5. Their conductors are prime to $7N$ for both curves. In particular the construction fits §2.4 of Castella–Hsieh. We use the version of Theorem A for a number-field-valued character, extending scalars at 7 as necessary.

The original $-31$ column and these two arguments give the required auxiliary nonvanishing and distinct roots for **all sufficiently high orders simultaneously on the two curves**. We do not identify the first such order. For both curves the class in [the comparison](third.md) is obtained using the same $\chi$, the same square root and the same choice of place above 7.

Run `python3 -B experiments/third.py` and `python3 -B -m unittest discover -s experiments -p test_third.py -v`. The latter checks the intervals, the points, both torsion exclusions, the split-prime calculation, several lifts, and altered inputs. It checks no analytic rank beyond the stated finite evidence and makes no computation of a generalized Kato class.
