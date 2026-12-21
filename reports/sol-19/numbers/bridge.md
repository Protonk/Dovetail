

## 10. Four receipts

The twist still allows $I=1,2,\ldots,7$. I will write a prime $\ell$ on a receipt when I can certify that $\ell$ does not divide $I$.

In any basis the two columns for $K,T$ have absolute determinant $I$. If $\ell$ divides $I$ those columns are dependent modulo $\ell$. Some $iK+jT$ must be an $\ell$-multiple with $i,j$ not both zero modulo $\ell$. Conversely such a combination makes the determinant zero modulo $\ell$.

**Receipt 2.** Reduce at 17. In this group of 24 points, doubling the points gives just
$$
 O,\ (9,0),\ (1,7),\ (1,10),\ (13,5),\ (13,12).
$$
But $K,T,K+T$ give $(10,4),(15,13),(14,16)$. This exhausts the three nonzero choices modulo two. We can strike out $2,4,6$.

**An odd receipt.** At a good prime $p$ where the group has $N$ points with $\ell\mid N$, multiply by $N/\ell$. This sends every $\ell$-multiple to $O$. Which coefficient pairs survive that test? It suffices to try $(0,1)$ and $(1,j)$ for $0\le j<\ell$. Multiplying a successful pair by a nonzero scalar modulo $\ell$ preserves success.

| $\ell$ | $p$ | $N/\ell$ | $K$ | $T$ | Surviving pair up to scale |
|---:|---:|---:|---|---|---|
|3|17|8|$(10,4)$|$(15,13)$|$(0,1)$|
|3|19|4|$O$|$(4,16)$|$(1,0)$|
|5|5|2|$(0,1)$|$(2,2)$|$(1,3)$|
|5|43|8|$(37,29)$|$(18,25)$|$(1,2)$|
|7|3|1|$(2,1)$|$(0,2)$|$(1,4)$|
|7|47|8|$(16,11)$|$(35,43)$|$(1,1)$|

At 5, §4 gave $K=2T$ locally with $T$ of order five. Doubling leaves this relation intact. At 43 after multiplying by eight we have $3U,U$. That is why these two rows disagree. At 47 the relation $K=34T$ gives $34+1=0\bmod7$.

For each receipt **the same combination** would have to succeed at both primes. No line survives twice. We have all four receipts, so $I=1$. Every rational point on the twist has a unique expression $iK+jT$.

The proof has produced something we can lose a piece of. How much of it do we have to send to someone else?





## 11. Two mistakes that fit

On both curves the first unequal comparison of [*Start at the Other End*](https://github.com/Protonk/Dovetail/blob/main/paper/start-at-the-other-end.md#6-how-many-passes) is the third. Use the full $L$-function including the bad factors. With both earlier gaps zero, left less right is
$$
 b=L''(E,1)/2
$$
at every meeting place. Call the curve in question $E$. For the two points we have been offered put
$$
 A=D\cdot\Omega\cdot\prod_p c_p .
$$
Here $\Omega$ integrates the absolute minimal differential over **all** real components. The finite factors $c_p$ count the rational components in the special fibres of the Néron model. Their products are 1 for $C$ and 2 for the twist. Both torsion groups are trivial. Use the [period enclosures and finite factors](https://github.com/Protonk/Dovetail/blob/main/reports/fable-07/README.md#how-the-intervals-were-obtained) with the convention of §6.

| Points offered | $I$ | Enclosure of $A$ | Independent bounds on $b$ |
|---|---:|---|---|
| $P,Q$ | 1 | $[0.756003,0.762355]$ | $[0.743782,0.775164]$ |
| $P,3Q$ | 3 | $[6.804033,6.861190]$ | same |
| $K,T$ | 1 | $[10.680612,10.696424]$ | $(145,197)$ |
| $K,4T$ | 4 | $[170.889800,171.142770]$ | same |

**Suppose I claim $A$ accounts for the gap.** The second row is out of the question. Can you catch me without computing either number?

I gave you $P$ and $V=(56/25,371/125)=3Q$. You ask for $Q$. At 3 I offer $P+V$. At 5 I offer $6P$. Can I give one answer that works at both? At 3 the orders of $P,V$ are 3 and 2. The coefficient of $P$ must be 1 modulo 3. At 5 we have $V=O$ and $P$ has order 9. Its coefficient must be 6 modulo 9. Impossible. Yet in every quotient by $2^n$ multiples, $P,V$ generate exactly what $P,Q$ generate. Three is invertible there.

**Try my last row.** The whole interval for $A$ fits inside the interval for $b$. At 17, $4T=O$ locally. I gave you only two of the four classes modulo doubles.

What could I have omitted from the calculation that would pay for the extra factor of sixteen?





## 12. What else comes in pairs?

Here we introduce a hypothesis. [Wiles, Remark 1](https://www.claymath.org/wp-content/uploads/2022/05/birchswin.pdf#page=2) describes a stronger conjecture than the rank assertion. Assume finiteness of the Tate–Shafarevich group $\mathcal X$ and the [leading-coefficient formula](https://www.wstein.org/books/bsd/bsd/node25.html). In rank two with analytic order two and trivial torsion the formula is
$$
 b=|\mathcal X|\cdot\operatorname{Reg}(E)\cdot\Omega\prod_p c_p,
 \qquad \frac bA=\frac{|\mathcal X|}{I^2}.
$$
We shall mark where we use it. A defect of index four and the omission of a factor of sixteen in $|\mathcal X|$ would cancel exactly.

**What does the group measure?** Write $S_n$ for the $2^n$-Selmer group. Its entries pass the local tests for division by $2^n$. The rational points supply entries. The [Kummer sequence](https://antsmath.org/ANTSXV/papers/ANTS-XV_fisher.pdf#page=1) says what remains,
$$
 0\longrightarrow E(\mathbb Q)/2^nE(\mathbb Q)
 \longrightarrow S_n\longrightarrow\mathcal X[2^n]\longrightarrow0 .
$$
Here brackets mean killed by the indicated integer. On our twist [the descent of §10 of *Which Ten?*](https://github.com/Protonk/Dovetail/blob/main/paper/which-ten.md#10-which-prime-sees-only-doubles) gives $|S_1|=16$. Rank two and trivial torsion give four rational classes. Hence $|\mathcal X[2]|=4$. This count needs no leading-coefficient formula.

**Could $|\mathcal X|$ tell us how many doublings it takes to kill the part of 2-power order?** The two squares in §3 object. Knowing the order of a group need not give its exponent.

We get one more instrument. For elliptic curves the [Cassels–Tate pairing](https://arxiv.org/abs/math/9911267) is alternating and nondegenerate modulo the divisible subgroup. Under finiteness that subgroup is zero. Thus an element of maximal order $m$ pairs with some other element to give a value of order $m$ in $\mathbb Q/\mathbb Z$. Indeed the map to the character group is injective, so the character has order $m$. Its finite image is cyclic.

The two elements span a copy of $(\mathbb Z/m)^2$. Test a relation by pairing with each in turn. Subtract a suitable combination of them from any element to cancel both pairings. This splits off the pair, leaving its orthogonal complement. Repeat there.





## 13. How deep?

Every pair with even order contributes four elements killed by two, counting zero. Exactly one such pair can occur on our twist. So for some $k\ge1$ and some positive odd $s$,
$$
 \mathcal X[2^\infty]\simeq(\mathbb Z/2^k)^2,\qquad
 |\mathcal X|=4^k s^2 .
$$
The two squares in §3 measured the difference between a pair of instructions and the available rational points. Here we have taken the locally admissible entries modulo the rational ones at each level. What ruled out the unpaired alternative here was a pairing **on the obstruction group itself**.

**Give me an entry at the first level.** How long can I keep producing a single entry at a higher level projecting to it? Write $W_n$ for the image of $S_n$ in $S_1$, and $R$ for the four rational classes in $S_1$. The [projection](https://github.com/Protonk/Dovetail/blob/main/paper/which-ten.md#what-would-one-failed-lift-tell-us) is induced by multiplication by $2^{n-1}$ on torsion. On rational classes it reduces a representative modulo doubles. Every rational class is still there.

The Kummer sequences at the two levels give
$$
 W_n/R \simeq 2^{n-1}\mathcal X[2^n].
$$
Indeed the map from $W_n$ to $\mathcal X[2]$ has kernel $R$. Its image consists of precisely those multiples because every element of $\mathcal X[2^n]$ has a preimage in $S_n$. We are free to choose a new preimage for each test. We have made no promise to continue a particular intermediate lift.

In a cyclic group of order $2^k$ the subgroup killed by $2^n$ has size $2^{\min(n,k)}$. Multiply that subgroup by $2^{n-1}$. Two elements remain if $n\le k$, one if $n>k$. Take both cyclic factors, then put back the four rational classes.
$$
 |W_n|=\begin{cases}16&1\le n\le k,\\4&n>k.\end{cases}
$$
Call $2^{k+1}$ the **date**. It names the first division test at which an original class fails to lift.

**Assume the formula of §12.** For the pair $K,T$ the positive intervals in §11 give
$$
 13 < \frac{145}{10.696424}<\frac bA=\frac{(2^k s)^2}{I^2}
 < \frac{197}{10.680612}<19 .
$$
Cover the four receipts. Keep $I<8$. Which ones must we turn over to recover the date?





## 14. Keep the date

You can begin on this page. I wrote three positive integers $I,s,k$ on a slip of paper.

* $I$ is less than eight.
* $s$ is odd.
* Square $2^k s$, then divide by $I^2$. The result lies between 13 and 19 inclusive.

The number I want you to recover is $2^{k+1}$. Call it the date. You might also like to recover the number I had just after squaring. Call this the order.

I have four receipts. They bear the numbers 2, 3, 5 and 7. A receipt for 3 certifies that 3 does not divide $I$. I have them all. The stranger who will check my work knows only the three rules and the claims on the receipts you send. No other evidence travels. The stranger must allow every slip satisfying that information. A missing receipt tells the stranger nothing.

**Which receipts must go in the envelope if the stranger must recover the date?** Suppose you have to send the order as well.

Put $m=2^ks$. How will we know that we have tried enough numbers? We have
$$
 m^2\le19\cdot7^2=931<31^2 .
$$
Try the fifteen even numbers from 2 through 30. For each, divide by two until you have an odd number. The number of divisions gives $k$. One more doubling of $2^k$ gives the date.

For example, $m=12$ gives $6,3$, two divisions. The date is 8. At $I=3$ the ratio is 16, so we have to allow this slip until we receive the receipt for 3.

**Try it without guessing the envelope.** Start with [the program](https://github.com/Protonk/Dovetail/blob/main/experiments/depth.py) alone and run the commands beside it.
~~~sh
python3 -B depth.py 13 19 --below 8
python3 -B depth.py 13 19 --below 8 --exclude 3
~~~
The columns are $I,s,k$, the ratio and the date. Give as many receipts as you like after `--exclude`. Try sending all four, then removing one at a time.

If two slips give different dates, can they still give **exactly the same ratio**?
