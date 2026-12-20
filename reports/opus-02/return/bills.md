**First test: one cell, two moves**

At n = k = 1 the scale is R = 1 and the last coordinate is 1/(2s). It rounds to zero exactly when s² > 1.

- **Stage 3 → 6.** The triple, s, the threshold and the global answer ("same class") stay the same. Only the enclosure of s² changes. The cell goes from orange to purple because the evidence improved.
- **Then k → 2.** Now the enclosure stays the same and the question changes. R = 2, the value is 1/s ≈ 0.98, the test becomes s² > 4, and the global class is now modulo 4E. The cell goes from purple to gray because the question changed. The figure calls both moves "doubling".

The packet lets me justify two of these three colors. Purple follows from 1.022981 > 1 (teaching/third.md:73), and gray from 1.037449 < 4. Orange doesn't, because the stage-3 enclosure is never printed. third.md:112 summarizes the T₁ volume intervals rather than printing them, and those are about 4Δ, not s². I can only reason backwards: orange means the stage-3 enclosure reaches 1. Since it must also contain the true s², which is at least 1.022981, it is at least 0.023 wide.

With that one missing line [a, b], I could:
- recompute all 81 stage-3 cells myself (each asks only whether s² > 4^(k−n)) and check the 28/45/8 count;
- check that [a, b] overlaps the stage-6 interval;
- ask a question the author didn't: would the tripled panel, which needs 4/9 < a and b < 16/9, ever have needed six doublings?

A summary only gives me the author's answer to the author's question. My earlier request for a sentence about the diagonal asked for something I could work out myself. What I actually lacked was the data.

**Second test: the copies at n = 1**

My sentence would have said: the first family loses promise 3 at 33, the second keeps all three by letting ρ = 1/n, and the third loses promise 2. At n = 1 that is false for the third. With one copy on each side, its form is x₁² + x₂² + (1/16)x₁x₂, which is exactly family 1, and promise 2 holds trivially. At n = 1 no family has lost anything.

The smallest case where the difference shows is n = 2. Put the copies of x in slots 1 and 2 and the copies of y in slots 3 and 4; family 3 couples slot 1 with 3 and slot 2 with 4. Then B(x₁, y₂) = 2 − 1 − 1 = 0, while B(x₁, y₁) = 1/16. Family 1 gives 1/16 in all four entries. So B(U, V) = 1/8 rather than n²B = 1/4, and the mean is 1/32 = 1/(16n), as line 170 says.

I'd want to do this calculation at teaching/rectangles.md:168, before reading line 170. A prompt like "try n = 2" would serve me better than a stated result. Line 176 notes that families 1 and 2 coincide at 32 but never says that families 1 and 3 coincide at n = 1.

I'd still want a summary afterwards, but one that tracks n: "At n = 1 the first and third coincide. From n = 2 the third loses promise 2. The first loses promise 3 at 33. The second keeps all three by changing its form." Without the n, my one-line version would have stated something false.
