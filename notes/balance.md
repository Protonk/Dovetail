# Did both reach the mark?

18 December 2026 · [Three unsigned reports](unsigned.md) · [The old component](component.md) · [Ledger](../CLAIMS.md)

Two magnitudes add to exactly $32K$ on Stein. They add to exactly the same number on 53771. A certificate that both reach $16K$ would settle the missing complex zero on Stein. On 53771 one falls short.

In [What a Return Remembers, §5](https://github.com/Protonk/landfall/blob/0ae637a90ae33828bc557e74b4085e2343cd1427/papers/return-remembers/WHAT-A-RETURN-REMEMBERS.md) [LRETURN], exact agreement between endpoints leaves an overpayment followed by a short payment possible. A controller who measures from each actual arrival supplies independent lower bounds. Here we have found the exact total. The corresponding measurement at each arrival is open.

## Build the two lists

Both [equations](row.md) have sign $+1$ and central order at least two. Keep the period $\Omega^+$ and the centered logarithms. Put $x=L''(E,1)/4=\widetilde\Lambda''(1)/4$. Let $S_m$ sum the second derivatives $I_{m,a}''(0)$ over every unit modulo $m$. Write $s=8x/\Omega^+$. At denominator one the only path gives $s$, by Mellin integration and the two lower zeros.

The [lift identity](unsigned.md#make-the-reports-out-of-weighted-paths) at 5 gives $S_5=(-4-2)s$. Moving to 25 subtracts the denominator-one path four times, once per unit modulo 5. Thereafter each preceding unit occurs five times. In particular

$$
S_{25}=-4S_5-4s=20s,\qquad S_{125}=-4S_{25}-5S_5=-50s.
$$

This agrees with [the earlier calculation](paths.md#what-the-component-measures). The next two multipliers are $100,-150$. For the full list, every such report measures the same unknown. Applying the three auxiliary primes of the unsigned exercise to this entire list gives zero because the **unweighted** sum vanishes. That zero holds on 53771 too.

Now start the auxiliary primes from the single path $12/25$. Their residues are still $\pm1$ modulo 25. Write $C$ for the resulting weighted sum with the same copy counts and $K$ for [the same positive constant](unsigned.md#three-primes-that-work-together). The [two tables](quadratic-run.txt) give $z_{25}(12)=8,-8$ respectively. Thus $C=-2Kz_{25}(12)$ has magnitude $16K$ on either curve and opposite orientations.

Take a copy of these paths for each of two measurements. Add five copies of the full list at 25 to one, two copies of the full list at 125 to the other. All multiplicities are positive. Take absolute values **after** summing each list.

$$
A=|C+5S_{25}|=|C+h|,\qquad
B=|C+2S_{125}|=|C-h|,\qquad h=800x/\Omega^+ .
$$

The [period and derivative intervals](row.md) give $\Omega^+>1$ and $|x|<4$ on both files. Already $\log 251>2$ gives $16K>16\cdot169\cdot4>3200>|h|$. Thus $C+h$ and $C-h$ have the same sign, so

$$
\boxed{A+B=32K,\qquad |A-B|=1600|x|/\Omega^+.}
$$

No numerical approximation to $K$ enters. Without the bound on $h$, the total would be $2\max(|C|,|h|)$. The [finite controls](../experiments/test_unsigned.py) include a case across that boundary.

## What can the clerk date?

Give the clerk only the exact total and the bound just proved. Both curves pay the same total. On 53771 the positive derivative and positive $C$ give $A>16K>B$. On Stein [the enclosure](contrast.md#what-can-be-signed) still gives only $|x|<3.4\cdot10^{-9}$. We have no proof that either individual payment on Stein reaches its mark.

Given the total, a proof of $A\ge16K$ and $B\ge16K$ forces $A=B=16K$, hence $x=0$. Conversely $x=0$ suffices. A proof that one payment falls short gives $x\ne0$. These are equivalent forms of the question. The two lower bounds together already cost the missing zero. The fact that a shortfall on one side can be detected by interval refinement gives no halting test for equality.

With [the rank cap and the four points](charles.md), a successful two-sided certificate would close Stein's file at four. A certified shortfall would put Bob at two and establish inequality. The record would still be needed to date the first appearance of the final pair. We claim neither new verdict.

### A failed way to supply the lower bounds

Try to compare the added full lists with zero pointwise in the common log coordinate $u=\log(\sqrt N y)$. Before integration the contribution at denominator $m=5^j$ has the sign of
$$
\sum_{n\ge1} a_n\big(m[\,m\mid n\,]-(m/5)[\,m/5\mid n\,]\big)e^{-2\pi n y/m}
$$
for $u\ne0$, by the [sum of cosines](paths.md#what-the-component-measures). The omitted common factors are positive. At 25 the first term occurs at $n=5$ and has coefficient $-5a_5=20$. At 125 it occurs at $n=25$ and has coefficient $-25a_{25}=-275$ since $a_{25}=(-4)^2-5=11$. For each fixed $m$ the rest is of smaller exponential order as $y\to\infty$, using $|a_n|\le2n$.

On Stein the common sign of the two complete sums is negative. Termwise comparison of each added list with zero would need both added integrands nonpositive to justify both lower bounds. The first fails already far up the path. Opposite signs in the tail do not decide the integrals.

## How much room do the lift identities leave?

Here is a stronger control than varying two numbers with fixed sum. Preserve the analytic identities of the lifts at **every good prime**, all unweighted symbols, all first moments and the centered reflections. We can still change the common second moment in a formal family.

Use all reduced cusps of denominator $m$ prime to $N$, including $m=1$. Define an even entire function $b_m(t)$ multiplicatively in coprime denominators by
$$
b_1=1,\quad b_q=\frac{a_q-q^t-q^{-t}}{q-1},\qquad
b_{q^{j+1}}=\frac{a_q b_{q^j}-b_{q^{j-1}}}{q}\quad(j\ge1).
$$
For real $\delta$ replace every function at the same denominator by
$$
I_{m,a}(t)+\frac{\delta t^2}{2}b_m(t).
$$

* If $q\nmid m$ there are $q-1$ primitive lifts. Their common addition matches $(a_q-q^t-q^{-t})b_m$ after factoring out $\delta t^2/2$.
* If $q\mid m$ there are $q$ lifts. Now $q b_{qm}=a_q b_m-b_{m/q}$.
* Evenness and independence of the numerator preserve the centered reflection $I_{m,a}(t)=I_{m,(Na)^{-1}}(-t)$ and all differences at a common denominator. The factor $t^2$ preserves the first two orders. Every combined second moment with the old coefficient canceled as in the [three-prime construction](unsigned.md#three-primes-that-work-together) is unchanged.

At zero, $b_5=-3/2$, $b_{25}=1$, $b_{125}=-1/2$. Thus the full second moments at 25 and 125 change by $20\delta$ and $-50\delta$. The base second moment changes by $\delta$, just as if $x$ had changed by $\Omega^+\delta/8$. Its fourth derivative is unchanged. In particular one can fit both $x=0$ and $x=10^{-12}$ inside Stein's stated interval in this model. Both keep the total $32K$.

These are **formal continuations**. There is no claim of another elliptic curve or another newform. Even at $m=1$ adding a nonzero quadratic polynomial spoils decay on the imaginary axis, where the original integral is the Fourier transform of an integrable function in the log coordinate. The control identifies a limit of deduction from the listed identities. An argument using the underlying common modular form can escape it.

**Question for a reader.** Which relation between paths of different denominators uses that common form, changes under this addition and can be checked without first evaluating $x$? Try the relation on 53771. A relation that just excludes this particular artificial family still owes the lower bounds on Stein.

[One attempt at a common physical height](height.md) recovers the magnitude in the limit. Its finite test fails to decide Stein's zero.
