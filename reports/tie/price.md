# What does a tie cost?

18 December 2026 · [Game](../../onboarding/tie.md) · [Class](../sol-luna-02/README.md) · [The swap](../sol-luna-02/return/README.md)

These are arguments after the sitting. The game is synthetic. The [last section](#back-to-the-twists) says which premises carry it back to the arithmetic reader.

## One penny, and what it buys

The reference always returns 2. Rival $h\ge0$ returns 2 through depth $h$, then 0. Each positive depth $j$ costs $j$, charges add, and the reader may skip all purchases. The reader sees replies and private fair tosses, may adapt and must stop almost surely on every input. Require reference success at least $1/2$ and rival success at least $1/2+d_h$.

With $d_h=2^{-h-1}$ the minimum expected reference bill is **one penny**. Let $K$ be the position of the first head, counting from one. At $K=1$ say rival for free. Otherwise buy depth $K-1$ and say reference exactly on 2. On the reference the paid half wins. On rival $h$ the free half wins and the paid wins have mass $\Pr(K>h+1)=2^{-h-1}$. The bill has mean $\mathbb E(K-1)=1$. The all-tails tape has measure zero.

Here is why *every* optimal buyer has the same purchase law on the reference. Let $A$ be the event of saying reference there, $p=\Pr(A)\ge1/2$, and $D$ the largest purchased depth, zero if none. Run rival $h$ with the same tosses. Every play in $A\cap\{D\le h\}$ repeats through the final declaration, now an error. Hence

$$
\Pr(A,D\le h)\le\tfrac12-d_h,\qquad
\Pr(D>h)\ge\Pr(A,D>h)\ge p-\tfrac12+d_h.
$$

Since $D$ is finite almost surely, letting $h$ grow forces $p=1/2$. A sequence of rival success rates can approach half strictly from above. The expected bill is at least $\mathbb ED=\sum_{h\ge0}\Pr(D>h)$, by counting the integers $0\le h<D$ on each run. The geometric requirements sum to one.

At equality no positive charge can accompany the maximum, and no individual tail can have slack. Thus, up to null sets, there is at most one purchase, $\Pr(D=j)=2^{-j-1}$ for $j\ge1$, and $\Pr(D=0)=1/2$. At $h=0$ the bound forces $A=\{D>0\}$ up to null sets. This explains why [03's seemingly expendable permission](../sol-luna-02/raw/03/exit.md) to spend nothing matters.

**Remove the stated margins.** The opening question requires only a strict win on each rival. Its infimum bill is zero. With probability $2^{-m}$ run the one-penny rule, otherwise guess with a fair coin without buying. Every rival keeps a positive edge, now $2^{-m-h-1}$. A zero bill would force $D=0$ almost surely and replay would lose the strict edge even at height zero.

**Free observations.** On the [tags card](../../onboarding/tie.md#tags), fix $h$. In $A\cap\{D\le h\}$ first keep only runs using moduli at most $n$. Invoke the promise once with the least common multiple of $1,\ldots,n$. One rival captures all these errors, so this event has mass at most $1/2-d_h$. The events increase to the desired event since each halt saw finitely many moduli. The rival may change with $n$. Choosing a different one for each tape would give no bound on their combined mass.

## Three questions from the class

[02](../sol-luna-02/raw/02/exit.md), [05](../sol-luna-02/raw/05/exit.md) and [08](../sol-luna-02/raw/08/exit.md) asked what happens when the advantages rise again. [04](../sol-luna-02/raw/04/exit.md) changed the price of a question. [03](../sol-luna-02/raw/03/exit.md) wanted to see divergence directly.

Take positive computable rational requirements $d_h\le1/2$ with a supplied computable rate of convergence to zero. They may come in any order. Let $c(j)$ be a finite nonnegative nondecreasing price, $c(0)=0$. Put

$$
b_h=\sup_{k\ge h}d_k,\qquad
\boxed{\displaystyle \min\mathbb E_{\rm ref}[\text{bill}]
=\sum_{h\ge0}(c(h+1)-c(h))\,b_h .}
$$

This includes infinite expectation. Indeed $\Pr(D>h)$ is nonincreasing, so it must cover $b_h$. The bill covers $c(D)$, the sum of the price increments through $D$. Taking expectations of the nonnegative partial sums proves the bound.

To attain it, answer rival immediately with probability half. Otherwise sample a nonnegative $J$ with $\Pr(J>h)=2b_h$. At zero say reference for free. At positive $J$ buy that depth once and say reference on 2, rival on 0. The reader wins with probability $1/2$ on the reference and $1/2+b_h$ on rival $h$. No tags are needed.

For implementation, compute $b_h$ by looking far enough that all omitted terms are smaller than $d_h$. To sample $J$, read fresh binary digits for uniform $U$ and take the first $j\ge0$ with $U>2b_j$. Compare by refining the dyadic interval for $U$ until it excludes each threshold being tested. The endpoints, ties and $U=0$ form a null set. All other runs use finitely many digits and tests. A bare promise of convergence would leave the finite search for the supremum unjustified.

* **Swap.** Exchange $d_1$ and $d_2$ in the geometric example. Their sum stays fixed. Now $b_1=b_2=1/4$. The extra $1/8$ at index 1 raises the minimum to $9/8$. Move the purchase at depth 2 to depth 3. This costs an extra penny on exactly one run in eight.
* **Sparse demands.** Even summable requirements can force infinite expected cost at linear prices. Start with the geometric example and replace $d_{2^m}$ by $2^{-m-1}$ for $m\ge1$. Their added sum is at most $1/2$. On $2^{m-1}<h\le2^m$ the bound $b_h\ge2^{-m-1}$ costs at least $1/4$ per block.
* **Harmonic.** Set $d_h=1/(2(h+1))$. The sampler works. To see divergence without the tail identity, on each run the sum of the powers of two at most $D$ is at most $2D$. But each term $2^m\mathbf1_{\{D\ge2^m\}}$ has mean at least $1/2$ by replay at $2^m-1$. Taking arbitrarily many terms rules out a finite bill.

## What does one toss buy?

[06](../sol-luna-02/raw/06/exit.md) and [07](../sol-luna-02/raw/07/exit.md) asked about the exceptional tape. Requiring finite termination on **every** tape forces a finite tree on the reference. Otherwise at each fork pick a child with unbounded remaining depth, producing an infinite play. A finite tree uses only bounded depths. Replay now defeats strict success on all rivals. Assigning a default value *at infinity* gives no finite test that the tape will never change. A single geometric integer supplied in one step has infinitely many possible outcomes. The opening rule with that $K$ stops for every outcome.

Under almost-sure stopping with fair tosses, any successful rule with all $d_h>0$ needs **at least two tosses in expectation** on the reference. For every $n\ge0$, some length-$n$ prefix must require a further toss. Otherwise finitely many prefixes cover all runs and give a common bound on the queries. A deterministic infinite pause before the next toss on a whole prefix would violate almost-sure stopping. So the toss count $T$ satisfies $\Pr(T>n)\ge2^{-n}$, and these lower bounds sum to two.

The first-head rule attains both minima, including after the swap. Even for the harmonic card two tosses in expectation suffice. At $K=1$ say rival. Otherwise buy $2^{K-1}-1$ and use the same declaration. For $2^m\le h+1<2^{m+1}$ the paid win mass is $\Pr(K\ge m+2)=2^{-m-1}\ge d_h$. The expected bill is still infinite. The card allows excess success.

[01](../sol-luna-02/raw/01/exit.md) asked about sampling an arbitrary integer law exactly. Some require infinitely many tosses in expectation. Give block $n\ge1$ mass $2^{-n}$, split equally over $2^{2^n}$ distinct integers, with disjoint blocks. A stopping prefix for any one of those integers has mass at most $2^{-n-2^n}$, so it uses at least $n+2^n$ bits. Each block therefore contributes at least one to the expectation.

## Back to the twists

Keep the [restricted transcript](../../notes/delay.md#contract) and promise either the displayed reference 389a1 or a rank-zero twist with finite 2-primary obstruction. A positive depth costs its index. Coefficient residues and, optionally, local isomorphism classes at individually named places are free. Pay nothing for computation or tosses. Set $h$ to the maximum cyclic length on a rank-zero input, zero for the empty bag, and impose the corresponding advantage on **every** such input.

For the upper bound say reference on any positive paid reply, rival on zero. Positivity is exactly $j\le h$ on a rival. For the lower bound the [matching twists](../../notes/delay.md#the-arithmetic-input) give the replies 2 through $h$ and 0 thereafter. Use the common modulus argument, bounding any place queries by the first $n$ places in a fixed enumeration at the same time. [Height zero](../../notes/delay.md#the-empty-bag--after-the-second-sitting) needs a separate use of [SMITH2@9] [SMITH2@10]. Thus the price formula applies, with the arithmetic existence assertion external. It measures this chosen query charge. It gives no running time for descent or decision procedure for arbitrary equations.

**Control.** Exclude the empty bag. The geometric requirements now start at $h=1$. Monotonicity forces $\Pr(D>0)\ge\Pr(D>1)\ge1/4$, and the bounds from 1 onward sum to $1/2$. The minimum is $3/4$. In the original rule replace buying depth 1 by saying reference for free. All remaining rivals give the same decisions as before. Against an empty bag this would win only $3/4$ where certainty was required.

[Exact controls](../../experiments/test_tie.py) use fractions. For $K\le n$ the omitted probability is $2^{-n}$, the omitted expected toss count $(n+2)2^{-n}$ and the omitted geometric bill $(n+1)2^{-n}$. The harmonic bill through $n$ is $n/2-1+2^{-n}$ with infinite remaining expectation. Run `python3 -B experiments/test_tie.py`. The [Lean replay](../../Dovetail/Reader.lean) concerns finite deterministic observations. The probability and arithmetic arguments here are on paper.
