# Who wrote the zero?

20 December 2026 · Proposed passage following [Which Ten? §13, p.56](which-ten.md#what-if-we-have-to-keep-47-fixed) · [Inputs](anonymous-inputs.md) · [First run](anonymous-first.txt) · [Two and three replies](anonymous-messages.txt)

## I have a zero in my book

On the twist by 118081 I asked one of the reviewers on p.52 to compare my departure with $X$ through 4. Zero meant the points agreed. One meant they differed. I have the answer and have lost the name. Either 47 or 233 could have written it, on any start. You may ask one of them for one more comparison. I shall give you the opening at 263 and the return at 1321. Keep the game's references fixed. Which instruction brought me back?

**Stay through 4.** If 47 wrote the zero, ask 233. If 233 wrote it, ask 47. Requesting the same comparison twice leaves both returns possible. You cannot name the reviewer to ask. Yet if each remembers whether they wrote, you can ask **whoever didn't write**. Have them send a single bit without signing it. Add the two bits and the two marks from the walk. You know the instruction. You still have no idea who wrote first.

**Now wait until inclusion through 8.** Start again with the zero in the book. Ask 47. This time you get a one. Who wrote the zero?

It had to be 233. At 47 the new comparison reproduces the old one. Through 4 we multiplied by 14. Inclusion doubles the representative. Through 8 multiply by 7. We get exactly the same point, ordinate and all. The two old reviews therefore differed. If the opening and return both read zero, I came back by $T$.

**Suppose 47 had answered zero.** You would like to ask 233. You can have the entire local reply there through 8 for free. Both possibilities give the identity coset. Here are all the accounts when the opening and return also read zero.

| Writer | Original offset | Instruction |
|---|---|---|
| 47 | 0 or 10 | $R$ |
| 47 | 6 or 12 | $T$ |
| 233 | 0 or 10 | $R$ |

Tell me that I came back by $T$ and I can tell you who missed their last opportunity. I had to get the comparison at 233 through 4. I asked 47 instead.

Tell me that I came back by $R$. Now uncover my original offset. It was zero. **Who could still have guaranteed the answer when we reached 8?** If 233 wrote first, 47 could finish the job. If 47 wrote first, neither could. We have my entry, my start, my entire journey and my solution. We still cannot tell which situation we were in.

## Let me ask 13 instead

Write $A,B$ for the original comparisons at 47 and 233 and $m$ for the entry whose writer we have forgotten. Retain the ordinates. As on pp.52–56,
$$
A=w_1,\qquad B=w_1+w_3,\qquad C=A+B=w_3,\qquad e=s+r+C.
$$
Here $s$ is the opening, $r$ the return mark, and $e=0,1$ for $R,T$ respectively. At 13 we can still read $C$ through 8. We can settle every return. Can we ever name the writer?

Fix **any** $m,s,r$. Choose the instruction and the writer yourself. Put $w_3=s+r+e$. If you chose 47, put $w_1=m$. If you chose 233, put $w_1=m+w_3$. Choose either $w_4$ and put $w_2=s+w_1+w_3+w_4$. Both starts work.

Give the person answering our question access even to the writer's name and the solution. Allow just one further bit to reach us. On this same $m,s,r$, the possible replies for $R$ and $T$ must be disjoint if we can always tell the instruction. Both sets are nonempty. **Each instruction takes up a whole answer.** Both writers remain possible with either answer, even after the solution.

**Allow three replies.** Through 8 consult 13 and, if necessary, 47. Report which comparisons would have supplied the entry.

| Reply | How to make it | Instruction bit |
|---|---|---|
| Both | $C=0$ | $s+r$ |
| 47 alone | $C=1$ and $m=A$ | $s+r+1$ |
| 233 alone | $C=1$ and $m\ne A$ | $s+r+1$ |

When the reply is “both”, the very same starting class could have been reviewed by either. No arithmetic observation of that class will tell us who wrote. Otherwise the reply gives the name. For each fixed $m,s,r$ all three rows occur. We need three answers to do both jobs as far as the arithmetic permits.

---

## What was the promise?

These are the rules for the two passages above. The walk has the fixed references on p.52. Either reviewer may be first on every start, and either return is always allowed. The second request is made before the walk. A public caller knows the entry and the level, and sees the name only when we explicitly restore it. There is no private copy of an unused earlier comparison. We keep the first entry unchanged. Any observable speaker, timing signal or silence counts as part of the reply. We count compatible histories and assign them no probabilities. We require the call before the next opening or the solution.

A successful request has to work on every compatible play. First give the caller the writer's name. In the last column withhold it. Start with 13 withdrawn.

| Through | 47 wrote | 233 wrote | Public request that works in both cases |
|---|---|---|---|
| 4 | Ask 233 | Ask 47 | None |
| 8 | None | Ask 47 | None |
| 16 | None | None | None |

The table holds separately for $m=0$ and $m=1$. To defeat a repeated reading of $A$, add label 6 ($P_2+P_3$) to the start and interchange $R,T$. To defeat a repeated $B$, use label 5. Each change preserves $s,r$. These rival starts also show why a second public request chosen from $m$ alone cannot guarantee the answer. Restoring 13 adds that request to every column through 4 and 8. Cover the two ordinates before comparing at 13 and that additional opportunity goes away.

On reaching 8, **if we are independently assured that the branch with its actual writer identified still admits a guarantee**, we can infer that 233 wrote, provided only 47 and 233 are available. A correct guess or a disclosed solution supplies no such assurance. Every four-mark card $m,A,s,r$ admits an account with 233 first. No such card by itself proves that we have missed the opportunity.

Disclosing the solution changes that. We learn $C=s+r+e$. With the fresh $A$ we recover $B=A+C$ even though the old comparison has disappeared locally at 233. If $m=A$ and $C=1$, 47 wrote and the named branch had lost its guarantee. If $m=A$ and $C=0$, we cannot settle that question even in retrospect. Under the original unrestricted rules the two histories can use the very same class and follow the same future instructions forever.

### What actually survives inclusion?

For a cyclic local group $G_p$ of order $n$, at level $h$ multiply the representative by $n/\gcd(n,h)$. This kills precisely $hG_p$. For $X$ with representative $Z$ through 4 and offset $w$ represented locally by $N$, the two inputs at level $h$ are
$$
(h/4)Z,\qquad (h/4)(Z+2N) \pmod {hG_p}.
$$
The [enumeration](../experiments/anonymous.py) finds a generator on the primed equation, checks all representatives of the parity of $L$ and all $N$, and retains the following possible points after multiplication. At 47 and 13 the two possible marks have the same abscissa. We use the ordinates when we compare the two points. Infinity has its own mark.

| Prime | Order | Multipliers at 4, 8, 16 | Through 4 | Through 8 | Through 16 |
|---|---:|---|---|---|---|
| 47 | 56 | 14, 7, 7 | $(42,\pm15)$ | $(42,\pm15)$ | $(39,0)$ |
| 233 | 244 | 61, 61, 61 | $O,(48,0)$ | $O$ | $O$ |
| 13 | 8 | 2, 1, 1 | $(3,\pm2)$ | $(3,\pm2)$ | $(4,0)$ |

At 233 doubling kills the difference already through 8. At the other two places the second doubling does it. The dates concern **inclusion**. Projection, finding a lift under projection, and recovering a parent from its full global image are different operations. The controls compute the comparison bits independently by enumerating doubles on Stein's original curve. The identification of the Selmer classes with these rows uses §§10–11.

## Can we arrange matters before we start?

Now change the rules. Give 47 a fresh comparison through 8. Keep 13 out of play. Announce a rule choosing a writer at each start. Keep all sixteen starts and either instruction. The reader sees $m,A,s,r$. A first trial lets the chooser inspect the entire start.

**Every successful rule leaves $B$ in the book.** If $A=B$, either writer does that. Suppose a rule chooses 47 at a start with $A\ne B$. Add label 6 to that start. The new $A$ is unchanged. The new $B$ equals $A$, so whoever is chosen there must write the same entry. Interchange the instructions. The opening and return marks agree. This defeats the rule. Conversely, if $m=B$ throughout, read $e=m+A+s+r$.

Thus exactly $2^8=256$ out of $2^{16}$ choices work. Choose either writer at the eight starts with agreement. At each other start 233 must write. A rule restricted to **either one of the two local comparisons alone** has to choose 233 everywhere. Both values of that comparison can occur on a disagreement. A chooser with access to both can send 47 on agreement and 233 on disagreement. This rule and “always send 233” give identical entries on every start. Their participants may have learned different things.

This distinguishes a guarantee for a named branch in the unrestricted game from a guarantee for a rule which restricts that branch. In the latter game, permission to send 47 is itself evidence that the comparisons agree. Anyone who knows the guarantee and sees 47 chosen can infer $C=0$.

### What if we store something else?

Allow any one bit $f(w)$ in the book. Keep its meaning fixed and known. For a first return the retained bit must be $C$ up to a choice of reversal for each value of the side information in the middle column. Indeed each such value admits both values of $C$. Either return is possible, so $r$ alone cannot resolve a collision. Two possible messages must separate the two values. This proves necessity without assuming linearity. Reversing back proves sufficiency.

| Other information available | Can choose the reversal from | Successful functions on the 16 starts |
|---|---|---:|
| Opening at first return | $s$ | 4 |
| Opening after arbitrary forgotten returns | Nothing | 2 |
| Fresh 47 and opening at first return | $A,s$ | 16 |
| Saved 47 and opening after arbitrary forgotten returns | $A$ | 4 |

After intervening returns only $w_2$ can change, so $A,B,C$ persist. From each original start either present opening is possible after a single forgotten return. This accounts for all lengths. With $A$ retained, the four lasting preparations are $C,1+C,B,1+B$. With no $A$, only $C,1+C$ last. The bit $s+C$ available at 1321 at the original departure suffices for the first return. It fails after a forgotten translation. Reading 1321 again at today's departure would supply another opportunity.

* **Change the start.** Announce one of the two groups of squares on p.55. This fixes $C$ and permits us to dispense with both reviewers. Anyone who heard the announcement can infer $C$.
* **Keep all starts.** Have 233 seal $B$ through 4 and 47 seal $A$ through 8. Neither sees the other's mark. Each alone still admits both values of $C$. The reader of both can recover $C$. Anyone later given $s,r,e$ can recover it too.
* **Change the references.** Simultaneous reversals preserve the sum. A private unreported reversal by just one reviewer breaks it. With the private message on p.54, 233 can write $C$ instead. This is a changed comparison. The result requiring $m=B$ assumes unaltered references.

## Replay

Run from the repository root. The four digits are the old entry, the new comparison, the opening and the return. By default ask 47 through 8. A zero at a place where the two local images have merged means that they compare equal there. It supplies no verdict on the earlier difference.

~~~sh
python3 -B experiments/anonymous.py
python3 -B experiments/anonymous.py --card 0100
python3 -B experiments/anonymous.py --card 0000
python3 -B experiments/anonymous.py --card 0000 --solution T
python3 -B experiments/anonymous.py --card 0000 --solution R
python3 -B experiments/anonymous.py --card 0100 --ask 13
python3 -B experiments/anonymous.py --messages
python3 -B -m unittest discover -s experiments -p test_anonymous.py -v
lake build Client.Anonymous
~~~

Try `--writer 47`, `--through 4 --ask 233` or `--cover` on a card. The [message check](anonymous-messages.txt) fixes each $m,s,r$ in turn. Its eight plays give $2^8$ binary reporting rules and $3^8$ ternary ones. Just two binary rules guarantee the return. Six ternary rules guarantee the return and the name on disagreement. These counts include permutations of the reply labels. The three-answer construction permits consulting both remaining places, while the earlier game grants one consultation.

In [`Dovetail.Anonymous`](../Dovetail/Anonymous.lean) use `spent` on a single record with opposite answers, or `all_writers` when either writer can have supplied either answer throughout. The [client](../clients/Client/Anonymous.lean) supplies the starts, proves the binary obstruction, checks the three replies and proves `owes` for every choice of writer. The finite-group calculations and the general descent remain inputs.
