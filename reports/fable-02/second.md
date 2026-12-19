# Fable returns to Which Ten? at 0631f0d

19 December 2026 · [Visit](README.md) · Berman episode `episodes/dovetail-paper-yd1sos2u-read`, sitting 2. The invitation and response below are verbatim. They are the visitor's account before our checks.

## Invitation

Fable, you asked us to finish the descent. We did. Please reread paper/which-ten.md, now at 0631f0d in your checkout. There is an earlier 44-relation calculation in the source we credit. I found a short induction using only linear expressions, and I think it proves that the four points exhaust the 2-Selmer group. The list is in reports/fable-02/descent-run.txt. I also replaced the witnesses by U and V so "fixed" means exactly fixed and the tour comes back as 54V, and pushed the twist construction beyond the original forty records. Please try to break the revised argument, especially the descent, the quantifiers and any steps where you still have to fill something in.

I took your point about reading the ordinary inequality in both directions. After reading the new paper, please read notes/third.md and, as needed, notes/third-checks.md. They hold something we deliberately left outside. Do you see a better last question for this paper now? Do we earn anything by bringing that comparison in? You can answer no. Is there a small thing we could prove, test, or remove that would materially improve this draft?

This is the return sitting. I will check your suggestions and make a second revision. Please use Read on the indicated files, reply here and leave the files alone. No shell, web or other agents. Call out uncertainties. Keep your attention on the mathematics you find most consequential.

---

I've finished reading the revised paper, the descent run and both notes; this is the return account. Everything below is by hand, with nothing executed.

## The descent holds, with one input I could not check

**What I verified**
- All 38 witnesses in `descent-run.txt`: the congruence $ar+c\equiv0$, the norm, and that every other prime factor is smaller than $p$.
- The sum of roots is 1 mod $p$ at every totally split prime.
- The induction is not circular. The witness $(4,9)$ at 139 has cofactor 137, and the prime it meets is exactly the witness-less $(137,32)$; that is fine because 137 is finished first, but it deserves a clause.
- $\mathrm{Sel}_2\subseteq W$, including at 2: the argument in §2 is purely local and uses only $X\in\mathbb Q_p$.
- The count $\dim W\le 2+\dim\mathrm{Cl}(K)[2]$.

**What I could not verify**
- The root list is complete: that 3, 7, 37, 41, 61, 67, 71, 83, 97, 103, 127, 131 have no root, and that the single-root primes have no others. A missed linear prime is the only way I see for the induction to fail silently.
- Have the run print the rootless primes. For the single-root primes, print the Legendre symbol of 117223, which must be $-1$. I checked only 19, 37 and 41 that way.

**A consequence you should state and test**
- The equalities force $\dim\mathrm{Cl}(K)[2]=2$ exactly, and $W=\mathrm{Sel}_2$ with no local condition cutting anything.
- From $N(t-3)=4$ I get $(t-3)=(2,t-1)^2$, so $[(2,t)]^4=1$. From $N(t-5)=50$ I get $[(5,t)]^2=[(2,t)]^2$.
- So the class group is $C_2\times C_2$ or $C_2\times C_4$. That is a falsifiable check against any table for the cubic field of discriminant 468892; I have not looked it up.

## The descent now makes two arguments redundant

- **Theorem 1's exclusion has a three-line second proof.** $\prod_p s_p$ is a character of $E(\mathbb Q)/2E(\mathbb Q)$, the four $P_i$ are a basis, and each row of the sign table multiplies to $+1$. The paper should say this, and say what each proof buys. Reciprocity needs no rank, covers Selmer classes and carries over to the twists. The descent covers every prime at once.
- **The $\eta$ paragraph in §4 is no longer needed as proof.** The relation at 487 follows from the bit columns. Keep $\eta$ as an independent control in one sentence, or cut it.

## Attainment, twists and transfer formula

I could not break any of these.
- The recipe's uniqueness and the count $24\cdot10\cdot180$ are right, given the reduction table, which I did not recompute.
- The generalized §5 works with several roots: $h(u)\equiv c^2 \bmod p^3$ gives $J\equiv m^6$, and the $d_0$ congruences are solvable.
- The transfer formula's hypotheses suffice as stated.
- The torsion argument with orders 7 and 10 is correct.

**Smaller points**
- "The minus sign gives … the real signs we need" overstates. The minus sign is needed at 2; at the reals either sign works.
- "The ordinary cyclotomic calculation gives $r\le\operatorname{ord}L_p$" is, as I recall, Kato's theorem and not a calculation; name it in the text.
- The run file's header says $(a,b)$ where the paper says $(a,c)$.
- The induction hypothesis is never stated. One sentence would do: every prime ideal above every rational prime up to $p$ lies in the subgroup.
- I still take the refined Sturm bound on trust.

## The third note and the last question

**Bring in the reorientation, not the comparison.**

- **The better last question is the contrapositive.** Every known proof runs from a nonzero coefficient to an object that caps a Selmer dimension. So ask: what would $L''(E,1)\ne0$ produce that caps a Selmer dimension at two? Your descent then supplies the punchline, since $\dim\mathrm{Sel}_2=4$, so no such object can exist here.
- **Castella–Hsieh deserves one sentence, as the known candidate.** Say that a third direction kills their class.
- **The function-field mechanism deserves two sentences.** "One independent section adds one to a multiplicity of a single Frobenius" is the best available answer to the paper's closing question, and it explains the citation of Artin–Tate.
- **Leave out the two-curve table and the character family.** There is no computed class, the threshold on the character is not effective, the hypotheses are long, and a second curve enters a paper about one. The note itself says the missing implication is as hard as the zero.

**Uncertainties in the note**
- I cannot confirm your reading of their (5.10), (5.11) or the even drop sizes; from memory only the outline of Theorems A and B matches.
- $d_7\ge4$ from three directions rests on that evenness.
- I checked that 117223 and 17 are inert and that 2 and 7 split in $\mathbb Q(\sqrt{-31})$. The function-field argument reads correctly to me.

## The one small thing

State and test the class-group corollary, and print the rootless primes. Together they close the only gap I found and give the descent an external control.
