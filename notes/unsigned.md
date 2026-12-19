# Can three later magnitudes identify an earlier zero?

18 December 2026 · [Try it first](../onboarding/unsigned.md) · [Fixed inputs](unsigned-input.md) · [Exact run](unsigned-run.txt) · [Bob's two measurements](balance.md) · [Ledger](../CLAIMS.md)

**Yes, for a collection of actual paths on both curves.** The reports can be magnitudes of integrals weighted by a squared logarithm. All paths enter with positive integer multiplicities. Two reports can leave the old zero undecided. A third always decides it in this exercise. The reason we can supply these reports also explains a limit on their use for Bob.

## One sign under a finger

A clerk has four integers. Each entry from the third on is $-4$ times the preceding one minus $5$ times the one before that. Cover the old entry, the sign of the next entry and the whole last one.

Old | Next | Next | Last
---:|---:|---:|---:
? | $\pm10$ | $-40$ | ?

Was the old number zero? How far was it from eight?

The old number must be $(40-4T_1)/5$. Either it was zero or it was sixteen. Its distance from eight was eight. Knowing the distance is a complete answer to the second question.

Two lessons from Landfall led here. In [What Must Be Put Right][repair] [LREPAIR], the instruction on Dido's ledger determines whether the two histories admit a common entry. In [What a Return Remembers, §6][return] [LRETURN], she keeps the original bookmarks fixed and listens to later reports. Three tags admit two actual winners. Seven particular tags force one winner even while the scheduled reader waits. Here we keep the question about $T_0$ and ask what a later magnitude could prove.

[repair]: https://github.com/Protonk/landfall/blob/0ae637a90ae33828bc557e74b4085e2343cd1427/papers/what-must-be-put-right/WHAT-MUST-BE-PUT-RIGHT.md
[return]: https://github.com/Protonk/landfall/blob/0ae637a90ae33828bc557e74b4085e2343cd1427/papers/return-remembers/WHAT-A-RETURN-REMEMBERS.md

## Which two reports force a wait?

Write $(a,b,c,d)$ for the row. For **any** real row satisfying $c=-4b-5a$ and $d=-4c-5b$,

$$
125a^2=d^2-11c^2+55b^2.
$$

Indeed $25a^2=c^2+8bc+16b^2$ and $d^2=16c^2+40bc+25b^2$. Eliminate the mixed product. Three exact magnitudes recover the old magnitude. Simultaneously reversing all four signs shows the limitation for recovering a signed value.

For an attainable pair of **integer** magnitudes $(u,v)=(|b|,|c|)$, the only candidates for $5|a|$ are $|v-4u|$ and $v+4u$. Discard any candidate indivisible by five. Either remaining candidate is realized by giving $b,c$ suitable signs and defining $a,d$ by the recurrence. This is the abstract integer experiment.

* Zero requires $v=4u$.
* With $v=4u$, the other candidate is $8u$. The two reports leave the zero question open precisely for $u>0$ divisible by five.

[Lean](../Dovetail/Unsigned.lean) proves this last equivalence and the three-report identity for integers. [The client](../clients/Client.lean) checks the particular slip. An abstract second history alone would leave open whether both histories occur in arithmetic.

## Uncover the history column

Use [Stein and the curve of conductor 53771](row.md), both with good trace $a_5=-4$ and sign $+1$. Take the integers $z_m(a)$ of [Charles's calculation](charles.md#computing-the-integers). At 125 put three copies on numerator 9, one on 11 and one on 12. This list was found by searching the [existing certified integers](quadratic-run.txt) for a collision. The new prime test was fixed afterwards at `ca4f42c`.

Curve | At 25 in that order | At 125 in that order | Weighted sum at 25 | $T_0$ at 125
---|---|---|---:|---:
Stein | $-16,-14,8$ | $4,12,-8$ | $-54$ | 16
53771 | $0,-2,-8$ | $-2,0,6$ | $-10$ | 0

At step $n$ use all lifts of each starting numerator to $m=125\cdot5^n$, keeping its multiplicity. Sum the resulting symbols to get $T_n$. For $5\mid m$ the [Hecke relation](segments.md#using-short-paths-to-go-further) gives
$$
\sum_{j=0}^4 z_{5m}(a+jm)=-4z_m(a)-z_{m/5}(a).
$$
At the first step subtract the weighted sum at 25 **once**. From the next step on each parent in the earlier full list has five children, giving the factor 5 in the recurrence.

Curve | $T_0$ | $T_1$ | $T_2$ | $T_3$ | $125T_0^2$
---|---:|---:|---:|---:|---:
Stein | 16 | −10 | −40 | 210 | 32000
53771 | 0 | 10 | −40 | 110 | 0

The last three columns of reports are deductions by recurrence. On 53771 the direct [625 table](deeper-run.txt) also gives the three first lift sums $8,2,-16$, hence $T_1=10$. The verifier sees the equation and tables. The reader sees only the recurrence and the disclosed reports. Giving away even the second sign leaves both histories. The arithmetic zero here is **on 53771**, where Bob's second derivative is positive.

## Make the reports out of weighted paths

Take $(a,m)=(m,N)=1$ with $N$ the conductor. Use the normalized weight-two newform $f$ of the curve and its least positive real period $\Omega^+$. Set
$$
I_{m,a}(t)=\frac{4\pi}{\Omega^+}\int_0^\infty
\operatorname{Re}f(a/m+iy)(m\sqrt N y)^t\,dy .
$$
The real part acts on $f$ only. Cusp decay at both ends permits differentiation of every order. The value is $z_m(a)$ at zero and $I''_{m,a}(0)$ inserts $\log^2(m\sqrt N y)$. Reflection of the numerator through zero preserves the integral since the Fourier coefficients are real. [Centering](paths.md#the-first-change-of-coordinates) matters.

For a good prime $q$, summing over all $j\bmod q$ in the Fourier expansion at $(a+jm)/(qm)+iy$ selects multiples of $q$. The [Euler recurrence](arithmetic.md) [STEIN@12] gives the sum of forms
$$
q a_q f(a/m+iqy)-q^2 f(qa/m+iq^2y).
$$
The positive vertical coordinate is $y$ here. In the integrals change variables to $qy$ and $q^2y$ respectively. When $q\mid m$ the second path has denominator $m/q$ and its log is already centered there. This proves the preceding lift rule for the entire functions with $q=5$.

When $q\nmid m$, the second term has baseline denominator $m$ and contributes $-q^{-t}I_{m,qa}(t)$. Remove the unique lift with numerator divisible by $q$. Its fraction reduces to $\bar q a/m$ modulo one, with $\bar q q\equiv1\bmod m$. Its original height contributes $q^t$. Thus the **remaining** lifts have sum
$$
\sum_{\substack{0\le j<q\\q\nmid a+jm}} I_{qm,a+jm}(t)
=a_q I_{m,a}(t)-q^{-t}I_{m,qa}(t)-q^t I_{m,\bar q a}(t).
$$

Let $F_n(t)$ sum the $I$'s in the list defining $T_n$. A prime $q\equiv\pm1\bmod125$ permutes the descendants of each original numerator, up to negation. Its inverse does too. The entire lifted list therefore gives
$$
(a_q-q^t-q^{-t})F_n(t).
$$
For a single prime its second derivative is $(a_q-2)F_n''(0)-2\log^2(q)T_n$. We want the last term. The prime need only respect the original classes modulo 125, however deep the later return.

## Three primes that work together

We could use a single prime with trace two. The [bounded search](unsigned-scan.txt) found none on either curve among the 648 eligible primes through 380000. There is no claim about larger primes. The first three eligible primes already suffice.

Prime $q$ | $a_q$ on Stein | $a_q$ on 53771 | Copies $w_q$
---:|---:|---:|---:
251 | 6 | −6 | 111
499 | −7 | 17 | 56
751 | 32 | 26 | 2

Count points on the two cubics. Subtract two from each trace. The rows are $(4,-9,30)$ and $(-8,15,24)$. Their cross product is $-6(111,56,2)$. Both dot products with the copy counts are zero. Using one fewer copy at 751 leaves multipliers $-30,-24$.

Start each prime from the same list. Add the three lists with these multiplicities and write $W_n$ for their combined second derivative. With
$$
K=111\log^2 251+56\log^2 499+2\log^2 751>0
$$
we have the exact formula
$$
\boxed{W_n=-2K T_n.}
$$
For example the first weighted **report** has magnitude $20K$ on both curves and opposite signs. All three unsigned reports in units of $2K$ are $10,40,210$ or $10,40,110$. The three-magnitude identity applies directly to the $W$'s. It recovers $|W_0|$ as $32K$ or zero. These are sums over paths with genuine squared logarithms. The sender can compute them using integer symbols and the explicit positive unit $2K$. The public reports can omit orientation. No choice of distribution or sign is needed.

This supplies an exact measurement for a specially chosen combination. The coefficient of the original $F_n''(0)$ was deliberately set to zero. Even $W_0=0$ gives no inference that $F_0''(0)=0$. [What survives when we keep Bob's coefficient?](balance.md)

## Replay and scope

Run `python3 -B experiments/unsigned.py` for the [record](unsigned-run.txt). `python3 -B experiments/unsigned.py --scan` prints the optional scan, one prime and the two traces per line. The proof uses only the first three. The old symbol enclosures, signs and tails are in [the calculation at 125 and 625](segments.md). Here the inputs are the isolated integers. Every new identity uses exact arithmetic or the full integrals, with no numerical logarithm or omitted tail. The [controls](../experiments/test_unsigned.py) check the lift multiplicities, both residue permutations, an ineligible prime, the old coefficient and the collision. The analytic step uses modularity and the good Euler factors. It is outside the Lean checks.
