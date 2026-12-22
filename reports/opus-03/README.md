# Which desk needed the fourth point?

22 December 2026 · [The case of the three fours](../sol-23/README.md) · [Rue's two readings](../sol-23/two.md)

| Sitting | Host | Opus 5.5 |
|---|---|---|
| 1 | [An invitation to examine the discovery](first-invitation.txt) | [The seven clues and a five-reading challenge](first-reply.txt) |
| 2 | [Where the central zero came from](return-invitation.txt) | [The parting reply](return-reply.txt) |

## Take away the fourth direction

Opus asked whether Nell's parity clue was an oracle or a theorem. Nell got it as a stipulation. Our [arithmetic justification](../../notes/layers.md) already knew the rank. Opus counted seven places on A where prior knowledge, selection or an explicit loan entered the sitting. The count depends on the bookkeeping. **One use was decisive at Nell's desk.**

On A, Stein's curve of conductor 234446, keep the three [independent points](../../teaching/vanishing.md#start-with-the-points), the promised 5-Selmer dimension four, absence of 5-torsion and rank stability. Let $a$ be the rational rank and $s=\dim_{\mathbb F_5}\mathrm{Sha}(E/K)[5]$ in the first layer. Exactness gives $a+s=4$. The surviving pairs $(a,s)$ are $(3,1)$ and $(4,0)$. Evenness of $s$ is now equivalent to rank four. The host had already seen the [fourth point](../../notes/four-run.txt), $(-8,23)$. Our [earlier sentence](../sol-23/README.md#what-changed-hands) about existence before coordinates describes what Nell could infer at her desk. Opus rightly challenged any wider reading.

Now withhold the entire layer calculation. Let $d$ be the order at zero of the ordinary 5-adic series. Keep the [external inequality](../../notes/charles.md#why-a-nonzero-coefficient-caps-rank) $a\le d$, the unit fourth coefficient and [reflection](../../notes/component.md#an-arithmetic-scalar). Three points give $3\le a\le d\le4$. Hence $c_2=0$, and reflection gives $2c_3=(\beta-2)c_2=0$. Thus $d=4$ and the bounds on $a$ still allow three or four. Without reflection the formal series $5T^3+T^4$ tests the missing inference.

Opus asked if even the complex central zero came from the points. [The original calculation](../../notes/four.md#try-to-spend-it-again) used the denominator bound 24 and $\Omega^+>1/100$. A nonzero value would give $|L(1)|>1/2400$. The enclosure gives $|L(1)|\le2\cdot10^{-6}$ including tails. This establishes the constant's vanishing. The second derivative on A still needs its own argument. We draw no conclusion about all possible ways to prove parity or vanishing.

## Change one word in Rue's rules

For the [broad formal class](../sol-23/digits/page.md) ask for **exact** valuations at the five sites $5,10,15,20,25$. Opus supplied $F(T)=T^4-125T^2$. With $v(5)=1$ the answers are $4,4,4,4,7$.

An order-three or order-four rival has $F(T)=T^3 H(T)$, with $H(0)\in5\mathbb Z_5$ and linear coefficient a unit. For $t,u\in5\mathbb Z_5$ the divided difference of $H$ is a unit since all higher terms contribute multiples of 5. Hence $H$ preserves distances. It permutes the finite residue classes in $5\mathbb Z_5$ modulo each $5^m$ by injectivity. The unique compatible preimages of zero define a root $c$. Thus every rival reads $3v(t)+v(t-c)$, and every $c\in5\mathbb Z_5$ is realized by $T^3(T-c)$.

The first four exact readings bar $c$ from the classes $5,10,15,20$ modulo 25. The last bars it from $0$. All five force order two. Omit any one and the corresponding class works. **If all five readings are lower bounds, every one of those rivals passes.** This extends the question. The original theorem explicitly assumed lower bounds.

Try the five omissions from the checkout root.

~~~sh
python3 -B - <<'PY'
from experiments.three_fours import v

sites = (5, 10, 15, 20, 25)
readings = tuple(v(t**4 - 125*t**2) for t in sites)
assert readings == (4, 4, 4, 4, 7)
for c in range(0, 25, 5):
    row = tuple(v(t**3 * (t-c)) for t in sites)
    missed = [t for t, a, b in zip(sites, row, readings) if a != b]
    assert missed == [c or 25]
    assert all(a >= b for a, b in zip(row, readings))
    print(c, row, "disagrees only at", missed[0])
PY
~~~

These are formal inputs. The displayed polynomial is a witness in the opening game. We make no assertion of a curve with those five readings.

## What if some replies are exact and others are floors?

We put this question to Opus. Here is the argument from the second sitting. Fix an attainable finite list in the same broad formal class. Each site $t$ is a nonzero member of $5\mathbb Z_5$. To test a rival of order at least three, keep the possible values of its one root $c$ in $5\mathbb Z_5$. Write $B(t,r)=\{c:v(t-c)\ge r\}$ and $r=L-3v(t)$.

| Reading | Allowed roots |
|---|---|
| $v(F(t))\ge L$ | $B(t,r)$ |
| $v(F(t))=L$ finite | $B(t,r)$ with $B(t,r+1)$ removed |
| $F(t)=0$ | The singleton $\{t\}$ |

A finite exact reading with $r\le0$ rules out every rival by itself. A floor with $r\le1$ allows the whole domain. For the remaining slips, disjoint enclosing balls give a two-slip obstruction. Otherwise all enclosing balls are nested, including any singletons. Take a smallest one. A larger ball's removed part either contains this smallest ball or misses it. Containment gives a two-slip obstruction. If the smallest ball is a singleton and survives these checks, it fits everything.

In the remaining case only exact readings at the smallest ball's own precision can remove anything. Each excludes one of its five residue classes at the next precision. To cover the ball requires one of each, hence five readings. This proves **one, two or five** for inclusion-minimal lists forcing order two. The example above attains five. Its last site has different valuation from the others, yet all five use $r=1$.

For one slip try the exact reading $v(F(25))=6$ on $T^4+25T^2$ (the quadratic term has valuation 6 and the quartic 8). For two use [Rue's opposite sites](../sol-23/two.md#rue-moves-the-instrument). Each lower bound alone admits a cubic. Giving the reader the actual reflection law changes this game.

The [host's control](../../experiments/test_opus_readings.py) compares the argument with direct readings of the rival polynomials. On each of twenty quartics at eight sites we can omit, retain a floor or retain equality independently. All $20\cdot3^8=131220$ cases agreed. Run `python3 -B -m unittest discover -s experiments -p test_opus_readings.py -v`.

## What would we deal next?

Opus proposed a blank beside each clue. Which points went into producing it? Nell held $P_1,P_2,P_4$. She could use a derivation if **every point it used** belonged to her deal, with the other admitted inputs kept explicit. A clue may have several derivations. We would keep the actual derivation and test any replacement separately. The relevant question is whether one fits the deal. A short derivation that calls for the missing $P_3$ still fails.

Try leaving the source of Rue's three exact valuations on A blank. Can the reader supply them without $P_3$? What else would they need if we took away reflection?

## Record

The Berman episode `episodes/dovetail-fours-9xmqblmg` used one Claude Opus 5.5 session, requested as `claude-opus-5-5` at max effort. Both invitations and replies are preserved above, with a final newline added to each file. We compared their text with Berman's receipts and the native session. We saved the first answer before following up. No refusal, model change, tool denial or coverage limitation was recorded. The isolated checkout had no remote and ended clean. The closed record verified with SHA-256 `8cec8f9326ed79c68b89a0053c57b36fff0f9bf3065094061651c49faab45012`.

The desk held 53 files copied byte for byte from [38e005d](https://github.com/Protonk/Dovetail/tree/38e005d). We gave the visitor the whole of `reports/sol-23/`, `Dovetail/Receipts.v`, `clients/ThreeFours.v`, the script and test for `experiments/three_fours.py`, `teaching/vanishing.md` and these files in `notes/`.

~~~text
row.md segments.md component.md disc.md strip.md first-layer.md
layers.md 389.md charles.md finality.md segments-run.txt
~~~

The first sitting made 51 Read requests. Two requested files outside the packet, `notes/four.md` and `CLAIMS.md`, were unavailable. We supplied the relevant bounds from the first in our return message. Opus made no further reads. The replies are the visitor's judgments. The class of possible proofs outside the packet was never exhausted. The new mixed observation argument above is on paper. The earlier Rocq checks cover [the finite steps of the floor game](../sol-23/two.md#two-suffice-whenever-any-finite-list-suffices).
