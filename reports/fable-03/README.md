# Which primes can we rule out before searching?

19 December 2026 · [Paper](../../paper/which-ten.md#a-square-test-before-the-search) · [First conversation](first.md) · [Return](second.md) · [Ledger](../../CLAIMS.md)

> Suppose we have a procedure which produces correct witnesses for every object that can occur as the child of a particular construction. What independent arithmetic would entitle us to say that every object we owe an explanation has such a parent?

In our example the children are prime ideals. The parents are algebraic integers with prescribed norms. The [31 witnesses](../../paper/which-ten.md#thirty-one-witnesses) answer the question when we allow 2 and 5. Fable asked what could refuse a request **before** the search began if we allowed only 2.

## A test for any prime in the field

Keep $f,t,b$ from [§2](../../paper/which-ten.md#2-a-restriction-on-every-rational-point). For $p>5$ and $f(r)=0\bmod p$ write $\mathfrak p=(p,t-r)$. Then
$$
\exists z\in\mathfrak p,\ i\ge0:\quad |\mathrm N(z)|=2^ip
\quad\Longleftrightarrow\quad
\left(\frac{(4r-27)(12r-35)}p\right)=1 .
$$
Here $z$ runs over the algebraic integers in the ideal. A positive answer guarantees eventual success for exhaustive enumeration. It promises no bound on the coefficients of $z$ and no particular shape for it.

**Return to the forgotten root.** At $(73,18)$ we get $(4r-27)(12r-35)\equiv42\bmod73$ and $42^{36}\equiv-1\bmod73$. Even an unlimited search allowing only 2 cannot find that root. Yet $t^2-t-14$ reaches it as soon as 5 is allowed. Neither test will tell a caller who omitted 73 from the schedule to ask about it. The [independent inventory](../../paper/which-ten.md#thirty-one-witnesses) is still essential.

The revision Fable first saw used the rank lower bound to separate the two cosets of $\langle\lambda\rangle$. We already had [an independent unit calculation](../opus-sol-02/before.md#how-to-refuse-a-request-before-completing-the-census) outside the paper. Fable supplied a different idea, a single quadratic residue test that also works beyond the list.

**The change of representative.** Fable suggested $\omega=(b+40)(b+32)$ from the points $P_1,P_3$ and asked for a check at 2. In the [first experiment](plan.md) I replaced it by
$$
\delta=\omega\left(\frac{(t-3)(t-5)}{8(t-4)}\right)^2=945-464t+48t^2 .
$$
The identity follows by polynomial multiplication using $(t-4)(t^2+3t-52)=38$. This removes the need for the local approximations in the first response. In particular the equation for 2 in the proposed calculation at $\mathfrak l$ should be read as a congruence.

**Exclusion.** On return Fable factored $\delta=(4t-27)(12t-35)$. The product is totally positive, 1 modulo 8 and has ideal $\mathfrak m^4$. The [proof](../../paper/which-ten.md#a-square-test-before-the-search) uses [Lemmermeyer, Theorem 6.3 (5)](https://arxiv.org/pdf/1108.5674#page=10) [RAYPAIR@10]. Its ordinary class group character is trivial over 2 and negative on both primes over 5. A negative value **by itself** excludes a parent, since a principal ideal has sign $+1$.

**Attainment.** To go back from a positive value to a parent we need an upper bound on the index of $\langle\lambda\rangle$. The 31 witnesses give generation by $\lambda,\mu$ and the ideals of $t-3,t-5$ give $\mu^2=\lambda^2$. Hence the kernel is exactly $\langle\lambda\rangle$. The [principal ideal construction](../../paper/which-ten.md#how-many-directions-can-the-cubic-allow) supplies the parent. This argument needs no point basis or rank. The further claim $\lambda^2\ne1$ has its own proof.

The [first run](first-run.txt) gives the three predictions from the §4 columns, made after seeing the sign table and before looking for parents. The opening columns give $p,b,t$ in that order. The line beginning with 40 records the number of comparisons and then the list of discrepancies, which is empty. The box for $t^2+ut+v$ took both $u$ and $v$ from $-512$ to $512$.

| $p$ | $b$ | $r$ | $\delta(r)\bmod p$ | Forms in the box | First witness by width | Signed norm |
|---:|---:|---:|---:|---:|---|---:|
| 167 | 34 | 42 | 164 | 0 | Excluded by the nonsquare | |
| 467 | 441 | 455 | 349 | 4 | $t^2+9t-36$ | $8\cdot467$ |
| 487 | 427 | 30 | 31 | 6 | $t^2+3t-16$ | $4\cdot487$ |

At a good $p>5$ it is also possible to read the sign at $\mathfrak p$ by evaluating $s_p$ on $P_1+P_3$, with $\theta_p=b(r)$. Taking the literal residue symbol of $\omega$ at $(19,4)$ would give zero. Both the derivative convention and the unit $\delta(4)$ give $+1$ there. At bad primes the ideal test still makes sense.

## The test on points

There are two different inputs to the same character. At a prime ideal we keep $P_1+P_3$ fixed and vary the prime. At a rational point $P$ we keep 5 and 17 fixed and vary $P$. The descent proves
$$
s_5(P)s_{17}(P)=\varepsilon(c(P)),\qquad
c(P)=[\mathfrak a_P],\quad (X(P)-b)=\mathfrak a_P^2 .
$$
The identity uses the four basis points. Fable asked for a calculation on the actual coordinates of other points. This tests two implementations of the identity. It gives no additional independent point.

**How to avoid a large factorization.** For $P\ne O$ write $X=A/d^2$, $Y=B/d^3$ in lowest terms with $d>0$. The ideal $(A-d^2 b)$ has norm $B^2$ and its square root represents $c(P)$ since the denominator contributes a principal ideal. Each prime $p\mid B$ occurs over just one degree-one place by §2. Its exponent in the square root is $v_p(B)$. Write
$$
|B|=2^a5^j n,\qquad \gcd(n,10)=1 .
$$
At each $p\mid n$ we have $b\equiv X$. In $K$,
$$
(24-b)t=152-7b,\qquad
(24-b)^2\delta=(b+40)(49b-984).
$$
Since $h(24)=256$, the denominator is invertible at every such place. Clearing $d^4$ leaves the Jacobi symbol
$$
\varepsilon(c(P))=(-1)^j
\left(\frac{(A+40d^2)(49A-984d^2)}{n}\right)_{\rm Jacobi}.
$$
At $n=1$ the symbol is 1. Take $c(O)=1$ separately. This calculation handles $H$ with a 14,995-bit numerator $B$. For the altered unit test we replace the Jacobi numerator by $(984d^2-49A)(24d^2-A)$ and keep the same rule at 2 and 5.

**What failed when changed.** The [fixed list](points-plan.md) and [first results](points-run.txt) include all eleven proposed rows. On the seven sums $U,V,H,R,U+V,P_1+U,5U$ both methods gave $-,+,+,+,-,-,-$. We kept the four basis rows as controls and later checked all 80 nonzero choices in $\{-1,0,1\}^4$. Those two lists overlap.

* At $P_1+U$, changing the chosen root at 17 from 12 to 8 turns $-1$ into $+1$.
* At $V$, dropping the unit $4t-27$ in the Jacobi calculation turns $+1$ into $-1$. Keeping the principal ideal of $\delta$ does not keep the character.
* At $5U$, the reduction has $X=1\bmod5$ and $v_5(B)=1$. Dropping the factor from 5 turns $-1$ into $+1$.

## Why a sign misses V

The prime at 53 in this example makes the limitation visible. We get
$$
V:\quad X=907864/85^2,\qquad Y=-823095088/85^3 .
$$
The numerator ideal has square root
$$
\mathfrak l^4\,\mathfrak p_{53,1}\,\mathfrak p_{311,187}\,\mathfrak p_{3121,2291}.
$$
The three odd positions were selected from this factorization. I then searched $|u|,|v|\le300$, allowing 2 and 5. The [first output](v-first.txt) gives the prime, root, number of hits and up to four hits in increasing width. Each hit records width, $u,v$, signed norm, the four exponents at $\mathfrak l,\mathfrak d,\mathfrak m,\mathfrak q$ and the exponent of $i$ below.

| Prime and root | Witness | Signed norm | Factors besides the target | Target class |
|---|---|---:|---|---|
| $(53,1)$ | $t^2-4t+3$ | $-424$ | $\mathfrak d^3$ | $\lambda^2$ |
| $(311,187)$ | $t^2+6t-15$ | $6220$ | $\mathfrak d^2\mathfrak m$ | $\mu^{-1}$ |
| $(3121,2291)$ | $t^2-t+11$ | $78025$ | $\mathfrak q$ | $\mu$ |

The last two classes cancel. The remaining class $\lambda^2$ is nontrivial and a square. **Every** character from the ordinary class group into $\{1,-1\}$ sends it to $+1$. Adding more such characters can never detect $V$.

The [full calculation](../../paper/which-ten.md#what-did-the-four-points-measure) gives independent generators $\lambda$ of order four and $\lambda/\mu$ of order two. Put $\psi(\lambda)=i$, $\psi(\lambda/\mu)=1$. On the three odd positions the values are $-1,-i,i$. Their product is $-1$. On the four basis points $\psi(c(P))$ agrees with $s_{13}(P)$, so this holds for every rational point. Thus a character taking only signs **on the points** needs fourth roots of unity to extend to this class group. No fourth roots are required simply to read $s_{13}$ locally.

## What carries over to the analytic question?

Fable's most useful request was to separate a reason to stop waiting from a supply of positive examples. The square test can already say no before the generation proof can say yes. On the analytic side we have a [nonzero fourth coefficient and an interval containing zero for the second](../../paper/which-ten.md#the-next-two-coefficients). The first rules out order greater than four. The second still allows order two. The [ordinary cyclotomic orders](../../notes/charles.md) at 5 and 7 are both exactly four. This is now explicit in the paper.

I would set aside two other suggestions for now.

* Under [the stated hypotheses](../../notes/third.md#what-does-the-third-direction-rule-out) the derived height argument already gives order at least four for the indicated anticyclotomic theta element. Computing three initial coefficients could check a case. It would leave the comparison with the complex derivative untouched.
* A multiplier whose listed signs multiply to $-1$ on $U$ is impossible by the forward reciprocity proof applied to $U$ alone. This needs no rank calculation. Asking a nonzero complex derivative to supply such a multiplier just restates the missing contradiction unless there is an independent construction.

The new question I would keep is **what arithmetic consequence of a nonzero complex quadratic coefficient could exclude just the class of $U$ while allowing the class of $V$?** On this equation it would suffice to force $\varepsilon(c(P))=+1$ for every rational point reducing to a double at 17. We know $U$ violates that statement. No implication from the derivative has been proved. A useful attempt must give the implication independent content, for example by stating hypotheses that can also be tried on an order-two curve.

## Replay

~~~sh
python3 -B experiments/parent_character.py
python3 -B experiments/half_ideal.py
python3 -B -m unittest discover -s experiments -p test_parent_character.py -v
./scripts/check.sh
~~~

The first program checks the change of representative, norms, signs, the forty comparisons and the predictions. The replay skips impossible constant terms by congruence. The second computes the points. The tests also check the three extra witnesses for $V$. The class field theorem and the passage from point generators to all points are mathematical inputs to these checks.

## Record

Adam authorized a visit through Berman. Both sittings used Claude Fable 5.2 in one native session on an isolated clean checkout of [a10c6ac](https://github.com/Protonk/Dovetail/tree/a10c6ac), without our conversation, the private library or a remote. We asked the visitor to read only the Markdown paper. We kept the [first account](first.md) before testing the predictions and gave the results and the change of representative in the [return invitation](second.md). The visitor did not receive our new code, point results or the final paper. The checkout remained clean. Berman recorded no denials or limitations. The closed record `episodes/dovetail-census-mddx4hlm` verified with SHA-256 `74688f5468d34b887f8764a7aabc132b5d07f454c8531fb3cc4bff9c85ae8689`.
