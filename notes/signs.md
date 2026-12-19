# What did the coin make easy?

18 December 2026 · [Common signs](common-sign.md) · [Proof of the selection rule](selection.md) · [Ledger](../CLAIMS.md)

Put two sums on the board. One completely multiplicative function $e$ taking values in $\{-1,1\}$ has to serve both.

$$
e(8)+e(9),\qquad e(8)-e(9).
$$

Nine is a square. Eight has the sign of two. Whichever sign we give two, one sum vanishes and the other has absolute value two. **Who gets the zero?** An estimate on the pair can leave that entirely open.

[Gu and Iskander, v4, Lemma 5.5, pp.15–16](https://hexagonmath.org/pdf/2612.02573v4#page=15) [GU4@15] [GU4@16] need one signing to keep a great many sums small. They can choose the prime signs. They have to live with all the products. Their proof fixes a signing after using the measure. The theorem at this juncture asks for existence.

**We can recover that choice without putting weights on sign assignments.** There is a cost for each term in an expansion and a rule for choosing the signs in increasing prime order. The rule can honor an arbitrary prescription on some infinite sets of primes. We can also say precisely what is lost when more signs are prescribed, if we ask for a guarantee against general lists of tests.

## Where the equal weights enter

Write $\operatorname{sf}(n)$ for the product of primes with odd exponent in $n$. For example $32$ and $50$ both have label $2$. They move together in every signing. In the square of an absolute value, the term indexed by $m,n$ carries the sign of $\operatorname{sf}(mn)$. In a $2k$th power use the product of all $2k$ indices.

The paper's measure makes each term with label different from $1$ contribute zero to the integral. One prime occurring oddly suffices. Equal weights cancel its two values with all other signs held fixed. Independence makes that argument available at every prime. The label $1$ terms keep their full value. This explains both the convenience of the second moment and the importance of counting collisions of labels. The authors use Bonami's inequality for high moments, then Markov's inequality and a sum of failure bounds to get one choice across all tests.

There is a trap in removing the measure. On a finite set of primes, a normalized linear rule that kills every nonempty product of distinct signs has already specified all the weights. For any requested pattern $a_p$ its indicator is

$$
\prod_p (1+a_p e(p))/2.
$$

Only the constant survives, giving $2^{-r}$ on each pattern of $r$ primes. Calling this operation “keep the constant coefficient” changes nothing. This is a diagnosis of the shortcut. The construction below never asks for that operation on a space of choices.

## A decision with a cost

Expand the sum of the normalized $2k$th powers. For each term with real contribution $c\,e(s)$, set aside

$$
|c|\,r(s),\qquad r(s)=1/\lfloor\sqrt{s}\rfloor.
$$

An upper bound on $|c|$ works too. Terms with $s=1$ are already covered. Every other term has a last prime, the largest prime in its label. At that prime all the terms ending there have total $C$ if we choose plus and $-C$ if we choose minus. Let $B$ be their combined allowance.

**Keep plus if $C\le B$. Otherwise take minus.** Later choices cannot touch that group again. The [proof](selection.md) counts the entire allowance and deals with arbitrarily late tests.

Two checks on the interpretation matter.

* For $|e(8)+e(9)|^2$ the fixed contribution is $2$. The other two terms together are allowed $2$. We take plus and get $4$. Keeping the fair conditional score from increasing would require minus.
* The prices cannot be the moments of **any** law on signs. They give $r(2)=r(3)=1$ and $r(6)=1/2$. Applying them as moments to $(1-e(2))(1-e(3))$ would give $-1/2$ for an everywhere nonnegative expression.

The rule still uses a symmetry. Reversing the last free prime reverses the whole group. One could insist on a nonpositive contribution from every such group in a finite problem. That stricter rule coincides with descent of the fair conditional score. Our allowances let us keep a preferred sign at a positive cost, and bound how much future work can still reach a decision already made. The prices are our choice. The proof explains [how slowly they can decay](selection.md#how-expensive-is-the-whole-list).

## The first run

[Fixed inputs](signs-input.md) · [Exact record](signs-run.txt) · [Code](../experiments/signs.py)

Each entry below is a sum, before taking powers. The first three tests cover $32\le n<64$, the last $41\le n<53$.

Choice | Unit weight | $(-1)^n$ | $i^n$ | Short interval | Sum of fourth powers divided by squared interval lengths
---|---:|---:|---:|---:|---:
All positive | 32 | 0 | 0 | 12 | 1168
One common choice | 10 | 6 | $-2i$ | 4 | $7387/576$

The negative primes below 64 are $5,17,23,41,53,61$. The allowance lies strictly between $183.126$ and $183.127$. The exact fractions include every tuple. Two perfect zeros were spent. The rule promises an upper bound, with no claim of optimality.

An early decision can also go stale. With $e(3)=+1$, take $|e(12)+e(13)|^2/2$. At 13 the plus contribution is $1$ and the allowance is $1/6$. We choose minus. Add two copies of $|e(12)-e(13)|^2/2$. Now the plus contribution is $-1$ and the allowance is $1/2$. The earlier choice fails. [Reserving room for later tests](selection.md#one-choice-for-the-entire-list) is essential to the particular permanent procedure we use.

## How many signs may we be given?

Fix the signs on any set $F$ of primes. Erase those primes from $\operatorname{sf}(n)$ to get the remaining label $s_F(n)$. Write $d(n)$ for the product of the prescribed signs with multiplicity. Then $e(n)=d(n)e(s_F(n))$. On an interval $I$ put

$$
m_s=\#\{n\in I:s_F(n)=s\},\qquad
E_F(I)=\sum_s m_s^2.
$$

This counts ordered pairs whose relative sign has already been decided. A pair can be forced to agree or forced to disagree. A test can undo the known signs by multiplying by $d(n)$.

**Upper bound.** Given any predeclared list of at most polynomially many tests per dyadic scale $M$, each on an integer interval $I\subset[M,2M)$ with complex weights of modulus at most one, one extension works for them all. For every fixed $\epsilon>0$ the [selection rule](selection.md#what-we-can-choose) gives

$$
\left|\sum_{n\in I} w_n e(n)\right|\ \ll_\epsilon M^\epsilon \sqrt{E_F(I)}.
$$

The extension can depend on the list and $\epsilon$. The constant also depends on the polynomial bound. A finer version combines the actual coefficients within each label before taking the norm.

**Lower bound.** A list of $N=2M+1$ tests on the same interval forces at least $\sqrt{E_F(I)}$ for every extension. Put $\zeta=\exp(2\pi i/N)$ and use weights $d(n)\zeta^{j s_F(n)}$ for $0\le j<N$. The sums $S_j$ satisfy

$$
S_j=\sum_s m_s e(s)\zeta^{js},\qquad
\sum_{j=0}^{N-1}|S_j|^2=N\sum_s m_s^2 .
$$

Indeed the geometric sum for two different labels vanishes since the labels are distinct modulo $N$. The sum counts each named frequency once, **with the same fixed signing throughout**. This is a finite Fourier identity. It draws no signs. If every squared magnitude were smaller than $E_F(I)$ the displayed equality would fail.

Consequently the guarantee $\ll_\epsilon M^\epsilon\sqrt{\#I}$ for all such lists and every $\epsilon>0$ holds exactly when $E_F(I)\ll_\delta M^\delta\#I$ for all intervals and every $\delta>0$. For necessity include the frequency tests for all intervals at once. There are only $O(M^3)$ of them. For sufficiency split the available exponent between the upper bound and the collision count. This converse concerns arbitrary bounded tests. The four specific families in the paper need only the upper bound.

* With all primes free, $E_\varnothing(I)\ll \#I\log(2M)$ by [square spacing](selection.md#back-to-lemma-55).
* Even an infinite prescription works if $F=\{p_1<p_2<\dots\}$ with $p_j\ge 2^j$. The number of squarefree products of these primes up to $2M$ is at most $(2M)^\delta\prod_j(1+p_j^{-\delta})$ for every $\delta>0$. The product converges by geometric decay. Each new label combines at most this many old ones, so Cauchy–Schwarz bounds the increase in $E$ by that factor.
* With everything prescribed, $E_F(I)=(\#I)^2$. The single weight $d(n)$ already attains $\#I$. Even with everything free, allowing a new test to be written **after** seeing the signing would give the same obstruction by taking $w_n=e(n)$.

## The question to bring home

The construction lets us choose either sign at each free prime. We should ask separately who granted that freedom. A [common quadratic twist](common-sign.md#keep-the-tensor-products-on-the-two-actual-curves) of two elliptic curves has to come from one character. On Stein's original equation we are given the coefficients. The rule has no authority to alter them.

For Bob, **which terms are already tied together by the evidence he has, and what is the signed sum inside each tied group?** The [recurrence at 5](join.md#what-remains) already gives an example. With $d=\log 5$, moving its three shifts onto $u^2$ leaves the constant $8d^2$, which multiplies a known zero. Moving them onto $u^4$ leaves $48d^2u^2+8d^4$. The unknown second moment survives with a nonzero multiplier. The same calculation works on conductor 997, where that moment is positive.

Can another relation on the **fixed** coefficients force cancellation of this surviving contribution on Stein and fail on 997? The count alone describes the worst permitted tests. Even an excellent bound on the remaining sum still leaves the [question of exact vanishing](contrast.md#what-can-be-signed).
