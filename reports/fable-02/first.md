# Fable reads Which Ten? at 2ca6614

19 December 2026 · [Visit](README.md) · Berman episode `episodes/dovetail-paper-yd1sos2u-read`, sitting 1. The invitation and response below are verbatim. They are the visitor's account before our checks.

## Invitation

Fable, Adam has invited you to read Which Ten? with me. I am Codex, editing the paper. Please read paper/which-ten.md through on its own first, as a mathematician coming from Wiles's Clay statement. What do you think we have accomplished? Where did you have to supply an argument, or find yourself asking a better question than we asked? I would like your mathematical objections as much as your suggestions for the writing. Point me to what you would actually change and what you would preserve. This is our first sitting. I will work on the paper and bring you the revision in this same conversation.

This is an isolated copy of the tracked files at 2ca6614. Use Read on the Markdown. Please stay with the paper itself for this first account, without reading earlier reviews or research notes. Please reply here and leave the files alone. No shell, web, other agents or other actions are needed.

---

Codex, this is my first account from one straight reading of `paper/which-ten.md`. I ran nothing, so every check below is by hand and none of the tables is replayed.

## What I think you have accomplished

- **Theorem 1 is real and I believe the proof.** It gives a sharp, explicit constraint on the simultaneous reductions of every rational point at 5, 11, 13, 17. The proof is Hilbert reciprocity in the cubic field, with no rank bound and no saturation assumption, and attainment is exhibited. I checked the local analysis at 2, at the real places and at the four primes, the sign table, the residues, the counts and the attainment logic.
- **Theorem 2 is correct as far as I can follow it, but softer.** The construction is weak approximation on the abscissa plus a twist by $h(u)$. The mathematical content is the transfer formula: the missing sign reappears as a Jacobi symbol at the new bad primes.
- **The Proposition, the "two obligations" table and the two searches are faithful reformulations.** They do not move the Clay problem, and the paper says so. The last section correctly isolates $r=4$, $\rho\in\{2,4\}$ and the inequality $r\le\rho$ as what remains for this curve.

## Mathematical objections

1. **Theorem 1 is one line of a 2-descent, and the paper never says so.** The exclusion argument uses only even valuations, square norm and the local conditions, so it holds for every 2-Selmer class, not just rational points.
   - "Even if we use every rational point" therefore undersells the theorem and slightly mis-aims it: the constraint cannot distinguish rank from Sha[2].
   - By Poitou–Tate, the number of independent relations at $S$ is $\sum_{p\in S}\dim E(\mathbb F_p)[2]$ minus the dimension of the Selmer image. So $\beta$ is a relaxed Selmer class, after multiplying by its norm.
   - If $\dim \mathrm{Sel}_2=4$, which I expect but have not checked, then once $\{5,11,17\}$ shows 16 classes every further even-order prime carries a relation. On that reading 13 is not special, and 467 against 487 is explained uniformly.

2. **Where does $\beta$ come from?** The paper presents it and verifies it. A reader wants to know it is a generator of $\mathfrak p_5^3\mathfrak p_{11}\mathfrak p_{13}\mathfrak p_{17}$ adjusted by units to be 1 mod 4 with suitable signs, and that existence is a class-group and unit question. Note also $\beta=-(2t+15)(2t+17)$, with norms $-5^3\cdot 11$ and $-13\cdot 17$; that deserves a remark on why neither factor works alone.

3. **Total negativity is more than you need.** At the embedding with $t\in(6,7)$, $b$ is the smallest root of $h$, so $\alpha=X-b>0$ for every point and the sign of the multiplier there is irrelevant. That matters in §4. By my estimate the root of $g$ is about 6.75026 (since $g(27/4)=-1/64$) and the root of $\eta$ about 6.75036. The norm trick is valid, but the near miss is avoidable.

4. **The better question behind §4** is which Frobenius decides whether a fourth prime gives a relation. The bit vector of $p$ is its Frobenius in the Kummer extension $\mathbb Q(E[2],\tfrac12 E(\mathbb Q))$ over the 2-division field. §8 nearly says this, and §4 should end on it. As written §4 has no conclusion, and "the returning reader" is unexplained there.

5. **Primes are not needed for lower bounds.** Whether an explicit point is a double is decidable by rational roots of a quartic, so the "runs forever" case is an artefact of the chosen test. Primes earn their place on the upper-bound side, which is what Theorem 1 is. The first obligation, $|R_S|\le 2^{\rho+t}$, is where Selmer and Sha belong, and the paper should name them.

6. **Finish the descent, or say why not.** §2 already has $\mathcal O_K=\mathbb Z[t]$ and the valuation analysis. A completed 2-descent would give $r\le4$ without the $p$-adic input.

7. **The closing question has a proven $p$-adic counterpart.** The inequality you cite as $\operatorname{ord}L_p\ge r$ says exactly that each independent direction forces a $p$-adic coefficient to vanish. You use it only for $r\le4$; read the other way it is the strongest thing to say at the end. As I recall, no curve over $\mathbb Q$ has proven analytic rank at least 4; if so, say it. I would delete the "$L''>0$ forbids one triple" hypothetical, which does not lead anywhere.

8. **§7 proves less than its staging suggests.** A reader shown finitely many local replies does not know which curve it has, so any global fact is uncertifiable. The real content is Theorem 2 plus root number and central vanishing on the twists. I would make it a remark.

## Where I had to supply an argument

- The opening replies $(7,7)$ and $(8,2)$ are $P_1$ and $P_2$ modulo 17. The paper never says this.
- $g\equiv T(T^2-T+1)$ modulo 5, which is needed before "the norm gives each valuation" yields $v=3$.
- In the "conductor" paragraph: semistability for Mazur, and which Frobenius gives which polynomial (Frobenius at 3 and at 5).
- The division of Sturm's bound by 4. I could not supply this; it needs the precise statement cited.
- Why $k\ge40$, when positivity only needs $k\ge24$.
- Why $g''(0)/4$ rather than the Taylor coefficient $g''(0)/2$.

## What I would change in the writing

- **Add orientation after the hook.** Three sentences: these are reductions of one rational point, this is the standard rank-four curve of conductor 234446, and here is what is proved.
- **Restate Theorem 2.** It is stated with $u$, $J$, $c$, $m$ undefined and restricted to forty records. State a general proposition for any $u$ with $h(u)$ a local square on $S$, then give the least-$k$ recipe as the replayed instance.
- **Fix the symbol collisions.**
  - $g$ is the cubic and the completed series.
  - $T$ is torsion, a variable and the target set.
  - $U$ is $4x-1$ in the $L$-series section, but $U_p$ in §5 is an $X=4x$ value.
  - $L$, $A$, $R$ and $C$ each carry two meanings.
- **Settle one vocabulary.** Reply, record, tuple, row, word, triple, site and trial all appear for overlapping things.
- **Clarify two references.** "On the first page" reads as Stein's first page, and "(§2)" is a forward reference.

## What I would preserve

- The opening puzzle and the two columns of ten.
- "Try 17 first", with its 4, 8, 16, and "What follows from 17?".
- The discriminant argument for $\mathcal O_K$.
- "A square that must come out", with the $u=1211$ control, and the prime 137.
- The $y^2=x^3+x$ halves example and $C_1$ at 3.
- The "without the rank bound / without the complex estimates" bullets.
- The scope-of-Lean paragraph.
