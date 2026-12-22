# Must we look at opposite sites?

22 December 2026 · [Play Rue's opening](digits/page.md) · [The exchange](README.md) · [Replay](replay.txt)

A reader has an integral 5-adic series $F(T)=\sum c_j T^j$. The first two coefficients vanish exactly, $c_2,c_3$ are divisible by 5 and $c_4$ is a unit. Write $v(5)=1$, $v(0)=\infty$. What forces $c_2\ne0$?

## Rue moves the instrument

At every nontrivial character of order $5^n$ the input $t=\xi-1$ has $v(t)=1/(4\cdot5^{n-1})$. The quartic term is uniquely smallest in valuation. All the readings give $4v(t)$, whatever the answer to our question. [Rue asked](digits/first.md) for $t=5$ and then for successive powers of 5.

Here are the actual readings. A and B use the [same branch as before](../../notes/segments.md#what-the-precision-means), trivial Teichmüller character, generator 6.

| $t$ | $5$ | $25$ | $125$ | $625$ | $50$ | $-50$ | $175$ |
|---|---:|---:|---:|---:|---:|---:|---:|
| A | 4 | 8 | 12 | 16 | 8 | 8 | 8 |
| B | 4 | 8 | 10 | 12 | $\ge9$ | $\ge9$ | $\ge9$ |

A uses [exact lower vanishings](../../notes/charles.md) and a unit at four. B uses $c_2,c_3,c_4\equiv625,1250,2401\bmod3125$ from the [saved calculation](../../notes/segments-run.txt). For $k=v(t)\ge1$ the unknown digits cost at least $5+2k$ in valuation and all terms from degree five on cost at least $5k$. We compute modulo $5^{\min(5+2k,5k)}$. Where the residue is zero the table gives just the lower bound. There is no equality claim for the last three readings on B.

The reader received only the first three columns. [Rue's review](digits/review.md) keeps $v(F(25))\ge8$ and $v(F(125))<11$. If $c_2=0$, the first forces $5^2\mid c_3$, and then the second fails. Dropping the first permits $T^4+5T^3$. Dropping the second permits $T^4$. Both rivals even pass the exact reading at 5 and the other retained exact reading.

**An editor changes one sign.** Replace $v(F(125))=10$ by $v(F(125))\ge10$. Now $T^4$ passes all three slips. An extra digit of divisibility can undo the inference. Keep track of whether an instrument gives an exact value or a floor.

For a second deal, keep only the two lower bounds at 50 and $-50$. The average of those series values kills the cubic. The quartic has valuation 8 and the even tail valuation at least 12. To reach 9 the quadratic must cancel the quartic at valuation 8. This certifies $v(c_2)=4$. [Rue asked](digits/return.md) what happens if we move either site.

## Two suffice whenever any finite list suffices

Allow **all formal series satisfying the opening rules**. Each slip gives a nonzero site $t_i\in5\mathbb Z_5$ and an integer $L_i$ promising $v(F(t_i))\ge L_i$. The finite list must be attainable by at least one such series. Define

$$
k_i=v(t_i), \qquad r_i=L_i-3k_i.
$$

The list forces order two exactly when there are two distinct sites $u,w$ whose slips satisfy

$$
v(u-w)<\min(r_u,r_w).
$$

These two slips alone force $v(c_2)=v(u)+v(w)$. If no such pair exists, an explicit series of order three fits the whole list.

**Try it.** With $L=9$ at both sites and $k=2$, the required separation is $v(u-w)<3$. Divide the two sites by 25 and compare modulo 5. The pair $50,-50$ works. The pair $50,175$ fails. The single polynomial $T^3(T-50)$ is zero at 50 and has valuation exactly 9 at 175. All three lower bounds in this little exercise came from the same B.

**Why the pair works.** Put $Q(T)=F(T)/T^2$, $k=v(u)$, $l=v(w)$ and $s=v(u-w)$. Eliminate the cubic by interpolating the constant term of $Q$.

$$
\frac{wQ(u)-uQ(w)}{w-u}
 = c_2-uw\left(c_4+\sum_{j\ge5}c_j\sum_{a+b=j-4,\ a,b\ge0}u^a w^b\right).
$$

The inner sum has valuation at least $j-4$, so the series converges and the bracket is a unit. On the left, the two terms have valuations at least $l+L_u-2k-s$ and $k+L_w-2l-s$. Our strict inequalities put both above $k+l$. Hence $c_2$ has valuation exactly $k+l$.

**Why a pair must exist.** For a nonempty list choose $j$ maximizing $r_j$. Without such a pair every site satisfies $v(t_i-t_j)\ge r_i$. This includes repeats of $t_j$. Now use

$$
G(T)=T^3(T-t_j).
$$

Its valuation at each $t_i$ is $3k_i+v(t_i-t_j)\ge L_i$. It has order three and still obeys every opening rule. For an empty list use $T^3(T-5)$. This also gives a single pass after choosing $j$. Any incompatible slip found in that pass pairs with $j$.

[Host's prediction](digits/prediction.md) · [Rue's test](digits/audit.md) · [Rocq, finite congruence choice](../../Dovetail/Receipts.v#L228) · [Rocq, integer implications on the two pairs](../../clients/ThreeFours.v). The congruence proof takes integer sites with precision $\max(0,r_i)$. Interpolation, series convergence and the arithmetic sources are separate mathematical inputs.

## What does reflection buy?

The actual ordinary series satisfy [a reflection](../../notes/component.md#an-arithmetic-scalar) that the opening withheld. Put $X=1+T$. For these signs and the corresponding $\beta\in\mathbb Z_5$,

$$
F(T)=X^\beta F(X^{-1}-1),\qquad 2c_3=(\beta-2)c_2.
$$

If $c_2=0$ the cubic vanishes too. This excludes Rue's order-three rival. Every order-four series gives $v(F(t))=4v(t)$ on these sites. **One lower bound above that value now suffices.** In particular B's slip at 50 alone forces order two. In fact $v(c_3)\ge v(c_2)$, so the cancellation forces $v(c_2)=4$ even from this one slip. The exact reading 10 at 125 would also settle order two.

This is sharp in the reflected formal class. Write $Y=T^2/X$ and $U=1+X^\beta$. The substitution fixes $Y$ and sends $U$ to $X^{-\beta}U$. Thus $U Y^2$ is an order-four rival satisfying every floor at or below the quartic readings. The binomial coefficients of $X^\beta$ are integral by continuity from nonnegative integer exponents.

**Can exact readings positively certify four?** Start from any reflected series of order four in our class and let the reader choose any finite set $S$ of nonzero sites in $5\mathbb Z_5$, even adaptively. Add

$$
5^M U Y\prod_{t\in S}\big(Y-Y(t)\big),\qquad M\ge1.
$$

The extra term has quadratic coefficient $2\cdot5^M\prod_{t\in S}(-Y(t))\ne0$. It has the same reflection and vanishes at every requested site. Every coefficient of the original series is preserved modulo $5^M$, so the first unit index and all the original character valuations survive. Even exact values at every site in $S$ coincide. By taking $M$ large enough we can respect any finite collection of coefficient congruences as well.

The rival depends on the stopping point. It obeys these formal rules. We have no second elliptic curve realizing it. In particular on A admitting the four point directions and the rank inequality excludes this rival right away.

## Replay

From the repository root run

~~~sh
python3 -B experiments/three_fours.py
python3 -B experiments/three_fours.py --slip 50 9 --slip 175 9
python3 -B experiments/three_fours.py --slip 50 9 --slip -50 9
python3 -B -m unittest discover -s experiments -p test_three_fours.py -v
./scripts/connections
~~~

The command with custom slips uses the broad formal class and lower bounds only. It takes attainability as a promise. A printed cubic can be checked at every supplied site. A pair certifies the order of every series fitting the list. The reader cannot infer existence of such a series from the pair.
