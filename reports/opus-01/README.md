# Two attempts to break Which Ten?

19 December 2026 · [Paper under review](https://github.com/Protonk/Dovetail/tree/6c736d14cfc94eead5fbf26987d973cf8dfc50f9/paper) · [Independent investigation](../../teaching/independent.md)

The referee was asked for the strongest unproved claim. The constructor was asked to produce a false belief about a rational point. Both read the same paper first, in separate Berman sessions. Neither had the December release or the other reader's answer in their materials. The host made [a five-prime construction](five.md) during these readings.

| Visitor | First question | First response | Challenge | Return |
|---|---|---|---|---|
| Referee | [Prompt](referee-1.txt) | [Account](referee-1.md) | [Defense](referee-2.txt) | [Decision](referee-2.md) |
| Constructor | [Prompt](constructor-1.txt) | [Account](constructor-1.md) | [Challenge](constructor-2.txt) | [Response](constructor-2.md) |

## Referee

The referee attacked the local sign governing the second pairing on 118081 and did not break it. The report is an adversarial reading. It leaves external pairing theory and most large numerical estimates unreviewed.

**Page 22.** The paper says “the nonzero fourth coefficient” directly after discussing a complex fourth coefficient. It needs a different coefficient in each of two ordinary series. The evidence was present in [the linked table](../../notes/charles.md), which the paper-only referee was instructed not to open. The first report challenged both the missing data and the precision at the anomalous prime 5. I restored the full original checkout, replayed its seven Charles tests and gave the two residues in the defense.

On return the referee recomputed the fourth residues from the saved weights, withdrew the inference from the anomalous Euler factor, and judged the objection to be about presentation. Under the cited inputs the orders are established. The precision argument uses integrality on **all finer classes**, not just the ones in the file. The referee accepted the interval-isolated modular symbols, semistable denominator bound, Fricke sign and Kato input conditionally. The seven replay tests include invalid tails, altered tables and the wrong sign.

[Work through the correction](../../teaching/fourth.md). The first run at 7 only bounds the order by six. With the second run the fourth coefficient is 21 modulo 49. Retaining all seven grouped totals to the same precision and discarding their lifts too early gives 14 instead. We identify the single extra weighted sum needed for that question.

**Two exact points.** The referee's rough $2^{-20}$ figure has no stipulated law and receives no evidential weight. For $d=118081$ take the two rows from the [original point file](../one/pair.txt). With $(X',Y')=(x/e^2,y/e^3)$ the triples $(x,y,e)$ are

~~~text
3073803620    81934764268439308   247
726084106992  178143960147476552  481
~~~

Write $z=de^2$. The integers satisfy $y^2=x^3-3zx^2-1264z^2x+18496z^3$ exactly. [Point reconstruction](../../experiments/one_pair.py) and [negative controls](../../experiments/test_one_pair.py) use the actual slopes. The same point tests call [the inertness check](../../experiments/twist_directions.py) on each twist. Printed abscissas also allow an integer square test.

## Constructor

On the twist by 118081 the visitor found a record of class zero at the **original** four places which no rational point supplies. This defeats carrying the attainment argument over to the twist. It leaves the opening theorem on the original curve intact. The visitor withdrew the claim that that theorem secretly needs an upper bound on rank. For the other record the visitor repaired a gap between lifting a class through four and obtaining all the requested replies from a single lift. [Our check](records.md) attains their upper bound of 360 and gives the complete counts through 32.

The visitor defended the [five-site argument](five.md) and found another five-site request that fails immediately at two. The first example needs the rank cap from the descent at two to prove an exclusion at **three**, even though every power-of-two test permits the record. On the original opening theorem it was reciprocity that excluded half the records. This distinction survives any later proof of the general rank conjecture. The [host's corrections](records.md#five-sites-without-waiting) also address the reported least common multiple and the claim of insufficiency at the original four sites.

## Record of the readings

* Input was exactly `paper/which-ten.md`, its PDF and `paper/chords.svg` at `6c736d1`, isolated tree `ae68d2ccad49554a2196ed7111884320b2a2f8a4`. The first responses were saved before disclosure at `f302c14` and `1f14831` respectively. Text files here preserve prompts and returned answers with trailing whitespace removed. These are reader accounts, including their errors.
* On return the referee received the original tracked tree `f0ca14aadc8527a2655746f575e473a2928d3f14`. The constructor received only the host's proof and test in addition to the paper, tree `e26b91f8c2dd108706d4a4dad986d540b19444ab`. Neither had private source copies. Each prompt defines the permitted reading.
* The initial unsigned home failed at login before a reading and was closed. The two recorded visits used a signed-in Berman home. Both requested `claude-opus-5-5` at `max`. The constructor's first sitting logged an automatic `model_refusal_fallback` at 01:44:30 UTC on 20 December, for a cryptanalysis classification. The CLI itself continued on `claude-opus-5`. We did not resubmit or rephrase the flagged prompt. Its later challenge ran on `claude-opus-5-5`. The referee used `claude-opus-5-5`. Effort metadata showed max. The first readings had 15 and 7 denied tool actions respectively. Neither visitor had the host's Python execution privileges.
* The readings are archived by Berman. Verification here checks the episode record, independently of the correctness of the mathematics.

| Berman record | Episode | SHA-256 |
|---|---|---|
| `episodes/dovetail-referee-e03g7kyl-b` | `bb264d40-387d-4424-9c61-a21d4763f652` | `ba4caae98d1f8b241b6c934fba6f21bbb69e8dfad3e8f19a27a96e607c6125bf` |
| `episodes/dovetail-constructor-e03g7kyl-b` | `742f3eaf-b6d8-4d3d-924a-c865d4c02311` | `5e6f295e702f3e057edc0240b11ca30c9bf24ca852f681e66468e8e3ca4dc8a3` |

The paper is unchanged by these visits. The independent teaching pieces and the preserved questions can be used without any new general rank or finiteness result.
