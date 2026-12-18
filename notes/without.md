# Who decided to stop?

18 December 2026 · Solo audit of Dovetail through `9e90802` · [Proofs and counterexamples](appointments.md) · [The arithmetic count](counts.md)

Write two instructions on a slip. Ask at depth 17. If the answer is inconclusive, declare rival.

The question returns either 0, which calls for rival, or 2, which leaves the instruction to declare rival. We can tear off the first sentence. On every secret we have made exactly the same declaration and saved 17 pennies. We have also lost a measurement. Anyone wanting to use the reply tomorrow should keep the first sentence.

That is the part of the second class's saving that survives on this slip. Nobody has said how many such slips there are, which one will be read, or how often. The new arguments use neither physical nor hypothetical draws. There is no prior over curves or histories. The old numerical claims below identify what the old assumptions purchased.

## Results in brief

* **Recovered.** Finite replay, the obstruction for groups of readers under two explicit conditions, an exact price for a named duty, and a sharp cost of two changes of mind for a provisional equality display. [Proofs](appointments.md)
* **Could not recover.** A unique tie, an average bill, a license to discard an infinite unfinished run, a certificate that a stabilized answer is final, or a proof of the required twist existence entirely independent of probabilistic arguments. [Where the arithmetic stops](counts.md#inside-the-imported-argument)
* **Depends on what we are doing.** Free coefficient residues can settle the answer in the limit without a single paid descent. They cannot certify the reference at a finite stop under the matching premise. Moving a declaration ahead of a query preserves the verdict and can erase its evidence. An observation needed by tomorrow's reader may have no value to today's scorekeeper.

## Where the reader acquired a measure

The first invitation to private randomness occurs in [Twists](../reports/flight/cards/delay.md#twists). The original [opening](../reports/flight/cards/README.md) required no such thing. The [first return](../reports/sol-luna-01/visits/plan.md) stipulated fair tosses and almost-sure stopping. The [second class](../reports/flight/cards/tie.md) made those the starting rules and added a price list. These are changes to the problem.

Operation | What was supplied | What remains without it
---|---|---
Fix the secret before play | The arithmetic and toy questions demand success separately for each input. No prior was given. | Keep the quantifiers. Sketching two possible secrets gives neither of them an assigned share.
Choose a depth | The first-head convention assigns weights to waiting times. Independence and equal transition weights give the geometric formula. | A specified depth $j$ detects exactly the toy rivals $h<j$. No depth is last among the allowed ones.
Guess after 2 | The reader chooses how to split the errors on an observation compatible with both secrets. | A fixed declaration is right on one secret and wrong on the other. No fact about the secret entered with that declaration.
Tolerate a tie | We chose half, chose which side could tie and decided whether a vanishing advantage would suffice. | Two exclusive answers alone give no rule for combining the records. The [overlap test](appointments.md#what-a-group-of-readers-can-certify) exposes a weaker requirement.
Halt almost surely | A law on instructions authorized setting aside some infinite computations. | Keep nontermination as a third outcome. The unfinished instruction “wait for the first head” still has an unfinished history. Naming an answer at infinity supplies no finite stopping test.
Compare two executions | The proof writer held the entire instruction fixed, then counted the resulting set of errors on another input. | Replaying a fixed instruction and pooling finite requests are logical operations. Reusing the numerical size of that set requires the same assignment of weights on both inputs.
Choose a cheap reader | We fixed depth prices, added charges, priced only the reference, made free observations and computation costless, then averaged. | Keep the bills indexed by name and input. Some can be compared directly. Some go in opposite directions.
Choose a random integer in one step | A supplied integer moved an unbounded choice into the input interface. Its specified distribution also supplied the weights. | Every named integer yields a finite run in the proposed rule. It matters who delivers that integer and which cases must be covered.
Use binary digits as a uniform real | Inverse sampling used the weights of binary prefixes and the exemption for boundaries. | A finite prefix gives an interval. A comparison ends once that interval excludes a threshold. No termination for every expansion follows.

### The objection to us

The [first reviewers' two successful arguments](../reports/sol-luna-01/README.md#the-lesson-that-came-back-from-a-pupil) used a common cutoff or finitely many accepting prefixes. Both identified enough correct declarations on the reference to make one rival fail. In the old argument with strict majorities the two operative properties were these.

1. Two sets each credited with strictly more than half must overlap.
2. When an increasing record is credited with strictly more than half in the limit, some stage is already credited with that much.

The first uses consistent additive accounting on the same underlying instructions. The second uses continuity from below on the events in question. **Neither requires equal weights on successive choices.** Simply attacking the fairness of a coin would leave this objection standing. [The new proof](../Dovetail/Reader.lean) asks explicitly for overlap and a sufficient stage, and proves impossibility even allowing divergence as failure. Lean states the conditions for predicates on arbitrary sets of names. In the historical argument they are needed only on the measurable sets of runs actually used. No extension to all subsets of infinite tapes is implied.

Allowing a reference tie against a strict rival preserves overlap. It loses the second implication at the boundary. In the old construction the reference decisions secured through depth $n$ were credited with $(1-2^{-n})/2$. Every finite stage fell short. [01's objection](../reports/sol-luna-02/raw/01/tie.md) promoted the limit to a finite violation. [07's stopping proof](../reports/sol-luna-02/raw/07/stop.md) used a genuinely different premise. If **every** path of a finitely branching execution on the reference ends, the tree is finite. Otherwise one can repeatedly descend to a child with unbounded remaining length. The resulting common bound is independent of weights. A single troublesome path of one particular algorithm proves much less.

The [working example with appointments](appointments.md#break-each-condition) keeps overlap and drops the sufficient-stage condition. Each date is a new entry on a public record. This changes the demand for a final verdict, and therefore supplies no counterexample to the original impossibility theorem.

### The arguments for us

The [old rule](../reports/sol-luna-01/visits/08-1.md) can be written as a pair of instructions $(j,g)$ giving a depth and a fallback declaration. For every pair the [new order](../reports/sol-luna-02/raw/02/tie.md) makes the same final declaration. It skips a charge of $j$ exactly when $g$ says rival. If the sequence of source symbols is literally kept in the same order, changing which symbol does which job can change the output. The comparison here holds **the two instructions** fixed.

The [price proof](../reports/tie/price.md) contains several separable steps.

* A correct reference declaration through depth $h$ is an error on rival $h$. Every run reaching past $h+1$ reaches past $h$ in the sense of maximum depth, even if it skipped the intermediate question. For a bill made of positive charges, the sum covers the largest charge. These statements hold run by run.
* Asking a named reader to get the reference and a finite list $H$ of rivals right costs exactly $1+\max H$ for nonempty $H$ at unit depth prices. No finite reference decision covers unbounded $H$. [One-query construction and a failed extension](appointments.md#the-price-of-a-named-obligation)
* The geometric price of one, the swapped price of $9/8$, the $3/4$ without the empty bag, the zero infimum under dilution, the harmonic and sparse divergences and the two expected tosses all require the former accounting. The depth thresholds retain their order. The bill of any one name is the sum of the price increments through its maximum if it buys just once. Passing from these sums to expected charges needs assigned sizes for the sets of names. Attainment additionally needs an implementable sampler. A shape for the tail alone supplies neither.
* The [backwards wins](../reports/sol-luna-02/return/README.md#a-check-that-can-fail) make sense without any of the numerical totals. A reader saying reference on rival 3 has lost. The weights happened to conceal a related mistake on rival 2. The two runs on the [unused card](../reports/tie/next.md) can be specified outright.

### Give one answer two names

Write one yes instruction and one no instruction. Now give the yes instruction a second spelling. A strict majority by spelling changes from absent to present. The possible declarations, procedures and charges have stayed put. On any finite list, invariance under permutation and duplicating an existing description forces a verdict to depend only on the set of distinct entries. Repeatedly remove redundant copies.

This test catches the use of counting by description. If an existing weight is divided between aliases with the same total, weighted totals can survive too. The test does not justify the original weight. Two genuinely commissioned jobs can incur two charges. A second printed description of a job incurs none of its execution costs. The old roster also does not acquire another reader when we copy an answer from `raw` to `first` and `full`.

## Where else to look

Source of apparent fairness | Finding
---|---
[Alice and Bob](arithmetic.md) and [the stopping rules](readings.md) | Running the first $t$ jobs for $t$ steps by stage $t$ eventually covers every specified finite job. The obligation is coverage. Running one unsuccessful search forever can starve the others. Retaining the best evidence is a separate obligation. Neither one certifies the last improvement.
[Analytic estimates](small.md), [signs and filters](audit.md) and [the fourth-order example](four.md) | Integral weights, geometric bounds on omitted terms, arithmetic parity, the volume in a height bound and symmetric cutoffs in explicit formulae have specified mathematical roles. A sign or a parity restriction assigns no odds. An interval containing zero gives no preference to its midpoint. The bad-tail control exhibits a false exclusion.
[Twists](counts.md) | The height cutoff, local conditions and counted characters define the arithmetic comparison. We can eliminate one auxiliary matrix experiment by double counting. We still need the external proof connecting these counts to the prescribed twists.
[Experimental and selected curves](companions.md) | The +133 pair was screened for small points before certification. The three small equations and Stein's example came with prior reading. Their evidence can be checked individually. No prevalence follows. [The audit](audit.md#what-the-filters-bought) records Fermigier's filters and the different assumptions behind rank bounds. A positive proportion such as [CUBES@3] does not decide a given input.
[Reductions and logical objections](audit.md#recent-leads-and-the-missing-maps) | Testing every class, listing all finite fibres and searching for proofs require coverage. Selecting a successful output first would presuppose the missing decision. Truth, a uniform terminating search and provability in ZFC retain separate quantifiers.
[Dominoes, patches and invariant laws](audit.md#the-demon-and-the-branch) | Delete the uniform phase. The two periodic coverage lists still have the same total over four sites and differ on exact coverage. A specified invariant probability is extra data. Keep those results in their own setting. Finite branching can supply a compatible branch in ordinary mathematics, without drawing a branch or computing one.
[Underhand](audit.md#local-precedents) [UNDERHAND] | In §15, reversing one piece preserves both separate records and reverses the answer at the join. The two cases suffice. Length in §7 and the counting measure and degree bound in §16 are explicit. Neither sets odds on the two joins. Here every finite collection can be matched, while the matching input can change as the collection grows.
[Reading desk](../reports/flight/first.md) | A seeded shuffle arranged seats. The balance is a fact about the printed roster and can be checked by listing its cells. Each class covered eight assignments once. Selected returns, a changed exercise, conversational memory, a common provider and a reviewer preclude treating the files as independent replication. Neither frequencies of model behavior nor training effects were estimated.

## Scope and replay

I traced the ledger, proofs, clients, controls, prompts, replies, reviews and return visits through the second sitting. I followed the imported arguments at the points where Dovetail spends a count or bound, including the proof of Smith II. This is a dependency audit of our uses. I have not re-proved the external literature. No new readers were enrolled. The [first](../reports/sol-luna-01/record.md) and [second](../reports/sol-luna-02/record.md) accounts keep their original hypotheses. The old tests check their arithmetic under those hypotheses. The new controls use named inputs and exact integers.

Run `python3 -B experiments/test_appointments.py` for the separate controls and `./scripts/check.sh` for the full replay. The probability calculations in the archive are historical claims. None is a premise of the new Lean theorems.
