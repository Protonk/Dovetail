# Can we keep seven totals instead of 49 weights?

The [referee's question](../reports/opus-01/referee-1.md) about [page 22](../paper/which-ten.pdf#page=22) is a good reason to try. The page uses three different fourth coefficients. The positive **complex** coefficient bounds the order at the center of the completed complex series. The other two coefficients belong to the ordinary cyclotomic series at 5 and 7. Neither assertion about them follows from that complex calculation.

Keep the original equation of conductor 234446, sign $+1$. Use the trivial Teichmüller branch, the generator $1+p$ and the ordinary unit root in the [normalization of Charles's calculation](../notes/charles.md#from-integers-to-coefficients). Here and below the inputs are the integral masses in that normalization, recorded to the indicated precision. We need no result from the December release.

| $p$ | Largest cusp denominator | What we can read |
|---:|---:|---|
| 5 | 25 | $L_5\equiv T^4\bmod(5,T^5)$ |
| 7 | 49 | $L_7\equiv4T^6\bmod(7,T^7)$ |
| 7 | 343 | $L_7\equiv21T^4+7T^5+39T^6\bmod(49,T^7)$ |

At level $p^n$ the ordinary masses $w_j$ collect the exponents $x\equiv j\bmod p^{n-1}$. For $k<p$, the expression $\binom{x}{k}$ is a polynomial with coefficients in $\mathbb Z_p$ because $k!$ is a unit. Its value throughout this class is therefore constant **modulo $p^{n-1}$**. Integrality of the measure on all finer classes allows us to calculate the series coefficient to that precision by summing $w_j\binom{j}{k}$. This controls the omitted refinements, even at $k=p-1$.

The [first run](../reports/fable-01/first-run.txt) has five weights equal to one modulo 5 and seven weights equal to four modulo 7. Over $\mathbb F_p$, multiplying $\sum_{j=0}^{p-1}(1+T)^j$ by $T$ gives $T^p$. This proves the first two rows by hand. At 7 we still cannot tell whether the fourth coefficient is zero.

## Lose the lift

Read the 49 weights in the [second run](../reports/fable-01/second-run.txt). Their fourth coefficient is

$$
\sum_{j=0}^{48}w_j\binom{j}{4}=46\,752\,097\equiv21\pmod{49}
$$

using the printed representatives. Collapse the seven lifts of each $r$ to $r$ itself. The seven total weights modulo 49 are $(18,18,4,18,18,4,18)$. With those representatives the same question gives $308\equiv14\pmod{49}$. The answer looks conclusive and it is wrong. Grouping the weights on this coarser partition retains the coefficient only modulo 7. Greater precision in the totals does not cure the loss of the exponents.

## Give back one linear combination

Write $j=r+7t$ with $0\le r,t<7$, $B(x)=x(x-1)(x-2)(x-3)/24$. Then

$$
B(r+7t)\equiv B(r)+7tB'(r)\pmod{49}.
$$

All remaining terms have a factor $49$ and $24$ is invertible. For the requested coefficient we need only

$$
\sum_{r=0}^6 B'(r)\sum_{t=0}^6 t w_{r+7t}\pmod 7.
$$

The inner moments are $(3,4,4,2,0,5,5)$ and the derivatives $(5,3,4,2,5,0,3)$. Their dot product is 1 modulo 7. Add 7 to 14. This recovers **21**. To see that some extra information is necessary for arbitrary weights, place a single unit at 0 or at 7. The totals agree. The fourth contributions are 0 and 35. We do not claim that both synthetic arrays come from curves.

~~~sh
python3 -B experiments/fourth_reading.py
python3 -B -m unittest discover -s experiments -p test_fourth_reading.py
python3 -B -m unittest discover -s experiments -p test_charles.py
~~~

[The two paths](../experiments/fourth_reading.py) add one block at a time. Cross them by the sequence of totals, then ask for the fourth coefficient. All seven nonempty matching prefixes separate on this data. The last command regenerates the two archived runs. The sign, period and error analysis in [the original note](../notes/charles.md#computing-the-integers) uses two Fourier sums with outward rounding in units $10^{-16}$ and cutoffs 50,000 then 380,000. Each half has tail at most $2q^{M+1}/(1-q)$, with largest charged radii 0.013407982 and 0.030171655. Integrality isolates one normalized integer in each enclosure. Using 999 terms already fails at denominator 25.

## What did we buy?

Using the hypotheses checked in [the same note](../notes/charles.md#why-a-nonzero-coefficient-caps-rank), [IWASAWA@20] Theorem 6.1 and [IWASAWA@22] Proposition 7.2 and Theorem 7.3 give $4\le r\le\operatorname{ord}_T L_p$. The two **different** nonzero fourth coefficients give the opposite upper bounds at 5 and 7. Thus the orders are four. The lower zeros are exact by the inequality. The displayed congruences alone cannot establish them. The 5-adic residue is a unit even though $a_5=-4\equiv1\bmod5$. The anomalous Euler factor alone does not determine the valuation of this coefficient.

The sentence on p.22 depends on the table in the linked note. One could print “The ordinary fourth coefficients are $1\bmod5$ at 5 and $21\bmod49$ at 7” beside that sentence. The archived paper is unchanged. The [question about the complex quadratic coefficient](vanishing.md) still has exactly the same independent gap.
