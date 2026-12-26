# Dovetail

Two people are working on the Birch and Swinnerton-Dyer rank problem. Alice raises a lower bound on the rank of an elliptic curve. Bob lowers an upper bound on the order of vanishing of its $L$-function at $s=1$. **[When can they date the last change of both numbers?](notes/finality.md)**

With [OpenAI's 19 December 2026 proof of rank equality](https://github.com/openai/math/blob/da599f2cecbc41da346df8a6f7af76ef37f27771/preprints/On-the-Birch-and-Swinnerton-Dyer-Conjecture-for-elliptic-curves-over-Q-December-19-2026/paper.pdf#page=1) available, they can stop at the [first agreement](notes/finality.md#return-to-clay).

[**When May I Stop?**](paper/when-may-i-stop.pdf) introduces the question through four experiments in mathematical observation. It starts with a rotating strip and ends with two ways to certify the same date on an elliptic curve. [Manuscript](paper/when-may-i-stop.md)

## The papers

These papers explore what can be established from incomplete observations and how the choice of measurement affects the answer.

**[*Which Ten?*](paper/which-ten.pdf)** A rational point on Stein’s elliptic curve reduces to the point at infinity modulo 5 and 11 and to $(7,7)$ modulo 17. Exactly ten reductions are possible modulo 13. Changing the prescription at 17 to $(8,2)$ gives the other ten. [Manuscript](paper/which-ten.md)

**[*Start at the Other End*](paper/start-at-the-other-end.pdf)** Two observers repeatedly integrate the same signal from opposite ends. If their results agree everywhere on the first two passes, readings at three equally spaced positions on the fifth pass recover the difference on the third. [Manuscript](paper/start-at-the-other-end.md)

**[*How Deep?*](paper/how-deep.pdf)** Two travellers follow the same instructions. Every distance between corresponding visits agrees. How close to home can each stop directly east? [Manuscript](paper/how-deep.md)

**[*May I Lift the String?*](paper/lift-the-string.pdf)** One copy of a marked sheet is folded and the other rolled. Every measurement along the paper agrees. Lifting one end of a string allows a traveller to distinguish the two shapes. [Manuscript](paper/lift-the-string.md)

**[*Which Prime Did You Use?*](paper/which-prime.pdf)** A point on a circle is reported modulo 7 or 11. On a list of twelve points, one extra bit identifies the point. If the prime is announced first, a line gives the bit. Asking the same question for both primes takes a quartic. [Manuscript](paper/which-prime.md) · [Try the circle](https://protonk.github.io/Dovetail/which-prime.html)

[Calculations and sources](paper/README.md) · [Claims and hypotheses](CLAIMS.md) · [Shorter readings](teaching/README.md)

## The instruments

Dovetail’s [OCaml library](ocaml/README.md) lets contributors [build and combine observations](ocaml/OBSERVATIONS.md) independently. They can [record an instrument’s readings](ocaml/RECORDINGS.md) before anyone has chosen the next experiment.

One contributor built a microscope to identify rotating strips. In an [exchange of instruments](reports/composition/README.md), another used the same photographs to determine how wide an opening would guarantee a view of both colours.

For a given list of histories, recovery returns either a decoder or two histories that give the same reading but require different answers. A third party can check either result independently.

A contributor can also [set aside the cases that need another measurement](ocaml/PARTIAL.md). In [one experiment with 252 ten-bead strips](ocaml/EXPERIMENTS.md), cutting lists and the printer’s choice of face settled 212 cases. Only the remaining 40 went under the microscope.

The examples range from [reading two clocks](ocaml/examples/clocks.ml) to [deciding whether more digits could settle a question](reports/machine/README.md#could-greater-precision-ever-suffice).

[Lean](Dovetail/README.md) · [Rocq](Dovetail/Connections.md) · [Examples](clients/README.md) · [Experiments](experiments/README.md)

## The detective game

[Play *Which return?*](onboarding/README.md#which-return) An author takes you out and brings you back. Can you name the return instruction before the reveal? Keep your copy for the next book.

[Try the string](onboarding/lantern/reader.md) · [Host a walk](onboarding/lantern/README.md)

## Checking the work

The [standalone library](ocaml/) needs only OCaml and Dune.

The full repository checks run offline with `./scripts/check.sh` from the repository root. They use Python 3.9+, Lean 4.33.1, Rocq 9.3.0 with its standard library, OCaml 5.5.2 and Dune 3.25.0.
