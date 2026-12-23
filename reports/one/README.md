# When does one of the four primes see only doubles?

19 December 2026 · [The four possible rules](../three/README.md) · [First pairing](quartic.md) · [Point and pairing records](pair.txt) · [Complex bounds](bounds.md) · [First runs](plan.md) · [Ledger](../../CLAIMS.md)

**When rational points fill 17, what could a nonzero complex quadratic coefficient do that would require at least one of 5, 47, 113 and 227 to see only doubles?**

It would suffice for the coefficient to force **even one of the sixteen classes to fail to lift at some finite stage**. We can prove the whole implication from that failure to a particular prime. We can also rule out requiring the failure at the first stage. On two curves the complex coefficient is positive, rational points fill 17, and all sixteen classes lift through 4.

The calculations below use only the original inputs. A failure at some finite stage would give more than the original question requires.

**23 December 2026.** With [OpenAI's rank proof of 19 December, Theorem 1.2](https://github.com/openai/math/blob/da599f2cecbc41da346df8a6f7af76ef37f27771/preprints/On-the-Birch-and-Swinnerton-Dyer-Conjecture-for-elliptic-curves-over-Q-December-19-2026/paper.pdf#page=2), $b_2(d)\ne0$ bounds the rank by two. Filling 17 forces rank at least two, so the rational image maps bijectively to the four classes at 17. The two witnesses therefore determine the rule on every rational point. The separate [finiteness theorem](https://github.com/openai/math/blob/da599f2cecbc41da346df8a6f7af76ef37f27771/preprints/Finiteness-of-Tate-Shafarevich-groups-of-abelian-varieties-over-number-fields-December-19-2026/paper.pdf#page=1) gives eventual failure of a lift by the criterion below. The two positive examples still disprove failure at the first lift.

## A single test

Use [Stein's model and the common space](../three/descent.md#the-common-space). Throughout, $d$ is a positive squarefree integer, $d\equiv1\bmod8$, coprime to $234446$, supported on primes inert in the 2-division cubic. This includes $d=1$. These hypotheses keep the entire 2-Selmer space $W$ of dimension four and all its local conditions fixed. Write $R_d\subset W$ for the classes of rational points on the twist. At each of the good primes in the question the roots are labeled by multiplying the original roots by $d$.

Let $a,b$ be the bits at 17, $c$ the bit at 5. The kernel of $(a,b)$ on $W$ has basis $U,V$. On it $c(U)=1,c(V)=0$. Therefore $U$ and $U+V$ are the only ways to change $c$ while keeping both answers at 17 fixed. Only these two need to be excluded.

| Bit on $W$ | 5 | 227 | 113 | 47 |
|---|---|---|---|---|
| Local test | $c$ | $c+b$ | $c+a$ | $c+a+b$ |

For each $p\mid d$ take the unique root $r_p$ modulo $p$ of
$$
f(t)=t^4+2t^3-3t^2-120t+256.
$$
Form just one sign
$$
\epsilon(d)=\prod_{p\mid d}\left(\frac{6-r_p}{p}\right).
$$
There are no zero residues, since $f(6)=34^2$ and the twisting primes exclude 2 and 17.

**Proposition.** If $\epsilon(d)=-1$, no nonzero element of $\langle U,V\rangle$ comes from a rational point. If rational points fill 17, exactly one of the four primes therefore sees only doubles. The identity of that prime can be computed before finding the two points.

For instance, $201=3\cdot67$. The roots are 2 and 41. At 3 the test reads the square 4. At 67 it reads $-35\equiv32$, a nonsquare. On this curve the prime seeing only doubles is 227. The [quartic calculation](quartic.md) explains the proposition, the number 6 and the selection of 227. The mechanism works for all four rules from the last file.

## Why the coefficient cannot be asked to force this sign

Here $b_2=L''(E^d,1)/2$ at the centre of the full complex $L$-function. The two point classes in each row already force both lower coefficients to vanish. The [enclosures](bounds.md) use no upper bound for the rational rank.

| $d$ | $b_2$ lies in | $r_d$ | Square root of $6-r_d$ mod $d$ | Only possible prime |
|---:|---:|---:|---:|---:|
| 118081 | $(145,197)$ | 24925 | 10995 | 5 |
| 132697 | $(173,254)$ | 49637 | 19871 | 113 |

Both twisting factors are prime. On **each** curve the entire first pairing vanishes, as verified on a basis and then by [all 210 ordered pairs](../../experiments/one_pair.py) of distinct nonzero representatives. Every class in $W$ is the image of a 4-Selmer class. In particular, the classes of $U$ and $U+V$ still pass. We have disproved the implication from the analytic and rational hypotheses to the existence of a prime seeing only doubles **on the image of the 4-Selmer group**.

The last column concerns the rational points. On 118081 the two exhibited masks 8 and 9 fill 17 and both give 0 at 5. Thus only the rule $c=0$ is possible. On 132697 the masks 3 and 9 force the candidate $c=a$. The points and first pairing alone give ranks between two and four. With Theorem 1.2 the indicated primes are conclusive. On 118081 the [later descent](../keep47/README.md) also gives rank two independently.

### Keep all five local curves

Compare 118081 and 341929. At $17,5,47,113,227$ the square signs of each twist factor are $+,+,+,+,-$. Their ratios are local squares, and the local identifications preserve the labeled bits. On both curves the same masks 8 and 9 are rational, the same two replies fill 17, and the 4-Selmer images inside $W$ are the same sixteen classes.

On 341929 we can also exhibit $U$ and $V$. Thus all sixteen are rational. The [point representing $U$](pair.txt) alone is a non-double at all four test primes and is a double at 17. We used no complex estimate on 341929. With OpenAI's Theorem 1.1 the rank gives order four. This comparison holds the observed local curves, the two lifts and the first Selmer lifting result fixed while showing why those facts allow a third direction.

On a second rank-four example, 23689, four integral points already suffice. The [quadratic interval](intervals.txt) is $[-0.001884,0.001878]$. It includes zero. Neither rank-four example supplies a counterexample to the original implication.

## What happens if we keep lifting?

Write $S_n=\operatorname{Sel}_{2^n}(E^d/\mathbb Q)$ and
$$
W_n=2^{n-1} S_n\subseteq S_1=W .
$$
The map is induced by multiplication on the torsion modules. Equivalently a class in $W_n$ has passed a lift through $2^n$. The spaces decrease and all contain $R_d$ by Kummer. Existence of a lift is all that is needed. Failure of one particular choice to lift further would be inconclusive.

**Claim.** Suppose rational points fill 17. Until the first strict decrease all sixteen classes remain. At the first decrease exactly four remain. They are precisely the rational classes and survive forever. At that very step the pairing gives the required prime.

**Proof.** Use the Cassels–Tate pairing with the elliptic curve identified with its dual. For $x,y\in W_n$ choose $X,Y\in S_n$ mapping to them. Define an $\mathbb F_2$-valued form by reading $0,1/2\in\mathbb Q/\mathbb Z$ as $0,1$ in
$$
B_n(x,y)=\langle x,Y\rangle_{\rm CT}
       =2^{n-1}\langle X,Y\rangle_{\rm CT}
       =\langle X,y\rangle_{\rm CT}.
$$
Here each argument of the pairing denotes its image in the Tate–Shafarevich group. The two expressions on the outside show independence of the lifts. The middle one gives alternation. The perfect quotient pairing of [Morgan–Smith, (1.5), p.2 and Example 1.4, p.5](https://arxiv.org/pdf/2103.08530#page=2) [PAIRING@2,5] with exponents $2$ and $2^n$ gives
$$
\operatorname{rad} B_n=W_{n+1}.
$$
Indeed pairing $x$ with every $Y$ tests exactly whether $x$ belongs to the image of $S_{n+1}$ in $S_1$. This argument needs no finiteness conjecture.

An alternating form has even rank. Since $R_d$ fills 17 the dimension cannot fall below two. Hence at the first strict decrease it falls from four to two and $W_{n+1}=R_d$. Now $W=R_d\oplus\langle U,V\rangle$. The form is nondegenerate on that last plane. In particular $B_n(U,V)=1$. Conversely this entry alone forces a strict decrease.

The functional $x\mapsto B_n(x,V)$ therefore takes values $1,0$ on $U,V$ and vanishes on $R_d$. Exactly four functionals on $W$ take those two values. They are the four local tests in the table. This identifies the prime. Equivalently, evaluate on the original basis classes $P_1,P_2$ above $(1,0),(0,1)$ at 17. If the results are $u,v$, the functional is $c+ua+(v+1)b$, since $c(P_1)=0,c(P_2)=1$. This calculation uses $P_1,P_2$ as Selmer classes on the twist. It does not assume they have rational representatives there. This proves the claim.

The [finite control](../../experiments/test_one_pair.py) checks all 64 alternating forms on $W$. Exactly 17 have a radical filling 17. One is zero and the other sixteen give the sixteen possible complementary planes. Without the premise, 409 has a nonzero pairing with $B_1(U,V)=0$.

## The strength of the missing implication

For these curves, with 17 filled, the following three conditions are equivalent.

1. At some stage even one class of $W$ fails to lift.
2. At some stage $U,V$ are still present and $B_n(U,V)=1$.
3. The rational rank is two and the 2-primary Tate–Shafarevich group is finite.

The claim proves the first two equivalent. For the third, the Kummer sequences identify $W_n/R_d$ with $2^{n-1}\mathrm{Sha}[2^n]$ inside $\mathrm{Sha}[2]$. If a decrease occurs, this quotient becomes zero, so the 2-primary group has bounded exponent and is finite by finiteness at each level. Conversely finiteness kills the quotient eventually and rank two gives the decrease. If the first form is zero and the rank is two, already $2\mathrm{Sha}[4]=\mathrm{Sha}[2]$ has dimension two. In particular $\mathrm{Sha}[4]$ contains two independent cyclic groups of order four.

**What the pairing alone leaves open.** Nonvanishing of $b_2$ forcing a finite decrease would suffice. It would prove a rank bound and a finiteness result together. The four-prime conclusion only asks that $R_d$ miss $U$ and $U+V$. It could still hold in a three-dimensional rational space containing $V$, or in rank two with divisible classes in $\mathrm{Sha}$. The sign calculation proves no implication from a complex coefficient to a later pairing. On Stein all sixteen classes already come from points, so every pairing here vanishes. Forcing any decrease from $b_2\ne0$ would settle the [quadratic coefficient left unresolved numerically](../../paper/which-ten.md#the-next-two-coefficients) on that equation.

## Replay

~~~sh
python3 -B experiments/one_pair.py
python3 -B -m unittest discover -s experiments -p test_one_pair.py -v
./scripts/check.sh
python3 -B experiments/one_grid.py
~~~

The full long grid is a separate computation with a C compiler supporting 128-bit integers and GMP. The standard suite checks the arithmetic, the stored intervals and smaller numerical controls. The optional [search](../../experiments/one_search.py) accepts `candidates`, `firstbox`, `wide`, `million` or `nextbox` to replay the corresponding [records](plan.md). The curve results use external mathematics. They are independent of the Lean theorems on dates.
