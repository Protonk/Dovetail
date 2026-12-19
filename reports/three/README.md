# Which of four primes must see only doubles?

19 December 2026 · [Question carried forward](../direction/README.md#what-i-would-ask-next) · [Proof of the ranks](descent.md) · [Bounds](bounds.md) · [First runs](plan.md) · [Ledger](../../CLAIMS.md)

**When two rational classes fill the quotient at 17, can a nonzero complex quadratic coefficient force the class at 5 to be determined by the class at 17?**

The implication remains open. We can now say exactly what the choice of primes costs. We can also show that **every one of the four possible functions occurs**, even with the same local 2-Selmer conditions everywhere, the same local curves at 17 and 5 up to isomorphism, positive quadratic coefficient and complex order two. Knowing that a function exists and knowing which function it is are different demands.

## Keep 17 and 5

Work with [Stein's equation and its twists](descent.md#the-common-space). Write 0 for a double, 1 for a non-double in a one-dimensional quotient. At 17 take $a,b$ to be the bits for the roots $0,12$ of $h$. On a twist by $d$ use $0,12d$. The third root reads $a+b$. The classes $A,B$ of the original $P_1,P_2$ have coordinates $(1,0),(0,1)$. At 5 write $c$ for the bit for the root $1$ or its twist $d$. The labels refer to local quotients. A curve filling 17 need not realize the original global classes of $P_1,P_2$.

Here are four twists of that one equation. In the table $b_2=L''(E^d,1)/2$ for the full complex $L$-function with centre 1. Each interval is rounded out from the [certified bounds](bounds.md). The columns for $c$ describe **all rational points** by the [rank calculation](descent.md).

| $d$ | $b_2$ lies in | $c(A)$ | $c(B)$ | $c(A+B)$ | Rule | Prime seeing only doubles among the four |
|---:|---|---:|---:|---:|---|---:|
| 1281 | $(42,44)$ | 0 | 0 | 0 | $c=0$ | 5 |
| 201 | $(54,55)$ | 0 | 1 | 1 | $c=b$ | 227 |
| 1561 | $(42,45)$ | 1 | 0 | 1 | $c=a$ | 113 |
| 3049 | $(12,45)$ | 1 | 1 | 0 | $c=a+b$ | 47 |

For instance 201 and 1561 each realize all four answers at 17 and both answers at 5. Ask for $A$ at 17. Every lift on 201 gives 0 at 5. Every lift on 1561 gives 1 there. All four twists are squares at 5 and nonsquares at 17, so their ratios are squares at both. All four have the very same sixteen Selmer classes. Each has just four rational classes. They have different quadratic coefficients. Only the nonvanishing and sign of that coefficient have been held fixed.

### How four separate tests can give one simultaneous witness

The following identities hold on the entire common space $W$ of sixteen classes. The root column is before multiplying by the twist. All four primes are good in the displayed examples. See the [root and mask calculations](classes.txt).

| Prime | Root | Bit |
|---:|---:|---|
| 5 | 1 | $c$ |
| 227 | 75 | $c+b$ |
| 113 | 39 | $c+a$ |
| 47 | 41 | $c+a+b$ |

For every rational image in $W$ filling 17, exactly one of these alternatives holds.

* Exactly one of the four primes sees only doubles. Its row gives the unique rule for $c$.
* Each prime sees a non-double. Then **one rational point** is a non-double at all four of them and is a double at 17. All eight joint replies at 17 and 5 occur.

Here is a construction that does not require a rank cap. Fix rational lifts $S,T$ of $A,B$ and let $u=c(S)$, $v=c(T)$. Among the four rows there is exactly one vanishing on both lifts, namely $c+ua+vb$. A point $Q$ with bit 1 in this row gives
$$
R=Q-a(Q)S-b(Q)T.
$$
Now $a(R)=b(R)=0$ and $c(R)=1$, so **every** row takes value 1 on $R$. Adding $R$ to the four combinations of $S,T$ supplies the other four replies. Conversely if this row is always zero the rule follows. With both lifts in hand, the search for a counterexample has only one prime left to test.

On Stein's curve itself take $S=P_1,T=P_2$. This selects **227**. Our $U$ already supplies $R$ and $V$ is invisible to all four tests. Thus the proposed implication on this particular curve is equivalent to $b_2=0$. The [existing interval](../../paper/which-ten.md#the-next-two-coefficients) gives $|b_2|<3.02\cdot10^{-268}$, including zero, with analytic orders 2 and 4 still possible. We have no new vanishing argument.

## How freely can we move the primes?

Let $E/\mathbb Q$ have full mod-2 image $S_3$, and put $D=E(\mathbb Q)/2E(\mathbb Q)$. There is no rational 2-torsion, so $\dim D$ is the rational rank. Use good odd primes. At a split prime $p$ write $L_p$ for reduction modulo doubles with two-dimensional target. At a prime $q$ with just one rational root write $\lambda_q$ for the one-bit map. For an onto $L_p$ the test is simply
$$
\lambda_q\text{ factors through } L_p
\quad\Longleftrightarrow\quad
\lambda_q(\ker L_p)=0.
$$

**Keep $p$ fixed.** Every linear functional on $D$ occurs at infinitely many $q$ by [§8](../../paper/which-ten.md#8-who-chooses-the-three-primes). If $L_p$ is onto, factorization for **every** such $q$ is equivalent to rank at most two. Even when the rank is larger, infinitely many $q$ give each of the four functions of $L_p$. Infinitely many others detect any specified nonzero element of its kernel.

For Stein, keep 17. The kernel has basis $U,V$. At 5, 13, 11 and 73 the respective pairs of bits on this basis are $10,01,11,00$. At 73 the bit is $b$ on all sixteen classes. At 5 it agrees with $b$ on $P_1,P_2$ and differs on $U$. Even the same first two readings and a nonconstant final bit can hide an extra direction.

**Move $p$ too.** Any two-dimensional quotient of $D$ can be observed at one split prime, up to a change of the two local coordinates. More precisely, any prescribed linear map $D\to E[2]$ is attainable up to this change, including maps of smaller rank. Apply [Mazur–Rubin, Lemma 3.5](https://arxiv.org/pdf/0904.3709#page=9) [LOCAL2@9–10] to the Kummer image with $\sigma$ acting trivially on $E[2]$. The target is now all of $E[2]$. As in §8 take the finite extension cut out by the action and the cocycles for a basis. Chebotarev gives infinitely many primes realizing the chosen conjugacy class. Conjugation acts by one common invertible map on the values since the coboundary term vanishes. Thus the kernel, and every relation between the answers, survives. Evaluation at Frobenius is the local quotient by [Lemma 2.2](https://arxiv.org/pdf/0904.3709#page=5). For a single bit use a transposition instead.

One may avoid any finite set. One may also keep a **compatible** invertible residue class modulo a fixed integer. Choose $\sigma$ with the specified action on the 2-torsion and the cyclotomic field, and include that field in the finite Chebotarev extension. Lemma 3.5 preserves the action on the maximal abelian extension. In particular one can keep the residue class of a known prime of the required type prime to the modulus. This does not prescribe a numerical prime or a labeling of its three roots.

**Keep $q$ fixed instead.** If $\lambda_q\ne0$ and the rank is at least three, choose one codimension-two kernel inside $\ker\lambda_q$ and one containing a vector on which $\lambda_q=1$. Both occur infinitely often. If $\lambda_q=0$ every test passes. For a concrete comparison with 5 fixed, both 249 and 409 fill the quotient at 137 and at 3947. At 137 they give different functions at 5 and at 3947 the same one. Both twists are local squares at all three primes. The [output](classes.txt) orders the three roots increasingly before twisting, with the three input words $110,011,101$.

### What a uniform proof would buy

For the $S_3$ family these statements are equivalent.

1. Whenever $b_2\ne0$ and $L_p$ is onto, the bit $\lambda_q$ factors through $L_p$ for **every** pair of the indicated types.
2. Every curve of complex order two in this family has rational rank at most two.

Indeed, rank at least three lets us choose $p$ onto and $q$ detecting its kernel. Conversely the two rational classes at $p$ already force rank at least two. By the [low-order theorem in Wiles, p.4](https://www.claymath.org/wp-content/uploads/2022/05/birchswin.pdf#page=4) [WILES@4] the lower coefficients vanish. Thus $b_2\ne0$ means order exactly two, and the proposed rank bound makes $L_p$ injective. This gives one inequality at one order under a Galois hypothesis. The argument does not reduce it to the two numerical primes 17 and 5 on every curve. In the presence of rational 2-torsion, three independent classes modulo doubles alone need not give rank three.

## Can we exhibit a counterexample?

The certificate must keep everything on **one curve**. It would comprise the three rational points giving $A,B,0$ at the first prime, with the last one giving 1 at the second, and an independent interval excluding zero for the full quadratic coefficient. Three distinct points alone would say too little. Under the hypotheses just given this would disprove the rank upper bound at order two.

**The closest mismatch in our file.** On 409 and 4201 all local 2-Selmer conditions agree with Stein's, and both twists are locally isomorphic to Stein at 17 and 5. Both have positive quadratic coefficient and order two. In the common space the [proved rational images](descent.md#points-and-cosets) are
$$
R_{409}=\langle U,V\rangle=\ker L_{17}|_W,\qquad
R_{4201}=\langle P_1+V,P_2+V\rangle .
$$
They have zero intersection and together span $W$. On 409 every rational point is a double at 17, and $U$ changes the bit at 5. On 4201 all four classes occur at 17, and the bit at 5 is $b$. The two lifts there mimic $P_1,P_2$ at 17 and 5 while differing by $V$ as global classes. Putting the lifts and $U$ on the same curve is exactly the step we cannot take. The earlier uncertainty on 249 and 409 is resolved. Both have rank two.

This also shows why the rational premise at 17 matters. On 409 **all four** test primes see a non-double, even on the very same point representing $U$. With the premise weakened to surjectivity of the Selmer group, this would be a false positive.

The [eleven checked twists](descent.md#points-and-cosets) all have rational rank and complex order two. None gives the required triple. The search in principle is one-sided. Enumerate integral nonsingular equations, primes and rational points by increasing height, testing the Galois and local conditions and dovetailing [effective enclosures](../../notes/arithmetic.md) of $b_2$. One can hold 17 and 5 fixed in the narrower question. A successful certificate stops the search, and a counterexample of the specified kind eventually supplies such a certificate. Without one it runs indefinitely. A finite screen cannot answer the universal question.

**What remains to explain.** On these twists, can nonvanishing of the complex coefficient, together with two rational lifts at 17, force *one* of 5, 47, 113 and 227 to see only doubles? Each choice occurs. The arithmetic exclusions use no analytic information. We have yet to find a reason the coefficient should require even one of them.

The [next investigation](../one/README.md) identifies a single pairing that suffices and finds two examples of order two on which all sixteen classes survive the first lift.

## Replay

~~~sh
python3 -B experiments/twist_graphs.py
python3 -B experiments/twist_graphs.py --screen
python3 -B experiments/twist_moments.py --three
python3 -B -m unittest discover -s experiments -p 'test_twist*.py' -v
./scripts/check.sh
~~~

The [selection record](plan.md) keeps the first runs and the unresolved interval for 4201 before tightening the tail. These are deductions from external arithmetic with finite controls. No Lean statement asserting BSD or a rank computation has been added.
