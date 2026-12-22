# Dovetail

Dovetail teaches the Birch and Swinnerton-Dyer rank problem through three papers, experiments and proofs in Lean and Rocq. One search raises a lower bound on the rank of an elliptic curve. Another lowers an upper bound on the order of vanishing of its $L$-function at $s=1$. **When can we certify the date of their last revision?**

[*Which Ten?* (PDF)](paper/which-ten.pdf) · [*Start at the Other End* (PDF)](paper/start-at-the-other-end.pdf) · [*How Deep?* (PDF)](paper/how-deep.pdf)

* **Listen to [Seven Beats](https://protonk.github.io/Dovetail/).** Tap *Play both*. While the two bars play, turn on *Count B one beat late*. Who moved?
* **Play [Which return?](onboarding/README.md#which-return)** An author takes you out and brings you back. Can you name the return instruction before the reveal? Keep the pages for the next book.
* **Try [two walks](teaching/first.md).** At 13 they agree 490 times. At 19 they agree 350 times. Find a pair of visits that works at both, or show why you can't. [More chapters](teaching/README.md)
* **Take [three readings](Dovetail/Connections.md).** I can tell you the squared length of your step. Can I tell which way you went? Change the departure and keep every local reply.
* **Take [five cards](onboarding/README.md#when-was-the-last-revision).** Date each answer before you turn the next card.
* **[Could more digits settle it?](reports/machine/README.md)** Run `./scripts/certify demo --scale`. On 389a1 one more comparison is enough. On Stein’s curve a three-entry vector explains why every finite tightening of the same interval still leaves room.

## The papers

**[What will let the next reader continue?](paper/README.md#seven-receipts)** Give two readers the same surviving names. A single further observation can settle the question for just one of them. [Try the file](reports/zero-editor/seven-inputs.md) or [check the arithmetic](Dovetail/Connections.md#seven-more-receipts).

**[What must the review give away?](paper/README.md#the-third-printing)** A critic's route fits the first book. The next line rules it out. Can you still use the review? Try one question in each paper, then give all three to [one editor](paper/which-ten.md#what-if-one-critic-gets-all-three-files).

*Which Ten?* asks whether four prescribed reductions at four primes can come from **one rational point**. On Stein’s curve, ask for the point at infinity modulo 5 and 11. Ask for $(7,7)$ modulo 17. Exactly ten points are possible modulo 13. Change the request at 17 to $(8,2)$ and you get the other ten.

On the quadratic twist by 118081, descent through 8 certifies rank two. Yet one impossible request at 5, 19 and 13 still has 2,048 matching Selmer classes through 16. At 32 it has none. The paper constructs a rational point for each of the fifteen surviving records. [Manuscript](paper/which-ten.md) · [Calculations and sources](paper/README.md) · [Claims and hypotheses](CLAIMS.md)

*Start at the Other End* begins on the tenth step of the same walk. Make a signal from the point counts. Two observers integrate it repeatedly from opposite ends. How long can they agree? If we lose the third and fourth pages, can the fifth tell us what happened on the third? [First draft](paper/start-at-the-other-end.md) · [Choose two positions](paper/README.md#start-at-the-other-end)

*How Deep?* gives two travellers the same instructions. Every distance between corresponding visits agrees. How close to home can each stop directly east? Take the arrows onto the twist by 118081, or start with [four receipts](paper/how-deep.md#14-keep-the-date) and decide which ones to send. [First draft](paper/how-deep.md) · [Draw the journey](paper/README.md#how-deep)

## The library

[Use a Lean operation](paper/README.md#using-an-operation) · [Use a Rocq theorem](Dovetail/Connections.md#use-the-proofs) · [Run an experiment](experiments/README.md)

The Lean modules let you combine observations, recover the other intersection of a line with a cubic, or test whether a measurement can be discarded. A [two-clock example](Dovetail/README.md) uses the same operation as the paper’s opening problem. Given readings on clocks with six and four positions, it decides whether one time can produce both and supplies a time whenever possible.

The library uses Lean and Std. The paper supplies the arithmetic arguments for the global descent and the analytic estimates. [Try the reader's instrument in Lean](clients/README.md) · [Proof coverage](paper/README.md#which-parts-are-in-lean)

## The last revision

Alice has found four independent rational points. Bob has certified a nonzero fourth derivative. Both write four on Tuesday. What could they learn on Friday that would prove Tuesday was the last change? [The two dates](notes/finality.md)

The [Clay problem](https://www.claymath.org/wp-content/uploads/2022/05/birchswin.pdf#page=2) asks whether rank and order agree for every elliptic curve over the rationals. Our [independent investigation](teaching/independent.md) gives rank four on Stein’s curve and leaves order two or four. [Why would the second derivative vanish?](teaching/vanishing.md) isolates exactly what the proposed [December proof](teaching/reading.md) would supply, pending independent verification.

## Reproduce

From the repository root with Python 3.9 or later, enumerate the 43,200 records in the paper’s first theorem and replay the two searches on 389a1.

```sh
python3 -B experiments/which_descent.py
python3 -B experiments/dated389.py
```

With Lean 4.33.1 and Rocq 9.3.0 with its standard library, run the full offline check.

```sh
./scripts/check.sh
```

The check builds the library and examples, audits both sets of proofs and replays the arithmetic tests. It works in a plain copy without Git history or private sources.

[Working in Dovetail](AGENTS.md) · [Source catalogue](sources/README.md) · [Calculations](notes/README.md) · [Reader accounts](reports/README.md) · [Earlier questions](notes/archive/README.md)
