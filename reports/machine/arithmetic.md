# Whose comparisons are they?

22 December 2026 · [Machine and replay](README.md) · [Equations and predictions](before.md) · [First answers](first.txt) · [Ledger](../../CLAIMS.md)

Every row used to exclude a value must be valid for that **same proposed value on the same input**. If an auxiliary reading changes in transit, give its replacement another column. Prove the price of the change. If no price is available, keep the two columns independent.

## Buying the constant on 389a1

Use the [dated releases](../../notes/389.md) and [saved enclosures](../../notes/389-run.txt). With $c=2\pi/\sqrt{389}$ and $\widetilde\Lambda(s)=c^{1-s}\Gamma(s)L(E,s)$ put $u_j=\widetilde\Lambda^{(j)}(1)/(2j!)$. The sign is positive. Use 48 coefficients, outward rounding at $10^{-16}$ and $q$ rounded above $e^{-c}$. The tail for the central sum is $2q^{49}/(1-q)$. The mesh for the second coefficient is $1/64$ through 32 with additional tail $8q^{32}/(1-q^{32})$.

* Tick 0 gives rank $a\ge2$ by points. At tick 1, $u_2\in[371891,387582]10^{-6}$ gives order $b\le2$. The reports agree.
* At 2, $u_0\in[-4,5]10^{-6}$. Thus $x=L(E,1)=2u_0$ satisfies $-8\le10^6 x\le10$. If $x\ne0$, take $m=|x|,h=1$. This proves the first row of `@389-period`. The row alone admits $m/h=10^{-5}$.
* At 3, the descent [KSW@5] gives $a\le2$. At 4, the [period argument](../../notes/four.md#a-successful-purchase) [NUMSYM@4] gives $\Omega^+>1/6$ and denominator at most 24 for $x/\Omega^+$. A nonzero numerator would imply $144m>h$. We may weaken that to $144m\ge h$.

The [Rocq client](../../clients/Machine.v#L105) takes the enclosure and weakened implication as premises, supplies the vector under the nonzero hypothesis, then replays the weights $1,10$ to prove $x=0$. The numerical analysis and arithmetic giving those premises remain external. With positive sign this buys $b\ge2$.

A different table asks whether either report could improve. Under the evidence at 1, set $r=a-2\ge0$, $s=2-b\ge0$. If either could improve, $m=r+s>0$. The [producer](../../experiments/machine.py) uses both directions of that equality. The cap gives $r\le0$. Now `@389-cap` still admits $(m,r,s)=(1,0,1)$. Even if we require even order we can double it. Adding $s\le0$ in `@389-pair` excludes every improvement. Under the sound accumulating timetable the last change was at **1**, certified at **4**. Admitting the low-order result from the outset permits certification at **3**.

## Can a fourth moment do the same job?

Use the full Euler factors on the other three equations. Each has positive sign, central zero and $a_5=-4$. Write $x=\widetilde\Lambda''(1)/4=L''(E,1)/4$, now with the appropriate conductor. The [joined integral](../../notes/join.md#what-remains) gives
$$
 R_4=48(\log5)^2 L''(E,1)=192(\log5)^2x.
$$
On the proposed nonzero branch set $m=|x|$, $h=1$, $j=\operatorname{sgn}(x)R_4/(192(\log5)^2)$. For the recorded interval $[\ell,u]/B$ enter
$$
 \max(0,\ell,-u)h\le Bm\le\max(-\ell,u)h,\qquad h\ge0,\qquad j=m .
$$
These are five integer rows. The division by a transcendental number is in the interpretation of the column. The two rows expressing $j=m$ carry no rounding error. The bound on the change of cut $C_4(iY)\to0$ leaves the interior term in $R_4$.

| Example | Outward bounds for $x$ | What survives |
|---|---|---|
| `@stein` | $[-1503655355748,1503655355747]10^{-280}$ | Arbitrarily small positive $m/h$ |
| `@997` | $[872743,928512]10^{-6}$ | $m/h=14508/15625$ |
| `@53771` | $2.9996<x<2.9997$ | The upper endpoint of the full recorded enclosure |

The last two intervals exclude zero. On Stein the same identity followed by its inverse has multiplier one. The extra digits and the exact identity together still allow every sufficiently small nonzero magnitude. A survivor demonstrates latitude in the supplied inequalities. Whether Stein's $x$ actually vanishes remains open here.

The [strip run](../../notes/strip-run.txt) supplies the full integer endpoints for Stein and 53771. It used [960 positive nodes](../../notes/strip.md) at spacing $1/80$, units $2^{-1024}$ and respectively 3,982,599 and 1,907,462 Fourier terms across the nodes. With $k$ terms at argument $t$, the omitted Fourier sum before multiplication by $t$ costs at most $2(k+1)80^2\,10^{-280}$. The mesh and omitted nodes together cost at most $1500000000001\cdot10^{-280}$. For [997](../../notes/join-run.txt) use the [160-term calculation](../../notes/contrast.md) at scale $10^{16}$ with ratio $65/64$ out to $Y\ge64$. For $c=2\pi/\sqrt{997}$ and $q$ rounded above $e^{-c}$ include $2q^{161}/(1-q)+12e^{-cY}/(1-e^{-cY})$ rounded upwards. All bounds in the table include tails.

## Why the search can return a witness either way

Write $Mv\le0$, $v_0>0$. The [search](../../experiments/comparison_search.py) uses Fourier–Motzkin elimination and carries nonnegative integer row weights. Eliminate a column other than the first. Keep the rows with zero there. Pair every positive coefficient with every negative one. Multiply by the opposite absolute coefficients divided by their gcd and add. The new inequality says precisely that a particular lower bound is at most a particular upper bound. Equal rows need only one derivation.

A row with just a positive first coefficient ends the search. Otherwise, after the last elimination, take $v_0=1$. Reinsert each variable in reverse order. Choose the largest lower bound when there is one, the smallest upper bound if there are only upper bounds, and zero if unconstrained. Every endpoint is rational. Clear the denominators together. This explains why even a real feasibility question has an integer witness here. The number of pairs can grow rapidly.

[Rocq proves the alternative](../../Dovetail/Elimination.v#L246) by integer elimination and [lifting intervals](../../Dovetail/Elimination.v#L79). The integer existence theorem is closed under the global context. The [real interpretation](../../Dovetail/Elimination.v#L268) uses Stdlib reals with `ClassicalDedekindReals.sig_forall_dec` and `FunctionalExtensionality.functional_extensionality_dep`. Python implements its own search. Each answer can be replayed independently in Rocq. There is no proof of the Python implementation or of a resource bound for a run.
