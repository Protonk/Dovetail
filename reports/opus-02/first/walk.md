**What it was like.** The first two chapters were a pleasure. They're short puzzles that pay off, and every number checks by hand: 37/13, 49, 38 ± 3√3, 8X = D + 7, the overwrite table, sin B = 4/5, the binary64 rounding, the phasor table, 720 W. Their opening puzzles needed no introduction. Then, in one sentence at line 14, `rectangles.md` turns into commentary on a manuscript that isn't in the packet. Its algebra checks too: the midpoint bound, the identity for E, |B| ≤ Ks/n, the failure at 33. The four-point Cauchy–Schwarz derivation (65–77) needed no help. What I often couldn't see was what the algebra was for.

**Where I wanted the author to stop**

1. **`teaching/rectangles.md:14`, before "Which angle did we measure?" (introduction).** The "rank manuscript" is never described. The only clue to its subject is the file path inside the page-217 URL. The next lines lean on "our four signed directions," "prices," "the bill," "charge" and "the 1/32 from our earlier example," all defined in files I don't have. The orienting paragraph does exist ("The inputs form a rectangle… No subtraction of points is available"), but at line 38, one section too late. At line 14 I wanted something like: *"The manuscript needs a right angle among points you can't subtract. A 'price' is just a squared distance. First we show the midpoint condition makes the vertical sides equal, then ask what it costs to show the slant vanishes."*

2. **`teaching/forget-an-angle.md:33`, "Here is the whole permission" (introduction, then a closing summary).** "Permission" and "record" carry the argument, but the test that defines them waits until 116–121, so through the middle sections I was building it myself. At the top I wanted: *"You'll keep part of a state and hand it on. Forgetting is allowed exactly when equal records give equal answers to every question you mean to permit."*
   - At the end, the test should cite its own examples: the north step is the continuation that tells two states apart, 8X = D + 7 is the rule on the record, and the overwrite table is a failed update.
   - "Two reasons an angle may be missing" (102–112) needs a closing line too. sin B = 4/5 loses which side of H, just as D lost the sense of the turn. Keeping c/2 instead of a rounded cosine is the same move as keeping x instead of D.
   - I drew those links myself, and the text never confirmed them.

3. **`teaching/rectangles.md:176`, end of "A failure at 33" (summary).** We get three numbered promises (125–127), then three families named in a different vocabulary. Then we're told to "compare the three columns" in a report that isn't here, so I matched them myself:
   - ρ = 1/32 breaks promise 3 at n = 33, since the worst cost per slot is 97/32 > 3.
   - ρ = 1/n keeps all three promises but changes the form with n. So B = 2/n shows the 1/n rate is real.
   - The partner form keeps promises 1 and 3 (at most 33/32 per slot) and breaks promise 2.

   Three lines saying that would close a long argument.

4. **`teaching/forget-an-angle.md:52`, "loses exactly the crossing at (2,2)."** "Crossing," "witnesses" and `after` are never defined. My reconstruction: visits are numbered from 0, a crossing is a pair of visits with equal recorded distance, and the north step separates only the pair at the tips. One plain sentence saying what the output shows would settle it.

5. **`teaching/phase.md:85`, "Keep that choice in view when you reach the last line on [COTTER@2]."** The derivation after it stands on its own; I checked p(t), the 720 W and the multiplication by j. But I never learn which claim of Cotter's it corrects. A one-line paraphrase would do.

**A figure problem.** In `chords.svg`, A and B label the diameter, while in the text A and B are the ends of a rotated chord. M is never drawn. The only right-angle mark is the special case M = P, so the general right angle that `forget-an-angle.md:100` makes a point of never appears.

**A transition that earned my confidence.** `teaching/phase.md:73`: "It is the northward step again." It comes right after the computation that gives 4by. I had already checked 4bY in the walk. So a current lagging or leading the voltage at once became the sense of the turn, and in-phase versus quadrature current became east versus north. The report (360, 25) stopped being a new problem. That is the kind of closing remark I wanted elsewhere.

**What I couldn't read.** The checkout contains only `teaching/`. Everything else the chapters link to is missing: `experiments/`, the Lean files under `clients/` and `Dovetail/`, `reports/`, `scripts/`, and the sibling chapters `reading.md`, `orthogonality.md` and `origins.md`. So I ran none of the shell blocks. As instructed, I followed no external links (Euclid, Kahan, Trevisan, Cotter, Berg–Nikolaev, the manuscript). I read both SVGs as source code rather than rendered images, and their coordinates match the text. Two passages were only words to me: `rectangles.md:151` (⌈H⌉, "polynomial in W," "m₀-moderate," "our curve") and `:192` ("lifts," "nonstandard a"). I couldn't check any claim about manuscript pages 190–193, 217 or 481. The checkout is unchanged.
