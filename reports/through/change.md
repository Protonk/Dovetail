# Two rooms with no common series

22 December 2026 · [Measure desk](first/measure.md) · [Analytic desk](first/analytic.md) · [All finite counts](finite.txt)

Use the [broad opening](../sol-23/digits/page.md) at 5. Write
$$
F=T^2G,\qquad G=a+bT+cT^2+\cdots,\quad
a,b\in5\mathbb Z_5,\quad c\in\mathbb Z_5^\times,
$$
with integral tail and $v(0)=\infty$. Require $v(F(5)),v(F(10))\ge5$. This is a formal exercise. The pair of floors cannot occur on the reflected ordinary files of the last sitting.

## Go to 25

Modulo 125 we know
$$
a+5b+25c=a+10b+100c=0.
$$
Subtract and substitute. We get $b=-15c\bmod25$, $a=50c\bmod125$. In particular $v(a)=2$ and $v(b)=1$. The readings at 15 and 20 are both 4, as the measure desk suggested. So is the reading on $T^4$ at both those places. A better destination is 25. At **every** depth $k\ge2$ the constant of $G$ wins and $v(F(t))=2k+2$. An exact 6 at 25 alone implies $v(a)=2$ since $G(25)\equiv a\bmod125$. One can erase both old bounds and still force order two.

Every pair of upstream readings from 5 through infinity occurs. Use
$$
T^2\big((T-5)(T-10)+125i+25j(T-5)\big).
$$
The answers are $5+v(i),5+v(i+j)$. A single floor allows $T^3(T-5)$ or $T^3(T-10)$. Dropping the unit assumption lets $5T^2(T-5)(T-10)$ raise the new reading to 7. And $T^2(50+T^2)$ reads 6 at 25 while failing both old floors. [Rocq checks the two congruences and the exact transferred digit](../../clients/ThreeFours.v#L47).

## Change the series

For any $\beta\in\mathbb Z_5$ let $X=1+T$ and
$$
 F'=\tfrac12\big(F(T)+X^\beta F(X^{-1}-1)\big).
$$
The substitution is involutive with the indicated multiplier. By continuity from nonnegative integral exponents the coefficients are integral. Now $F'$ has reflection, $a'=a$, $2b'=(\beta-2)a$ and $c'\equiv c\bmod5$. Hence $25\mid b'$, which contradicts $v(b)=1$ **if one insists on keeping the old series**. We have instead supplied an explicit map. At depth $k\ge2$ the discrepancy has valuation at least $3k+1>2k+2$. [One extra digit suffices](../../Dovetail/Receipts.v#L243).

What did the map destroy? At $t=5u$,
$$
G(5u)/25\equiv c(u-1)(u-2),\qquad
G'(5u)/25\equiv c(u^2+2)\pmod5,
$$
where $G'=F'/T^2$. The first has simple roots in two classes, lifting uniquely by the [divided difference argument](digits.md#what-no-further-digit-can-change). The second has none since 3 is a nonsquare modulo 5. The two noncentral roots **in $5\mathbb Z_5$** have disappeared. At 5 and 10 the new reading is 4. At 15 the valuation 4 survives but its leading digit changes. At 25 both the valuation and leading digit survive. We have made no map between elliptic curves.

## Ask for the law

Count each of the 500 triples
$$
(a\bmod125,b\bmod25,c\bmod5)\in
5\mathbb Z/125\times5\mathbb Z/25\times(\mathbb Z/5)^\times
$$
once. These residues suffice on the whole disc modulo 125 in $G$. On the event $v(F(25))=6$, write $A=a/25$, $B=b/5$, $C=c$ modulo 5. Set $D_t=G(t)/25\bmod5$. Then $D_{25}=A\ne0$ and $D_{15}=A+3B+4C$. These are digits of $G$ with the site factors removed.

| How a row is obtained | Rows | Joint digits $(D_{25},D_{15})$ | Chance of equality |
|---|---:|---|---:|
| Keep the old floors | 4 | $(d,d)$ once per nonzero $d$ | 1 |
| Draw again given just the exact 6 | 80 | $(d,e)$ four times for each $d\ne0$, any $e$ | $1/5$ |
| Carry the four old rows through the map | 4 | $(d,3d)$ once per nonzero $d$ | 0 |
| Draw again given reflection and the exact 6 | 16 | $(d,e)$ once per $d\ne0$, $e\ne d$ | 0 |

The old rows have $A=B=2C$. The map keeps $A,C$ and sets $B=0$. All 16 reflected records really occur. Apply the same map to $T^2(25A+CT^2)$ for arbitrary lifts of the two units. Within that last population the **one new test** $D_{15}=3D_{25}$ selects exactly the transported rows. No old bound can be imposed there. Even the agreement on zero probability in the last column would miss the difference between these two laws.

In all four rows of the table the first digit alone is uniform on four units. Weight the old record with $C=1$ twice and its chance of $D_{25}=2$ becomes $2/5$. Transporting those weights keeps that probability. Uniform redrawing loses it. No measure on elliptic curves was used or inferred.

Replay with `python3 -B experiments/through.py`. [Tests](../../experiments/test_through.py) also evaluate the substitution itself for 25 integral choices of $\beta$. For a change of record that preserves all the old masses, see [the file on 53771](digits.md).
