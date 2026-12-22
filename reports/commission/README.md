# Bring the slip

22 December 2026. [First question](before.md) · [First replay](first.txt) · [Read from any desk](../../paper/README.md#bring-the-slip)

A message can remove the only affordable witness while leaving both extremes untouched. The reader who owes a number can still use the midpoint. The reader who owes a possible history can have to refuse the job. The next truthful message can put the job back within reach.

## The four desks

Choose a history before opening the file. At each stop the reader knows the public rules and the contents of the receipts already delivered. Keep each answer. A new estimate may use any history still possible. Silence, timing and the order itself supply no further information. To run both orders use the same history satisfying A and B. A sender who can encode the answer in the order has changed the experiment.

The charge is worst absolute error against the live histories, with equality allowed. A fixed allowance is $c$ times the **original** span on that desk. No coins are spent. No expected loss, distribution on histories, BSD or GRH is used.

| Desk | Opening readings | Receipt A | Receipt B | Prices in units of the opening span, in order of no receipts, A, B, both |
|---|---|---|---|---|
| [Point](../../paper/which-ten.md#20-bring-me-the-point) | $0,1,2$ | Plus at 11 | Plus at 17 | $1/2,1,1/2,0$ |
| [Slope](../../paper/start-at-the-other-end.md#32-a-spare-ruler-in-the-drawer) | $12,13,14$ | Error setting a half from a half | Setting at most a half | $1/2,1,1/2,0$ |
| [Order](../../paper/how-deep.md#39-the-clerk-brings-back-my-slip) | $16,144,400$ | Exclude multiples of 3 | Exclude multiples of 5 | $2/3,1,1/3,0$ |
| [String](../../paper/lift-the-string.md#did-the-run-end-here) | Prefix 10, uncut excess $W=1/256$ | Letters 3 and 4 agree | Letter 3 is one | $15/16,255/256,15/256,15/4096$ |

The common range for acceptance, refusal, acceptance with A first and three acceptances with B first is **$15/16\le c<255/256$**. Take the largest of all the opening, B and joint prices and the smallest of the four A prices. At the left end the string just qualifies at the opening. At the right end it also qualifies after A. Keeping both cards open still leaves a free fifth letter.

1. On the fixed equation $y^2+xy=x^3-x^2-79x+289$ require $O$ at 5. Count minuses at 13 and 17 with the roots of [§1](../../paper/which-ten.md#1-one-sign-at-each-prime). The product law of Theorem 1 excludes odd counts after A. The three point combinations in the replay witness the full list of possible counts separately in every state. The three slips need not exhaust the rational points. Applying the sign law to the fixed equation is an arithmetic input.
2. At centre one the observed contrast is twice right minus twice left, $56r$ at radius $r$. The true slope is $14-2e$ when the same instrument adds $et^2$ at every site and $e$ is zero, a half or one. A known standard measured with that instrument supplies the receipts. An arbitrary new instrument on the standard would leave the original ambiguity.
3. [§14](../../paper/how-deep.md#14-keep-the-date) supplies the finite rules, $1\le I<8$, even $m>0$, $13\le m^2/I^2\le19$ and the opening exclusions 2 and 7. Order means $m^2$ in this game. All three original dates are eight. If the date is the target, the charge stays zero.
4. The author chooses the strip count as in [§11](../../paper/lift-the-string.md#11-send-me-a-word). One means that the roll reaches. The cut goes on the left. Keep the whole tail. In units $W/4096$ the next pieces weigh 3840, 240 and 15, with one unit left. A ties the first two together. B fixes the first. At the final stop the first free piece costs 15. Stopping at two free places would let the reader see only the ends of the remaining interval and overcharge by a factor $16/15$.

## What can the clerk afford?

Let $S$ be the readings of the surviving histories and let its two extremes $l,h$ be attained. To quote $x$ within $b$ of every reading, it is necessary and sufficient that $h-b\le x\le l+b$. To bring a slip, also require $x\in S$. For each candidate the exact charge is
$$
\max(h-x,x-l)=(h-l)/2+\left|x-(h+l)/2\right|.
$$
This uses no assumption that every intermediate value can be attained. A minimum over slips needs an attaining slip. The tables give witnesses. If a formerly affordable witness survives, the old allowance still pays. If the extremes stay fixed, refusal after disclosure is equivalent to losing every affordable witness. An empty file cannot supply a witness.

For a finite file of truthful exclusions, let $p(S)$ be today's price after delivering the subset $S$ of receipts. Filter histories before projecting to readings. The two copies of order 676 in drawers 6 and 7 react differently to 7. For the least peak over delivery orders use
$$
M(\varnothing)=p(\varnothing),\qquad
M(S)=\min_{a\in S}\max\{p(S),M(S\setminus\{a\})\}.
$$
Every order has a last receipt. Removing it proves the lower bound. Append it to a minimizing predecessor for the reverse inequality. Keep a predecessor and a witness at every stop. This visits $2^m$ subsets for $m$ named receipts. The [Rocq proof](../../Dovetail/Commission.v) splits at the first receipt instead and proves the funded permutation criterion for arbitrary history types. The finite implementation rejects repeated names and an inconsistent final file.

Giving the stranger all four receipts from scratch costs at least 468 at the opening. The order 5, 7, 2, 3 costs 468, 468, 420, 128, 0. Change it to 5, 3, 2, 7 and pay 468, 468, 644, 660, 0. Across all 24 orders the peaks 468, 500, 644, 660 occur 8, 6, 2, 8 times. The first appearance of the eventual answer and the first proof that no rival remains can be different visits.

## One less than what?

[Question](ratio-question.md) · [Replay](ratio.txt) · [Earlier diagonal and error bounds](../string-cuts/README.md)

Let a free block weigh $a$, and let the independent remaining totals lie between 0 and $u$, attaining both ends. Bringing a slip costs exactly $a$ if and only if $a\ge u$. For necessity even a bare number has to cover 0 and $a+u$. For sufficiency quote $a$ with tail zero. Flipping just this block changes any proposed history by $a$. The proof needs no intermediate tail values.

Write the opening reserve as $w=a+u=nu$ for $u>0$. The block price divided by $w$ is $(n-1)/n$ when $n\ge2$. The share formula itself holds even below the threshold. If $u=0$ the whole reserve goes at once. A run already known to be on the left supplies a known offset. A run required to stay together with its side still free supplies a choice. The distinction determines the price.

On the lantern, at each visit multiply $k$ by an announced positive multiple of four. Begin at $k=1$ on $(3,2)$. Use $3k$ pins and $k$ or $2k$ strips. Every vertical multiplier is even, including the first move. This preserves the old pins and the same height bounds, with string $8+1/k^2$. Thus $n$ is the product of the squares of the multipliers in the block. Taking four each time gives $16^d$ for $d$ visits. Twelve once gives $143/144$ for one cut. Four then twelve give $2303/2304$ for a tied block. The order desk already gives $2/3$ by a different calculation.

The replay checks 256 schedules with words, all contiguous blocks and exact extreme continuations. Decreasing cut sizes alone fail. For independent pieces of lengths 4, 3, 2 the nearest attainable totals to $9/2$ are 4 and 5. The price is 5.

## Whose ruler?

[Question after the exploratory search](turnpike-question.md) · [Reconstruction](turnpike.txt) · [Change the first step](first-step-question.md) · [Decoder replay](first-step.txt)

In [Lemke, Skiena and Smith, pp.597–598](https://dodona.be/exercises/1441444585/media/Lemke2003.pdf#page=2) the reader receives the multiset of pairwise distances with the endpoint labels missing. The [pinned excerpt](../../sources/README.md) covers only the opening two pages of the [2003 chapter](https://link.springer.com/book/10.1007/978-3-642-55566-4?page=2). [Bloom's counterexample](https://doi.org/10.1016/0097-3165(77)90013-9), also [printed by Masai and McShane on p.2](https://macbuse.github.io/MC0726.pdf#page=2), supplies the first control. Each of its fifteen distances occurs once. A bag of adjacent run lengths separates that pair. The other two examples come from a finite search for different charges, with no claim of minimality.

Mark the start, every change of envelope and the end of a nonempty finite word. A mark at $i$ lies after piece $i$, before piece $i+1$ if any. Adjacent differences give the runs. Measuring **every** pair includes blocks crossing changes. Forget the endpoint names and retain repetitions. There are three instruments.

* **One ruler.** Publish $U_0,\ldots,U_N$ with $U_N>0$ and $U_i\ge 2U_{i+1}$. Return $U_i-U_j$ for $i<j$. It belongs to $[U_{i+1},U_i)$, so it determines $i$ and then $j$. For different starts, the earlier drop is at least the later start while the later drop leaves at least $U_N$. At a common start the finishes are at least $U_N$ apart. The [proof](../../Dovetail/RunMarks.v) covers error $e$ per returned amount if $2e<U_N$. With reserves 4, 2, 1 a report of $3/2$ fits two pairs at equality. With 2, 1, 0 or 3, 2, 1 even exact drops can coincide. The sufficient condition need not hold on every successful table. With reserves 10, 6, 3, 1 all six drops differ.
* **A new unit at each start.** For $U_i=16^{-i}$ return $(U_i-U_j)/U_i=1-16^{-(j-i)}$. The duration gives the share and the share gives the duration by exact comparison with powers of sixteen. Thus the two bags are interchangeable. A translation fixes the left endpoint at zero. Reversal is still possible. To enumerate all realizations of a valid integer bag, find the number of marks from the triangular size, take the largest distance as the right end and try every subset of inner distances of the required size. Each interior mark occurs as a distance to zero. Keep precisely those lists reproducing the input with multiplicity. This finite procedure has no hidden oracle.
* **One exceptional step.** Still reset the unit. Multiply $k$ first by twelve and thereafter by four. The reduced denominator of a duration $d$ is $9\cdot16^d$ starting from zero, $16^d$ elsewhere. Select the multiples of three to recover every positive mark. From the first envelope the runs recover the word. If it was withheld, exchanging envelopes preserves all distance readings. This recovers a finite word only to the publicly announced end. The full-file check rejects corruptions such as a missing amount. It cannot establish the timetable. Paying twelve last instead of first and reflecting the marks preserves every reset reading under the correspondence $(i,j)\mapsto(N-j,N-i)$. The decoder accepts the reflected diary. An inventory sorted by envelope may expose the swap.

The third instrument distinguishes two reports of equal duration $d$ by $8/(9\cdot16^d)$. Hence its exact test has no fixed positive error margin as $d$ grows. The bound for the first instrument also depends on the last reserve. Both statements concern the resolution of an individual reading.

## Which pieces stayed together?

Start on the left. These two lists pass the same 36 reset readings under constant multiplier four.

~~~text
0  1  3  4   5  10  12  14  17
0  1  3  8  10  12  13  14  17
~~~

The entire distance bag permits four lists. Sorting the adjacent runs separately for the two envelopes leaves precisely the displayed two. Both have left runs $1,1,2,5$ and right runs $1,2,2,3$. The first separates pieces four and five. The second keeps them together. Asking whether the first two runs took three visits helps a search without deciding between these two. Asking whether the second left run lasted more than one visit settles it.

The target is a mark in visits. Against a known list the best marked centres are 10 and 8, with respective charges 10 and 9. A reader permitted to exhibit **some** compatible list and one of its marks can bring the second list with 8 against both for 9. A reader required to quote a mark on **every** compatible list needs 10. A reader owing only a number can quote $17/2$ at cost $17/2$. The two checks alone cannot certify the bill on the author's actual list. [The two bills](../../paper/how-deep.md#how-much-for-a-postmark) are checked by finite computation in Rocq. The count of surviving lists is an exhaustive Python replay.

## Turn over one factor

[Question](factors-question.md) · [First replay](factors.txt) · [The calculation on p.47](../../paper/how-deep.md#turn-over-one-factor) · [IMA preprint 453](https://conservancy.umn.edu/server/api/core/bitstreams/128a8e7d-c6e8-4042-a30e-dd4aa99aa955/content#page=3)

The scan called 453.pdf is Paul Lemke and Michael Werman's October 1988 preprint. The title is on PDF 1. Printed pp.2–3, PDF 3–4, give the autocorrelation product and the choice of reciprocal factors. Both scans used here matched the public files byte for byte. The [reading room](../../sources/README.md) records the editions and checksums. Only the polynomial identity is used. The following family came from factoring the two 17-visit files after finding them by enumeration.

For integers $a,b>0$ write $c=3a+b$. Begin at zero, start on the left and take either row of successive run lengths.

~~~text
a   b   a    a    c   b   2a   a+b
a   b   c   2a    b   a    a   a+b
~~~

Call the sum of $z^i$ over the resulting marks $P(z)$. Write
$$
G=1+z^a+z^c,\qquad H=(1+z^{a+b})(1+z^{5a+2b}).
$$
The first sum is $G(H-z^{4a+2b})$. The second is $G(H-z^{2a+b})$. The subtractions cancel three terms apiece in $GH$ and both products have only zero and one as coefficients. Replacing $z$ by $1/z$ in the second factor and multiplying by $z^{6a+3b}$ exchanges those factors. For every positive $d$, the coefficient of $z^d$ in $P(z)P(1/z)$ counts pairs a distance $d$ apart. Reversing just this factor leaves the product unchanged. In particular all 36 distances survive, counting repetitions.

The pooled run lengths always agree. Remove $a,a,c$ from both left inventories. The remaining entries are $2a$ and $b$. They coincide exactly for $b=2a$, and then the right inventories agree too. At duration $T=9a+4b$ the first row has a gap around $T/2$ from $c$ to $2c$. The latter mark charges $6a+2b$ and its rival charges $6a+3b$. The second gap runs from $4a+2b$ to $2c$. Now the earlier mark charges $5a+2b$. Every other mark is farther from the middle. With $b=2a$ the two charges differ by $a$ even after giving out both inventories. This gives arbitrarily large absolute differences by scaling. In units of the duration the difference stays $1/17$ on that ray.

[Rocq](../../Dovetail/RunMarks.v) matches each occurrence by an explicit permutation, cancels the common runs and checks both optimal costs. [Lean](../../clients/Client/OrderSlip.lean) independently multiplies out the factors with $x=z^a$ and $y=z^b$. The proof of the coefficient interpretation above is on paper. The example concerns the indicator of the boundary positions. A one in this polynomial marks a boundary. It says nothing by itself about which envelope received that cut.

## Replay

~~~sh
python3 -B experiments/commission.py
python3 -B experiments/run_share.py
python3 -B experiments/run_distances.py
python3 -B experiments/run_distances.py --first-step
python3 -B experiments/run_distances.py --factors
python3 -B -m unittest discover -s experiments -p 'test_commission.py'
python3 -B experiments/printed.py
./scripts/check.sh
~~~

The [tests](../../experiments/test_commission.py) compare all five files byte for byte. They repeat the two searches for nine marks, try all 1,023 positive words of length through ten with the first side fixed, check both 17-visit mesh histories and exercise the counterexamples. The frozen questions distinguish known answers and exploratory hits from first combined runs. No fresh reader saw this sitting.

[Lean](../../Dovetail/Commission.lean) checks the interval, the cost of a block and the effect of removing eligible readings. [The joint proof](../../clients/Client/FourSlips.lean) uses the actual feasibility predicates in each of the four clients. The printed symbol $\mathcal{R}(c)$ expands to the local predicate selected by the manuscript. The string client proves the result for every normalized terminal set with both endpoints and no values outside them. In particular the apparent interval enclosing the tail need not be filled. The [print checker](../../experiments/printed.py) compares 46 displayed propositions with the assigned theorem types. Its [controls](../../experiments/test_printed.py) change individual statements and require a type mismatch.

[Rocq](../../Dovetail/StringCuts.v) treats the infinite cut values in the real numbers. [The connection guide](../../Dovetail/Connections.md) links the printed claims to their proofs. The two kernels check their own statements. The attribution of slips to a curve or an instrument, the interpretation of the receipt text and the match between those statements remain reviewable inputs. Controlling the numerical tail still leaves the date of a last one open.
