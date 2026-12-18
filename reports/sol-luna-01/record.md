# Record of the first sitting

18 December 2026 · [Findings](README.md) · [Unscored first impressions](first/marks.csv) · [Full review](full/marks.csv) · [Facilitator log](raw/log.md)

The [plan](raw/plan.json) fixes the prompts at revision `f11dfeb`. The [roster](raw/roster.csv) gives the model requested at each launch and the SHA-256 of the packet. The eight seats cross two topics, two opening orders and two models once each. Sol means `gpt-6.2-sol` and Luna means `gpt-6-luna`, with service defaults. The seed 20261218 shuffled seats within the balanced design. It did not control model sampling.

Seat | Model | Topic | First card alone | Entire exchange | Revisit
---|---|---|---|---|---
01 | Luna | Companions | [Offer](first/01.md) | [01](full/01.md) | —
02 | Sol | Zero | [Offer](first/02.md) | [02](full/02.md) | —
03 | Sol | Companions | [Meeting](first/03.md) | [03](full/03.md) | —
04 | Luna | Zero | [Meeting](first/04.md) | [04](full/04.md) | [First](visits/04-1.md) · [Hint](visits/04-2.md)
05 | Sol | Zero | [Meeting](first/05.md) | [05](full/05.md) | —
06 | Luna | Companions | [Meeting](first/06.md) | [06](full/06.md) | [First](visits/06-1.md) · [Hint](visits/06-2.md)
07 | Sol | Companions | [Offer](first/07.md) | [07](full/07.md) | —
08 | Luna | Zero | [Offer](first/08.md) | [08](full/08.md) | [First](visits/08-1.md)

## What each reader saw

Each fresh conversation began with just the [invitation](../flight/README.md#at-the-first-sitting), with its seat and local player path substituted. The [player](raw/play.py) displayed one card, saved the reader's public answer once and returned the next card. The reader retained earlier exchanges. The two opening replies were on disk before the tool card appeared. The tool, transfer, wait, twists and return followed in that order. No timed limit or external research. Separation relied on instructions in a shared workspace.

The first response was saved at 16:56:51 UTC and the last at 16:59:18. [File times and hashes](raw/times.csv) accompany the raw UTF-8 replies. Sessions overlapped. Modification times are archival evidence, unsuitable for comparing speed. All seats reached seven saved answers. The review copies were generated at 16:59:27.

## What the reviewer saw

One fresh reviewer with no parent history received only the eight numbered first sheets and the blank CSV. We asked for the attempt, supporting words and first hesitation, leaving support blank. That [description](first/marks.csv) was saved at 17:00:01 and checked unchanged after review. Only then did the same reviewer get the full exchanges and [guide](../flight/rubric.md). They saved [marks by part](full/marks.csv) at 17:04:13. No roster, return-visit answers or worked notes were supplied to the reviewer. The facilitator who invited the readers knew the assignments. The review and separate return visits overlapped.

The support column records S for a supported statement, I for incomplete support, X for a contradicted statement and O for an omission. For yes/no questions the verdict is the pupil's commitment. A question mark is a withheld verdict. The reviewer marked a precise description of the private-coin obstacle as supported when the card invited a partial argument. In the findings we count a complete impossibility argument only if a single input captures more than half of the accepting probability. Read the claim in the evidence column before interpreting any letter.

### Calls worth preserving

* **01** could see the promise of a common dimension. No numeral for it was printed on the opening card. The conditional solution on the tool card is useful. The final demand for another measurement fails since the printed size bound already suffices.
* **04** first excludes order zero and then expressly allows it in the same reply. The reviewer preserved both. The later denominator theorem does give a reason to exclude it. That is a change of evidence.
* **08** writes “a matching pair at every depth” and then explains the match expires. We credit the distinction between a match per depth and a fixed pair. On return the reader answered the zero question accurately. The Thursday entry remained missing.
* **03 and 07** predict a possible positive rank for B while giving the correct limits of the evidence. The conjectural guesses do not vitiate their arguments. No pupil had to predict the hidden rank.

The private-coin split on this occasion followed the model labels exactly. The two proof strategies occurred within Sol, and the Luna responses ranged from an unspecified obstacle to a proposed cutoff that later worked. One observation per combination cannot tell us how often this will recur, what caused it, or how the order affected it. Neither the selected visits nor the individual marks are independent replications.

## For the next sitting

The two proposals in [the handout](next.md) come from [07 on the lift](full/07.md#transfer) and [03 on one more twist](full/03.md#return), in that order. The questions surrounding their words are for the next pupil. The only change to the live cards since this sitting is the opening of the return card, which now points to Tuesday.

## Replay

~~~sh
python3 reports/flight/flight.py status reports/sol-luna-01/raw
python3 -B -m unittest discover -s experiments -p test_sitting.py
./scripts/check.sh
~~~

The [test](../../experiments/test_sitting.py) regenerates both views from the frozen packets and replies, checks recorded hashes, dates in order within seat and coverage of the 56 stages, and checks the separate visit files. This replays the record. No model is called, no private reasoning was requested, and the judgments are human-readable interpretations.
