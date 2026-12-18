# Claim ledger

Use [source keys](sources/README.md). @ denotes the one-based PDF page. Replay of an external result opens a passage or exercises a consequence. It does not verify its proof. All curve claims below concern nonsingular integral models over Q.

Status | Quantifiers and assumptions | Evidence and replay
---|---|---
Lean theorem | For all streams, dates and naturals, soundness alone gives the meeting and crossing implications. With accumulation and separate attainment, both equivalences hold. The alternative `Close` premise also suffices with soundness. | [Chase](Dovetail/Chase.lean), [client](clients/Client.lean), `./scripts/check.sh`
Computation | For the four stipulated synthetic histories and postponed control, a prefix through a first equality cannot distinguish the two continuations. | [Runner](experiments/walk.py), `python3 experiments/walk.py --budget 4`
External theorem | For every E with b ≤ 1, a = b by modularity and the low-order results. | [WILES@4] [STEIN@9], `./scripts/read WILES 4`
Conditional implication | For all E, MW, effective heights, local data, modularity, tail control and fair scheduling supply the streams. Universal rank BSD gives total rank and generators. | [STEIN@10]–[STEIN@11], [argument](notes/arithmetic.md), `./scripts/read STEIN 10`
Conditional implication | For every E, some finite primary part suffices for rank by effective descent. Finite Sha suffices for the stated torsor test. | [POONEN@9] [STEIN@31], `./scripts/read POONEN 9`
Arithmetic presentation | Given the uniform checks, all-curve safety has a Π⁰₁ presentation, all-curve contact and rank equality have Π⁰₂ presentations. No hardness claimed. | [Encoding](notes/arithmetic.md), compare [QUANTIFIERS] §4, `./scripts/read --find 'Corollary 4.2' QUANTIFIERS`
Open question | For every E, is a = b? The separate input problem asks for the equality bit. Neither ZFC independence nor rank noncomputability is established. | [WILES@2], [two routes](notes/arithmetic.md), `./scripts/read WILES 2`
Open question | Is Sha finite for every E? One finite primary part per curve is a weaker termination premise. | [POONEN@9], `./scripts/read POONEN 9`
Open question | Does the full leading-term identity with finite Sha hold for every E? It would imply rank equality. | [MILNE@171] [WILES@2], `./scripts/read MILNE 171`
Open question | Does the good-prime product have exponent a and a positive asymptotic constant for every E? This would also imply elliptic RH. | [BSD2@2] [KM@1] [MILNE@172], [implications](notes/audit.md), `./scripts/read KM 1`
Computation + external theorem | D = 2 gives torsion, D = 9 gives a ≥ 1 via 3P. The specified pair on the −36 model is dependent. | [HEIGHT@462], [witnesses](notes/small.md), `python3 experiments/curves.py`
Mathematical argument + example | Every deterministic transcript-only odd-prime reader fails total correctness for positive rank. The foil depends on its stopped run. | [WILES@3] [ISOGENY@22], [induction](notes/small.md), `python3 experiments/reader.py`
Computation + external theorems | On 11a3, 37a1, 389a1 the displayed point, descent, sign and analytic checks give (a,b) = (0,0),(1,1),(2,2). | [KSW@5] [DD@28] [PARITY@5] [WILES@4], [derivation](notes/small.md), `python3 experiments/small.py`
Computation | On 389a1 truncating at 65 with an invalid order-zero bound falsely excludes zero. For prime powers the damped factor is 2/(pᵐ+1). | [QUANTIFIERS] §10 [MESTRE@10], `python3 experiments/controls.py`
Analogy | Under integer translations the two specified domino records have equal means and different coverage. No equivalence with rank has been constructed. | [LANDFALL@7] [MARGINALS@4] [GT@8], [comparison](notes/audit.md), `python3 experiments/controls.py`

## Second reading · 18 December 2026

Status | Quantifiers and assumptions | Evidence and replay
---|---|---
Computation + external theorem | For 389a1 the saved enclosure and semistable denominator force b = 2 without using independent points. | [NUMSYM@4] and [gap](notes/four.md), `python3 experiments/companions.py`, too-small tail in `experiments/controls.py`
Computation + external theorems | On Stein (1.4.1), a ≥ 4 and b ∈ {2,4}. The second derivative is unresolved. Stein's designation of rank four is separate. | [STEIN@16] [NUMSYM@4], [derivation and controls](notes/four.md), `python3 experiments/four.py`
Mathematical equivalence | For each uniformly enclosable family a total computable positive lower bound on nonzero magnitudes exists iff the family has a total zero test. No such new test for derivatives asserted. | [Both algorithms and zero branch](notes/four.md), compare [tail](notes/arithmetic.md)
External theorem + deduction | Over all number fields and quadratic characters, 5-Selmer queries agree for the two displayed +133 twists, including identified subspaces. The sign of the trace at 3 separates them. | [COMPANION@4]–[COMPANION@7] [COMPANION@17], [inputs](notes/companions.md), `python3 experiments/companions.py`
Computation + external theorems | For this selected pair A,B the analytic orders are 2,0 and a(A) ≥ 2. No twist frequency claim. | [TWISTS@2] [INTEGRAL@3] [OPTIMAL] [ECDB@18] [AGM@18], [bounds](notes/companions.md), `python3 experiments/companions.py`
External implication + application | Equal 5-Selmer dimensions and no rational 5-torsion transfer the bound under the stated ordinary, surjectivity and nonvanishing hypotheses on B. Here a = 2,0 and the 25→5 lift images are full, zero. | [WILES@4] [IWASAWA@24], [argument](notes/companions.md), `python3 experiments/companions.py`. Direct pairing check [PAIRING@5] [PAIRING@21] remains a proposal.
Lean theorem | For every deterministic rule, any halt uses a finite list. If each list can be matched by a negative input, a sound positive decision cannot halt on the target. | [Reader](Dovetail/Reader.lean), [bounded queries client](clients/Client.lean), `./scripts/check.sh`
External theorem + deduction | For each finite list of residue moduli, local places and 2-power depths on 389a1, infinitely many rank-zero twists match with finite 2-primary Sha, dropping at the chosen next depth. Displayed models may be nonminimal. | [SMITH1@2] [SMITH2@10] [SMITH2@12], [hypotheses, search and controls](notes/delay.md), `python3 -m unittest discover -s experiments -p test_delay.py`. No specific foil computed.
Mathematical consequence | On precisely that transcript, no deterministic total decision for positive rank and no private-tape rule with success greater than half on every promised input. | [Coupled runs](notes/delay.md), `./scripts/check.sh` for the deterministic step only
Computation + external theorems | 389a1 and its twist by 5 have the same 2-Selmer subspace and ranks 2 and 0. Twisting each again by 5 still gives equal first-level answers. No general simultaneous matching claimed. | [LOCAL2@7] [TWISTS@2] [WILES@4] [IWASAWA@23], [calculation and sufficient restriction](notes/delay.md), `python3 experiments/five.py`

## Reading trial · 18 December 2026

Status | Quantifiers and assumptions | Evidence and replay
---|---|---
Finite controls | For the two stated polynomial germs, both orders fit the three enclosures. The two product groups have equal 5-torsion sizes and different 25→5 images. These are toy inputs. | [Boundary and group tests](experiments/test_lessons.py), `./scripts/check.sh`
Protocol, no observations | One seat per model × topic × opening order. Only the seven assigned prompts and earlier replies are in scope. Temporary fixtures check the player, packet integrity, interrupted sessions and first-only review. No conclusion about any reader. | [Protocol](reports/flight/README.md), [tests](experiments/test_flight.py), `python3 -m unittest discover -s experiments -p test_flight.py`
Conjectures for discussion | A uniform second-derivative gap on the stated family, sufficiency of one lift on the specified twist family, and matching the extra twist-by-5 entry for each finite depth and modulus. None established by the trial. | [Zero](onboarding/zero.md), [companions](onboarding/companions.md), [joint question](onboarding/delay.md), [scope](notes/delay.md)

## First sitting and separate visits · 18 December 2026

Status | Quantifiers and assumptions | Evidence and replay
---|---|---
Dated observations | Eight fresh sessions, one per cell of the prepared roster at f11dfeb. Each saw its seven cards in order, with earlier replies retained. A fresh reviewer read the first sheets before the complete exchanges. No inference to a model population. | [Record and raw files](reports/sol-luna-01/record.md), [archive check](experiments/test_sitting.py), `python3 -B -m unittest discover -s experiments -p test_sitting.py`
Dated observations | Three selected readers who mentioned private randomness on exit revisited a changed problem with their own context. Two received the planned hint. Additional practice, changed inputs and changed threshold are confounded. | [Visit plan](reports/sol-luna-01/visits/plan.md), [public replies](reports/sol-luna-01/visits/README.md), `./scripts/check.sh` checks the saved files
Mathematical argument + controls | For the reference and rank-zero rivals with finite bags and the simultaneous matching premise, the best possible reference success probability is 1/2 if correctness must exceed 1/2 on each rival. A first-head depth and fresh fair coin attain it with advantage 2^(-h-1) on a rival of maximum length h, using 0 for an empty bag. | [08's rule and proof](reports/sol-luna-01/visits/README.md), [arithmetic premise](notes/delay.md), `python3 -B experiments/test_delay.py`
Lean theorem | For any finite list of deterministic rules accepting the target, one finite list of queries suffices for all. Under the mixed matching hypothesis one rank-zero input replays every selected acceptance. Selection by probability and arithmetic realization are external. | [jointUse](Dovetail/Reader.lean), [oneFoil](clients/Client.lean), `./scripts/check.sh`
Mathematical argument + controls | For a finite abelian 5-group H with dimension two at level 5, the smallest order permitting a nonzero element of 5H[25] is 125 under the group rules alone. No curve realization claimed. | [First sitting](reports/sol-luna-01/README.md#the-smaller-group), `python3 -B experiments/test_lessons.py`
