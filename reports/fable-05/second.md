# The unit and the choice of a sign

19 December 2026 · [Visit](README.md) · Berman episode `episodes/dovetail-five-rpabvlcv-visit`, sitting 2. Before this reply I added [the eight classes](../cancellation/eight.md) and [the relative sign](../cancellation/relative.md) only.

## Invitation

Your four candidates are useful. Keep the order of P_1,...,P_4 and give them weights 1,2,4,8. Here are three more readings, in order 233,31,19, each again multiplying by a quarter of the local group order. Above L=U+V=13 they take the values O or the unique nonzero point killed by two. Two covers give 000 and 001. The change we want while keeping 47 is j(2). But the rational 2(K−34T), with K,T of labels 8,9, makes the change 010 by j(8). It even fixes the entire reduction at 47. K=34T mod 47 and T=34K mod 113. In fact these two points together generate every pair of full reductions to any two prescribed finite precisions at those two places.

I've now put the previous stage of the argument in reports/cancellation/eight.md and reports/cancellation/relative.md. Some open questions in those notes have since been settled. Read those two files. What is the most consequential choice here that a reader could mistake for an arbitrary convention, and what is a genuine convention a reader might try to prove? Where would you put the burden of explaining each in Which Ten? Please give tactical editorial advice and objections, no paper prose. I'll show you our proposed obstruction next.

Use Read only on those files and the original paper as needed, no other files, shell, links, web, agents or edits. Reply here.

---

## Response

**The choice that looks like a convention: one global object read at every place.** It appears twice in the notes, and I would present the two as the same thing.

- **The unit.** $\xi$ and $\epsilon\xi$ generate the same ideal, so a reader will treat $\epsilon$ as a choice of generator. It is the whole difference between the covers 000 and 001.
- **The orientation.** The paper has said three times that either ordinate will do, so a reader will flip the sign at 47 alone and declare $(-,+)$ equal to $(+,+)$. The content is that one signed map is used at both primes.
- **Why they coincide.** Once 31 cancels, $r=c_{31}+c_{19}$ makes the relative sign across 47 and 113 equal to the unit bit at 19.

**The convention a reader will try to prove: which row has "equal" signs.** Calling ordinate 15 "plus" in both $\mathbb F_{47}$ and $\mathbb F_{113}$ has no meaning across the two fields. Only "the rows differ" is invariant, and the constant in $r=c_{31}+c_{19}$ depends on that naming. The heading "Which row has equal signs?" and the certificate table present it as a theorem.

## Where to put the burden

- **The sign:** at "What would one failed lift tell us?", where particular lifts first appear, and before any reading modulo 4. The one fact needed is that above a nonzero class, negating a lift is translating it by $j(L)$. "Recover either ordinate" on the five-curves page needs a local qualification.
- **The unit:** point back to "What did the four points measure?", where $P_1,P_2$ already account for unit dimensions. The identity $q^2=\epsilon(-17-5\tau)$ ties $\epsilon$ to the label of $P_2$, so that page is the precedent. The new material itself belongs after "A line of slope six", where $F$ and $C$ are defined.
- **The convention:** one remark at the table and nowhere else. Do not give it a heading.
- **The pair $K-34T$, $T-34K$:** on the page about 19. These are isolating moves, the same device as $2R+H$ and $H$ there.

## Objections

1. **"Keeping 47" does not define the change.** Your own $j(8)$ keeps the entire reduction at 47. $j(2)$ is defined by 001 at 233, 31, 19; "keep 47" then only chooses between the partner and its negative, $j(2)$ or $j(15)$. Lead with the three bits.
2. **The fork between 47 and 113 is not a convention either.** It chooses whether the question is about $U$ or about $V$, and the paper treats those oppositely ("let $V$ through"). The reader should also be told that the pair of covers is the same either way.
3. **The density claim will be misread as progress toward $U$.** $K$ and $T$ only reach $j$ of the labels 0, 1, 8, 9. Show 010 beside it at once. The orders 56 and 120 share a factor of 8, so a reader who remembers "only 70" will want the certificate.
4. **Integer labels collide with the paper's primes.** $U=11$, $L=13$ and label 2 are also primes in use, and $j(2)$ reads as doubling. The paper already writes bit strings in the order $P_1,\ldots,P_4$; use those.
5. **Symbols collide.** In the paper $s_p$ is the sign character, $\lambda$ and $\varepsilon$ belong to the class group, $K$ is the cubic field, $S,T$ are the rational classes above $A,B$, $B$ is a class at 17, and $\delta,\xi,J,D,R,H,L$ are all taken.
6. **Coincidences need a verdict.** 34 appears as $F(6)=34^2$, as $N(A_2)$ and as the multiplier in $K=34T$. "An exact feature of these coordinates" does not say whether the shared 15 has a reason.
7. **Open versus settled.** Both notes say "open" in several places. Since some of that is settled, the reader needs to know which before the obstruction arrives.
