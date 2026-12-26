# Use a proof

[Three visits in Lean and Rocq](Connections.md) · [Try a new interval](Connections.md#use-the-proofs) · [Check an integer certificate](../reports/machine/README.md)

The [Lean audit](../scripts/lean_audit.py) discovers all library, client and standalone reader modules, builds them, checks kernel replay for each and inspects the imported declarations with `Lean.collectAxioms`. It allows only `propext`, `Quot.sound` and `Classical.choice`. Run `lake env python3 -B scripts/lean_audit.py` from the repository root. The [Rocq audit](Connections.md#use-the-proofs) records its own assumptions.

[PrimeChoice](PrimeChoice.lean) counts the changes forced by two lists of pairs in two different circular orders. The [client](../clients/Client/PrimeChoice.lean) takes the sign-change bound from [the circle argument](../paper/which-prime.md#3-how-much-does-a-marking-cost) as a hypothesis.

[Stopping](Stopping.lean) proves the two sharp thresholds for keeping the current maximizing index and the best possible error of a numerical estimate. [Finality](Finality.lean) dates two accumulating reports. See [the introduction](../paper/when-may-i-stop.md).

[Tallies](Tallies.v) computes the total squared error from two signed counts and characterizes when a binary mark counts every wrong return. [Exact](Exact.v) checks the [eighteen footnotes](../paper/README.md#what-could-you-have-settled-already) on the information needed for a decision.

[Seam](Seam.v) finds every starting phase where one edge changes a first meeting. Try [the two prices](Connections.md#seam_deadlines), [the actual logarithm](../clients/SeamLog.v) or [a table of movements](../clients/Client/SeamJoin.lean).

[Recovery in Rocq](Recovery.v) builds a table or returns two conflicting histories. [Recovery in Lean](Recovery.lean) proves the finite alternative independently. [Use the OCaml interface](../ocaml/README.md) or [compare the four accounts](../reports/ocaml/README.md).

[Composition in Lean](Composition.lean) and [Composition in Rocq](Composition.v) prove the refinement laws, join valid tables and restrict them to smaller populations. See [which guarantees survive composition](../reports/composition/README.md#correspondence-and-replay), [exchange instruments](../ocaml/OBSERVATIONS.md) or [check the submitted strip readings](../reports/composition/strips/README.md).

[Replay](Replay.v) constructs a decoder from a finite list, prices a guess and dates the last return when records can only merge. [ReturnGap](ReturnGap.v) dates contact for a moving probe. [Again](Again.v) ties the two to a question about [ten pins](../clients/ReturnVisit.v).

For a moving maximum, [CutPeak](CutPeak.lean) retains ties, [CutResponse](CutResponse.lean) bounds every step and [CutLimit](CutLimit.lean) gives a timetable for all winners. [Near](Near.v) tests what a reader can learn from four sites and three even modes. [Try the packet](../reports/near/card.md) or [follow the proofs](Connections.md#near_ruler) to the two stops on the lantern.

For a shuffled bag, [TurnpikeFile](TurnpikeFile.v) enumerates the survivors of one file. [TurnpikeEnds](TurnpikeEnds.v) compares arbitrary words without counting every strip. [TurnpikeJoin](TurnpikeJoin.v) tests the price with one bit. Try [the reader's page](../reports/turnpike/page.md).

For a linear reading, [StepResponse](StepResponse.v) tests a whole class of increasing inputs by cutting at one site at a time. [What happens to a jump?](../reports/turnpike/chebyshev.md)

For the charge on a particular signal, [CutWager](CutWager.v) changes the winning rise at zero total. [CutScale](CutScale.v) separates the two winners by any prescribed number of places. [CutString](CutString.v) gives the sharp restriction on the fifth price when the maker promises to reproduce quadratics. [Try the wager](../paper/README.md#did-the-worst-cut-do-it).

If an estimate needs a witness, [Rocq](Commission.v) and [Lean](Commission.lean) give the interval to search. [RunMarks](RunMarks.v) asks whether the reader can recover the witness's dates from anonymous distances. Compare [two diaries](../reports/commission/README.md#whose-ruler) and [four prices](../clients/Client/FourSlips.lean).

For the diagonal, [StringCuts](StringCuts.v) prices the error after any prefix. Compare `real_radius` and `diary_radius` or [ask which piece of string to recover](../reports/string-cuts/README.md#the-earliest-missing-cut).

For a folded sheet, [Rocq](Lantern.v) and [Lean](Lantern.lean) compare chords, price the change of ruler and date the last agreement given a rule for the replies. [Try the signed steps](../clients/Client/Lantern.lean) or [check what the rule assumes](../reports/lantern/README.md#a-moving-question).

For a vanishing question, [Comparisons](Comparisons.v) checks a vector or a sum of rows. [Elimination](Elimination.v) proves one always exists. [Scale](Scale.v) asks whether a stronger enclosure could ever help. [Completeness](Completeness.lean) separates sound answers from eventual success on all inputs. [Try the clients](../clients/Machine.v).

Which rows could contribute to an exclusion? [Rocq](ActiveRows.v) lifts a survivor and uses the finite alternative. [Lean](ActiveRows.lean) transports the weights directly. [Try equality at twenty](../clients/Client/ActiveRows.lean) or [send one table to both](../reports/split/README.md#one-table-in-two-kernels).

For two columns or two strips, [Rocq](TwoReadings.v) and [Lean](TwoReadings.lean) start with integer coordinates. [Try a fixed first column](../reports/counter/README.md#all-the-prices-with-one-arrow-fixed) or [lose the spacing](../reports/split/README.md#two-strips). The [paper clients](../paper/README.md#two-readings) check the printed comparisons separately.

Can two clocks with six and four positions show 5 and 3 together? Change the request to 0 and 1. The same function gives you a number in both cases. When can you use that number?

From the repository root with the pinned Lean toolchain, run

~~~sh
lake build Client.UsingJointImage
lake env lean --stdin <<'LEAN'
import Client.UsingJointImage
open Clocks
#eval both.build (5, 3)
#eval (six (both.build (0, 1)), four (both.build (0, 1)))
#check Dovetail.JointImage.Decoder.realizes
LEAN
~~~

Time 11 gives the first pair. The second attempt reads back as $(0,2)$. In [the example](../clients/Client/UsingJointImage.lean) the clocks must agree in parity. In [the general decoder](JointImage.lean) the caller supplies a proof of `accepts` to use `realizes`. Import `Dovetail.JointImage` to use the operation on your own reports.

[Choose another operation](../paper/README.md#using-an-operation) · [Try the reader's instrument](../clients/README.md) · [What Lean checks](../paper/README.md#which-parts-are-in-lean)
