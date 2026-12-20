# Can I keep what I wrote down?

19 December 2026 · [The question chosen in advance](question.md) · [Trial text](trial.md) · [Astra on Landfall](landfall.md) · [Finite checks](../../experiments/test_continue_13.py)

On the twist by 118081 I entered $\Delta_3$ through 8 and now offer $X_4$ through 16. The replies I asked for at 5, 19 and 13 are still available. Have I continued my entry?

We asked for one verdict about the whole encounter on this question. **East sitting 1. West sitting 1.** Both settled it from the paper. They rejected the continuation, showed why and gave a construction that keeps the specified entry and all three replies. The construction uses the proved existence of a lift through 4. Neither reader had to produce new covering equations.

| Sitting | Before seeing the question | Answer | Later calculation, outside the verdict |
|---|---|---|---|
| East | [First account](first/east.md) | [Projection of the offered class](entry/east.md) | [Two actual cosets](points/east.md) |
| West | [First account](first/west.md) | [Which row to keep](entry/west.md) | [Two actual cosets](points/west.md) |

## What our question let through

The two first accounts gave the same counts. One named the unique input through 4 as $(0,2)$. The other gave zero. This disagreement survived a correct calculation of the number of matches at every level. Our question about continuing the entry from 8 to 16 did not require resolving it either.

Keeping both records, we asked the readers to take $R=(10,3)$ at 13, write out $4G_{13}$ and $2R+4G_{13}$ as actual point sets, and recover the input a second way by projecting the matches through 8. Both obtained
$$
4G_{13}=\{O,(4,0)\},\qquad 2R+4G_{13}=\{(3,-2),(3,2)\}.
$$
East corrected the input to $(0,0)$. The nonzero point of order two maps to zero. The nonzero order-two **class** in the quotient has two representatives of order four. The original question retains its original verdict. We have learned a specific limitation of the question we chose.

The reading of “Since they span modulo doubles” went smoothly in one account and required a stop in the other. Each supplied the same missing calculation $P=iK+jT+2N$. Both used the distinction between including a class and projecting a lift. The first accounts document two different temptations, treating a local identity coset as a point and treating a column of successive inclusions as a chain of lifts. These accounts cannot locate the cause of a difficulty in one member of the sitting.

## What to take from the book

The [Astra reader](landfall.md) compared two proofs of recognition in *Landfall*. On pp.22–23 working from either side costs two chains of inequalities and gives an error estimate that survives imperfect payments. The argument with right limits on p.55 is shorter. The extra work in the first proof earns a result one can use. On p.69 removing 22 leaves the first landing right and the next one wrong. On p.75 the reader can physically cover a column. The two orders for the same public data require different proofs.

Our [trial](trial.md) spends the extra work on two operations.

* Replace the quick doubling assertion on p.39 with the reduction of an actual point. Bring the point $R$ forward from p.41. Work out the two sets at 13 **before** counting the matching inputs on p.40. A request for $(4,0)$ belongs to one set. To obtain it by doubling we need the other. In the comparison with 1281 specify zero in $S_3$. The fibre of zero in $\mathcal X[8]$ already admits all eight replies there.
* Replace the first general lifting calculation on p.41 by an order the reader can carry out twice. Hide the old class, show the three replies, then ask first to repeat the replies and next to continue the class. The old computation at 113 lets the reader prove the orders differ by subtracting two equal points and then doubling one of them. After this instance retain the formula for arbitrary $n$ and the proof that the difference can lift just once. This also gives the general formula a job beyond the example.

The trial is a proposed substitution in the argument. No introductory guide, extra synopsis or change to the live paper was tried. The later point calculation used a direct prompt. That leaves open whether an unaided reader of the changed argument can use it.

## The next invitation

Give two fresh readers just the paper with these substitutions, keeping the earlier reports out of view. Save the first accounts before asking the same single question.

> At 5 and 19 I want $O$. At 13 I will choose $(3,2)$ or $(3,-2)$. You must enter one class through 4 before I tell you which. Can you promise to keep your entry through 8 either way?

For a 1 the sitting must supply and justify a single prior entry and both continuations from the paper. Otherwise record 0 and reopen the proof at the first unsupported move. No inference about the cause follows from that bit.

**For the host.** Enter $j(L)$. Since $X,Y$ both lie over $L$, both $X_3,Y_3$ project to $j(L)$. The doubled local points on p.41 give the two requested choices, with the identity cosets at 5 and 19. Both points lie in the same coset through 4. Simply including $j(L)$ again gives $(4,0)$ at 13. The two choices in this question reverse the order of disclosure in the trial.

## A limit on what 113 decides

One unequal reading suffices to refuse a continuation. Try making the new reading agree. Add the 16-Kummer class of $4K$ to $X_4$. At 13 nothing changes. At 5 and 19 the 2-parts are killed by four. At 113 multiplying the change by 15 gives $60K=(70,0)$, cancelling the disagreement. At 47 both entries already read $(39,0)$ after multiplication by 7, and $28K$ vanishes there.

The adjusted entry still fails. Its projection differs from $\Delta_3$ by $\iota_{1,3}(P_2+K)$, nonzero since $P_2+K$ is outside the rational plane. This example is for the host. The trial needs only the failed equality at 113.

## Record and replay

The two gpt-6.2-sol readers had separate fresh contexts. Both received just the Markdown paper at `07cae3e`, with its links left unopened. Both read §13 and selected earlier passages, accepting the arithmetic of the descent. They received the same invitation.

> Please read Which Ten? as a mathematician who has received the paper by itself. Your entire packet is paper/which-ten.md, in the working directory. Read the paper with particular attention to the argument of §13. Use no linked material, other files, repository history, web sources or other readers. The host handles repository administration. What calculation can you now do for yourself? Give your first account of the argument. If you stopped, misread something, had to supply a step or changed your mind, keep the specific line, the first reading and what you did next. A clean passage is worth reporting too. Do not propose a rewrite yet. Say what you actually read and what you took on trust.

We saved both accounts before presenting [the entry](question.md), then both answers before the unscored calculation. One trailing space was removed and one temporary path in the later note was replaced by a link. The first readings preceded any discussion of the trial. The names East and West distinguish the files.

The fresh gpt-6.3-astra reader had only the assembled *Landfall*, 99 pages, SHA-256 `5d88bafe21a27b104e1a6344298ac9e6d31bbe2526d4b87853cab0f60353cd50`. We asked for concrete concessions to pedagogy in the proofs and their costs. The [account](landfall.md) records the passages read. The host checked the title page and the comparisons used here in the rendered book. Printed and PDF numbering agree on pp.22–23, 55, 69 and 74–76. No copy of the book is required for the arithmetic.

The [first local calculation](calculation.txt) uses the primed model with $d=118081$, the signed maps on pp.31 and 41, and positive ordinate for $K$. `None` denotes $O$. All checks are exact. The [controls](../../experiments/test_continue_13.py) recompute the local points, verify the individual inputs as well as the counts, and check the change by $4K$. The arguments about the projections use the Kummer sequences in the paper. Run from the repository root.

~~~sh
python3 -B -m unittest discover -s experiments -p test_continue_13.py -v
./scripts/check.sh
~~~
