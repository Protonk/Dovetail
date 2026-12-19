# Which Ten?

*Simultaneous reduction of rational points on an elliptic curve and its quadratic twists*

At 5 and 11 I want the point at infinity. At 13 I want $(5,10)$. At 17 may I have $(7,7)$? What if I ask for $(8,2)$ instead?

All four replies must belong to **one rational point** of
$$
E\colon y^2+xy=x^3-x^2-79x+289.
$$

No to the first question. Yes to the second. Changing the request at 17 exchanges the entire list of acceptable replies at 13.

Here is a way to walk through a list. Use the four rational points
$$
P_1=(-10,7),\quad P_2=(-9,19),\quad P_3=(-8,23),\quad P_4=(-7,25).
$$
Put $R=P_3-3P_2$. Do the additions in each of the small groups.

| Point | 5 | 11 | 13 | 17 |
|---|---|---|---|---|
| $R$ | $O$ | $(8,7)$ | $(1,11)$ | $(2,16)$ |
| $2R$ | $O$ | $O$ | $(6,8)$ | $O$ |

Start at any solution of the three requests at 5, 11 and 17. Add $2R$. Only the reply at 13 changes. Keep going. The tenth step takes you back to your first reply at 13. There are twenty points in that group. What prevents some other rational point from starting a second tour?

## Two statements

Write $X=4x$, $Y=8y+4x$ and $h(X)=X^3-3X^2-1264X+18496$, so $Y^2=h(X)$. At $p=5,11,13,17$ respectively take the root $r=1,10,2,12$ of $h$ modulo $p$. Write $s_p(O)=1$. Elsewhere take the quadratic character of $X-r$, replacing this argument by $h'(r)$ when $X=r$.

**Theorem 1.** A record in $\prod_{p=5,11,13,17}E(\mathbb F_p)$ is the reduction of one point of $E(\mathbb Q)$ if and only if its four signs multiply to $+1$. There are 43,200 such records. Any three entries may be prescribed freely. They leave exactly half the last group available. Neither the upper bound nor the lower bound requires the rank of $E(\mathbb Q)$.

**Theorem 2.** Fix any finite set of primes to inspect. Prescribe $O$ at 5 and 11, any point at 13 and either of the two opening choices at 17. There is a quadratic twist, allowed to depend on both the set and the record, with the same reduced equations and local isomorphism classes at every inspected prime, on which a single rational point gives the requested record. For the construction below, with $h(u)=J(c/m^3)^2$ and positive odd $J$, the product of the four signs is
$$
\left(\frac{(5u^2+113u-5238)/2}{J}\right)_{\rm Jacobi}.
$$
A negative product forces a negative local factor at a newly bad prime outside the inspected set.

*Draft statements, 18 December 2026. The multipliers, the twist formula and a further example were proposed by the returning reader of Dovetail at 714eb78. Proofs and checks follow in the next revision.*
