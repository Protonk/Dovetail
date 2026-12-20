# What did we gain by keeping the third of a point?

19 December 2026 · [Which Ten?](../../paper/which-ten.md) · [Finite checks](../../experiments/test_five_replies.py)

On Stein's original curve ask for $O$ at 23, 61, 67 and 113. At 191 ask for $(75,67)$.

* Drop **any one** of the five requests. A rational point works. In fact any four replies whatsoever at those four primes occur together.
* Keep all five. The request is impossible. It passes every power-of-two Selmer test in the paper, with the same zero entry throughout.
* Every record passes those tests. Exactly one third of the records come from rational points. The four points on page one, with all their integer combinations, give just one ninth.

This is a calculation by the host during the first readings. The curve, model and first four points are those on page one. We use the rank-four proof in §3. We give the finite computation and the argument turning it into a statement about every rational point separately.

## The point we already had

Put $Q=(4,3)$, the second point in the [slope-six calculation](../../paper/which-ten.md#a-line-of-slope-six). On the equation $y^2+xy=x^3-x^2-79x+289$ one checks
$$
P_1+P_2-P_4=3Q
=\left(-\frac{35466}{61^2},-\frac{1276697}{61^3}\right).
$$
Thus modulo doubles $Q$ was already accounted for. Indeed modulo **every** $2^n$ we can substitute a multiple of $P_1+P_2-P_4$ for $Q$ by inverting 3. What happens if we want complete reductions?

Each row lists a cyclic group, one generator $g_p$ and four coefficients in that generator. A reader can reconstruct the row by starting at $O$ and repeatedly adding $g_p$. Count all the points of the reduced curve to check that none is missed.

| $p$ | Order | $g_p$ | $P_1$ | $P_2$ | $P_3$ | $Q$ |
|---:|---:|:---:|---:|---:|---:|---:|
| 23 | 30 | $P_3$ | 3 | 28 | 1 | 12 |
| 61 | 69 | $P_1$ | 1 | 28 | 25 | 46 |
| 67 | 75 | $P_3$ | 55 | 36 | 1 | 2 |
| 113 | 120 | $P_1$ | 1 | 81 | 99 | 5 |
| 191 | 204 | $P_3$ | 64 | 186 | 1 | 138 |

Call the product $G$. For a record of points write $x_p$ for the coefficient at $p$ reduced modulo three. Form two readings in $\mathbb F_3$,
$$
a=x_{23}-x_{61}+x_{113},\qquad b=x_{67}-x_{191}.
$$
On each of $P_1,P_2,P_3$ both readings vanish. The equation for $3Q$ gives the same conclusion for $P_4$. But on $Q$ we read $a=1$, $b=-1$.

**Keeping $3Q$ enforces two equations. Keeping $Q$ leaves one.**

## Why no further rational point can change the answer

All five orders have exactly one factor of three. In the table reduced modulo three, omit one row in turn from the top down. The four-row determinants are $1,1,1,2,2$ modulo three. Thus the four points displayed in the table give four independent directions. The rational quotient by triples has dimension four since the rank is four and rational 3-torsion injects at 5 into a group of order ten. Hence these directions exhaust the quotient. Every rational record satisfies $a+b=0$.

To see sufficiency, consider the other prime factors of the five orders.

* At 2 keep the rows for 23, 113, 191. On the first three columns the determinant is 1 modulo 2.
* At 5 keep the rows for 23, 67, 113. The same three columns give determinant 1 modulo 5.
* At 17 and 23 only one row remains in each case, with a generator already in hand.

These checks supply the whole corresponding primary groups. Indeed a subgroup surjecting modulo $\ell$ in a finite $\ell$-group fills the group, since multiplication by $\ell$ would be surjective on the quotient. The primary parts can be selected individually by integer multiplication. Thus the first three points alone supply every part away from three. Modulo three they span precisely $a=b=0$ by the independence just checked. Adding $P_4$ contributes nothing there. Adding $Q$ instead gives the whole hyperplane $a+b=0$.

Every coefficient in that last equation is nonzero. Any four prescribed replies can therefore be completed by adjusting the fifth. Of the $3,800,520,000$ records, exactly $1,266,840,000$ occur.

## Try the proposed record

At 191 the point $(75,67)$ is $68P_3$. Its order is three and $68$ is nonzero modulo three. Thus it breaks the equation when the other four replies are $O$. Yet the zero class works at every level since doubling permutes the subgroup of order three.

For a direct check, multiply the indicated combination by $78,200$, the least common multiple of the five orders divided by three. The resulting point misses the named request and meets all four others.

| Omit | Combination before multiplication |
|---:|---|
| 23 | $P_1+P_2+Q$ |
| 61 | $P_1+Q$ |
| 67 | $P_3-P_2$ |
| 113 | $-P_1+P_2-P_3+Q$ |
| 191 | $O$ |

More generally, match the 2-primary coordinates of any prescribed record using one fixed rational point from the first three columns. The discrepancy has odd order, so lies in $2^nG$ for every $n$. The compatible Kummer classes of that one point pass every test. This does not require any finiteness assumption on the Tate–Shafarevich group.

## Can a sixth prime be necessary?

**No.** Take any finite list of good primes for Stein's curve. If a request cannot be met, some sublist of at most five requests already cannot be met. The five above attain the bound even if we insist that every power-of-two test pass.

Here is the general argument. Let an abelian group $M$ supply the replies by homomorphisms to finite abelian groups. Pass to an inclusion-minimal impossible request $x$ on $k$ sites. Write $I$ for the image of $M$ in this product. Choose a prime $\ell$ dividing the order of $x+I$. Then
$$
k-1\ \le\ \dim_{\mathbb F_\ell} M/\ell M .
$$

For each $i$, choose $y_i\in I$ that works everywhere except at $i$. The error $e_i=x-y_i$ is supported at $i$ alone. Its order is divisible by $\ell$ because it represents $x+I$. **The same prime works for every error.**

Now forget site 1. For each $i>1$, the attainable difference $y_1-y_i=e_i-e_1$ gives just $e_i$ on the retained sites. Take a multiple of each to get order $\ell$. The resulting $k-1$ elements are independent because their supports are disjoint. In the projected image $J$ they belong to $J[\ell]$. This has the same dimension as $J/\ell J$ by counting the kernel and image of multiplication by $\ell$ on the finite group $J$. The latter quotient is an image of $M/\ell M$. No identification of the two vector spaces is needed.

On Stein's curve the orders at 3 and 5 are 7 and 10. Prime-to-residue-characteristic torsion injects under good reduction. At 5 this leaves only 2 and 5 as possible torsion primes, and 3 rules out both. Thus the dimension on the right is four for every $\ell$ by the rank proof. On a general elliptic curve we must add $\dim E(\mathbb Q)[\ell]$ to the rank. Even $M=\mathbb Z/2$ with two identity maps defeats a bound of one based just on free rank. Ask for 0 and 1.

The result concerns the size of a witness to impossibility. It does not give an algorithm for deciding whether five prescribed reductions occur. In particular, no number of tests modulo powers of two settles that question in our example.

## How the five primes were chosen

This was a search after seeing the question. We fixed the original model and four points and tried good primes from 5 through 299, requiring a cyclic group generated by one of the points and exactly one factor of three in the order. We sought five places with every four rows independent modulo three and full projections at the other prime factors. The [first program](five-first.py) [found none](five-first.txt). The common relation suggested checking division by three over the rationals. Replacing the fourth point by $Q$ gave the [first successful run](five-q-first.txt). No minimality or frequency is asserted.

From the root run

~~~sh
PYTHONPATH=experiments python3 -B reports/opus-01/five-first.py
python3 -B -m unittest discover -s experiments -p test_five_replies.py -v
~~~

For the second search insert `P = P[:3] + ((4,3),)` after the import from `which_ten`. The tests check the selected places directly, including the sign of $3Q$, all five deletions and the failure with $P_4$ restored.
