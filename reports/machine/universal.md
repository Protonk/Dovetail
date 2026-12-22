# What would the missing bit say?

22 December 2026 · [Try the machine](README.md) · [Arithmetic obligations](arithmetic.md) · [The two dates](../../notes/finality.md)

Fix a way of releasing evidence. For input $i$ at time $t$ it writes an integer table $M(i,t)$. First ask whether our particular table rules out a positive first coordinate. Next ask whether **every input eventually gets such a table**. The first question is settled by finite integer arithmetic. Write the second as a single proposition about the producer.
$$
 H_M\quad\equiv\quad\forall i\ \exists t\quad
 \{v:M(i,t)v\le0,\ v_0>0\}=\varnothing .
$$
[Rocq proves](../../Dovetail/Elimination.v#L281) that $H_M$ is necessary and sufficient for an exclusion certificate to be available eventually on each input. The time may depend on the input. This applies to any tables of the specified finite widths. The checker cannot take $H_M$ as an argument.

For measurements that improve on true inputs, [the scale theorem](scale.md#a-precise-place-to-put-a-conjecture) gives a different formulation. It separates the assertion that every goal is true from a condition entirely on the other comparisons. Each input must eventually receive either a direct exclusion or a bound on scale at unit magnitude.

## What a conjecture can do

For a particular application give a proof that failure of the goal would supply a real vector in **each** released table. This binds the table to its input. To prove a vanishing, cover both signs of a nonzero reading. [The 389 client](../../clients/Machine.v#L105) supplies this translation from two explicit hypotheses. Merely offering the one-row table $m\le0$ would amount to asking for a proof of the desired vanishing in the translation.

A guess can order the search. For example try first the releases predicted to close an agreement. Interleave those attempts with the ordinary enumeration so no proposal is lost. For an effective producer, one sufficient schedule at stage $s$ runs each release through time $s$ with a budget of $s$ pairings per table, revisiting unfinished work. If each table is computed in finite time, every particular finite elimination eventually fits. For partial producers dovetail the production steps too. Record completion only on a checked answer. A search for an exclusion may continue forever, returning survivors along the way.

[Lean separates](../../Dovetail/Completeness.lean#L46) three issues for an arbitrary Boolean verifier. It reads just an input and a candidate. Suppose acceptance implies the goal and the schedule eventually offers every candidate. Then
$$
 \text{every search succeeds}
 \iff
 (\forall i,\ G(i))\ \land\
 (\forall i,\ G(i)\Rightarrow\exists c,\ V(i,c)=\mathrm{true}).
$$
The second conjunct is adequacy of the available certificate language for the goals. For tables, bind each candidate to a release by checking it against the producer's actual output. A hypothesis $H$ that proves both conjuncts gives a [conditional theorem](../../Dovetail/Completeness.lean#L58) about all searches. Replacing $H$ changes no local check. For local independence, the proof that rows apply to the input must also be free of $H$.

In the [paired version](../../Dovetail/Completeness.lean#L65), sound, accumulating reports eventually attain the true numbers. A certificate must protect an agreement against later changes. Taking the intended family to be **all rational elliptic curves** and the two numbers to be rank and complex analytic order would make the first conjunct weak BSD, with [both inequalities](../../notes/finality.md#return-to-clay). That interpretation needs the arithmetic streams and their proofs. Even granting the equality, one still owes the argument that these releases can certify every true case. No such result for the curves is claimed here.

## Can coverage vary with every actual answer fixed?

Yes. Let the true magnitude be zero on every input. Let $p(i,n)$ be any total decidable predicate. Send one row, with coefficient 1 if $p(i,n)$ holds and 0 otherwise. Both rows are true of the actual value. For coefficient 1 the weight $[1]$ excludes. For coefficient 0 the vector $[1]$ survives, which rules out every exclusion. Thus for the very same checker
$$
 H_M\quad\Longleftrightarrow\quad\forall i\ \exists n\ p(i,n).
$$
[The actual Rocq checker](../../clients/Machine.v#L136) proves this equivalence. For accumulating releases replace $p(i,n)$ by its disjunction up to $n$. The first positive row then persists and the existence condition is unchanged. [Lean's two producers](../../clients/Client/Completeness.lean) agree at **every input** through any prescribed tick $k$. One releases a positive row at $k+1$. The other never does.

Here is a consequence in ordinary computability theory over the standard natural numbers. Given a program and input, effectively write a producer whose predicate ignores $i$ and runs that program for at most $n$ steps on the given input, returning whether it has halted. Every release terminates, without an oracle. If the program halts, the same time works for all $i$. Otherwise every table admits the survivor forever. A total algorithm for the coverage bit on arbitrary such producers would therefore decide halting. Applied to program codes on their own input it would let us write a program that loops when predicted to halt and halts otherwise, a contradiction on its own code.

The checker equivalence is formalized. The program reduction above is a mathematical argument. It concerns **uniform decision over producers**. It gives no independence or undecidability result for BSD, a particular arithmetic producer, or provability in a specified formal theory. A single proposition may encode a great deal of mathematics.

## Even if everybody keeps receiving better measurements?

Try a stronger test. Give every input the same true reading zero and a certified enclosure $|x|\le1/(n+2)$ at tick $n$. Independently, release the true disjunction “$x=0$ or $|x|\ge1$” as soon as some $p(i,t)$ holds with $t\le n$. Keep it thereafter. For instance a separate integrality certificate could imply this disjunction.

On the nonzero branch the enclosure alone allows $(m,h)=(1,n+2)$. The disjunction alone allows $(1,1)$. Together they require $(n+2)m\le h\le m$, which is impossible for $m>0$. The two weights are both one. The gap row is justified only on the nonzero branch, exactly as on 389. The answers to all actual vanishing questions and the entire precision schedule are the same for every producer.

Rocq checks [retention](../../clients/Machine.v#L162), [both separate survivors](../../clients/Machine.v#L173) and [the very same equivalence with $\forall i\,\exists t\ p(i,t)$](../../clients/Machine.v#L195). Thus the preceding bounded simulation also works with unbounded precision and with neither piece capable of certifying a single zero alone.

## Where to look for a useful hypothesis

For $t=1,2,\ldots$ keep every row $t m\le h$ released so far. The true reading zero with $h=1$ satisfies them all. Every finite table admits $(m,h)=(1,t)$. No fixed real $h$ works forever at $m=1$. In particular, excluding a single rival that survives the entire infinite record need not produce a finite certificate.

One sufficient hypothesis is available in fixed finite dimension. Normalize $m=1$. Suppose the closed sets of survivors are nested and some finite release already bounds **all** their remaining coordinates. If no one vector fits forever, a finite release is empty. Indeed, otherwise choose a point from every subsequent set. The sequence is bounded, so it has a convergent subsequence. Every earlier closed set contains its limit. This compactness argument supplies no deadline. For the specific precision rows above, the [second pass](scale.md) needs a bound on just the scale.

The period comparison for 389 bounds $h$ at $m=1$. The exact fourth moment on Stein bounds $j$ there but leaves $h$ free to grow. **Which further measurement on that same equation could bound $h$ independently of the requested precision?** A bound alone would still need a contradiction. This is a concrete place to try an outside hypothesis without changing the reader.

## Dating both numbers

[RevisionCost](../../Dovetail/RevisionCost.v) gives a separate sufficient test for a proposed date. After Bob's first finite report, count $k$ units of improvement on either side of a transition. At common scale $D>0$ use a trial $0\le W\le D$, reserve $C\ge0$ and charge $e\ge0$. Require
$$
 2^k(W-e)\le W',\qquad C'\le 2^k(C-e).
$$
Then $2^k(W-C)\le W'-C'\le D$. Starting strictly above $D/2$ forces $k=0$ and preserves the strict inequality on every covered step. At equality we can wait arbitrarily long at $W=D/2,C=0$ with $D$ even and then jump once to $W=D$ at zero charge. [Controls](../../clients/Machine.v#L75) include this case and an underfunded edge.

Applying this finite check to a stream requires a proof that **every actual future transition** is covered. A list of previously observed transitions cannot by itself supply that proof. Having protected a pair, scan the accumulated record back to its first occurrence. Keep that date and the date of certification separately. Equality of the pair is another question.
