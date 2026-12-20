**What it was like**

Absorbing, and often disorienting. Locally the pages hold up. Nearly every step can be checked by hand, and everything I checked held: the curve arithmetic (Q, the reductions at 17), the row sum 169110, polarization, −q tr T², the price bound, the four-gap identity and the midpoint chain. Globally, most of my effort went into working out what each computation was *for*. The prose is clipped. For example, teaching/third.md:48 says doubling is injective, then gives the reason in the next sentence without saying it is the reason. Chapters tend to end on questions about what comes next, not on remarks that close what was just shown.

**Where I wanted the author to stop**

1. **teaching/third.md:3, before the first formula.** *Help I'd want:* a preface like "These chapters test one ingredient of a rank manuscript, its eq. (3.5): points whose height Gram matrix is nearly the identity. We ask what finite computations can and can't certify about them." *Difficulty:* terms pile up without definitions: "reader", "labels", "proposed rank result" and "translated flags" (rounding.md:78), and "complex derivative" (third.md:116). The manuscript is first named at orthogonality.md:32, and "flag" is defined only at orthogonality.md:48. The manuscript's subject appears only in a URL slug (rectangles.md:180).

2. **teaching/third.md:57, "Fix any finite depth first."** *Help:* a closing remark before the height section begins: "For any finite set of primes, a suitable n fools them at every depth. The global reader is fooled only through depth n. The order of quantifiers is the point." *Difficulty:* this is the chapter's main idea, and it's the paragraph I understood least. It is tangled up with Kummer images, places, "projections to lower levels" and "other lifts", none of them explained, and the next line changes subject.

3. **teaching/third.md:69 and the figure.** *Help:* "Here 'doublings' are stages of the height calculation, not the n in 2ⁿP₄. The eight open cells are the k = n diagonal, where the test is exactly s² > 1." I'm inferring that three stages can't yet rule out s² = 1. *Difficulty:* the figure's subtitle says "Each step down doubles the offset" right above panels titled "After 3 doublings". I only sorted this out from `--stage 3`. The best summary of the chapter is the image's alt text, which someone reading the rendered page won't see.

4. **teaching/rounding.md:16.** *Help:* "These rows are R times the Gram–Schmidt vectors derived below. The open entry is 32/s, which is third.md's 1/(2ⁿs) at R = 64." *Difficulty:* the rows are used at line 16 but derived at line 49. "The third point" means Q₁ at line 3 and A₃ at line 37. "The third row we have already seen at scale 32" (line 84) appears nowhere in the packet. I rebuilt it from the scale-64 row.

5. **teaching/orthogonality.md:106 and :170.** *Help:* first, say what is being priced, what the "center" is, and how the "low-frequency" interval differs from the "thin" one. Then close with something like: "For small shifts the angles cost O(z⁴), so even three copies of one arrow pass. On the thin interval vcz² is fixed at ca, so the small-shift excuse disappears and any trace-preserving error strictly lowers the minimum." *Difficulty:* the algebra is self-contained, and I checked it, but the conclusion arrives as an aphorism: "The competitor can see that we repeated it." Also, "standard a > 0" (:36) is a nonstandard-analysis term, and nothing flags that until "standard part" at :68.

6. **teaching/rectangles.md:176.** *Help:* one sentence matching the three example families to the three numbered promises. *Difficulty:* each bullet states its own lesson, but pulling them together is left to a report outside the packet.

Smaller snags:
- third.md:40 refers to "the middle column" of a four-column table.
- I never learned why these six primes were chosen, or why there is a P₄ but no P₃.
- Q, B, z, s, n, k, d, C and η change meaning between chapters, and sometimes within one.

**A transition that earned my confidence**

rounding.md:132 into orthogonality.md:15–26. "We can now return three answers separately" is exactly the kind of closing remark I wanted. The next chapter then shows the 31 and 32 triples giving G₂₃ of opposite signs: "31 remains a useful witness." What I had taken for fussiness about rounding turned out to be the central example. Later, orthogonality.md:91 ("exactly the bills we tried at the start") resolves the chapter's opening puzzle.

**What I couldn't read**

- Nothing linked outside teaching/ is in the checkout. That covers five sibling chapters (vanishing, three-labels, reading, forget-an-angle, origins) and the experiment, Lean, client, report and script directories. I followed no web links. None of the commands could run, so every claim about the manuscript's pages and every interval figure is taken on trust.
- rectangles.md:3 opens by sending me back to forget-an-angle.md, which is missing. The text never mentions two of the three panels in turns.svg (the east and north steps); they seem to belong to that missing chapter.
- I read both SVGs as markup, not as rendered images. Decoding third.svg's cells reproduces the counts in its captions.
- A quick Python check of third.md's table of group orders needed approval in this session, so I haven't verified that table.

The checkout is unchanged.
