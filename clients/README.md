# Try the reader's instrument in Lean

[Three independent paper clients](../paper/README.md#two-readings) · [Join their proofs](Client/Join.lean) · [Check the area conversion in Rocq](Split.v) · [Try a surviving vector](Client/ActiveRows.lean)

[When May I Stop?](../paper/when-may-i-stop.md) [Stopping](Stopping.v) checks the deadlines and the perpetual miss in Rocq. [Stop](Client/Stop.lean) checks the copied trial, the score example and the signed calculation in Lean. [Proof details](../reports/stop/README.md).

[ExactJoin](Client/ExactJoin.lean) combines the printed tests for one common remainder and transfers bounds on winning indices to the sixteen-place lantern. [ExactCuts](Client/ExactCuts.lean) checks the recurrence argument under [the stated endpoint and gap hypotheses](../reports/exact-cuts/README.md#scope-and-replay).

[Take it taut?](../reports/seam/card.md) [SeamJoin](Client/SeamJoin.lean) guarantees two first-contact bounds from local movements in a table. [SeamLog](SeamLog.v) supplies the natural logarithm for the [exact Rocq dates](../Dovetail/Connections.md#seam_calendar).

[Can you give it back?](../reports/again/card.md) [AgainJoin](Client/AgainJoin.lean) dates the last guaranteed answer after clearing the probe denominators. [ReturnVisit](ReturnVisit.v) proves in Rocq that a common permitted reading gives exactly the relation of equality in the clerk's drawer and checks what happens on a change of contract.

[Have we reached the same place?](../reports/near/card.md) [Runge](Client/Runge.lean) applies one location theorem to two score rows. [Packet](Client/Packet.lean) computes the contests from integer node products. [LastReading](LastReading.v) rules out every late return after changing one point. [NearJoin](Client/NearJoin.lean) combines the [four papers](../paper/README.md#have-we-reached-the-same-place) to send one bit with a string. The caller supplies a bound on the present reading.

[Did the worst cut do it?](../paper/README.md#did-the-worst-cut-do-it) The [joint client](Client/CutJoin.lean) compares charges on two orders of the same rises. [CutString](Client/CutString.lean) tests the maker's promises. In Rocq, [CutDistance](CutDistance.v) checks when the two winners can last agree on the folded grid.

[Which bill can I send?](../paper/README.md#which-bill-can-i-send) The [joint client](Client/Turnpike.lean) uses an optimal grid mark and a calibrated price. It combines three local tests. See [what certifies the full file](../reports/turnpike/README.md#a-file-and-a-verdict) before using its answer.

Where did the eight come from? [The fourth paper's client](Client/Lantern.lean) applies the joint theorem to the fold. Use `python3 -B experiments/printed.py --paper lift-the-string` to compare ten propositions about the walk, thirteen about its diary and five about the stops with Lean. [What the traveller has to supply](../reports/lantern/README.md#four-ways-in).

To change the order of delivery, start at [any of the four desks](../paper/README.md#bring-the-slip). Run `lake build Client.FourSlips` for the [common interval](Client/FourSlips.lean). The letters in each table refer to that paper's own observations.

The [reader's card](../reports/hints/rules.md) takes a possible start and an instruction. Try start 5 and T. From the repository root, run

~~~sh
lake build Client.PublicHints
lake env lean --stdin <<'LEAN'
import Client.PublicHints
open Client.Exchange Client.PublicHints
#eval starts false
#eval marks 5
#eval marks (state 5 [true])
LEAN
python3 -B reports/hints/reader.py 5 T
~~~

The first line of Lean output lists all starts with opening mark zero. Compare the next two lines with the four rightmost columns in Python. In [the Lean example](Client/PublicHints.lean) T is `true` and the newest instruction comes first. The Python word starts with the oldest. Each row gives all the marks you **could** take. In a game, count only the marks actually published.

[Change the four readings](Client/Exchange.lean) · [Bound the supply of fresh hints](../Dovetail/PublicHints.lean) · [More examples by question](../paper/README.md#using-an-operation)
