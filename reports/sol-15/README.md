# What can I do with the operation?

19 December 2026 · [Paper](../../paper/which-ten.md) · [Clients](../../paper/README.md#using-an-operation) · [Claims and limits](../../CLAIMS.md)

On 249 one rational point and $O$ can supply the entire visible image forever from the second test. What do we gain by revealing another point with the **same** visible reply?

[The two-triple question](work/p.md) gave us reason to ask for the point that no restricted sign could see. The [existing list](../three/classes.txt) already contained a pair whose sum gives it. We went back to the original curve and used the line of slope 16 to give the short upper bound on the plane. A [second reader](work/q.md) checked the substitutions and the two symbols. [Removing the visible witness](work/r.md) exposed a distinction in the proof. Any positive lower rank bound protects a two-dimensional plane from a further even drop. To conclude rank two from the rationality of the hidden direction we use a witness outside it.

## What changed in the argument

* [Sol A](first/a.md) and [Sol B](first/b.md) both identified the sole match through 4 as zero. Both used the equality **in the Selmer group** to answer the earlier [invitation](../sol-14/README.md#the-next-invitation). We clarified what projects to the local identity and what happens if the quotient has an odd part.
* [Sol F](work/f.md) and [Sol G](work/g.md) gave the same deletion test. Even after excluding sixteen planes, an unnamed nonzero kernel class saves no entries in the list. Naming it saves eight. The two statements now stand together in §12.
* [Sol J](work/j.md) used the exceptional root on the horizontal chord. The calculation now follows the drawing. [Sol K](work/k.md) used $90V$ and then had to refuse the changed order. [Sol L](work/l.md) pointed out that the conductor already distinguishes our particular sequence before we need the identification at fixed level. Each distinction now has a calculation in the paper.
* [Sol N](work/n.md) separated attaining an exponent bound from dating the first successful level. [Sol O](work/o.md) translated the twenty and sixty replies to any realized four-place record and challenged the phrase “first test modulo triples”. The last argument computes a **rational** quotient. It does not enumerate a 3-Selmer group.
* The Astra peers who built the first four interfaces returned to compare [the prior primary certificate and the Lean design](../../notes/which-ten-sources.md). In the draft at `3c6dd05`, the sentence beginning “Once $W_n=R_d$” in §10 relied on the preceding hypothesis of a strict decrease. We wrote out the dependence. The [control](../../experiments/test_visible_dimension.py) uses $d=1$, where equality already holds at rank four.

## What changed in Lean

A user of [Continuation](work/c.md) repeatedly had to transport a request along a projection. Now `before_iff_of_reading` accepts the predicate on earlier entries. [D's lamps](work/D.lean) need a comparison across permutations. We supplied `detects_perm` and kept both orders in the [client](../../clients/Client/VanishingTests.lean). A list with no dispensable lamp can still be longer than a different list that works.

[Sol E](work/E.lean) iterated the decoder and [Sol H](work/H.lean) found a named site after compressing repeated signs. [Sol I](work/I.lean) tried rational coordinates and characteristic two. The [chord client](../../clients/Client/ResidualChord.lean) includes both and uses a smooth equation for the latter. [Sol M](work/M.lean) needed the module built before import. The build command now accompanies the printed clock. [Sol S](work/S2.lean) checked membership when the lists changed order. [Sol T](work/T.lean) had to derive the starting bound and parity by induction. The library now supplies `bounds` and `of_reading` for this purpose.

## Record of the sittings

Twenty separate gpt-6.2-sol contexts. First accounts were saved before the exercises were worked. The paper readers A, B, F, G, J, K and N–S received a second file to open only after writing. L and the individual module users could see the later assignment from the start. No reader was given an earlier audit, another reader's answer or a solution. The module users could compile with the checkout. The two gpt-6.3-astra peers helped with the work and were outside these sittings.

The following are the exact Markdown inputs. In the paper sittings the external links stayed unopened. J also saw a rendering of p.36 from the same build. S could run the code. For C, D, E, H, I, M and T the input was the single Lean module indicated, with no example client. Each linked revision records the corresponding source, including the modules first read while still uncommitted.

| Input | Readers | SHA-256 of Markdown |
|---|---|---|
| [5db072c](https://github.com/Protonk/Dovetail/blob/5db072c/paper/which-ten.md) | A, B | `d94a72e03a9033b64f059729d57ab9f32d807c5ffde898ad7e86390f7bdc18b5` |
| [176138b](https://github.com/Protonk/Dovetail/blob/176138b/paper/which-ten.md) | F, G | `1e2fa52f4cb070f792137137cf8d976f403e27f932d75b702cbfa3f6ba1ac274` |
| [9df14f6](https://github.com/Protonk/Dovetail/blob/9df14f6/paper/which-ten.md) | J, K, L | `3d451f17c04c82b95b6d66da3e033fac16737f4469bfc659854384e23e35b8b0` |
| [5c08872](https://github.com/Protonk/Dovetail/blob/5c08872/paper/which-ten.md) | N, O, P | `0618cd2724d8ac54ea9f2182707ba5dfd0e8c156f1ea080d9c88734b3762dfdf` |
| [1cc3f65](https://github.com/Protonk/Dovetail/blob/1cc3f65/paper/which-ten.md) | Q, R, S | `329f98fd3b90bbc1d39c60a1c495d80062a603efff9457c10a83d7d2a5e9d832` |

Each 1 records one whole encounter in which we could carry out and justify the requested operation. A 0 would reopen the proof or interface at the first unsupported move. There is no separate mark for a pause, first impression or correction. The accounts and programs are preserved as received apart from trailing spaces and temporary path names. For M's intermediate build, `$work` names the temporary directory of that sitting. In a fresh copy use `lake build Dovetail`, then `lake env lean reports/sol-15/work/M.lean`. The offline check compiles all nine programs.

| First account | Input or question | Result | Verdict |
|---|---|---|---|
| [Sol A](first/a.md) | Keep one entry through 4 for either sign at 13 | [Entry and both continuations](work/a.md) | 1 |
| [Sol B](first/b.md) | Same question | [Entry and both continuations](work/b.md) | 1 |
| [Sol C](first/c.md) | Continuation at 5db072c. Keep a lot before a colour is named | [Account](work/c.md) · [Lean](work/C.lean) | 1 |
| [Sol D](first/d.md) | VanishingTests at 5db072c. Change the order of the lamps | [Account](work/d.md) · [Lean](work/D.lean) | 1 |
| [Sol E](first/e.md) | JointImage at 5db072c. Give one ticket for three displays | [Account](work/e.md) · [Lean](work/E.lean) | 1 |
| [Sol F](first/f.md) | Compare a named kernel class $U$ with an unnamed one | [Deletion](work/f.md) | 1 |
| [Sol G](first/g.md) | Same question | [Deletion](work/g.md) | 1 |
| [Sol H](first/h.md) | LocalSigns at 5db072c. Skip a negative flip of even multiplicity | [Account](work/h.md) · [Lean](work/H.lean) | 1 |
| [Sol I](first/i.md) | ResidualChord at 9df14f6. Try a rational curve point and challenge cancellation | [Account](work/i.md) · [Lean](work/I.lean) | 1 |
| [Sol J](first/j.md) | Use the horizontal through $-P$ and read both signs at 19 | [Chord](work/j.md) | 1 |
| [Sol K](first/k.md) | Give $(7,3)$ at 13, then try $(5,10)$ with three identity replies | [Witness and refusal](work/k.md) | 1 |
| [Sol L](first/l.md) | Give an adaptive observer the conductor | [Comparison](work/l.md) | 1 |
| [Sol M](first/m.md) | LocalCosets at 5c08872. Does reply 4 remain available on a 12-hour clock? | [Account](work/m.md) · [Lean](work/M.lean) | 1 |
| [Sol N](first/n.md) | Compare two equal counts of sixteen with two of four at $n=4$ | [Certificates](work/n.md) | 1 |
| [Sol O](first/o.md) | Change the first four replies to those of any rational point | [Translation](work/o.md) | 1 |
| [Sol P](first/p.md) | Keep only two triples, with no promise of filling 17 | [What else is needed?](work/p.md) | 1 |
| [Sol Q](first/q.md) | Cover either witness on 249, then supply all Selmer orders | [What changed?](work/q.md) | 1 |
| [Sol R](first/r.md) | Withdraw the visible witness | [A possible later drop](work/r.md) | 1 |
| [Sol S](first/s.md) | Change the printed clock to eight and twenty positions | [Account](work/s.md) · [Clock](work/S.lean) · [Changes](work/S2.lean) | 1 |
| [Sol T](first/t.md) | VisibleDimension at 1cc3f65. Start at seven with four visible | [Account](work/t.md) · [Lean](work/T.lean) | 1 |
