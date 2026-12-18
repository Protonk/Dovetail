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
