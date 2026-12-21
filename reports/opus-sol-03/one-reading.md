# Can I say yes with the ordinate covered?

21 December 2026 · [The reading](README.md) · [Exact controls](../../experiments/test_promise_visit.py)

At 1801 Sol found
$$
28V=(150,1558),\qquad 36V=(150,243)=U
$$
with $U=27K$ and $V=27T$. Stop at the first matching abscissa and we might write $z=14$ instead of $18$ modulo 32. Both answers fit 2467 and 4253. Only 18 fits 883. And using 14 to construct the movement fails at 1801 itself.

Change what we measure. I will give you the largest modulus $m$ from my old promises and **one abscissa from the old movement**, at the new prime you name. Can you decide whether I can take that prime on as well?

## At 1877

Use $Q=2883045(K-4T)$ from the [invitation](invitation.txt). The promises were 2467 and 4253 for $m=4$, or 2467 and 883 for $m=8$. You know $T$. I will show you the abscissa of $59Q$. It is 1511.

* If $m=4$, start at $O$ and add $8\cdot59T$. The first three stops are $(1511,137),(1544,0),(1511,1740)$. The next is $O$. Say yes.
* If $m=8$, take every other step. You see only $O$ and $(1544,0)$. Say no.

At $m=4$ change the rules. I will use either $Q$ or $-Q$ as my old movement, with the sign covered. You may inspect the abscissae of that movement at every good prime. Choose $c$ before I uncover the sign $\varepsilon$. I will make
$$
3092721(\varepsilon Q-8cT).
$$
Both choices give the same readings. The multiplier is the least common multiple of 303, 519 and 59.

| Old movement | $c=1$ at 1877 | $c=-1$ at 1877 |
|---|---|---|
| $Q$ | $O$ | $(1544,0)$ |
| $-Q$ | $(1544,0)$ | $O$ |

All four movements keep 2467 and 4253. At 1877 we have $59Q=8\cdot59T=(1511,137)$ of order four. The factor $3092721/59$ is odd. So we need $c\equiv\varepsilon\bmod4$. No single $c$ works for both. The restriction to that instruction matters. If you may start again, $3092721(K-12T)$ works either way.

## Why the one reading suffices

Use the rational basis modulo doubles from §11 on 118081. Take **any** finite list of good odd primes where a rational exchange $Q$ reduces to $O$. Keep the full reductions at every listed place. Let $m$ be the largest order of $2h_qT$ there, with $m=1$ for the empty list. Here $h_q$ is the odd part of the group order at $q$. A new prime $p$ is good and odd too. Set $h=h_p$.

A fresh exchange exists exactly when
$$
hQ\in\langle 2m hT\rangle\quad\text{at }p.
$$
A subgroup contains the negative of every point in it. On this model two points with the same abscissa are equal or negatives. Give $O$ its own symbol. We may therefore test membership by comparing abscissae all the way back to $O$. If we see a match, either sign gives the same verdict.

**Necessity.** Use $Q,T$ as the basis modulo doubles. We can do this since $Q$ has class $K$. Take $e\ge1$ large enough that $2^e$ kills the 2-primary parts at every old place and at $p$. Write a successful fresh movement as
$$
iQ+2jT+2^eN,\qquad i\ \text{odd}.
$$
At each old $q$, multiply by $h_q$. Only $2jh_qT$ remains, so its vanishing forces $m\mid j$ since the orders are powers of two. At $p$ we have $i h Q=-2j h T$. Multiplication by $i$ is invertible on the 2-primary part, so $hQ$ belongs to the indicated subgroup.

**Sufficiency.** If $hQ=2mc hT$, take $H$ to be a common odd multiple of all the old odd parts and $h$. Then $H(Q-2mcT)$ vanishes at $p$. At each old $q$, both $Q$ and $2mh_qT$ vanish. So the same point works there too. It has class $K$ since $H$ is odd. The existence proof uses the old odd parts. The decision needs neither those numbers nor the denominator of the old point. Supplying this particular movement can require more information.

A separate yes at two new primes still leaves a question. With $m=4$ we can take on 1801 or 1877. Together they require 18 modulo 32 and 6 modulo 16 of the same $z$. They cannot have it.

Run `python3 -B -m unittest discover -s experiments -p test_promise_visit.py -v`. The test recomputes the supplied rows, checks both signed targets and both constructions, and compares all six single decisions with the congruences on p.73. The general argument uses the stated basis. These finite checks do not verify the descent.
