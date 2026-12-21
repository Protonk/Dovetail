# Two walks and one witness

**First report · 19 December 2026**

Can the same two visits agree at both primes? At 13 there are 490 agreements. At 19 there are 350. Moving one start by $H$ wipes out every common witness. Moving it once more brings 70 back.

[Work through the first chapter](first.md) · [Open the offline experiment](visits.html) · [Read the paper](../paper/which-ten.md)

[When can I forget an angle?](forget-an-angle.md) One number lets a friend continue a walk east. Overwriting it at the wrong moment loses even that freedom. [Whose zero is it?](phase.md) asks how two correct branch currents can add to the wrong total. [How many copies does it take to straighten a parallelogram?](rectangles.md) takes the same walk into §4.6.2.7 of the rank manuscript.

[When does the third point count?](third.md) Six primes miss a difference at every power of two. [Must we decide between 31 and 32?](rounding.md) Both choices work, only one rounds to nearest, and they reverse the sign of a comparison. [Who needs the angle?](orthogonality.md) follows that comparison into the rank manuscript. [Where does the third point enter the derivative?](three-labels.md) follows the same three directions through the proposed proof.

[Give the instruction first](orthogonality.md#give-the-instruction-first). Can you choose the signs before finding out which triple you got? [Can we keep just four rows?](sign-rows.md)

[Play Which return?](../onboarding/README.md#which-return) Keep the hints from every previous book. [Can I end the book here?](hints.md) tries to stop one visit earlier on the twist by 118081.

[What did the bit at 59 decide?](origins.md) asks when independent fair bits appear in the new argument, what forces equal weights and what changes if we want only one inequality.

[Can we keep seven totals instead of 49 weights?](fourth.md) takes a referee's question on page 22 back through the modular symbols. Grouping the weights too early loses exactly the correction this example needs.

1. **What we had.** [Two dated snapshots](independent.md) preserve the argument before the public PR and before we learned of it. On Stein's curve our independent rank proof gives four. The analytic tests left two or four. The twist by 118081 already had a proof of both values at two.
2. **How to use the collection.** The paper keeps its own argument. Each new chapter starts with a question, gives a calculation, and puts the reusable operation and its limits beside the first use. [The ledger](../CLAIMS.md) carries hypotheses and replays. The [reading room](reading.md) pins the external results separately. Removing an external implication leaves a stated problem.
3. **What would settle the derivative?** [Three directions at two primes](vanishing.md) already suffice for the proposed forward inequality. The reverse construction and the finiteness theorem play no part in that inference. [Joint restrictions](joint.md) gives a plane calculation, two actual Frobenius graphs and the quantifier comparison with Chapters 14 and 15.
4. **What runs now?** [The small library](../experiments/crossings) retains visits, unknown readings and witnesses. [The three calculations](first.md) produce 70, 0, 70 joint agreements, 71 versus 140 joint states, and equal-sized pairs that answer the same next question differently. [The two searches](computing.md) explain how either proposed route would defeat the original undecidability wager.
5. **What comes next?** On 118081, keep the individual lifts in [the chase](../paper/which-ten.md#how-many-entries-can-we-make) and compare projection with inclusion. Then try a signed pair of [modular-symbol paths](../notes/paths.md) and the [Flight readers](../reports/flight/first.md). For each use, keep the actual map and the information available at the time of the request. A new mathematical observation belongs in its own adapter. The renderer needs only cells.

Run in a local copy with Python 3.9 or later. Open `teaching/visits.html` from disk for the selectable crossings. No server or installation is needed.

~~~sh
python3 -B experiments/sheets.py
python3 -B experiments/sheets.py --pair 2 40 0
python3 -B experiments/frobenius.py
python3 -B experiments/third_direction.py --pair 1 2 --primes 17 31
python3 -B experiments/three_labels.py
python3 -B experiments/shared_heights.py --compare
python3 -B experiments/angle.py --step 0 1
python3 -B experiments/angle.py --overwrite
python3 -B experiments/angle_blocks.py
~~~

All uses of the December release in these chapters are conditional. The external formalization has not been built or independently verified here.
