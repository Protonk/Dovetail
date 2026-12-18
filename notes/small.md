# Where the witnesses end

## Cubes

Run `python3 experiments/curves.py`. [ZIMMER@13] suggests [STEPHENS]. The following substitution is independent of the unavailable paper. For $D\ne0$ write $s=u+v$ and $d=u-v$. Then $4D=s(s^2+3d^2)$, so $s\ne0$, and
$$
(12D/s)^3-432D^2=432D^2(4D/s^3-1)=(36Dd/s)^2.
$$
The rational point $[1:-1:0]$ on the projective cubic gives the identity in the extended map, outside this affine calculation. The code uses `None` for O and checks both inputs and the result of the chord or tangent operation. On $y^2=x^3+Ax+B$ integral, [HEIGHT@462] requires integral affine torsion coordinates and $y^2\mid 4A^3+27B^2$ for nonzero y.

* D = 2, (1,1) gives (12,0). Its double is O. This witness says nothing about the rank of the whole curve.
* D = 9, (1,2) gives (36,−108), then (252,3996), then (73,−595). The third y is nonzero and divisible by 5. The discriminant $-432(432D^2)^2$ has only factors 2 and 3 up to sign. Thus the third multiple and hence P have infinite order. We get $a\ge1$, no b from this calculation.
* On $y^2=x^3-36x$, adding (0,0) carries (12,36) to (−3,9). Both doubles equal $(25/4,-35/8)$. The relation is $2P-2Q=O$. Altering the last y to 10 fails membership. Absence of this one relation would leave independence unknown.

## Odd-prime reader

Run `python3 experiments/reader.py`. For **every** deterministic reader with only the ordered transcript, either it fails to stop on $E_0:y^2=x^3-x$ or it has an indistinguishable input requiring the opposite answer. A reply is the displayed equation modulo an odd prime, or a bad flag. The witness uses only primes of good reduction so conventions at nonminimal bad models play no role.

Fermat's unit-area theorem and the congruent-number correspondence [WILES@3] give $a(E_0)=0$. Independently [TUNNELL@2] p.323 has leading coefficient 1 at $q^1$ in the odd test. In Wiles's count notation both counts are 2 (only $y=\pm1$), so $2\ne2\cdot2$. The obstruction is unconditional. The converse from equality in that account needs the positive-rank implication from central vanishing.

Take M to be the product of distinct queried primes, or 1 if none. On $E_M:y^2=x^3-x+M^2$, $\Delta=64-432M^4\ne0$. Both discriminants are 64 modulo each queried prime, which is nonzero there. Initially records are empty. Given equal records, determinism chooses the same stop and answer, or the same next prime. In the latter case this prime divides M, so the coefficients and replies coincide. Induction includes the final decision. Yet the tangent at $(0,M)$ has slope $-1/(2M)$, giving double x equal to $1/(4M^2)$, never integral. Nagell–Lutz proves positive rank. For the demo M = 3·5·7·11 = 1155. Repeated queries add no factor.

The reader function accepts only reduced replies and refuses extra arguments. This data interface assumes a fixed pure program. With integer coefficients exposed the initial records already differ at the constant term. The reader can branch before its first query. There is no fixed pair working at almost all good primes. Equal traces there imply isogeny [ISOGENY@22], which preserves rational rank by composition with the dual isogeny.

## Can either side finish?

Run `python3 experiments/small.py`. [First run](first-run.txt) was saved in 588cf48 before consulting [TABLES]. Model choices were informed by the reading, which already included rank examples. Each calculation gets the equation and any proposed points. Take $y^2+y=x^3+Ax^2+Bx$. Intervals below are for $\widetilde\Lambda^{(r)}(1)/(2r!)$, scaled by $10^6$. All analytic arithmetic uses integers and fractions.

Cremona / LMFDB | A,B | independent points | descent cap → with Selmer parity | w | r and nonzero interval | exact lower zeros | a,b
---|---|---|---|---|---|---|---
11a3 / 11.a3 | −1,0 | empty | 1 → 0 | + | 0, [126920,126922] | none | 0,0
37a1 / 37.a1 | 0,−1 | (0,0) | 2 → 1 | − | 1, [149485,156548] | value by sign | 1,1
389a1 / 389.a1 | 1,−2 | (0,0),(1,0) | 2 → 2 | + | 2, [371891,387582] | value by low-rank theorem, first derivative by sign after value | 2,2

**Algebraic checks.** The discriminants are −11, 37, 389. Each has one prime divisor to exponent one with $c_4=16A^2-48B$ a unit there. These models are minimal with multiplicative reduction there and good elsewhere, hence conductor $N=|\Delta|$. The 2-division polynomial in $t=2x$ is $f(t)=t^3+2At^2+4Bt+2$, Eisenstein at 2. There is no rational 2-torsion. For 37 the displayed point is outside the doubles mod 5. For 389 the two points and their sum (−2,−1) are outside the doubles respectively mod 11, 3, 3 by complete enumeration. Good reduction respects addition. Any relation modulo torsion can be divided by common factors of 2 until some coefficient is odd. The odd-order torsion subgroup consists of doubles, contradicting one of the reductions.

Use the Brumer–Kramer upper bound as stated in [KSW@5] Prop 3.1. No even multiplicative or additive contribution occurs. Here is the class group check so we need no GRH. The cubic order discriminant is $4\Delta$, maximal away from 2 by squarefreeness and maximal at 2 by Eisenstein (a local uniformizer in a totally ramified extension generates its integer ring). For field discriminant d every ideal class has an integral representative of norm at most $(2/9)(4/\pi)^{r_2}\sqrt{|d|}$. Indeed apply Minkowski [MILNE] Thm 6.3 to an integral ideal in the inverse class and the body $\sum|x_i|+2\sum|z_j|\le R$. Its volume is $2^{r_1}(\pi/2)^{r_2}R^3/6$ against covolume $2^{-r_2}\sqrt{|d|}\,\mathrm{Norm}(I)$. AM–GM bounds the element norm by $(R/3)^3$, then divide its principal ideal by I.

The integral caps are 1,2,8 respectively. The unique prime over 2 is principal by $f(0)=2$. For 389 there is one linear factor mod 3 and no linear factors mod 5,7. The norm-3 prime is principal by $f(1)=-3$, and residue degree ≥2 above any odd prime costs at least 9. Thus all three class groups are trivial. The 2-Selmer dimension caps are 1,2,2. For the first two, use [DD@28] Thm 4.19 at 2. The 2-infinity Selmer corank lies between rank and the 2-Selmer dimension by Kummer and the inclusion of the divisible part's 2-torsion in the image of finite-level Selmer. Its parity equals analytic parity. This sharpens the caps without assuming arithmetic rank parity.

**Analytic checks.** Count points even on the singular special fibre to get $a_N=\pm1$ [STEIN@12]. The multiplicative sign there is $-a_N$ and the real sign is −1 [PARITY@5]. The code computes the resulting w and Euler coefficients to 48, with the [proved tail bound](arithmetic.md). It brackets $\exp(-c/64)$ by alternating partial sums with rational bounds for π and square root, then rounds repeated products outward in units of $10^{-16}$. The π bounds here and in the negative control follow for example by Machin's formula $16\arctan(1/5)-4\arctan(1/239)$ using 12 and 13 terms as alternating bounds.

For r = 1,2 integrate from 1 to 32 on a mesh of 1/64. On each cell, enclose the exponential sum by endpoint bounds termwise, accounting for sign. Enclose log by right and left sums for $1/y$, then multiply interval bounds for the integrand. The unintegrated tail in y is at most $8q^{32}/(1-q^{32})$ where $q\ge e^{-c}$, since the weight is ≤1, $c>1/4$ and $|a_n/n|\le2$. For 389 the order-zero interval **[−4,5]** in millionths stalls. The independent points imply $a\ge2$, so [WILES@4] rules out $b\le1$. Thus the value vanishes exactly, and even completed parity gives zero first derivative also for ordinary L. With the positive second derivative we have b = 2. This uses an arithmetic input for the missing analytic lower bound. For 11 and 37 the analytic tests and sign suffice by themselves, then Wiles also gives a. The database equation and both rank fields agreed in all three cases.

**Second reading, 18 December.** [The denominator argument](four.md) now supplies the missing central zero of 389a1 directly from that same straddling interval. Keep the earlier proof to see which inputs the two routes spend.

**A bad stop reproduced.** `python3 experiments/controls.py` uses tighter constants and 65 terms for 389. In units of $10^{-12}$ the partial sum lies between 358 and 359. A safe radius rounded up is 5419. Dividing the tail estimate by $66c-1$ (using a lower bound on c) gives 271 rounded up, falsely excluding zero. The proposed kernel bound $e^{-x}/(x-1)$ already fails for $G_0(x)=e^{-x}$ at every $x>2$. For positive orders it follows when $x>1$ from the stronger $e^{-x}/x$ bound. This is an independent instance of the failure reported in [QUANTIFIERS] §10.
