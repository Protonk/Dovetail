# Can I choose the two restrictions separately?

Write a linear form $aX+bY+cZ$ on a projective plane. On $Y=0$ prescribe $uX+vZ$. On $X=0$ prescribe $wY+tZ$. Either task is easy. The two tasks together are possible exactly when $v=t$. Necessity is evaluation at $(0:0:1)$. For sufficiency use $uX+wY+vZ$. We just computed the codimension of a joint image. It is one.

This is a special case of [OAIRANK@3] Example 1.4. In the general example the two curves meet transversely on a smooth projective surface over an algebraically closed field. For sufficiently high powers of an ample line bundle the evaluations at the intersections can be prescribed independently and a section on the union extends. Those two existence assertions do work. Agreement at the intersections gives necessity without either one. Sufficiency and the count of **independent** equations need more.

Our four-sign law on the original curve also has a necessary compatibility condition and a separate extension proof. The [Lean decoder](../Dovetail/JointImage.lean) asks for the correction that constructs a common witness. The [Opus example](../reports/opus-01/records.md) shows what can happen if one transports just the necessity. The groups and restrictions differ from the surface example. No statement about ample powers follows from a decoder.

## Count the two graphs on our curve

Use a good prime $p$, write $C$ for the reduced curve, and let $F$ raise coordinates to the $p$th power. In $C\times C$ compare $(Y,Y)$ with $(F^jY,Y)$. The common second coordinate matters. Intersections occur exactly at $Y\in C(\mathbb F_{p^j})$. They are simple. The differential of $F^j$ is zero for $j>0$, so the two graph tangents are different. The diagonal with itself would defeat this argument.

In [OAIRANK@5] Example 1.5 the two fiber classes are $H=C\times\{O\}$ and $V=\{O\}\times C$. The local graph equation $x=y^{p^j}$ gives length one on setting $y=0$ and length $p^j$ on setting $x=0$. An ordinary dot at $(O,O)$ forgets that difference. Using $H^2=V^2=0$ and $H\cdot V=1$, subtract the two fiber components from each graph. The resulting pairing is

$$
(\Gamma_0-H-V)\cdot(\Gamma_j-p^jH-V)
=\#C(\mathbb F_{p^j})-1-p^j=-A(p^j).
$$

Here is a small part one can actually compute.

~~~sh
python3 -B experiments/frobenius.py
~~~

| $p$ | Fixed by $F$ | Fixed by $F^2$ | $A(p)$ | $A(p^2)$ |
|---:|---:|---:|---:|---:|
| 13 | 20 | 160 | −6 | 10 |
| 19 | 28 | 336 | −8 | 26 |

[The program](../experiments/frobenius.py) constructs the quadratic field by adjoining the square root of a nonsquare, enumerates the curve by completing the square and counts fixed points by conjugating both coordinates. This computes the second count before checking $A(p^2)=A(p)^2-2p$. You can use the same sheet API.

~~~python
import sys
sys.path.insert(0, "experiments")
from frobenius import graph
from crossings import walk, cross
F = dict(graph(13))
points = iter(F)
path = walk(next(points), points, lambda old, new: new)
s = cross(path, path, lambda y: y, F.get)
print(s.count(), sum(s[i, i] for i in range(len(path))))
~~~

The answers are 160 and 20. All 160 have a partner because conjugation is a permutation. The diagonal remembers that we need the **same** $Y$. Try replacing both observations by the graph maps themselves, using `lambda y: (y, y)` and `lambda y: (F[y], y)`. The second coordinate now enforces that constraint and only twenty marks remain. This use of the diagonal is justified by our deliberate common enumeration. It would have no such meaning on the [two independent walks](first.md).

For a point $Y$ and its conjugate, restriction of a linear form to the two fibers has rank two if the points differ and one if they coincide. Indeed the projective coordinate vectors are then independent or proportional respectively. This is the plane cubic instance of the evaluation immediately below Example 1.5. Getting a global arithmetic estimate still requires lifting this description to a common space of sections and controlling many primes and their precisions together.

## Who gets to choose last?

These next chapters address the **reverse** inequality. They are not prerequisites for [our derivative](vanishing.md).

**Return.** In [OAIRANK@828] Theorem 14.3(1), fix a rational $0<\delta<1$. A common width and sequence of primes and rates work simultaneously for all real directions. The integer translates and subbundles may depend on the direction. There is one $p$ for the entire tuple. Finding one sequence for each direction could give disjoint sequences.

**Comparison.** In Theorem 14.3(2), fix the rate, good $p$, direction and translate as specified there. For each positive width parameter $n$ there is a $\rho$ with $0<\rho<10^{-4}$ working at every sufficiently large prime $q$ for **every** admissible pair at widths $n,qn$, in both pencils. The pair may be chosen after $q$. The bound on relative gap is $0.02$ through duration $\rho\log q$. This is a statement about subbundles and a kernel in reduction, with tolerances. It does not assert exact equality of two reductions of rational points.

[The Lean counterpart](https://github.com/openai/math/blob/da599f2cecbc41da346df8a6f7af76ef37f27771/lean/OAI/NumberTheory/BSD/C14/Milestone.lean#L56) makes this order particularly easy to inspect. `Compare` chooses $\rho$ before the cofinite quantifier over $q$ and the pair. `Milestone` chooses $p,R,W$ before the axis and allows $c$ afterwards. Its $W$ can depend on the target lower bound for $R$. The printed fixed-width sequence is stronger on this point. This is an interface comparison, with no claim of equivalence.

**Rationality.** In [OAIRANK@881] Lemma 15.12 the width index $N$ may depend on $q$. The support point in Lemma 15.14 is fixed. This lets Lemma 15.15 (pp.884–885) apply the comparison to one coordinate $\alpha$ in the same field $K=\mathbb Q(\alpha)$ for all sufficiently large $q$. Outside finitely many exceptions, the lower bound on kernel length forces at least $0.98[K:\mathbb Q]$ places of degree one over each such $q$. That conclusion has lost its dependence on $N$.

Here is the counting argument in miniature. If the degree were at least two, choose two distinct norm-$q$ prime ideals $U_q,V_q$ at every sufficiently large prime. Form an ideal with one marked factor $V_q$ and all other factors of type $U$. Let the other factors encode any integer $t\le X/q$ coprime to the fixed excluded primes, by its ordinary factorization. Different $(q,t)$ give different ideals by unique factorization. Even restricting to $q\le\sqrt X$ gives at least a constant times $X\sum 1/q$ over those primes for large $X$. This contradicts the linear upper bound on ideals of norm at most $X$ proved there. If $\alpha$ changed with $q$, the ideals need not belong to one field. The argument would stop before the count.

**Independence.** Rationality one axis at a time is insufficient. Theorem 15.1 (pp.872–873) requires joint data for the translations as well as two per-axis hypotheses. Its Gram bound dominates $200a\,\mathrm{diag}(R_i)$ for $a$ axes. Section 15.8 fixes the points, tries a single nonzero integer relation modulo torsion, clears the torsion, balances the widths, and applies the bound to multiples of that relation to eliminate the constant error (p.888). The [Lean interface](https://github.com/openai/math/blob/da599f2cecbc41da346df8a6f7af76ef37f27771/lean/OAI/NumberTheory/BSD/C15/Window.lean#L83) separates propagation, location and independence. Our four rows already exclude every such relation for **our given points**. They provide no method of extracting points from a central zero.

A useful test for a future picture is whether it can retain the choice that is already fixed while the next one varies. For Selmer lifts the [inclusion and projection](../paper/which-ten.md#can-we-take-zero-with-us) act differently even on a single reply. No drawing should silently identify them.
