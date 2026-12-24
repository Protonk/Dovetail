# Dovetail

Two people are working on the Birch and Swinnerton-Dyer rank problem. Alice raises a lower bound on the rank of an elliptic curve. Bob lowers an upper bound on the order of vanishing of its $L$-function at $s=1$. **[When can they date the last change of both numbers?](notes/finality.md)**

With [OpenAI's 19 December 2026 proof of rank equality](https://github.com/openai/math/blob/da599f2cecbc41da346df8a6f7af76ef37f27771/preprints/On-the-Birch-and-Swinnerton-Dyer-Conjecture-for-elliptic-curves-over-Q-December-19-2026/paper.pdf#page=1) available, they can stop at the [first agreement](notes/finality.md#return-to-clay).

[**When May I Stop?**](paper/when-may-i-stop.pdf) introduces the question through four experiments in mathematical observation. It starts with a rotating strip and ends with two ways to certify the same date on an elliptic curve. [Manuscript](paper/when-may-i-stop.md)

## The papers

**[*Which Ten?*](paper/which-ten.pdf)** Can four prescribed reductions come from one rational point? Ask for the point at infinity modulo 5 and 11 and for $(7,7)$ modulo 17. Exactly ten points are possible modulo 13. Change the request at 17 to $(8,2)$ and you get the other ten. [Manuscript](paper/which-ten.md)

**[*Start at the Other End*](paper/start-at-the-other-end.pdf)** Make a signal from the point counts. Two observers integrate it repeatedly from opposite ends. If we lose the third and fourth pages, can the fifth tell us what happened on the third? [Manuscript](paper/start-at-the-other-end.md)

**[*How Deep?*](paper/how-deep.pdf)** Two travellers follow the same instructions. Every distance between corresponding visits agrees. How close to home can each stop directly east? [Manuscript](paper/how-deep.md)

**[*May I Lift the String?*](paper/lift-the-string.pdf)** I fold one copy of a marked sheet and roll the other. Your partner sends you every measurement made on the paper. Can you tell which copy is yours? [Manuscript](paper/lift-the-string.md)

[Calculations and sources](paper/README.md) · [Claims and hypotheses](CLAIMS.md) · [Shorter readings](teaching/README.md)

## The libraries

[OCaml recovery](ocaml/README.md) · [Composable observations](ocaml/OBSERVATIONS.md) · [Recording and replay](ocaml/RECORDINGS.md) · [Lean](Dovetail/README.md) · [Rocq](Dovetail/Connections.md) · [Examples](clients/README.md) · [Experiments](experiments/README.md)

Try [two clocks](Dovetail/README.md) or ask [whether more digits could settle a question](reports/machine/README.md). Run `./scripts/check.sh` offline with Python 3.9+, Lean 4.33.1, Rocq 9.3.0 with its standard library, OCaml 5.5.2 and Dune 3.25.0. The [standalone library](ocaml/) needs only OCaml and Dune.

## The detective game

[Play *Which return?*](onboarding/README.md#which-return) An author takes you out and brings you back. Can you name the return instruction before the reveal? Keep your copy for the next book.

[Try the string](onboarding/lantern/reader.md) · [Host a walk](onboarding/lantern/README.md)
