# Which way does the dimension change at 227?

19 December 2026 · [Question from Fable's visit](../fable-03/README.md#what-carries-over-to-the-analytic-question) · [Plan and first runs](plan.md) · [Arithmetic](classes.txt) · [Complex bounds](bounds.md) · [Ledger](../../CLAIMS.md)

**Could a nonzero complex quadratic coefficient exclude $U$ while allowing $V$?**

There is a precise arithmetic condition that does this. We can test it by changing one local condition at 227. Three twists of the same equation have complex order two. On one the change increases the Selmer dimension. On the other two it decreases the dimension. On the twist by 409 the very classes $U,V$ both come from rational points. We must say which other rational directions the proposed implication keeps.

## 1. How do people attack a question about a specified direction?

[Mazur and Rubin, pp.7–9](https://arxiv.org/pdf/0904.3709#page=7) [LOCAL2@7–9] keep a common space of global classes and change the test at a few places. The quadratic twists have the same 2-torsion module. Thus we can compare subgroups of one $H^1(\mathbb Q,E[2])$. At a place $v$ the local condition is membership in the image of the Kummer map from local points modulo doubles. The 2-Selmer group imposes this condition everywhere.

At one prime $\ell$ compare the ordinary condition with **strict** (the local class must be zero) and **relaxed** (no condition there). In Lemma 3.2 the two local images are orthogonal complements under local duality. If the local group modulo doubles has dimension one, exactly one of the following happens.

* Some ordinary Selmer class uses the direction. Going strict removes one dimension. Relaxing adds nothing.
* All ordinary Selmer classes miss the direction. Going strict costs nothing. Relaxing supplies a global class which fails the ordinary condition there and passes at every other place.

The second alternative gives a concrete object to seek. A class of this kind would exclude a specified observation even on rational points. On a general curve this asks more than excluding it on rational points alone, because the Selmer group may be larger.

### Which prime reads our direction?

Keep [Stein's equation, cubic and points](../../paper/which-ten.md#how-many-directions-are-there). The point classes fill the 2-Selmer group $S$ and give the basis $P_1,P_2,U,V$. Write 1 for a negative sign. At a good prime use the indicated root of $h$ in [§1](../../paper/which-ten.md#1-one-sign-at-each-prime). These are the relevant rows of the [calculation](classes.txt).

| Prime | Root | $P_1$ | $P_2$ | $U$ | $V$ |
|---:|---:|---:|---:|---:|---:|
| 17 | 0 | 1 | 0 | 0 | 0 |
| 17 | 12 | 0 | 1 | 0 | 0 |
| 5 | 1 | 0 | 1 | 1 | 0 |
| 227 | 75 | 0 | 0 | 1 | 0 |
| 307 | 181 | 0 | 0 | 1 | 0 |
| 13 | 2 | 0 | 0 | 0 | 1 |

At 227 there is just one root. So for every class in $S$ the complete observation modulo doubles there is the single sign
$$
s_{227,75}=s_{5,1}s_{17,12}=\varepsilon\circ c .
$$
The last equality is the [ordinary class group calculation](../../paper/which-ten.md#which-primes-can-the-search-miss). Among the classes zero at 17 this test permits $0,V$ and excludes $U,U+V$. Closure under addition makes it impossible to keep $V$ and $U+V$ while excluding $U$.

The 227 test is stronger than just asking about the kernel at 17 on an arbitrary subgroup. On Stein the two classes $P_1,P_2$ map onto the group at 17 and already pass the test at 227. Subtract their combination from any class to put it in the kernel without changing its answer at 227.

## 2. Where has such a method succeeded?

**From modular symbols to a localization map.** A particularly close theorem is [Chan-Ho Kim, §1.4 and Theorem 1.10](https://arxiv.org/pdf/2203.12159#page=8) [KIMLOC@6,8]. For $p\ge5$ assume surjective residual representation, Manin constant and Tamagawa factors prime to $p$, and $E(\mathbb Q_p)[p]=0$. A nonzero mod-$p$ Kurihara number with a minimal number of auxiliary prime factors, among the allowed squarefree indices, certifies an isomorphism
$$
\mathrm{Sel}_p(E/\mathbb Q)\longrightarrow
\bigoplus_{\ell\mid n} E(\mathbb F_\ell)/pE(\mathbb F_\ell).
$$
In particular a class zero at those primes must be zero globally. The input includes modular symbols at many rational arguments and a minimality condition. The order counts auxiliary prime factors. It is a different quantity from the complex Taylor order. The theorem also states the extra hypothesis needed to read off the rational rank. This explains why such a result would be useful here, and why we cannot substitute 2 for $p$ or $L''$ for its input.

**Kim's example is an old friend.** In [§8, example (1), p.35](https://arxiv.org/pdf/2203.12159#page=35) [KIMLOC@35] he gets a nonzero mod-5 Kurihara number at $41\cdot61$ for $y^2+y=x^3+x^2-2x$, our [curve of conductor 389](../../notes/small.md). He obtains the isomorphism onto the two local quotients. We checked the local part with $A=(0,0)$ and $B=(1,0)$ from our original file. Of the 45 points at 41, nine are multiples of five. Of the 70 at 61, fourteen are multiples of five. [Enumerating the cosets](../../experiments/test_twist_directions.py) gives
$$
iA+jB\in5E(\mathbb F_{41})\iff i=j\bmod5,\qquad
iA+jB\in5E(\mathbb F_{61})\iff j=0\bmod5 .
$$
Thus a test at 41 allows $A+B$ and excludes $A$. The test at 61 reverses the choices. Together they give 25 different replies. The assertion that this exhausts the Selmer group comes from Kim. We did not recompute the modular symbols.

**On our cubic we can carry out the desired exclusion.** Write $E^d$ for
$$
Y'^2=d^3 h(X'/d)
$$
and $S_d$ for its 2-Selmer group. At a root $r$ of $h$ the twist uses $dr$. All signs here compare Kummer classes via $E[2]$, never the coordinates of two unrelated points.

Take $d=921=3\cdot307$. At 3 the cubic is irreducible. At 307 the three roots are $2,127,181$. In our basis their rows are $1010,1000,0010$. The old image fills the two available dimensions. By [the comparison below](#how-the-twist-comparison-is-checked), the new group is exactly the kernel of these rows,
$$
S_{921}=\langle P_2,V\rangle.
$$
In particular $U$ is impossible and $V$ occurs. A point representing $V$ is $(25600,1402984)$. The first direction $P_1$ has also been lost. We can account for the order two here with two independent rational classes and a nonzero quadratic coefficient. We established the exclusion using 307, independently of that coefficient.

## 3. What fails when we try to make the derivative do this?

**Two local comparisons.** All three [quadratic coefficients are rigorously positive](bounds.md). The constant and linear terms vanish. Here $b_2=L''(E^d,1)/2$ and dimensions are over $\mathbb F_2$.

| $d$ | Interval containing $b_2$ | $\dim S_d$ | Classes proved to come from points | $\dim S_{78769d}$ |
|---:|---:|---:|---|---:|
| 249 | $(52,53)$ | 4 | $U,\ P_2+P_3+P_4$ | 3 |
| 409 | $(53,54)$ | 4 | $U,\ V$ | 3 |
| 921 | $(45,48)$ | 2 | $V,\ P_3$ | 3 |

* The twists by 249 and 921 are locally isomorphic at **each** of 5, 11, 13, 17. Their ratio is a square at all four. A point on the former represents exactly the class forbidden on the latter. We have no claim that the two sets of simultaneous rational replies coincide.
* On the twist by 409 **all local 2-Selmer conditions** agree with Stein's. At 409 there is no local 2-torsion. At 5 and 17 the twist is locally isomorphic to Stein. Both $U$ and $V$ have actual rational representatives on this twist. Thus even retaining all the local conditions, the two named directions and the sign of the functional equation is insufficient for the proposed exclusion.

The ranks are exactly two for 921 and between two and four for 249 and 409 by these arguments. In particular we have not proved that the two directions filling 17 on Stein remain rational on 409. If both did, the four directions there would be rational. A statement explicitly requiring those two directions is a different question.

**A tempting false positive.** Our first choices were 89 and $489=3\cdot163$, both squares locally at 5 and 17. The same calculation shows
$$
S_{89}=\langle U,P_3+P_4\rangle,\qquad
S_{489}=\langle V,P_3+P_4\rangle .
$$
The kernels at 17 are opposite lines. [Both central values are nonzero](bounds.md), hence both rational ranks are zero. The surviving lines lie in the respective Tate–Shafarevich groups killed by two. A test that stops at Selmer membership mistakes both for rational directions.

**The incomplete analytic step.** [Castella, Choice 5.2.1 and Theorem 5.2.3](https://arxiv.org/pdf/2312.01481#page=15) [CASTLOC@15–16] gets very close to identifying a line. Under his ordinary, residual and auxiliary hypotheses and positive even complex order, a nonzero generalised Kato class forces the $p$-adic Selmer space to have dimension two. In dimension two the class is nonzero precisely when localization at $p$ is nonzero, and then spans its kernel. Remark 5.2.5 even describes the combination of two basis elements using their logarithms. The passage from a complex quadratic coefficient to the nonzero class is missing. His kernel is in a $p$-adic vector space. No identification with our kernel modulo two follows. Compare [our earlier check of the three variables](../../notes/third.md).

## How the twist comparison is checked

All $d$ in the table, both initial cases and the extra multipliers below are positive squarefree and $1\bmod8$, coprime to $N$. Compare each twist **directly with Stein**. The real place and 2 split, the prime 117223 of multiplicative reduction is unramified, and the discriminant valuation there is odd. At good unramified primes the local conditions agree. At ramified good odd primes they meet in zero. These are exactly [Mazur–Rubin, Lemmas 2.10–11](https://arxiv.org/pdf/0904.3709#page=7).

For $T$ the primes dividing $d$ with local 2-torsion, put $t=\sum_{\ell\in T}\dim E(\mathbb Q_\ell)[2]$ and $a$ equal to the rank of the combined rows on $S$. All roots are counted. The dimensions with zero, one or three roots are respectively zero, one and two. The root signs give the complete quotient, as can also be checked by [direct doubling](../../experiments/test_twist_directions.py). Then
$$
S_d\cap S=\ker(\mathrm{loc}_T|S),\qquad
\dim S_d=4-a+e,\qquad 0\le e\le t-a,\quad e\equiv t-a\bmod2 .
$$
This is [Proposition 3.3](https://arxiv.org/pdf/0904.3709#page=8) and its proof. The integer $e$ is determined in all our cases. At 89, 163 and 307 the three rows span two dimensions. At 3, 83, 347 and 409 there is no root. Hence $S_d\subset S$ for the five original twists and their classes can be named unambiguously.

### Changing one condition

For Stein alone $681=3\cdot227$ deletes precisely the fourth coordinate of the $P_i$ basis. This is the sign $\varepsilon\circ c$ above. Its twist has root number $-1$. For the three-way comparison use $D=347\cdot227=78769$. The prime 347 is inert and $D$ is a square at 5, 17 and 307. Substituting 681 here would require another check at 307, where it is nonsquare.

Only the local condition at 227 changes between $S_d$ and $S_{Dd}$ for $d=1,249,409,921$. At old divisors 3, 83 and 409 the local 2-torsion is zero. At 307 in the last case the multiplier is a square. The remaining places follow by the same local criteria. For the comparison of $S_{Dd}$ with $S$, the new $t$ is $t+1$ and the new $a$ is $a+b$, where $b$ is the dimension of the image of $S_d$ at 227. Since originally $t=a$, the formula gives
$$
\dim S_{Dd}-\dim S_d=1-2b.
$$
Thus the same final dimension three can mean losing an observed class or acquiring a previously unavailable one. In the increasing case the new class passes the old local tests everywhere except 227. We have proved existence by duality and dimension. We have no rational representative for that new class.

## Checking the points

Write $K=\mathbb Q(t)$, $f(t)=t^3-t^2-64t+170=0$, $b=46-6t-t^2$. Here are short certificates in the common cubic. In the table $I$ is a set of indices in the original point list, so $124$ represents $U$ modulo doubles and $23$ represents $V$. For each row check the twist equation and
$$
(X'-db)\prod_{i\in I}(4x(P_i)-b)=z^2
$$
by reducing modulo $f$. These are exactly the corresponding Kummer classes under the identification of the three roots. All products are nonzero. The search for $z$ used both signs of square roots at real embeddings, interpolation and rounding. The identities are checked in integers.

| $d$ | $X'$ | $Y'$ | $I$ | $z$ |
|---:|---:|---:|---:|---|
| 249 | 4240 | 126712 | 234 | $-105t^2-1062t+14326$ |
| 249 | 4696 | 67888 | 124 | $233t^2-474t-7638$ |
| 409 | $-16384$ | 48232 | 124 | $1813t^2-1074t-75358$ |
| 409 | 12120 | 550352 | 23 | $109t^2+78t-4526$ |
| 921 | $-2792$ | 4171312 | 3 | $39t^2+34t-1482$ |
| 921 | 25600 | 1402984 | 23 | $-57t^2-262t+5798$ |

Distinct nonzero classes on each row pair give two independent directions since the cubic stays irreducible. The [program](../../experiments/twist_directions.py) also evaluates the signs at the good primes using $X'-dr$, switching to the derivative at a root.

## What I would ask next

*Follow-up on 19 December.* [Which of four primes must see only doubles?](../three/README.md) answers the two outstanding rank questions on 249 and 409 and gives examples of every possible rule at 17 and 5.

**When two rational classes already fill the quotient at 17, can a nonzero complex quadratic coefficient force the class at 5 to be determined by the class at 17?**

On Stein this would permit $V$ in the kernel and forbid $U$. With the actual $P_1,P_2$, it would give the precise equation $s_5=s_{17,12}$, or the missing observation at 227. A rational $V$ in addition to two independent classes at 17 would itself give rank at least three. The proposed test could pass such a record. It would therefore be weaker in its conclusion than a rank bound of two.

The [twist by 409](#checking-the-points) shows why the word **rational** matters in the premise. All the Selmer classes filling 17 are still there, and the complex order is two, and $U$ occurs. Replacing the premise by a statement about the Selmer image would make the proposed implication false. We have no proof with the rational premise.

## Replay

~~~sh
python3 -B experiments/twist_directions.py
python3 -B experiments/twist_moments.py
python3 -B -m unittest discover -s experiments -p test_twist_directions.py -v
./scripts/check.sh
~~~

The [selection record](plan.md) separates exploratory floating sums from proofs. The optional longer `python3 -B experiments/twist_screen.py` replays the corrected floating screen. The main suite checks the exact certificates and intervals. The arithmetic theorems cited here are external to Lean.
