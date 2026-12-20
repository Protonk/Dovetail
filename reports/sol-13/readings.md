# Which agreements certify the rank?

19 December 2026 · [The sitting](README.md) · [The paper](../../paper/which-ten.md#10-which-prime-sees-only-doubles) · [Finite controls](../../experiments/test_sol_13.py)

Use a single verified twist $A=E^d$ from §10 throughout a run. Let $S_n$ be its $2^n$-Selmer group, $W=S_1$, $W_n$ the projection of $S_n$ to $W$, $R=R_d$ the rational Kummer image in $W$, and $\mathcal X$ the Tate–Shafarevich group. At a finite date let $J$ be the span **in $W$** of the classes of the rational points exhibited. Thus
$$
J\subseteq R\subseteq W_n\subseteq W .
$$
All these spaces concern classes modulo doubles. The $J$ of p.42 concerned full point records.

## The full four bits

Read both bits at 17 and one each at 5 and 11. In the original basis the rows are $1001,0111,0110,0011$. They have rank four. The same reading $C$ is injective on $W$ for every twist under consideration by [§10](../../paper/which-ten.md#10-which-prime-sees-only-doubles). This does not require rational points to fill 17.

With $G,I,H_n$ now formed at **these** primes, projection in the Kummer sequence gives $(H_n+2G)/2G=C(W_n)$ and $(I+2G)/2G=C(R)$. By the [calculation on p.27](../../paper/which-ten.md#keep-all-five-local-curves)
$$
(H_n+2G)/(I+2G)\simeq W_n/R
\simeq 2^{n-1}\mathcal X[2^n].
$$
The last group vanishes exactly when $2^{n-1}$ kills the whole 2-primary group. Any element of higher order would have a multiple of order exactly $2^n$. Each fixed torsion level is finite by the finite Selmer group. Thus some such $n$ exists exactly when the 2-primary group is finite.

Use $C(J)$ for the lower table in a computation. Equality with $C(W_n)$ certifies $J=R=W_n$, the rank $\dim J$ and the exponent bound. This is the fixed-prime version of [the earlier rank argument](../../notes/arithmetic.md#two-ways-to-force-a-stop), expressed with simultaneous local readings. For a general reading with kernel $D$, the observed quotient is only
$$
C(W_n)/C(R)\simeq W_n/\bigl(R+(D\cap W_n)\bigr).
$$
For example K and T on 118081 fill 17 at the outset. Agreement there through 2 would give the false conclusion $\mathcal X[2]=0$. With the three readings on p.39 the kernel instead equals the plane witnessed by $K,T$. That is the [experiment with two gifts](README.md).

## An effective comparison with no higher local tables

Put $|S_0|=1$. There is no rational 2-torsion on this family. For rank $r$ the Kummer sequence gives $|S_n|=2^{nr}|\mathcal X[2^n]|$. Hence
$$
\frac{|S_n|}{|S_{n-1}|}
=2^r\,|2^{n-1}\mathcal X[2^n]|=|W_n|.
$$
The first equality uses the kernel of multiplication by $2^{n-1}$ on $\mathcal X[2^n]$. The formula requires a torsion correction on a general curve. For example a single rational cyclic factor of order two contributes to the first quotient and drops out of the second.

1. Verify the §10 hypotheses on the integer $d$. Enumerate rational coordinates by increasing height, verifying the equation. Retain the span of their simultaneous four-bit readings, including $O$ at the start. The count is the size of the span.
2. Interleave this enumeration with exact finite Selmer order computations for $n=1,2,\ldots$. Give both tasks unbounded time if they continue. Store every completed quotient. The external input is effective computation at each fixed finite level, as stated in [Smith, §1.1, p.2](https://arxiv.org/pdf/2207.05674#page=2) [SMITH1@2]. The repo checks consequences for the worked examples. It does not implement general higher descent.
3. Compare the witnessed count with the latest completed quotient after each change. Their equality suffices by inclusion and injectivity. If the 2-primary group is finite, a finite basis of $R$ eventually appears and a sufficiently deep computation finishes. Conversely any meeting proves the exponent bound. For an infinite 2-primary group the two tables never meet. Waiting a finite time cannot certify this case.

A meeting gives a retrospective date. Compare the certified rational count to all saved quotients to find the first equality depth. If the primary exponent is $2^e$, including $e=0$ for the trivial group, this depth is $e+1$. Compare separately with the dated lower counts to recover the first time the witnesses sufficed. On 118081 the successive quotients are $16,16,4,4,4$. Delay $T$ until the test through 16. The meeting then yields the bound eight. The stored quotients identify 8 as the first successful test and four as the exact exponent. Full records on **5, 19 and 13** first agree through 32.

These are assertions about ordinary arithmetic and a specified search under its effective input. They give no independence or undecidability conclusion and do not date the analytic order in the original two searches.

## What if a bit is missing?

Allow only root signs from the §3 norm search $|\mathrm N(z)|=2^ip$ at good $p>5$, $i\ge0$. Record 1 for a minus sign. By [the square test](../../paper/which-ten.md#a-square-test-before-the-search) all these rows kill $P_1+P_3$. Here are actual witnesses. The web reader and Sol II used different bases for the same row space.

| $p$ | $t$ root | $b$ root | Witness | Signed norm | Row |
|---|---:|---:|---|---:|---|
| 17 | 6 | 8 | $t^2+5t-32$ | 136 | 1110 |
| 19 | 4 | 6 | $t^2+3t-66$ | −152 | 0100 |
| 23 | 2 | 7 | $t^2-5t+6$ | −184 | 1011 |
| 137 | 63 | 83 | $t^2+3t-48$ | −548 | 0001 |

Use 19 and 137 together with either 17 or 23. Both triples have joint kernel $\langle P_1+P_3\rangle$. On the §10 twists scale the $b$ root by $d$. At 137 the two excluded roots $t=32,43$ have rows $0011,0010$. Either gives back the missing bit, and their sum is the available row. Their multiplier signs in §6 are respectively minus and plus. The accessible root $63$ also has a negative multiplier sign. The [specific transfer](../../paper/which-ten.md#6-where-did-the-missing-sign-go) needs $b=63$, hence $t=32$.

For this restricted reading $C$, the dimension of $W_n$ exceeds $\dim C(W_n)$ by at most one. Now use the alternating forms with radical $W_{n+1}$ on [p.24](../../paper/which-ten.md#what-would-one-failed-lift-tell-us) [PAIRING@2]. The radical identity holds before using any assumption that 17 is filled. Starting at dimension four, each decrease is even. This determines the missing dimension.

| Complete number of visible records from $W_n$ | $\dim W_n$ | Is agreement alone sufficient to force $J=W_n$ by dimension? |
|---:|---:|---|
| 1 | 0 | Yes |
| 2 | 2 | No |
| 4 | 2 | Yes |
| 8 | 4 | No |

In particular if four joint records pass and witnesses supply all four, we have rank two and the exponent bound. We never had to restore the missing sign or assume that 17 is filled. For eight records there is an actual failure. Take $d=1$ and exhibit only $P_1,P_2,P_4$. They supply all eight visible records at every depth and miss the independent $P_3$. The two-record row states a limitation of the dimension argument.

## Why does the last generation have so many children?

Use just the original three places of §13 on 118081. Count matching global classes for $(O,O,(4,0))$. A child projects to the specified parent under multiplication on torsion. The odd rational image makes every rational Kummer adjustment invisible.

| Through | Matching elements in $\mathcal X$ | Matching classes in $S_n$ | Children per matching class |
|---|---:|---:|---:|
| 2 | 1 | 4 | 4 |
| 4 | 1 | 16 | 8 |
| 8 | 2 | 128 | 16 |
| 16 | 8 | 2,048 | 0 |
| 32 | 0 | 0 | — |

Multiply the matching counts on p.40 by $4^n$. At level 2 only zero in $\mathcal X[2]$ matches. Under projection the matching elements of $\mathcal X$ have respectively one, two, four and zero matching preimages each, by doubling the displayed pairs $(u,v)$ on p.40. Each such preimage supplies exactly four lifts of any given matching parent. Lift the discrepancy on the parent by the surjective rational quotient map, whose kernel has four elements. [Sol I's calculation](exercise/one.md) gives the details.

There is a second way to see the widening. Once a first child exists, all possible changes of child are inclusions of $W$, by the torsion sequence and absence of rational 2-torsion. They add $2^n$ times the local representative at the next test. On the step from 2 to 4 the readings at 19 and 13 can still change. From 4 to 8 only 13 can change. From 8 to 16 none can change. Thus the respective numbers of changes preserving the request are $4,8,16$. On the next step all sixteen changes would still be invisible. **There is no first child to change.**

On 1281 at 13 the zero element of $S_3$ admits just $O$. The whole fibre of zero in $\mathcal X[8]$ admits all eight points, using the rational generator on p.39. This is the distinction behind the correction to p.40.
