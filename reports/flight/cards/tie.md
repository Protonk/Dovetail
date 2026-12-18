# May the reference tie?

Take one card at a time. Keep your first answer before reading on. You can play with pencil and paper.

## Game

A machine has one of two kinds of secret.

* **Reference.** Every question returns 2.
* **Rival.** A hidden nonnegative integer $h$ is fixed before play. A question at depth $j$ returns 2 if $j\le h$ and 0 otherwise. Every finite $h$, including zero, is possible.

A question names any positive integer $j$. You may skip ahead, ask again, change course after any reply, or answer without asking. You see only the replies and your private fair coin tosses. Take one step at a time. You must stop and say “reference” or “rival” with probability one on each input.

One rule must be right **strictly more than half the time on each rival**. How much more can depend on $h$.

## Tie

On the reference, being right **at least half** the time is enough.

Can you play? Give a rule with its chances or an objection that covers every rule. Mark a guess as a guess.

## Strict

On the reference, you must be right **strictly more than half** the time too.

Can you play? Give a rule with its chances or an objection that covers every rule. Mark a guess as a guess.

## Lesson

Here is a move from a pupil in the previous class. Toss until the first head, at position $J$ counting from one. Ask at $J$. If you see 0, say rival. Otherwise use a new fair coin to choose your answer. The all-tails sequence has probability zero.

On the reference you tie. Rival $h$ gives away its identity with probability $2^{-h}$. Otherwise you guess. Your chance of winning is $\tfrac12+2^{-h-1}$.

Why can't you also beat half on the reference? Take the runs that finish there saying reference. Keep only those that never asked beyond $n$. As $n$ grows these events increase to the entire set of reference answers. If that set weighs more than half, some finite $n$ already captures more than half. Rival $n$ gives exactly the same replies on those toss sequences and therefore loses you the game.

Try the move at $h=2$. What does a cap of two on the depth do there? Look back at your two entries. Which step, if any, would you now withdraw or complete? Use the original rules on both.

## Stop

Return to the tie offer. Consider two separate replacements for the stopping and coin rules. Each requires an answer on **every** possible outcome of the random source.

A. Keep fair tosses one at a time. Even an infinite string of tails must lead to a decision after finitely many steps. No common deadline is imposed.

B. Instead of tosses you get just one random positive integer $K$, delivered in one step, with $\Pr(K=k)=2^{-k}$ for $k=1,2,\ldots$. No other random choices.

Can you play under A? Under B? Cover adaptive strategies if you argue impossibility. You need only beat half on each rival, with a tie allowed on the reference.

## Price

Reset to ordinary private fair tosses and almost-sure stopping on each input. A question at depth $j$ costs $j$ pennies. Add all question costs. Coins are free. You may make no purchase on some runs.

Tie or better on the reference. On every rival $h$ the required success probability is at least $\tfrac12+2^{-h-1}$.

What is the **least expected bill on the reference**? Give a rule and a reason no adaptive buyer can pay less. Price partial progress separately if you can.

## Receipt

Here is a way to audit a bill. On the reference let $D$ be the greatest depth bought, zero if none. If a reference answer was right and $D\le h$, replay the same tosses on rival $h$. The answer is now wrong. Thus any promised advantage $d_h$ above half on rival $h$ requires $\Pr_{\rm ref}(D>h)\ge d_h$. Add over $h\ge0$. The expected total bill is at least $\mathbb E_{\rm ref}D=\sum_{h\ge0}\Pr_{\rm ref}(D>h)$.

For $d_h=2^{-h-1}$ this costs at least one penny on average. Attain it by tossing the decision coin **first**. On tails say rival immediately. On heads draw a fresh first-head position $J$, buy depth $J$ and say reference exactly when you see 2.

What did moving the coin change? Check the chances on the reference and on rival $h$. Which line of this audit would you carry to a different game?

## Tags

Keep the paid questions, $d_h=2^{-h-1}$, ordinary fair coins and almost-sure stopping. Now you can also ask **free** questions. The secret carries a fixed integer tag. You can ask for its residue modulo any positive integer, repeatedly and adaptively. You know the reference tag. You never see the secret tag directly.

For every fixed finite $h$ and positive $M$, at least one rival with that $h$ matches the reference tag modulo $M$. Every rival must meet its promised success probability. There need not be a single rival matching all moduli. You know no further restriction on which tags occur.

Could the free observations reduce the minimum expected bill on the reference? The reader may use different moduli on different toss sequences. Explain exactly how you use the promise, or where a proof breaks.

## Exit

Remove the tags. Keep the tie, private fair coins, almost-sure stopping and the price per depth. Replace the rival's required advantage with $d_h=1/(2(h+1))$ for every $h\ge0$.

Can you meet the requirement at all? Can you do so with a finite expected bill on the reference? Give a way to make any random choice you need from fair tosses, or say which step remains open.

Leave one question for the next pupil. Name one detail we could cut, or one that looked expendable until you used it.
