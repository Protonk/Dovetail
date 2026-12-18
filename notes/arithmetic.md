# From equations to streams

This is the mathematical contract for [Chase.lean](../Dovetail/Chase.lean). The external results and the constructions here have no Lean implementation. The exact examples implement small parts.

## What the searches check

The input is the signed integer tuple $(a_1,a_2,a_3,a_4,a_6)$ in
$y^2+a_1xy+a_3y=x^3+a_2x^2+a_4x+a_6$ with nonzero discriminant. Include the point at infinity. Both workers get the same tuple. No labels or rank hints.

**MW and Height.** Enumerate finite tuples of reduced rational points by total code length. Verify membership exactly. Mordell–Weil gives finite generation [STEIN@32]. Use the positive definite Néron–Tate pairing on the free quotient [STEIN@10]. In the normalization $H(P)=\lim_m 4^{-m}h_x(2^mP)$, take $h_x=\log\max(|u|,v)$ for reduced $x=u/v$, $v>0$, and zero at infinity.

One way to obtain a computable uniform-in-the-point error constant is to transform effectively to a short integral model and use the duplication map on the projective x-line. Its homogeneous numerator and denominator are coprime quartics since the discriminant is nonzero. The sums of absolute coefficients bound their values above by $C\|(u,v)\|_\infty^4$. Homogeneous Bézout identities express $R u^d,R v^d$ as integral polynomial combinations of the quartics for computable nonzero R and some d. Thus the common divisor divides R on primitive input and the same identities bound the maximum below by $c\|(u,v)\|_\infty^4$ with computable $c>0$. So $|h_x(2P)-4h_x(P)|\le K$ effectively, including a pole. Sum the geometric tail to get error at most $K/(3\cdot4^m)$. Compare the explicit height bound cited in [STEIN@11].

Enclose logarithms by rational intervals, polarize via $(H(P+Q)-H(P)-H(Q))/2$ and evaluate the determinant with outward bounds. Accept k only for a strictly positive lower endpoint. The empty tuple gives zero rank lower bound. A free basis occurs and its determinant is positive, so refinement eventually works. A tuple dependent modulo torsion has zero determinant. For an actual decision on independence one can also enumerate nonzero integral relations summing to O, since a torsion sum can be multiplied away.

**LocalData and Modularity.** Use minimalization and Tate's algorithm for conductor N and bad factors, effective local root numbers for sign w [PARITY@5], point counts, multiplicativity and Euler recurrences for $a_n$ [STEIN@12]. These are external algorithmic inputs. Modularity gives continuation and the functional equation [STEIN@13]. The series has first coefficient 1, so it is not identically zero. Its order b at 1 is finite.

**Tail.** Here is a derivation with the normalization exposed. Put $c=2\pi/\sqrt N$, $f(y)=\sum_{n\ge1} a_n e^{-cny}$ and $\widetilde\Lambda(s)=c^{1-s}\Gamma(s)L(E,s)$. The weight-two Fricke relation gives $f(1/y)=wy^2f(y)$. Split the Mellin integral at 1 and invert the lower interval. Then
$$
\widetilde\Lambda(1+z)=c\int_1^\infty f(y)(y^z+w y^{-z})\,dy.
$$
The tails are exponentially convergent locally uniformly in z, including after differentiation. Opposite parity derivatives vanish. For $w=(-1)^r$, integrate by parts for $r>0$ to obtain
$$
\frac{\widetilde\Lambda^{(r)}(1)}{2r!}=\sum_{n\ge1}\frac{a_n}n G_r(cn),\quad
G_0(x)=e^{-x},\quad
G_r(x)=\int_1^\infty e^{-xy}\frac{(\log y)^{r-1}}{(r-1)!}\frac{dy}{y}.
$$
Hasse and the Euler factors give $|a_n|\le d(n)\sqrt n\le2n$. The indicated log power divided by its factorial is at most $y$ by the exponential series. Thus $G_r(x)\le e^{-x}/x$ for positive r, and for **all** r the bound is $e^{-x}$ when $x\ge1$. For $c(M+1)\ge1$, the unscaled sum after M costs at most
$$2e^{-c(M+1)}/(1-e^{-c}).$$
Multiply by $2r!$ for the derivative. For the finite integrals cut at Y and pay $e^{-xY}/x$ each before the coefficient. Rational subdivisions with interval exp, log, positive square root and π enclosures converge on a compact interval. Increase M, Y and precision until the requested total width holds. This supplies a halting enclosure procedure for every order, even for a zero.

A completed derivative alone suffices to bound b because the extra factor is analytic and a unit at 1. To request the **ordinary** derivative, divide Taylor series through j by that unit, with interval arithmetic. Its coefficients are computable, e.g. differentiate the gamma integral at 1. Below $e^{-K}$ bound the absolute log moment by $\int_K^\infty v^j e^{-v}dv$, above K by $\int_K^\infty t^j e^{-t}dt$ for $K\ge1$. Both are elementary by parts. The constant term is 1. Parity applies to the completed series. Where earlier derivatives vanish the leading ordinary and normalized completed derivatives agree.

**Dates.** Encode the curve, worker, tuple or order, precision and finite computation trace with integers. Check the input and replay rational operations and outward rounding, including the tails. A strictly positive lower or strictly negative upper endpoint suffices for Bob. A zero endpoint fails. Run the first t jobs for t steps each by stage t, including every candidate at every requested accuracy eventually. A log stores each success with date. Take running max with default 0 and running min with default missing. The basis argument and a width smaller than the absolute value of derivative b give the two finite witness dates. Neither requires recognizing when the best value is final. Order 7 can succeed before order 2.

## What logic this buys

Over standard integers encode signed entries by zigzag and finite tuples by pairing. Invalid curve codes satisfy the tests vacuously. Use bounded machine histories (including decoding) so a finite stage is primitive recursive. Equivalently check supplied trace codes by bounded local transition tests, quantifying over complete traces for safety and supplying one for contact. In ZFC the mathematical argument above identifies the following arithmetic sentence with rank BSD. Write $S(e,t)$ for no strict crossing by t and $C(e,u)$ for weak contact by u. Missing is above every natural.
$$
\underbrace{\forall e,t\,S(e,t)}_{a\le b\text{ for all curves}}
\quad\land\quad
\underbrace{\forall e\,\exists u\,C(e,u)}_{b\le a\text{ for all curves}} .
$$
Merge to $\forall e,t\,\exists u\,(S(e,t)\land C(e,u))$. The halves have $\Pi^0_1$ and $\Pi^0_2$ presentations, the whole a $\Pi^0_2$ presentation. Per input the second half is $\Sigma^0_1$. These are upper bounds. A strict crossing is a finite refutation. Failure to meet forever on one input need have no finite detection by these checks.

Take T = recursively axiomatized ZFC, in ordinary external mathematics about standard natural numbers and finite proofs. Independence of the displayed sentence F requires neither T-proof of F nor T-proof of its negation, equivalently consistency of both T+¬F and T+F. Assume Con(T) for the question. Consistency alone supplies neither extension. Assuming arithmetic soundness plus truth of F would rule out a refutation, still leaving nonprovability to prove. No such separation is established. PA can express the machine sentence via coding primitive recursion or bounded traces, and can verify a particular finite crossing. The equivalence with analytic BSD here is external to PA. No PA independence claim. See [the tiling comparison](audit.md).

## Two ways to force a stop

* Under universal rank equality the first weak encounter is equality and returns the correct rank on every input. Truth suffices in the standard integers, even absent a proof in T. With only $a\le b$, any meeting is decisive but termination is missing. With only $b\le a$, contact is guaranteed but generally does not determine rank.
* Independently use the Kummer exact sequences [STEIN@31] [KSW@5] and effective computation of finite Selmer groups and transition images, an external descent input [POONEN@9] [FRONTIER@31]. For every prime p and $k\ge1$, map the $p^k$-Selmer group to the p-Selmer group by $p^{k-1}$ on torsion. The left Kummer term maps onto $E(\mathbb Q)/pE(\mathbb Q)$. Modulo it the image is $p^{k-1}\mathrm{Sha}[p^k]$. Thus image dimension minus rational p-torsion dimension is $a+\dim_{\mathbb F_p}p^{k-1}\mathrm{Sha}[p^k]$. Stop when any such cap equals the certified point count of independent generators. A finite p-primary part for **some p depending on E** forces equality at sufficient depth. Conversely equality forces bounded exponent in that primary part, hence finiteness since each finite-level group is finite. Dovetail p, k and the point search. Waiting on one prime could miss success at another.

Consequently noncomputability of rank from equations would imply both a rank-BSD counterexample and a curve with infinite primary part at **every** prime, assuming those effective inputs. A failed run proves neither. Conversely a total rank routine alone gives no analytic identification.
