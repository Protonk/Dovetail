# The choice of a quadric

19 December 2026 · [Visit](README.md) · Berman episode `episodes/dovetail-five-rpabvlcv-visit`, sitting 3. I added [the proof and controls](../keep47/README.md) after the two earlier replies. The visitor saw the four Markdown files in that directory. The proposal about rulings was a conjectural identification at this sitting.

## Invitation

I agree especially about who has the right to change just one sign and about fixing the target before choosing a partner. I intend to keep the rational move in front as a problem, then distinguish all four candidates. A new table of six smooth residues lets me check 000,001 without a long slope enumeration. I plan to keep this together as a new §11.

Here is the obstruction and the other side of the argument. I've added reports/keep47/{README,pairing,controls,permission}.md. Adam suspects that it is choices all the way up. One line can be switched and the class can really change. When the difference between two choices can still be lifted after neither choice can, what exactly has survived?

Please try hard to find the weakest logical passage or a hidden dependence on a choice, especially between the two quadrics and the claim about 19. Which part must be proved on the page to earn the conclusion, and which belongs in working notes? Please give your diagnosis and tactical advice, without writing the paper. You'll see my edit after this.

Use Read on those four files and the three already supplied only, no shell, links, web, agents or edits. Reply here.

---

## Response

**Diagnosis.** I found no break in the obstruction itself. The weak passages are in what links the two tangent planes to the claim about 19, and the main hidden choice is the member of the pencil. I could not check Fisher's Lemma 5.1, the 2-adic unit test, or the residues from the files I was allowed.

## The hidden choice: the member of the pencil

- **The determinant cannot certify the member.** $F(6)=F(-5)=34^2$, so $\det=34^2d$ for both, and they give opposite signs. The page must define the second matrix by the rule $(t+2)u_3-u_2$ at $t=6$ and let the reader check that; the determinant only caught the earlier slip.
- **The member is a class.** A member is usable only when $F(t)$ is a rational square, which means the line of slope $t$ through $(1,-15)$ meets $E$ in rational points. I worked the three members in `controls.md` by hand:

| $t$ | Abscissas on the line | $s_{19}$ on the original curve | Product in `controls.md` |
|---:|---|:---:|:---:|
| 6 | 4, 38; the first is $(4,3)$ of §10 | $-$ (checked at 4) | $-$ |
| $-5$ | $-7$, 27; the first is $P_4$ | $+$ | $+$ |
| 3 | 5, 7 | $-$ | $-$ |

- **So the test at member $t$ appears to return the old sign at 19 of the point on that line.** The alarming control at $-5$ is then a prediction: $P_4$ has label 8, which is rational on the twist. Three agreements are evidence, not proof.

## The weakest passage: lines and matchings

`controls.md` identifies the two line choices with $\{\bar U,\bar V\}$ by using the rank result, and the README then speaks of "which matching we examined". The proof never examined a matching: no map from lines to matchings is constructed.

I believe one exists. A line is a ruling, a ruling of $Q_t$ is a point of $C$ above $t$, and the divisor is then §10's $(Q)-(O)$ one level up. If you prove that, the class is $U$ or $V$ before any rank count, and the computed number really is the pairing of the two covers. If you do not, say plainly that "the two normalized classes pair to $1/2$" is a restatement of $R_d=\langle8,9\rangle$, with no second obstruction behind it.

## The claim about 19

It is sound and forced. 19 was chosen as the one row killing $8,9,L$, and $B_2(\cdot,L)$ must kill the same three. By contrast, "233 decides whether it keeps 47" is a tautology: masks 5 and 1 agree on the rational plane. The page should say 19 is intrinsic and 233 and 31 are coordinates.

## What has survived

Only the label. $j(u)$ lifts through $2^n$ exactly when $u$ lifts through $2^{n-1}$, so the extra stage is the already-known fact that all sixteen lift through 4. In $(\mathbb Z/4)^2$, two elements of order four differ by an element of order two, which is a double. Its half lies above $U$ or $V$, not above $L$. The table mixes items starting in $S_1$ and $S_2$; a reader will take row three as a fact about the endpoints.

## On the page

1. **Local solubility of the cover at every place.** Without it $z$ is not in the Tate–Shafarevich group. Smoothness gives it at good primes, so certificates at 2, 117223 and $d$ would make the page independent of the admissible-class machinery.
2. **The anti-invariant divisor and Fisher's formula.** State that the lemma is being applied to a class of order four.
3. **The even-valuation argument**, the certificate at $d$, and the two residues. Give a square root for 26979 and for 7 times 90762, as the paper does with 10995.
4. **A second local point at $d$.** Constancy there is where the local hypothesis is used, and `controls.md` never varies the point.
5. **Why the difference label is 2 or 15.** Either the six residues or $q^2=\epsilon J$, if you prove that multiplying by a slope class translates by its label.
6. **The member table above**, in place of the scale control.

## In the notes

The alternative tangent points, the factor 7, the $t-2$ slip, the search order, the formal-group proof of density, and the second twist, apart from one sentence as a positive control.

## Two objections

- The rank result needs neither the name of the class nor the fact that the cover lies above $L$. The exclusion of both matchings needs both. Keep those two conclusions visibly separate.
- Density at 47 and 113 should sit next to the order-three image at 19: the same two points do everything at the first pair of places and almost nothing at the third.
