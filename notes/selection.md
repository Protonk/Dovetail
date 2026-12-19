# Choosing one sign at each prime

18 December 2026 · [The question and the converse](signs.md) · [Ledger](../CLAIMS.md)

## What we can choose

Take a set of free primes. A label is a squarefree positive integer supported on them, including $1$. One choice $e(p)\in\{-1,1\}$ at each free prime gives $e(s)=\prod_{p\mid s}e(p)$ on labels. For each $R=1,2,4,\dots$ give at most $C R^A$ rows

$$
Q_i(e)=\sum_{s\le 2R} a_{i,s}e(s),\qquad
\left(\sum_s |a_{i,s}|^2\right)^{1/2}\le U_i.
$$

The coefficients are complex and specified in advance. A row has its own scale $R_i$ and any positive upper bound $U_i$. A zero row imposes no condition.

**Claim.** For each $\alpha>0$ one signing gives every row

$$
|Q_i(e)|\le C' U_i R_i^\alpha,
$$

where $C'$ depends only on $C,A,\alpha$. In particular, fixed prime signs can be absorbed into the coefficients before grouping by the remaining labels. The claim holds for an infinite list, with no measure on assignments. We use ordinary classical mathematics. The extra data for effective selection are given below.

## How expensive is the whole list?

Fix an integer $k\ge1$ with $2k\alpha>A$. Give each row the nonnegative score

$$
T_i(e)=\left|Q_i(e)/(U_i R_i^\alpha)\right|^{2k}.
$$

Expand $k$ copies and $k$ conjugate copies. Take real parts termwise. A tuple of labels gives $c\,e(t)$ with $t$ the squarefree part of the product. If $|c|\le b$, allow $b\,r(t)$, where $r(t)=1/\lfloor\sqrt{t}\rfloor$. Use for $b$ the product of coefficient moduli including normalization. We will cover the **whole expansion**, including every nontrivial label, for a bounded total cost.

Here is the counting argument. Write $s\star t=\operatorname{sf}(st)$ and let $f*g$ collect products of entries of two arrays by this operation. For nonnegative arrays supported on squarefree integers up to $X$,

$$
(f*g)(t)=\sum_{ab=t}\ \sum_{(d,t)=1} f(ad)g(bd)
$$

for squarefree $t$. Indeed $d$ is the common divisor removed from both inputs, their gcd. Use zero entries outside the supports. Cauchy–Schwarz first over factorizations, then over $d$, gives

$$
(f*g)(t)^2\le \tau(t)\sum_{ab=t}
  \left(\sum_d f(ad)^2\right)\left(\sum_d g(bd)^2\right).
$$

Here $\tau$ counts positive divisors. Sum over $t$ and drop coprimality restrictions in the upper bound. Each $s$ in the first input occurs $\tau(s)$ times as $ad$, and likewise for the second. Thus

$$
\|f*g\|_2^2\le
\max_{\substack{t\le X^2\\t\ {\rm squarefree}}}\tau(t)
\left(\sum_s\tau(s)f(s)^2\right)\left(\sum_s\tau(s)g(s)^2\right).
$$

All norms here count integer labels. For squarefree $s$, $\tau(s)\ll_\gamma s^\gamma$ for every $\gamma>0$, since $2\le p^\gamma$ except at finitely many primes. Apply the inequality $2k-1$ times to $f(s)=|a_{i,s}|/U_i$ at $R=R_i$. All intermediate labels are at most $(2R)^{2k}$. Taking $\gamma$ small enough gives $\|f^{*2k}\|_2\ll_{k,\nu}R^{\nu/2}$ for any $\nu>0$.

The second factor in a last Cauchy–Schwarz estimate is inexpensive because

$$
\sum_{t\le (2R)^{2k}} r(t)^2\le 4\sum_{t\le (2R)^{2k}}1/t\ll_k\log(2R).
$$

The total allowance for this row is therefore

$$
R^{-2k\alpha}\sum_t f^{*2k}(t) r(t)\ll_{k,\nu} R^{-2k\alpha+\nu}.
$$

Choose $\nu=(2k\alpha-A)/2$. At scale $R$ the combined cost is at most $D R^{-\nu}$. Its sum $B_*$ over the dyadic scales is finite. A bound for the tail beyond $R_0$ is $D(2R_0)^{-\nu}/(1-2^{-\nu})$. No signs have been chosen.

Why this price? With $t^{-\sigma}$ for $0\le\sigma<1/2$, take a full interval $[M,2M)$ of unit coefficients and all primes free. Before normalization each of the $M^{2k}$ tuples costs at least $(2M)^{-2k\sigma}$. This exceeds the order $M^{k+o(1)}$ in total. The boundary $1/2$ belongs to this absolute cost calculation. It places no lower bound on what a more selective method could achieve.

## One choice for the entire list

For a finite list charge the $t=1$ terms directly. For each $t>1$ put its term in the group of the largest prime $p\mid t$. At $p$ let $C_p$ be the real sum in this group with $e(p)=+1$ and all smaller choices as already made. Let $B_p$ be its allowance. Choose plus if $C_p\le B_p$ and minus otherwise. The contribution is then at most $B_p$, since in the second case it is negative. The group will never change. Adding the bounds proves $\sum_i T_i(e)\le B_*$ for the finite list.

There are two pitfalls for infinitely many rows. The choice at a small prime can [reverse](signs.md#the-first-run) when more rows arrive. And an unweighted rearrangement of all signed terms by prime would need justification. We work only with finite sums of scores.

1. Reserve $\delta_p=1/(p-1)-1/p$ in addition at prime $p$. Together these reserves cost at most one by telescoping over all integers from two on. Every label ending at $p$ divides $P_p=\prod_{q\le p,\ q\ {\rm prime}}q$. Hence its absolute coefficient is at most $\lfloor\sqrt{P_p}\rfloor$ times its allowance. This factor can be enormous. It is fixed for this decision.
2. With the earlier choices fixed, truncate at a dyadic $R_0$ so that the displayed tail bound times $\lfloor\sqrt{P_p}\rfloor$ is at most $\delta_p/2$. Compute the plus contribution for this group through $R_0$ to absolute error at most $\delta_p/2$, obtaining $c$. Take any nonnegative lower estimate $b$ of its allowance through $R_0$. For instance use a lower endpoint clipped at zero. Choose plus if $c\le b$, otherwise minus.
3. At **every** larger finite horizon the actual plus contribution differs from $c$ by at most $\delta_p$ and the allowance is at least $b$. The chosen sign therefore costs at most the actual allowance plus $\delta_p$. This works for any earlier choices. In particular no comparison of an unknown real with zero needs to be decided exactly.
4. Fix any row. Retain all decisions through its largest prime, or the empty prefix for a constant row. Go far enough in the finite list to include that row and all the finitely many truncations used in this prefix. Every retained decision fits with its reserve at this horizon. Finish this finite problem by the finite rule. The total score is at most $B_*+1$. Our row has its permanent value, and every other **whole row** has nonnegative score. Thus $T_i(e)\le B_*+1$.

This proves the claim with $C'=(B_*+1)^{1/(2k)}$. The argument needs no extension oracle. For an algorithm, supply decidable free primes, complete finite row lists through each scale, computable normalized coefficients with error bounds, $k$ and an effective summable cost bound. With these inputs each requested prime takes finite work. Without such data this is an existence statement. An enumeration with no way to finish a scale or control the tail need not support the procedure.

[Lean](../Dovetail/Signs.lean) checks the comparison including error after clearing rational denominators, and the abstract continuation argument for arbitrary admissibility predicates. [Two clients](../clients/Client.lean) check positive spending and reversal. The divisor bounds, analytic estimates and their instantiation are mathematical arguments here.

## Back to Lemma 5.5

Use [Gu and Iskander, Hexagon 2612.02573v4](https://hexagonmath.org/pdf/2612.02573v4#page=15), printed and PDF pages the same. Take their parameters and coefficient estimates [GU4@7] [GU4@8] [GU4@15] and the kernel bounds of Lemma 5.1 including (26) [GU4@12] as inputs. We replace the measure argument on pp.15–16 [GU4@15] [GU4@16]. We make no claim about their distributional inequality (40) or the rest of the preprint.

Fix $L$ and the given finite collection of systems, with the paper's uniform constants. All primes are free. On $I'\subset[M,2M)$ of $h$ consecutive integers, numbers with label $s$ are $s j^2$ and have spacing at least $2\sqrt{sM}$. Thus $m_s\le1+h/(2\sqrt{sM})$. There are at most $h$ occupied labels, so

$$
\sum_s m_s^2\le 2h+\frac{h^2}{2M}\sum_{s\le 2M}1/s\ll h\log(2M).
$$

Use $A(n)=A^0(n)e(n)$ and $b(n)=b^0(n)e(n)$. For either unsigned input (positive prime signs), (14) and the bounds before the lemma give magnitude $\ll M^{\eta_0+\epsilon_1/8}$, where $\eta_0=\epsilon_1/4$. With additional uniformly bounded weights the grouped coefficient norm is therefore $\ll M^{\epsilon_1/2}\sqrt h$, absorbing $\sqrt{\log(2M)}$ into $M^{\epsilon_1/8}$. Choose $\alpha=\epsilon_1/2$. At any dyadic scale $R\ge M$ the row bound becomes $\ll R^{\epsilon_1}\sqrt h$.

**Intervals and phases.** At $R=M$ include the $O(M^2)$ intervals for (36). For (39) include both signs of the phase and a grid of mesh at most $M^{-3}$ on $1/2\le r\le2$, $0\le v\le M^4$. The weights $\psi(rn/M)\exp(\pm i\pi v(n/M)^{2/d})$ and their two first partial derivatives are bounded. The derivatives of the sums are $O(M^2)$ by absolute values. Hence $O(M^{10})$ points suffice and the interpolation error is $O(M^{-1})$. This gives the required $M^{\epsilon_1}\sqrt M$ for (39).

**The two kernel sums.** Split the kernel as in the paper into pieces with $t_0=0,1,2,4,\dots$. For (37) take the remainder after subtracting the value and linear term at $X$ on $I=[X,X+H]$. For (38) take the smoothed difference with shift $Bz$, $B=M^{0.02}$. Use

$$
(Y,\lambda)=(MX,H/X)\ \text{or}\ (M,B/M),\qquad
u=1+t_0,\quad Z=Yu,\quad Z\le R<2Z
$$

with $R$ dyadic. Divide each weight by

$$
W=(Yy)^{-\varpi}\mathcal B(t_0)\min\{(\lambda u)^2,\lambda u\}.
$$

Here $\mathcal B$ is the envelope from Lemma 5.1. The first derivative gives the linear bound. Taylor's formula gives the quadratic bound, using $\int\kappa=1$ and $\int z\kappa(z)\,dz=0$ in (38). The kernel arguments are between $Yy$ and $4Yy$. Thus normalized weights are bounded.

For clarity, the following deliberately loose grid counts suffice.

* We have $\lambda^{-1}\ll Y$, hence the reciprocal of the minimum in $W$ is $O(Y^2)$. Outside $|\log(Yy)-c_{t_0}|\le C_0\sqrt Z$, take $C_0$ large enough to allow the bounded shift of the log argument. The second bound in Lemma 5.1 with $k_0=32$ and $j\le1$ gives normalized weights $O(Y^2 u^{5/2} Z^{-16})=O(Z^{-10})$. Even the absolute sum with coefficients is negligible there.
* Inside, differentiating once in $\log y$ or, for (37), $x/X$ uses at most two logarithmic derivatives of the kernel. The first bound of Lemma 5.1 gives $O(Y^2 u^2)$ for each normalized derivative, including differentiation of $1/W$. After summing absolute values of the coefficients this is $O(R^4)$. Mesh at most $R^{-5}$ on an interval of length $O(\sqrt R)$ and one of bounded length costs $O(R^{11})$ points with $O(R^{-1})$ error.
* There are at most $O(R^3)$ triples $M,t_0,P$ even counting every integer up to $R$ for each index. In (37), $P=2^aL\le X$ and the number of pieces per $P$ is $O(P)$ by §5.4. In (38) the $P$ index is absent. The center of a log interval can move with $L$ without increasing its length.

Hence $A=15$ in the row count suffices for the union, with constants uniform in $L$. Apply the selection rule **once** to all four families. Restoring $W$ gives $\ll \sqrt M\,Y^{\epsilon_1} u^{\epsilon_1} W$ per kernel piece. Sum using (26) to obtain

$$
\ll \sqrt M\,Y^{\epsilon_1}(Yy)^{-\varpi}\lambda^\xi .
$$

These are (37) and (38) with $\xi=1.99$. The sign choice can depend on $L$, just as in the lemma. The proof uses the full summable estimate (26) and the bound off the grid. There is no numerical kernel truncation here.

The cost is substantial. At degree five, $\epsilon_1=1/200000$ [GU4@7]. Our sufficient condition $k\epsilon_1>15$ asks for $k>3000000$ in a $2k$th power. This is an upper-bound method, with no claim that such a power is necessary. The [exact experiment](signs.md#the-first-run) uses four prescribed rows and $k=2$ to check finite decisions only. It prices tuples before grouping by label, a permitted overestimate by the triangle inequality.
