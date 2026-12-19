# Two readings of a rational point

19 December 2026 · [Return account](second.md) · [Paper at the visit](https://github.com/Protonk/Dovetail/blob/a10c6ac/paper/which-ten.md)

Keep the same $E$, $h$, $b$, $P_i$, and the roots 1 and 12 at 5 and 17. In the original order of the $P_i$ use
$$
U=(3,1,0,1),\quad V=(2,1,1,0),\quad R=(0,-3,1,0),\quad H=18(1,3,0,1).
$$
Choose fixed additional sums. Include $5U$ because $U$ has order ten at 5, so $5U$ must land at the root. On $U,V,H,R,U+V,P_1+U,5U$ I predict $-,+,+,+,-,-,-$ from the fourth indices. Also take the four starting points as controls. Keep every row.

One computation reduces the indices by the addition law at 5 and 17. The other uses rational coordinates on $Y^2=h(X)$, writing $X=A/d^2$ and $Y=B/d^3$ in lowest terms. For odd $p\mid B$ the root is $b=X$. Reduction of $f$ gives $(24-b)t=152-7b$ and $h(24)=256$. Thus to evaluate $\delta$ up to a square we can take $(A+40d^2)(49A-984d^2)$. Use a Jacobi symbol with denominator $|B|$ stripped of 2 and 5, so even the point $H$ needs no factorization. Give every factor at 2 sign $+1$ and each at 5 sign $-1$. For small entries also try literal prime factorization.

Try root 8 at 17, drop the factor $4t-27$ in the Jacobi calculation alone, and omit the contribution of 5. Those changed rules have no entitlement to hold. I expect the changed root to fail on $P_1+U$. Whether the other changes will be detected depends on this particular list. We have previously seen the local reductions in the paper. These trials test implementations of a known identity.
