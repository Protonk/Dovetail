# Which Prime Did You Use?

[Eight-page draft](../../paper/which-prime.pdf) · [Manuscript](../../paper/which-prime.md) · [Try the circle](https://protonk.github.io/Dovetail/which-prime.html) · [First trial](first/README.md)

The drawing and the list of possible primes are public. The clerk knows the pin. You choose the question. You must do so either before the prime is chosen or after it is announced, always before seeing the two residues. Your letter gives the prime, the residues and the clerk's answer. You want the pin.

The same information arrives in both versions. What changes is **when you have to specify the measurement**.

## The twelve pins

Open the [single HTML file](../../docs/which-prime.html) locally in a browser or use the link above. Try $x>0$ at 7. Leave all twelve answers in place and switch to 11. Pins 1 and 2 now give the same letter. Both have positive $x$. The question $y>0$ separates them. What else does changing that question disturb?

| What the question has to handle | Working markings of 4,096 | Least degree | One witness |
|---|---:|---:|---|
| 7 alone | 64 | 1 | $x>0$ |
| 11 alone | 64 | 1 | $y>0$ |
| Either, with prime in the letter | 2 | 4 | $(x-2y)(x-y)(3x-y)(x+y-1)>0$ |
| Either, prime erased | 0 | Impossible | The same residue pair $(1,0)$ can come from 0, 1 or 2. |

To check the joint answer by hand, take the two lists of pairs on page 3. Each step between successive numbers forces a change. This fixes all answers once you choose the first. Read the answers in the order on page 2, including the gap back to pin 2. There are eight changes. The product in the table gives yes at the even pins. Negating it gives the only other successful marking.

The bit is the strict test $F(x,y)>0$ at the original real point. We count total degree, with a constant answer costing zero. Coefficient size, the length of a description and the work of decoding are free. Each reduction is affine, using least nonnegative coordinates. No averaging or sampling assumption enters the answer.

## A separate check that no cubic works

Take just eight rows from page 2, in increasing order of $t$.

| Pin | 3 | 6 | 9 | 2 | 5 | 8 | 11 | 4 |
|---|---|---|---|---|---|---|---|---|
| Sign of weight | − | + | − | + | − | + | − | + |

For each listed pin $i$, form a weight using just these eight parameters.

$$
w_i=\frac{(1+t_i^2)^3}{\prod_{j\ne i}(t_i-t_j)}.
$$

Check the signs above and the ten identities

$$
\sum_i w_i x_i^a y_i^b = 0 \qquad (a,b\in\mathbb Z_{\ge 0},\ a+b\le 3).
$$

The [test](../../experiments/test_prime_article.py) reads the printed fractions and does these ten sums exactly. As a control, the sum for $x^4$ is nonzero.

Every real polynomial of total degree at most three therefore has weighted sum zero. A polynomial giving yes at the even pins would have strictly positive contributions there and nonnegative contributions at the odd pins. Its sum would be positive. Reversing the answers makes the sum negative. This rules out both markings, including any zeros on the no pins.

To find the weights, substitute the circle parameter in a cubic and multiply by $(1+t^2)^3$. This gives a polynomial of degree at most six. Interpolate it at eight parameters and read the coefficient of $t^7$. It must vanish. A reader checking the ten sums can skip the interpolation argument.

## How the example grew

On 24 December 2026 the [first account](first/construction.md) prescribed the pairs and angular order in blocks of six. The search used angular windows to find the twelve small fractions. The [programs and replay](first/README.md) preserve that choice. All subsequent checks start from the fractions. For example, the OCaml client sorts by half-plane and determinant while Python sorts by the rational circle parameter. The two sorts agree without consulting the original angles.

The 25 December draft gives a deterministic construction for all positive $k$. The first family has $6k$ pins and costs $2k$ in advance. The twelve original pins realize its order and pairs at $k=2$. Running the general construction at $k=2$ produces different fractions and primes.

In the second family the southwest quadrant visits offset 6 before 1. This makes all $8k$ gaps change, so the price reaches $4k$. Exchange those two offsets in a single block of eight. The same two coordinate tests still work separately, the pairs still force parity, and the price drops to three. This is a way to check which part of the argument uses the geometry.

The primes and heights may grow. No claim is made for arbitrary populations on the same curve. In fact adding just $t=77$ to the original file produces a third pin in the $(1,0)$ class at 7. Even a question chosen after learning that prime fails.

## What to inspect

| Step | Evidence and scope |
|---|---|
| Which pins can give the same letter? | [Pages 2–3 and 5](../../paper/which-prime.md#4-what-the-reductions-must-accomplish) give both directions and a decoder. [PRIMECODE](../../sources/README.md), printed pp. 99–100, PDF pp. 1–2, supplies the characteristic graph context. No priority claim is intended. |
| Why does counting changes measure degree? | [Page 4](../../paper/which-prime.md#3-how-much-does-a-marking-cost) moves zeros off the pins, counts roots and constructs a product of lines. [Python](../../experiments/which_prime.py) builds and evaluates integer factors for every marking of the twelve pins in the tests. |
| Can one prescribe the pairs and the angular order at once? | [Page 6](../../paper/which-prime.md#5-put-a-pin-where-it-is-needed) proves the placement argument. The [finite controls](../../experiments/test_which_prime.py) recompute readings, order, both coordinate tests and a joint product for $1\le k\le10$ in both families. |
| What holds for every block count? | [Lean](../../Dovetail/PrimeChoice.lean) proves the two possible markings on the listed indices, both permutations and the cyclic change counts. It checks the two separate sign patterns for the six-place order. The [client](../../clients/Client/PrimeChoice.lean) assumes the bound of two changes per degree. |
| Which evidence does the software check? | The [OCaml client](../../ocaml/which_prime/which_prime.ml) gives both solvers the twelve pins for a named prime or the 24 prime–pin pairs for the joint trial. The target always keeps only the pin. Every proposed decoder or conflict goes through `Recovery.check`. |

The polynomial argument, the correspondence between residues and edges, the rational placement and the sign tests for the eight-place family are proved in the text. The Lean client applies the combinatorial conclusions under explicit hypotheses. The PDF build checks the registered inequality on page 7. The existing Rocq audit and extracted solver are reused. There is no new Rocq theorem about the circle.

One further check on the number of primes is on page 5. Use parameters $0,7,18$ at $7,11,3$. Each prime contributes a different edge of a triangle. Every pair of columns permits a common bit, and all three together exclude it. The [article tests](../../experiments/test_prime_article.py) recompute these edges and compare the printed coordinates, residues, offsets, figures and game parameters with the exact experiment.

## Replay

From the repository root, with Python 3.9 or later and assertions enabled, run

```sh
python3 -B experiments/which_prime.py
python3 -B -m unittest discover -s experiments -p 'test_*prime*.py'
python3 -B experiments/prime_figures.py --check
```

To run the two solvers and check the proofs and registered display, use the [project toolchain](../../README.md) and run

```sh
(cd ocaml && dune runtest --root . --force which_prime)
lake build Client.PrimeChoice
python3 -B experiments/printed.py --paper which-prime
./scripts/check.sh
```

For the [typeset build](../../paper/README.md#rebuilding-the-typeset-papers) run `python3 -B paper/typeset.py which-prime`. The four SVGs can be regenerated with `python3 -B experiments/prime_figures.py`. The browser needs no server or network connection to play.
