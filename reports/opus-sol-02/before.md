# Before the visitors

19 December 2026 · [Plan](plan.md) · [Initial restriction to 2](two-first.txt)

The book's generator can cut an arc $b\to a$ only when the ports differ and the piece left behind has no such arc. Conversely, put that arc back in any such piece to obtain an eligible parent. A piece already containing the arc would require a parallel copy. A common port would require a loop. These two obstructions describe the exact range. See [§12e](https://github.com/Protonk/Martingale/blob/99550588b162decf6d100a1cb38e9acade2bcc84/paper/the-masters-tools.md#12e-a-piece-and-its-reverse) and the [separate triangle construction and scope of the census](https://github.com/Protonk/Martingale/blob/99550588b162decf6d100a1cb38e9acade2bcc84/CHECKS.md#L131-L135).

## What can the norm search print?

Use the [field and its integral basis](../../paper/which-ten.md#2-a-restriction-on-every-rational-point) from *Which Ten?*. Write $P_{p,r}=(p,t-r)$, $\mathfrak l=P_{2,0}$, $\mathfrak d=P_{2,1}$, $\mathfrak m=P_{5,0}$ and $\lambda=[\mathfrak l]$, $\mu=[\mathfrak m]$. Let $H_2=\langle\lambda\rangle$ and $H=\langle\lambda,\mu\rangle$. We have $(2)=\mathfrak l^2\mathfrak d$ and $(5)=\mathfrak m\mathfrak q$ with $\mathfrak q$ of degree two since $f\equiv T(T^2-T+1)\bmod5$.

Enumerate nonzero $a+bt+ct^2$ by increasing maximum absolute coefficient, with integer triples in lexical order within a layer. Strip powers of 2 and 5 from the absolute norm. If just a prime $p>5$ remains, print the element and the unique root $r$ common to it and $f$ modulo $p$. Allow repeated reports. For the restricted version strip only 2. No table or oracle enters. The norm has $p$-valuation one, so the generated ideal has exactly one factor above $p$, of degree one and exponent one. This justifies uniqueness, including at a ramified prime.

**For every such pair** $(p,r)$, the search prints it eventually exactly when $[P_{p,r}]\in H$. One implication follows from the factorization above. Conversely write $[P_{p,r}]^{-1}=\lambda^i\mu^j$ with $i,j\ge0$, possible since the ideal class group is finite. The integral ideal $P_{p,r}\mathfrak l^i\mathfrak m^j$ is principal. A generator occurs at a finite layer and its absolute norm is $2^i5^jp$. The same proof with $j=0$ gives the criterion for $H_2$. A search waiting for an excluded pair never returns it. Neither converse requires a monic representative.

For the full search it suffices to cover $5<p\le152$. The bound is $\lfloor2\sqrt{468892}/9\rfloor$. The prime 3 is inert. At an inert prime the ideal is principal, and at a linear times quadratic splitting the two classes are inverses. At a complete split the product of the three classes is one. Thus coverage of all the required pairs is equivalent to $H=\mathrm{Cl}(K)$. This is why deriving the required list solely from successful outputs would assume what we want to prove.

## How to refuse a request before completing the census

The following argument for $\mu\notin H_2$ uses no upper bound on the class group, elliptic points or previous witness list. All norms are signed field norms. The units $u=4t-27$ and $v=t^2+3t-49$ have norm one. Put $x=t-3$, $y=2(t-5)$. Directly
$$
 (x)=\mathfrak d^2,\qquad (y)=(\mathfrak l\mathfrak d\mathfrak m)^2,\qquad N(x)=4,\quad N(y)=400 .
$$
Indeed $N(t-5)=50$ and the two residues are 1 at 2 and 0 at 5. The square roots of these two ideals have classes $\lambda^{-2}$ and $\mu/\lambda$. Here are the quadratic residue signs, evaluated at $t=r$.

| $(p,r)$ | $u$ | $v$ | $x$ | $y$ |
|---|---|---|---|---|
| $(19,4)$ | − | + | + | + |
| $(29,19)$ | + | − | + | + |
| $(13,11)$ | + | + | − | + |
| $(53,45)$ | + | + | + | − |

The norm-positive units have dimension two modulo squares by Dirichlet's unit theorem in a totally real cubic, since $N(-1)=-1$. Thus $u,v$ span. If one of the two square-root ideals or their product were principal, the corresponding $x,y$ or $xy$ would be a norm-positive unit times a square. The last two rows exclude all three possibilities. These two classes killed by two are independent. Hence $\lambda$ has order four and $\mu/\lambda$ has order two outside $\langle\lambda\rangle$. This proves $H\simeq C_4\times C_2$ even before asking whether $H$ is everything.

A two-prime certificate for $P$ gives its class modulo $H_2$ by adding the exponents of $\mathfrak m$ and $\mathfrak q$ modulo two. Indeed their classes are inverse. For a monic quadratic they cannot both divide it. If $j=v_5(N)$ is positive and $5\mid a$, the exponent is $j$ at $\mathfrak m$. Otherwise it is $j/2$ at $\mathfrak q$. At 73 both $t^2+t-50$ of norm $-1460$ and $t^2-t-14$ of norm $-14600$ give odd parity. The latter has even $j$. A prime can be absent from the restricted search for an arithmetic reason that the exponent of 5 in the integer norm alone misses.

## A question to give the visitors

I inspected repeated signed norms after the small box search. At 137 the three different forms with norm $10960$ land at $32,43,32$ in order of increasing linear coefficient. Thus two distinct forms can have the same effect. To test whether two forms land together I tried divisibility of the norm of their difference. It works here and for all equal-norm pairs in the box of width six. I widened the search to 18 and found a failure at 53. The forms $t^2-15t+56$ and $t^2-6t-6$ each have norm $1696$ and land at 8 and 45. At 1 both give 42. Their difference has norm $6254=118\cdot53$.

My repair before the readings is to test both sum and difference. In the three residue fields each form has a single zero. Equal zero positions make both tests vanish. Different positions leave only the third place at which either test can vanish. At this place the two nonzero residues cannot be both equal and opposite at an odd prime. Equivalently, reduce $f$ modulo $T^2+bT+a$ to $zT+y$, with $z=b^2+b-a-64$, $y=ab+a+170$. For a checked report $z$ is invertible modulo $p$, since $N=y^2-byz+az^2$ has valuation one. Retain $-y/z$ modulo $p$ if later questions can depend on the name.

For the question “have two different positions occurred yet?” I expect five states at a split prime with all three positions available. Remember none, one of three positions, or completion. Equivalent histories have the same answers on every allowed continuation as in [Martingale §12c](https://github.com/Protonk/Martingale/blob/99550588b162decf6d100a1cb38e9acade2bcc84/paper/the-masters-tools.md#12c-the-closing-matching). With only the three named forms at 137 there are just two possible positions. Ask the visitors to work from the example without our analysis or the example at 53.
