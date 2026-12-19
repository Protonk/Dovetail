# What did taking the ideal forget?

19 December 2026 · [Which Ten? as read](https://github.com/Protonk/Dovetail/blob/4deae77/paper/which-ten.md) · [Questions kept in reserve](questions.md) · [Ledger](../../CLAIMS.md)

> What is the least we would need to learn from the nonvanishing of the complex quadratic coefficient to distinguish 118081 from 341929 in the way that matters at 5, and would we have learned anything about $V$ in the process?

We can single out $V$ without choosing 5. We can also distinguish the two twists in a way suggested by Fable. **A third twist defeats that distinction as an explanation.** On 274481 the local information we recovered agrees with 118081, and we can put a rational point in the class of $U+V$.

## Four sittings

1. [The paper alone](first.md). Fable asked whether allowing $V$ saved anything. Changing 5 to 11 changes which direction is invisible. The visitor also wanted a fuller justification of the pairing formula and suggested a simplification at the bad prime.
2. [The guiding question alone](second.md). Given the two exhibited classes, there are five possible rational images in the linear algebra. Just two have bit zero at 5 on every point. A failed lift anywhere leaves only one of the two. The arithmetic cost of preserving the other is substantial.
3. [The cubic calculation](third.md). We supplied the representative $9t^2-86t+174$. Fable withdrew the objection about the choice of 5 and identified the classes supported over 2. The visitor proposed looking at the degree-one primes in the quartic field of halves and tentatively suggested testing if their product represents a square class in the ideal class group.
4. [Three generators and a failure](fourth.md). We found generators on 118081, 132697 and 341929 and sent a counterexample on 193. Fable withdrew the proposed sufficiency of the ordinary ideal class and asked for the square classes of the generator at the places over 2, allowing for the choice of unit. The visitor did not see the subsequent comparisons.

## What survived checking

**In the cubic field**, [allow exactly $V$](ideal.md) among the three nonzero classes in the kernel at 17 by asking for a representative with ideal a fourth power. Requiring an eighth power would exclude $V$ too. This uses the group $C_4\times C_2$ and the kernel at 17. We have a reason for choosing this particular line. We have no reason yet why the complex coefficient should put the rational classes on it after subtracting their replies at 17.

**In the quartic field**, [principality fails as a sufficient test](quartic.md) even with 17 filled. Our first example 193 did not fill 17. We subsequently exhibited 63889 and 871249 where rational points do. The Hilbert product above 2 recovers the slope-six sign and shows precisely why a generator of the right norm can still fail a necessary local condition.

**At 2**, [keep the generator in the whole local algebra](local.md) up to squares, a common rational scalar and a global unit. Even two components separate 341929 from 118081. For 274481 we checked a match with 118081 in every component. The latter match uses both a scalar and a unit. The raw tuples differ.

| Twist | Same five local twist types as 118081 | Same generator class at 2 in this comparison | $U+V$ rational | Complex order |
|---:|:---:|:---:|:---:|:---:|
| 118081 | yes | yes | open | 2 |
| 341929 | yes | no | yes | unclaimed |
| 274481 | yes | yes | yes | unclaimed |

All three exhibit the classes labeled 8 and 9 and all sixteen classes lift through 4. On 274481 the point
$$
(X',Y')=(32223532/9,\ 236720960884/27)
$$
is a double at 17 and a non-double at all four other primes. This is a control on the information retained. A counterexample to the analytic implication would require a nonzero quadratic coefficient too.

## What we learned about the first reading

* **The bad prime.** Fable's simplification works for the entire §10 family. At $p\mid d$ the Frobenius of the cubic is a 3-cycle, so its discriminant $2^{10}\cdot117223$ is a square modulo $p$. Multiplying gives $(117223/d)=1$. Reciprocity with $d\equiv1\bmod4$ gives $(d/117223)=1$. Consequently the twist splits at 117223 as well as at 2 and infinity. Its global sign is $+1$ by the [coprime twist formula](https://www.math.mcgill.ca/radziwill/QuadraticTwists.pdf#page=2) [TWISTS@2]. The empty product gives the original curve. Dropping inertness admits 73, which has one root and sign $-1$ at 117223.
* **The divisor.** The [longer proof](../one/quartic.md#the-pairing-over-a-quadratic-extension) distinguishes the original Selmer class from its image in the Tate–Shafarevich group. The divisor norm computes the latter pairing via [Fisher, Lemma 5.1](https://antsmath.org/ANTSXV/papers/ANTS-XV_fisher.pdf#page=8). The 210 comparisons check implementations. They cannot supply this identification.
* **The next lift.** A nonzero second pairing on 118081 would settle rank two. A zero pairing would leave all sixteen candidates through 8. There is no guarantee the next pairing decides the rank. At rank two, survival through 4 would already force the subgroup killed by four in the Tate–Shafarevich group to have size 16 by [the Kummer sequences](../one/README.md#the-strength-of-the-missing-implication). On 201 the first decrease gives 2-primary order four unconditionally. The rank conjecture alone supplies no finiteness assertion.
* **What the five rows mean.** If the rational image is generated by the two exhibited classes and $V$ alone, then all sixteen Selmer classes lift forever. The 2-primary Tate–Shafarevich group would be infinite. Our result concerns possible subspaces. It supplies no such curve. We use no distribution on characters, twists or lift outcomes.

## What to ask for next

Fable also proposed a larger analytic calculation on 341929, regulators, a second descent, and exploration of other class fields. I would keep those in reserve. The [two actual slopes](local.md#give-back-the-slope) supply a smaller test. On 341929 the linear element from a point agrees locally with the chosen generator up to the stated ambiguities. On 274481 the exhibited linear element fails that comparison although the point is rational. Fable explicitly allowed extra classes. We have yet to justify the suggested number eight or their relation to the next pairing.

**What additional class carries the exhibited slope on 274481 past the test that its principal generator fails to explain?**

## Record and replay

Adam authorized the visit. Berman episode `episodes/dovetail-four-1fejamo3` used one fresh Claude Fable 5.2 session. Its isolated checkout contained just the Markdown paper from `4deae77`, SHA-256 `c2c2103ca1e49622cee6003f5452225463e0409829628c50f407d9a6b2fe6bdc`. It had no remote, prior discussion, reports or private cache. We saved the first response before asking the guiding question. The four invitations and responses are preserved in order. We checked the responses against the native records. The checkout stayed clean. There were no reported denials or limitations. The closed episode verified with SHA-256 `95eb9c1b15750bc4e6381dea0fd5d895156255a1cab9205dadc5d4f454dacbac`.

The [first check](plan.md) and [quartic search](quartic-plan.md) describe selection. The tests use exact certificates, independent of the search bounds and the visitor software.

~~~sh
python3 -B -m unittest discover -s experiments -p test_fourth_ideal.py -v
python3 -B -m unittest discover -s experiments -p test_quartic_ideal.py -v
python3 -B experiments/quartic_local.py
./scripts/check.sh
~~~
