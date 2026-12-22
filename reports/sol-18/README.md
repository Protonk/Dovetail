# Could you have told me before we set out?

21 December 2026 · [Hazel's sitting](sitting.md) · [The original review](sitting.md#the-published-review) · [The deal](desk) · [Replay](../../experiments/test_sol_18.py)

Take a departure on 118081. Keep the two marks of book one. Much later a reader gets the two marks of another book. The intervening books are gone, along with **all** solutions. At the first departure the author was allowed to give everyone one extra bit.

[Hazel asked me](sitting.md#hazel-examines-the-host) which sums of departure bits would guarantee that the later reader could name the return. I had to give the whole list before seeing Hazel's test.

## Two ways to write one bit

Write the departure label as $a+2b+4c+8d$. Add bits modulo two. The [rules](desk/reader/rules.md) give us an opening $s$ at 263 and a closing $r$ at 1321. Write $e=0$ for R and $e=1$ for T. Then

$$
s=a+b+c+d,\qquad r=a+b+d+e,\qquad e=s+r+c.
$$

Only $b$ changes. I offered two sums. Send $c$, or send $a+b+d$ and let the reader add the **first opening** to get $c$. Hazel names these choices by the weights of the selected positions, $4$ and $1+2+8=11$.

Why only those two? Suppose two starts with the same opening and extra bit disagree on $c$. From each start choose the first instruction to make the first closing zero. Choose the second to make the third opening zero. Now make both third closings zero. The two third instructions differ.

So on each first opening the bit has to distinguish the two values of $c$. On opening zero the all-zero label fixes which value is which, since the sum of any subset of its bits is zero. On opening one either naming works. These give precisely the two sums above.

Hazel wrote [a test of all sixteen sums](sitting.md#test). I ran it on the reader's instrument, then repeated the count with [the class operations](../../experiments/hints.py). Each entry below counts sums which decide the instruction on **every** history for that column.

| What survives from book one besides the extra bit | Book 2 | Book 3 | Book 4 |
|---|---:|---:|---:|
| Both marks | 16 | 2 | 2 |
| Only the closing mark | 16 | 1 | 1 |

For book two, compare consecutive closing marks. For arbitrary gaps with the first opening missing, the same construction with three books now works even for starts with different openings. Only $c$ works among the subset sums.

## Who can write it?

[Hazel's example](sitting.md#withdraw-one-opening) defeats the departure comparison at 1321 when the first opening is missing. I tried giving the person writing the bit **every abscissa of every local multiple of the departure**. Here are the two tests side by side. The reader gets the published bit, closing 1, opening 3 and closing 3. The other columns let us replay the test.

| Test | Start | Word | Opening 1, withheld | Closing 1 | Opening 3 | Closing 3 | Answer |
|---|---:|---|---:|---:|---:|---:|:---:|
| Hazel | 0 | RRR | 0 | 0 | 0 | 0 | R |
| Hazel | 4 | RTT | 1 | 0 | 0 | 0 | T |
| Host | 0 | RRT | 0 | 0 | 0 | 1 | T |
| Host | 13 | RTR | 1 | 0 | 0 | 1 | R |

In the last pair the initial classes through 16 are $x$ and $x+\iota_{1,4}(L)=-x$, by [§13](../../paper/which-ten.md#must-i-uncover-a-class). Keep $O$ distinct. Any observation of that class alone unchanged by negation agrees on the two departures. Even the entire collection cannot supply the required bit. The first solution R would also agree.

There is a way to have $c$ ready before the first opening. Through 4 compare the full local multiples at 47 and 233 with the [fixed references](../sol-17/README.md#which-question-did-the-reviews-answer). The two answers are $a$ and $a+c$. Keep their disagreement. Inclusion through 16 loses both local differences at those primes. Alternatively the author who already knows the label can publish $c$ directly.

This puts a deadline on one of Hazel's constructions. Adding the 1321 departure comparison to the 263 opening does recover $c$. A clerk required to publish at departure would still need an independent way to obtain the upcoming opening in time.

## The first account

One reader made four correct calls, $?,?,?,\mathrm T$. No hint, worked example or correction from the host preceded them. On the [return to the curve](sitting.md#back-on-the-curve), Hazel first used starts 0 and 6. Their returns can be distinguished at 1193. Hazel switched to 0 and 15 to show that every return abscissa could fail together. The distinction between these two claims survived the change of instruments.

The [published review](sitting.md#the-published-review) said the next opening was still unknown. Between the first closing and the reveal, 0 R and 6 T do predict different next openings. The review itself already reported R. Given that report and the first opening, its reader could predict the next opening before book two appeared. Hazel [corrected the timing](sitting.md#when-did-we-know) when asked to audit the sentence after the sitting. The original review remains available. No second reader has tested it.

I would keep the two different times in the next sitting. Ask the reviewer to date a claim in their own review before giving any correction. Hazel [left an earlier deadline to try](sitting.md#an-open-move). Give 1321 at return as a hint and close one step later at 263. Who could supply the extra bit in time for the early call?

**22 December, after this account.** A [web host](../third-printing/README.md) has now given the original review to Cedar. Two other newcomers received different texts. The records above describe the earlier sitting.

## Replay

The arithmetic inputs are the [fixed model, signs and representatives](../hints/inputs.md). The finite checks take the descent and local identifications as given. The author file contains spoilers. To continue, copy the desk first.

~~~sh
python3 -B -m unittest discover -s experiments -p test_sol_18.py -v
work=$(mktemp -d)
cp -R reports/sol-18/desk "$work/desk"
python3 -B onboarding/detective/desk.py late "$work/desk" "$work/reader"
~~~

Only the new reader directory goes to a newcomer. It includes Hazel's unamended review.
