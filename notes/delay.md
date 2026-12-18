# How late can the first drop be? · 18 December 2026

**A claim to try to break.** Someone who sees arbitrarily many local observations and arbitrarily deep 2-power descent can eventually certify positive rank whenever the 2-primary obstruction is finite. Allow the next observation to depend on all previous answers.

The following is an argument in ordinary mathematics using [SMITH2@10]. Only the finite transcript step is formalized. Its conclusion depends strongly on what an observation means.

**Later audit.** See [the count behind the matching premise](counts.md), [the obstruction without a measure](appointments.md#what-a-group-of-readers-can-certify) and [what unrestricted waiting permits](appointments.md#what-can-be-learned-for-free). The private randomness and price calculations below belong to the earlier contract.

## Contract

The secret is a displayed integral Weierstrass model over $\mathbb Q$ of a quadratic twist of $E:y^2+y=x^3+x^2-2x$ (389a1), including the trivial twist. Promise finite $\mathrm{Sha}[2^\infty]$. Queries, in any order and with repetitions, return

* the five displayed coefficients modulo any **positive** integer $n$, or
* for any $j\ge1$, $r_j=\dim_{\mathbb F_2}\operatorname{im}(\operatorname{Sel}_{2^j}\longrightarrow\operatorname{Sel}_2)$, via multiplication by $2^{j-1}$.

The reader knows the family and sees just this transcript. No height, minimality promise, conductor, timing, marked subgroup of points, equations of coverings or other twists of the secret. The decision is whether the secret has positive rational rank.

**Conclusion.** A sound reader cannot halt with yes on the displayed $E$. This holds even adding the local $\mathbb Q_v$-isomorphism class at any queried place. It concerns a restricted reader. The usual curve input gives the entire integer tuple at once.

## The arithmetic input

For **each** $m\ge1$, finite set of places $S$ and modulus $M\ge1$, infinitely many distinct rank-zero twists admit integral presentations matching $E$ modulo $M$, locally isomorphic to it on $S$, with
$$
r_1=\cdots=r_m=2,\qquad r_{m+1}=0 .
$$
Here is the deduction. In particular the foil can be chosen after the list is known.

1. The cubic for $E[2]$ is $t^3+2t^2-8t+2$ with $t=2x$. Eisenstein at 2 and nonsquare discriminant $4\cdot389$ give Galois group $S_3$. Twisting preserves this mod-2 action. There is no rational 2-torsion, so Smith's ranks at $2^j$ in [SMITH1@2] and [SMITH2@6] are exactly our $r_j$. Indeed multiplication by $2^{j-1}$ counts the full-length cyclic factors. The [two points and cap](small.md) on $E$ give $a=r_1=2$. Hence $r_j=2$ forever by [Kummer](arithmetic.md), with trivial 2-primary obstruction.
2. In [SMITH2@5]–[SMITH2@10] take $F=\mathbb Q$, $N=E[2^\infty]$, quadratic characters, elliptic local conditions, $V_0$ containing $\infty,2,389,S$ and every prime dividing $M$. Prescribe the **trivial** character at every place of $V_0$. The global trivial character witnesses Definition 2.10. There are infinitely many allowed twists, for instance by primes congruent to 1 modulo 8 times the product of the odd primes in $V_0$. All quadratic characters are admissible. The only submodules of $E[2]$ are zero and the whole group, both giving Tamagawa ratio 1 in Definition 2.4 (for the latter use multiplication by 2 on $N$). Thus every allowed twist is favored. Section 3.1 and Example 3.3 [SMITH2@12] supply the remaining hypotheses of Case 2.13 for $S_3$.
3. The parity map (2.4) is the sign character in additive notation. Fixed dimensions for identity, transposition and 3-cycle are 2, 1 and 0. We are in the parity-invariant subcase, even by the trivial twist. The limiting mass $P(2\mid\infty)$ for the initial dimension is **positive**. From the even alternating matrix formula on p.9 it equals $\frac43\prod_{i\ge1}(1-2^{1-2i})$. On a two-dimensional space the two alternating matrices over $\mathbb F_2$ have nullities 2 and 0. Each transition costs a factor $1/2$ and zero is absorbing.
4. Theorem 2.14 [SMITH2@10] therefore gives limiting relative frequency $P(2\mid\infty)\,2^{-m}$ for exactly $m-1$ stays followed by a drop, among these locally prescribed twists ordered by product of ramified primes outside $V_0$. Both $V_0$ and $m$ are fixed before the height tends to infinity. This gives existence with no useful search budget here. The general distribution without prescribed local conditions [SMITH1@4] alone would leave a gap.
5. For a twist in this event the vanishing cap gives rank zero. The identity $r_j=a+\dim 2^{j-1}\mathrm{Sha}[2^j]$ excludes elements of order $2^{m+1}$, so the 2-primary part is finite by finiteness at finite level. Its two cyclic factors each have length $m$. Indeed $r_1=2$ counts the factors and $r_m=2$ counts those reaching $m$.
6. Write the character using a positive squarefree integer $d$. At primes dividing $4M$ it is a local square unit. Choose $z\in\mathbb Z$ by the Chinese remainder theorem with $dz^2\equiv1\bmod 4M$. Put $t=dz^2$. Completing the square gives the following model of the same twist class
$$
y^2+y=x^3+t x^2-2t^2x+(t^3-1)/4.
$$
Its displayed coefficients match modulo $M$. It may be nonminimal. The twist is locally trivial on $S$. For a **model check only**, $M=360,d=409,z=13$ works. Neither the bare $d$ nor merely requiring $t\equiv1\bmod M$ suffices in general. No rank or Selmer calculation for 409 is intended.

Even the abstract groups and their downward maps through depth $m$ agree up to simultaneous isomorphism. On $E$ these are the Kummer quotients of the points. On the foil they are the $2^j$-torsion of $(\mathbb Z/2^m)^2$ with transition multiplication by 2. Choose generators at the top and descend. Both diagrams become $(\mathbb Z/2^j)^2$ with reduction maps. This supplies no identification of cocycles or of the subspaces arising from global points.

## From fixed requests to a reader

Follow a halting run on $E$. Take $M$ the lcm of the queried moduli and $m$ the largest requested depth, using 1 for an empty list, and collect any requested places. One foil from the argument matches all these answers. Equal past records force the same next move, so the final verdict recurs. Nontermination on $E$ already loses totality.

[Reader.finiteUse and noYes](../Dovetail/Reader.lean) prove the adaptive step for any deterministic rule. [Mixed.obstruction](../clients/Client.lean) groups the two types of requests by a finite bound $n$ on zero-based indices. For that client use $m=n+1$ and $M=\operatorname{lcm}(1,\ldots,n+1)$. The arithmetic hypothesis stays external. Run `./scripts/check.sh` for both and the [finite controls](../experiments/test_delay.py).

**Effectivity.** Given the list, enumerate positive squarefree $d$ satisfying the local tests. Assuming exact halting algorithms for finite Selmer groups as in [SMITH1@2], test the ranks through $m+1$ and search for $z$ modulo $4M$. The density argument guarantees success. No rank oracle or computation of an infinite group enters. Generating the original list by running an arbitrary reader may itself diverge. The obstruction only needs existence for a finite list.

## Earlier scoring rule

**Private randomness.** Even success probability strictly above $1/2$ on every input is impossible. Couple runs by the same private tape. If yes on $E$ has probability greater than $1/2$, restrict to yes runs using only the first $n$ queries in a fixed enumeration of the query *alphabet*. These events increase to the yes event since each halt uses finitely many queries. For some $n$ the restricted mass still exceeds $1/2$. A single foil matching that finite alphabet answers yes on **all those tapes**. No conditioning on a lucky stopping time is needed. Divergence counts as failure.

On a [return visit](../reports/sol-luna-01/visits/README.md) a reader gave a rule attaining a tie on the reference while winning strictly on each rank-zero input. The proof above is sharp at half. [Reader.jointUse](../Dovetail/Reader.lean) and [Mixed.oneFoil](../clients/Client.lean) check the finite replay in the alternative proof using finitely many accepting coin prefixes.

## The empty bag · after the second sitting

The [price question](../reports/tie/price.md) needs one more case. A depth is always positive, but a rank-zero bag may have **height zero**. For each fixed $M$ and finite $S$ as above, are there matching twists with $r_1=0$? The assertion about $m\ge1$ alone leaves this open.

Yes. Keep steps 1–3 above, including the prescribed trivial local characters and the even parity. In [Smith II, Case 2.13 and Theorem 2.14](https://arxiv.org/pdf/2207.05143v2#page=9) [SMITH2@9] [SMITH2@10] [SMITH2@12], use the all-zero sequence. Its initial mass is
$$
P(0\mid\infty)=\lim_{n\to\infty}P(0\mid 2n)
=\prod_{k\ge1}(1-2^{1-2k})\ge 1-\sum_{k\ge1}2^{1-2k}=\tfrac13 .
$$
The inequality follows by multiplying one factor at a time. Subsequent transitions have probability one. Positive limiting mass again gives infinitely many twists. The Kummer identity at level one forces rank zero and no 2-torsion in Sha, hence trivial 2-primary part. Apply step 6 unchanged. The same search now tests just $r_1=0$. No particular twist was computed.

This supplies a match through **zero paid questions** for any finite set of free observations. It fixes the first term of the bill. Without the empty bag, a reader can save a quarter penny on the geometric offer. See the [comparison](../reports/tie/price.md#back-to-the-twists) and [finite controls](../experiments/test_tie.py).

## Controls and a next question

* Move one level further on a **fixed** foil. The answer drops. With a given exponent bound $2^h$, $r_{h+1}=a$ on the entire promised class. Without a bound, a zero reply still certifies rank zero. Any pair with finite primary parts and all levels equal has equal rank by eventual stabilization.
* Reveal the full equation. The constructed inputs differ immediately. A marked rational point class of nonzero image in $E(\mathbb Q)/2E(\mathbb Q)$ would also settle positivity here. Neither observation is in the contract.
* The [5-Selmer pair](companions.md) has a different quantifier order. One pair agrees on **all named quadratic twists** at depth one. Here the pair changes with the finite depth, and the distribution theorem treats one family at a time.

## What if the reader can name another twist?

For every $M,m$ in the argument, **can we also insist on** $r_1(E^{5d})=r_1(E^5)$? Here $E^d$ denotes a twist, not a power. The extra observation is just that one dimension. This is the conjecture on the last card. The theorem used above gives marginal distributions. Intersecting two positive-density events could give the empty set.

**A first check.** Over $\mathbb Q$, the twist by 5 itself already exchanges two ranks without changing the 2-Selmer subspace. The canonical identification on 2-torsion identifies their ambient cohomology. Use [LOCAL2@7] Lemma 2.10 for $\mathbb Q(\sqrt5)$.

* The real place and 389 split. Indeed $5^{194}\equiv1\bmod389$.
* At 5 the 2-division cubic has no root modulo 5, so there is no local 2-torsion. This particular test fails at 3 where $f(1)=-3$.
* Every other finite place, including 2, is unramified in the quadratic extension and has good reduction on $E$.

Thus all the local conditions agree. In particular $r_1(E^5)=2$. Twisting again by 5 gives back $E$ up to rational isomorphism. Neither of the two level-one answers distinguishes these twists.

For the rank of $E^5$, fix $y^2+y=x^3+5x^2-50x+31$ as chosen by this question. No rank table was used. [First run](five-run.txt), `python3 experiments/five.py`. By [TWISTS@2] use $N=9725$ and the coefficients of $E$ multiplied by the quadratic character mod 5. Check against direct counts at 2,3,5,7,11. With the [same completion](arithmetic.md), $M_{\rm series}=300$, alternating degrees 11 and 10 and outward rounding at $10^{-16}$, we get $q=e^{-2\pi/\sqrt N}\in [9382732808737147,9382732808737148]10^{-16}$. Include the [same series and Fricke tails](companions.md). In millionths, $f(1)\in[27061833,27061930]$ (radius at most 49 from the tail), giving sign $+1$. Then $L(1)/2\in[4454627,4454628]$ (tail radius at most 1). By [WILES@4] rank is zero and Sha finite [IWASAWA@23]. The pair therefore works for the two first-level observations alone. No drop at level two has been checked, and the two displayed equations already differ modulo 2.

**One sufficient restriction to test.** In the earlier construction include 5 in $V_0$. If each prime dividing $d$ either splits in $\mathbb Q(\sqrt5)$ or has no local 2-torsion on $E$, apply the same lemma to $E^d$. Twisting preserves the 2-torsion action. The new bad primes are now covered and the old places still work. Thus $r_1(E^{5d})=r_1(E^d)=2$. What remains is to realize the late drop under that restriction, or find another way. Restricting **every prime dividing a variable integer** is stronger than fixing the twists at a finite list of places. Nothing above shows the density theorem survives it.
