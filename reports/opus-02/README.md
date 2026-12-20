# Which line would let you do the next calculation?

19 December 2026 · [Chapters as read](https://github.com/Protonk/Dovetail/tree/3d133cd27a16a775bcbe1ac551e5f28336b1efb4/teaching) · [Experiments and limits](../../CLAIMS.md#two-opus-readings-of-the-companion--19-december-2026)

Two Opus readers asked independently for a summary at the end of the same example. I asked one to try writing it for a single copy. Their proposed summary would have been false there.

## When does the first difference appear?

[Walk](first/walk.md) and [Bills](first/bills.md) both matched the three forms in [A failure at 33](../../teaching/rectangles.md#a-failure-at-33) to the promises that precede them. They wanted the author to confirm the match. In particular, the form that singles out partners was supposed to break the promise that every cross pair costs the same.

[Bills tried one copy](return/bills.md). There is just one cross pair. The first and last forms actually agree on the whole space. Give each side two copies and ask for the four mixed terms. In the same order they are

$$
\frac1{16}\begin{pmatrix}1&1\\1&1\end{pmatrix}
\qquad\text{and}\qquad
\frac1{16}\begin{pmatrix}1&0\\0&1\end{pmatrix}.
$$

Both still permit addition. It is the replacement of the four entries by four copies of the first that now fails. The chapter asks the reader to keep $x_1$ and change its partner before taking the mean.

## An introduction that would have led us astray

Walk wanted the [two opening puzzles](../../teaching/forget-an-angle.md) left alone. On reaching the diagonals they wanted an introduction about the need to prove a right angle. We tried moving the chapter's own distinction between input and output forward and deferring the pricing example.

[Walk's return](return/walk.md) supplies a check on the proposed introduction. In the 60° drawing the midpoints are four units apart, exactly as in the 90° drawing. The comparison pushes $Q$ to its maximum of 18 in both. The two edges measured by $Q$ are parallel. A different subtraction detects the slant.

I made the move in [Which angle did we measure?](../../teaching/rectangles.md#which-angle-did-we-measure) and placed the 60° test at the line where the midpoint argument ends. Later, substitution in the two rows gives $g=9-Q/2=0$, while $B$ is 12 or zero. This calculation uses the sides and diagonals in the drawing. Obtaining a single function of parameter differences in the manuscript still takes the external work identified [there](../../teaching/rectangles.md#the-job-still-outstanding).

## One missing interval

Bills had to infer the stage-three interval from the color of a cell. [On return](return/bills.md) they distinguished holding $n=k=1$ fixed and refining the height estimate from moving one column right. The latter raises the threshold on $s^2$ from 1 to 4. They asked whether the panel with the tripled offset could have been drawn earlier.

It could. The [archived stage-three interval](../third-direction/calculation.md#what-has-been-certified) contains 1. Multiply it by nine.

$$
4 < 5.279742 \le 9s^2 \le 13.850514 < 16.
$$

That locates the answer between consecutive powers of four. For the ordinary offset eight cells are still open. With the tripled offset every cell is decided. Tripling changes the rational displacement and the rounding question. Agreement in the quotients by powers of two survives because three is invertible there.

| Height stage | Original offset, yes / no / open | Tripled offset, yes / no / open |
|---|---:|---:|
| 0 through 2 | 0 / 0 / 81 | 0 / 0 / 81 |
| 3 and 4 | 28 / 45 / 8 | 45 / 36 / 0 |
| 5 and 6 | 36 / 45 / 0 | 45 / 36 / 0 |

These are the dates for the [existing procedure](stage-inputs.txt). We checked [all entries](../../experiments/test_third_direction.py) as well as the [counts](stage-first.txt). The [chapter](../../teaching/third.md#round-one-coordinate) now gives the intervals beside the figure and lets the reader try the earlier stage. The picture still shows the original experiment.

## When is a comparison earned?

Walk liked the sentence connecting northward steps and quadrature currents. Both calculations had already given the same contrast $4by$ for the two reflected inputs. Bills liked finding that the coefficient 31, already ruled out for nearest rounding, still provided an admissible triple that reversed the order of two bills. In each case the reader could test the closing sentence immediately.

Walk proposed that keeping a half-chord in place of a rounded cosine was the same move as saving $x$ before overwriting a distance. The reader withdrew that description for the original table. At zero baseline both walks give nine **exactly**. Exact cosines still distinguish triangles with short sides $2^{-30}$ and $2^{-29}$, though both cosines round to one.

Then Walk found a baseline where the comparison works. For $u=2^{56}$ take the exact squares $u^2+9\pm3u$. The spacings immediately below and above $u^2$ are $2^{59}$ and $2^{60}$ respectively. Both values round to $u^2$ in binary64. At $u=2^{55}$ the smaller one rounds down to the preceding float. Move the baseline to one by the same displacement for either turn. The two answers are still 13 and 7. [Inputs](precision-inputs.txt) · [First run](precision-first.txt) · [Test](../../experiments/test_angle.py)

## What I would try next

* The [chord drawing](../../teaching/chords.svg) has $M=O$ on the diameter and $M=P$ on the vertical chord. Each hides a different term in the proof. A third chord through $P=(3,0)$ with endpoints $A=(4,3)$ and $B=(7/5,-24/5)$ has midpoint $M=(27/10,-9/10)$. Both endpoints have squared norm 25. The vector $M-O$ is perpendicular to the chord direction $(1,3)$, and $AM^2-PM^2=169/10-9/10=16$. Draw that case before adding any explanation.
* In [rounding](../../teaching/rounding.md#can-we-answer-without-another-doubling), print the [scale-32 row](../third-direction/candidates.txt) where the reader needs it. Substitution into $-7P_1-4P_2+16Q_1$ gives $9P_1+12P_2+32P_4$. The chapter currently refers to a row outside the packet.
* Walk read the [waveform question](../../teaching/phase.md#can-we-recover-the-waveform-from-complex-power) as a correction to Cotter. His choice of current clock [COTTER@1] makes $I$ real. Substitution gives his $P+P\cos(2\omega t)-Q\sin(2\omega t)$ [COTTER@2]. Writing this substitution where we change clocks would settle the question.

### A separate trial by the host

Before reading either answer I tried continuing with the actual 60° turn. Scale the sides to unit length before applying the budget on slots of magnitude at most one. In the dense form with cosine $1/2$ the all-ones cost per slot is $1+(2n-1)/2$. At two copies it is $5/2$, at three $7/2$. The matched form keeps the first mixed term and stays at or below $3/2$ per occupied slot by $2|ab|\le a^2+b^2$. This is a smaller trial of the budget, specific to these forms. I kept it outside the chapter. [Inputs](copies-inputs.txt) · [Output](copies-first.txt) · [Checks](../../experiments/test_drawn_copies.py)

## What the readers saw

Two independent Berman sessions, two sittings each, Opus 5.5 at max effort. We deliberately asked for readers who wanted introductions, summaries and conclusions. This establishes no preference among human readers. Each got an isolated copy of the listed files in `teaching/` and the same invitation apart from the reading order. Each first response was committed before the follow-up. Neither saw the other account, the Sol reports, the host's trial or the resulting edits.

| Route | Chapters and figures in the packet | First sitting | Return |
|---|---|---|---|
| Walk | `forget-an-angle.md`, `phase.md`, `rectangles.md`, `turns.svg`, `chords.svg` | [Request](first/walk.txt) · [Account](first/walk.md) · `33b26c2` | [Test](return/walk.txt) · [Reply](return/walk.md) |
| Bills | `third.md`, `rounding.md`, `orthogonality.md`, `rectangles.md`, `third.svg`, `turns.svg` | [Request](first/bills.txt) · [Account](first/bills.md) · `37fc403` | [Test](return/bills.txt) · [Reply](return/bills.md) |

Both read SVG source. Missing links reflect the packet boundaries. One shell request was denied in each first sitting, none on return. Bills could not run a group-order check. The host ran the local controls. Neither reader audited the external manuscript. The text records preserve responses including errors, with trailing whitespace removed. We compared both packets byte for byte with `3d133cd`, then closed and verified both Berman records.

| Berman record | Episode | Record SHA-256 |
|---|---|---|
| `episodes/dovetail-k1nbdntf-walk` | `d7236f44-92a2-4150-85df-d0008bf4850e` | `a5130e4139ebb866523b24c16917b198327a7c853c5dc97ad66fbe039e8d94f4` |
| `episodes/dovetail-k1nbdntf-bills` | `f3cc8ef8-acbb-404f-9f81-61ed06a1ab97` | `b8e03eb763d5a103bc8de01b315b3ecb4e435561c5b1b844365bddc04c8bd218` |

~~~sh
python3 -B experiments/test_drawn_copies.py
python3 -B -m unittest discover -s experiments -p test_angle.py
python3 -B -m unittest discover -s experiments -p test_third_direction.py
~~~
