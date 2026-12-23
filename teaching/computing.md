# The test that never has to finish

Try the [dated experiment](../notes/389.md).

~~~sh
python3 -B experiments/dated389.py
~~~

It releases previously computed evidence on a schedule. In the first run the display reads $(2,2)$ at date 1. The proof that it will stay there arrives at date 4. With a different theorem it arrives at date 3. Remove the rank cap and watch what the same schedule can certify.

Why was there a wait at all?

## Two questions about an equation

Give both workers the five integer coefficients of the same nonsingular Weierstrass equation over the rationals. Write $r$ for the rank of its rational points and $a$ for the order of its $L$-function at 1. We reason in ordinary classical mathematics about algorithms over standard integers. No oracle for equality of real numbers is available.

**Alice** asks whether there are at least $m$ independent rational points. Enumerate tuples by increasing code length. Check the equation by integer arithmetic. To see independence modulo torsion one may enclose the determinant of the canonical height pairing. A strictly positive lower endpoint suffices. Revisit uncertain determinants. A basis exists by finite generation and its determinant is positive, so at a finite time the best lower bound $A$ reaches $r$. The empty tuple initializes $A=0$. [How the height errors are bounded](../notes/arithmetic.md).

One can instead enumerate points and finite lists of good odd primes together. Take the dimension of their joint image modulo doubles and subtract the dimension of rational 2-torsion, with a floor of zero. [The finite observation proof](../paper/which-ten.md#can-a-finite-set-of-primes-see-the-whole-rank) explains why some finite list suffices. An experiment restricted permanently to a favorite list does not have that guarantee.

**Bob** asks whether the coefficient of degree $j$ is nonzero. Compute rational intervals for the Taylor coefficients of the completed function centered at 1. Use modularity, the functional equation and [explicit tails](../notes/arithmetic.md). The completion factor is analytic and nonzero there, so the first nonzero index is still $a$. Retain the least index $B$ with a certified interval disjoint from zero, starting at infinity.

Consider the series $0+0z+0z^2+0z^3+9z^4$. Suppose all Bob gets at precision $n$ are intervals of radius $2^{-n}$ around the coefficients. The first test never excludes zero. The fifth succeeds immediately. A loop that waits at the first test is broken even on this polynomial.

Number each worker's finite jobs, including the requested precision. At stage $n$ give each of the first $n$ jobs a further step, saving unfinished work. A completed positive test enters the permanent ledger. Every fixed job gets arbitrarily much time. In particular the nonzero coefficient at the true order is eventually enclosed tightly enough to exclude zero. That order is finite because the analytic function is nonzero somewhere. Neither worker has to recognize its own last success.

## What could certify a date?

Without a theorem, equality of reports at $k$ gives only $a\le k\le r$. If tomorrow Alice shows five points, today's four did not bound her. If Bob proves the quadratic coefficient nonzero, today's fourth coefficient did not settle his order.

> **External hypothesis A.** Use the two directions of OpenAI's rank proof [OAIRANK@1], [Theorems 1.2 and 1.3, 19 December 2026](https://github.com/openai/math/blob/da599f2cecbc41da346df8a6f7af76ef37f27771/preprints/On-the-Birch-and-Swinnerton-Dyer-Conjecture-for-elliptic-curves-over-Q-December-19-2026/paper.pdf#page=2). They supply $r\le a$ and $a\le r$ respectively.

The first inequality makes $A\le r\le a\le B$. Equality of the outside numbers certifies every number in between. This is **soundness**. The second inequality makes $B\le A$ inevitable by the time both workers have entered their true values. This is **termination of the search for contact**. Together they give a total algorithm returning rank at the first equality. Compare [OpenAI, proof of Corollary 16.9, pp. 892–893](https://github.com/openai/math/blob/da599f2cecbc41da346df8a6f7af76ef37f27771/preprints/On-the-Birch-and-Swinnerton-Dyer-Conjecture-for-elliptic-curves-over-Q-December-19-2026/paper.pdf#page=892), which pairs a positive height determinant with a nonzero derivative of matching order. If issued later, the theorem would let us go back and date the first equal pair. Continue recording evidence after it.

Remove the first inequality and a meeting could be accidental. Remove the second and a permanent gap is possible. [Chase](../Dovetail/Chase.lean) and [Finality](../Dovetail/Finality.lean) separate these assertions under the stated stream hypotheses. This is why the gamble was about a uniform algorithm, distinct from a proof that a particular school of observers could be kept waiting.

## A different way to stop

Keep Alice. Replace Bob's intervals by successive descents at 2. For $n\ge1$ put $S_n=\mathrm{Sel}_{2^n}(E)$ and let $W_n$ be its image in $S_1$ under **projection**. The map on the torsion modules multiplies by $2^{n-1}$. The Kummer sequence gives, with $R=E(\mathbb Q)/2E(\mathbb Q)$ identified with its image,

$$
R\subseteq W_n,\qquad W_n/R\simeq 2^{n-1}\mathcal X[2^n].
$$

Indeed every rational class lifts using the same rational point. The image on $\mathcal X$ is multiplication by $2^{n-1}$, and the kernel left in the first Selmer group is exactly $R$. Inclusion in the opposite direction doubles local **representatives** at each step. [Try both maps on the eight replies](../paper/which-ten.md#can-we-take-zero-with-us).

> **External hypothesis B, independent of using A.** [OAISHA@1] Theorem 1.1 would give finiteness for every number field and abelian variety. We need only finiteness of $\mathcal X(E/\mathbb Q)[2^\infty]$ for this algorithm at 2.

Assume effective finite descent at each fixed level as in [the arithmetic contract](../notes/arithmetic.md) and [§13](../paper/which-ten.md#when-does-agreement-certify-the-rank). Then $\dim W_n-\dim E(\mathbb Q)[2]$ bounds rank from above. If the primary group has exponent dividing $2^e$, level $e+1$ attains $r$. Even the exponent need never be given as input. Run the jobs for levels and point searches together. Conversely, equality of a lower bound and this upper bound forces $W_n=R$. No element of order $2^n$ remains, so the whole primary group is killed by $2^{n-1}$. Its fixed-level subgroup is finite. This equivalence concerns this meeting procedure. A long wait gives no finite certificate that it will run forever.

On 118081 the first projected sizes are $16,16,4,4,\ldots$. Two independent rational classes already give size four. Level 8 settles the rank. A demand about exact local points can last until 32 or [escape every power of two](../reports/opus-01/five.md). The extra work is easy to miss if a program throws away the actual maps and records only the sizes.

**Cost.** The bounds on heights of the first useful points, the separation of a nonzero coefficient from zero, and the depths and sizes of finite descents determine the work. An existence proof of eventual agreement supplies no useful budget on its own. Under totality one can even compute a worst running time for inputs up to a given length by running them all to completion. That observation offers little help in scheduling the first run.

The simultaneous searches predate both this project and the release. See [our first account](../notes/archive/first.md), Stein [STEIN], Poonen [POONEN] and the unreviewed [QUANTIFIERS] §§4–5. The original wager fails **if** the effective inputs and either stated termination argument hold. This conclusion concerns computability of rank from equations. It makes no independence assertion about PA or ZFC, and the two approaches need no distribution on curves.
