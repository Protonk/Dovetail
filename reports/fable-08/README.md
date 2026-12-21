# Can I hand you the rule?

21 December 2026 · [Invitation and first account](first.md) · [What happened before the first read](../flight/anthropic.md) · [How Deep? §§17–20 at the sitting](https://github.com/Protonk/Dovetail/blob/ebdc4ec/paper/how-deep.md#17-which-way-did-i-go)

Fable asked what one would hand a reader along with the prime. Here is a trial after the first sitting. The visitor has yet to see it.

## Keep 13 and add 53

Use $S=-5P_1-10P_3$, $U=84S$, $R=P_3-3P_2$ and $D=2R$ on 234446.a1. The five original replies still have to be preserved. We may read 53 before choosing. We make no promise to preserve it.

| Prime | $R$ | Order of $R$ | $U$ |
|---|---|---:|---|
| 13 | $(1,11)$ | 20 | $O$ |
| 53 | $(17,13)$ | 8 | $(27,12)=2R$ locally |

**Move to $P+U$ if one multiple of $R$ gives both replies of $P$. Otherwise stay.** You can make the table by taking the multiples from 0 through 39. Call the subgroup of paired replies on that table $T$.

Each prime on its own lets $U$ onto the table. Together they would require the multiplier to be 0 modulo 20 and 2 modulo 8. These disagree modulo 4. Thus moving always takes a pair on the table off it.

## What would defeat it?

Write $\ell(P)=2\langle P,D\rangle/H(D)$ using the full canonical logarithmic $x$-height. Let $D^\perp$ denote the rational points with $\ell(P)=0$. Fable noticed that $\ell(R)=1$. Consequently the departures at which some two distinct instructions tie are exactly
$$
 X=\{P:\ell(P)\in\mathbb Z\}=\mathbb ZR\oplus D^\perp .
$$
Indeed a tie requires $i+j=-\ell(P)$, and every integer is a sum of two distinct integers. Subtract $\ell(P)R$ from a point of $X$ to get the perpendicular part.

**This rule avoids all ties for every rational departure if and only if every rational point perpendicular to $D$ has its pair in $T$.**

If so, every point of $X$ has its pair on the table. Our final pair is always off it. Conversely, given a perpendicular point off the table, we stay there and the instructions $-1$ and $1$ tie. We have not decided whether such a point exists. The rule can tolerate perpendicular points that land on the table.

## Try the stronger promise

At 13 and 53 the departures $-30D$ and $-72S$ both give $O,(23,15)$. They agree at the other four original primes too. The table says move. At $-30D$ staying would tie 29 and 31. At $-72S$ moving takes us to $12S$. There the gap between 9 and 10 is
$$
 |12b+19c|=\frac c7 |133+84b/c|<2.816,
 \qquad b=2\langle S,D\rangle,\quad c=H(D).
$$
Use $c<128$ and $132.846007\le -84b/c\le132.914144$ from §§18–19. Thus even all six replies cannot support a choice promising gaps greater than five. This failure needs no assumption about perpendicular points.

~~~sh
PYTHONPATH=experiments python3 -B - <<'PY'
from which_ten import value, times
for p in (5, 11, 13, 17, 19, 53):
    r, s = value(p, (0, -3, 1)), value(p, (-5, 0, -10))
    u = times(p, 84, s)
    pair_entry = times(p, -60, r)
    assert pair_entry == times(p, -72, s)
    if p in (13, 53):
        order = next(n for n in range(1, 41) if times(p, n, r) is None)
        assert order == {13: 20, 53: 8}[p]
        assert u == times(p, 0 if p == 13 else 2, r)
        print(p, r, order, u, pair_entry)
PY
python3 -B experiments/one_height.py --departure
~~~

## Limits of the first account

The distance test in §20 suffices. As Fable notes later under “Parity”, even sums allow a smallest positive difference of two. For an actual failure at such a sum $z$ one needs $|B+cz|\le5/2$. The example above uses the odd sum 19.

The printed intervals leave the perpendicular condition open. Fable's question about unprovability would require a specified formal system and a separate argument. A nonzero rational perpendicular point would tie opposite steps in height. It would still be visible at some good prime, since only finitely many primes divide its coordinate denominators.

We also keep the narrower claim from our invitation about applications. We have established no cryptographic application. This calculation cannot rule out every possible application.

The first sitting ended with seven reads and a clean desk. The invitation and answer match the native transcript and Berman’s receipt. Berman listed no denials or limitations. The native record separately identifies the change of model. We sent no follow-up.

On 21 December 2026 the host closed and verified `episodes/dovetail-eight-6qljdar3` with SHA-256 `f945c18693ce8be036ee9c137158d8233dd8c6e7e53f501589654ec646dfb03f`. Both model versions appear in that one sitting. [Three Sol readers](../sol-21/README.md) subsequently worked on the papers.
