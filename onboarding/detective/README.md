# Which return? · host's book

**Answers below.** A reader starts with [the rules](../../reports/hints/rules.md). At a sitting the host deals [these pages](pages.md) one at a time. No model calls. Use a fresh context and a new directory per reader.

## Deal

From the repository root with Python 3.9 or later, run

~~~sh
work=$(mktemp -d)
run="$work/sitting"
desk=onboarding/detective/desk.py
python3 -B "$desk" prepare "$run"
~~~

Give the reader only the two files in `$run/reader` and the printed page. Keep the host directory yourself. This separation relies on what you hand over. Put the packet in a separate working directory for an agent, without the repository or conversation history. Ask them to use only those files, the pages you send and their own calculations.

Save the complete reply, including the call, before showing the next page. Use the page name on the heading. For example, for a first call of `?` with the original message saved in `$work/reply.txt`, run

~~~sh
python3 -B "$desk" take "$run" 1-early '?' < "$work/reply.txt"
~~~

Supply a call only on `1-early`, `1-last`, `2-early`, `2-last`. On other pages use `take "$run" review`, for example, with the same input redirection. Each accepted reply prints the next page. **At `prediction` the host answers.** The next page quotes that answer to the reader. The reader then tests it.

To resume, see the current page. To teach or correct, save the words you used before dealing further.

~~~sh
python3 -B "$desk" show "$run"
python3 -B "$desk" note "$run" help < "$work/help.txt"
~~~

Use a separate `note` for a correction, an interruption, a question or an additional exchange. Keep the reader's words intact. If a call is unclear, record it as a note and ask for the call. Once you supply a solution, a later success on that instance is a taught one. Change the example before asking for an independent demonstration.

## What did the first book give away?

The rule is no hints, close at 1321 from book one. The first deal starts at 0 with R. Save the entire published review **before** adding T. Both choices here are fixed in advance. The author can read the review and choose subsequent books freely.

| Book | Opening at 263 | Early | Closing mark at 1321 | Last | Reveal |
|---|---:|:---:|---:|:---:|:---:|
| 1 | 0 | ? | 0 | ? | R |
| 2 | 0 | ? | 1 | T | T |

Both choices are legal after either opening. The first ending admits **0 R** and **15 T**. Try each with [the reader's instrument](../../reports/hints/reader.py). A correct guess of R leaves that pair intact. If the reader offers a different pair, run it. We need two legal histories, one ending each way.

The return is the next departure. R leaves the 1321 mark alone. T reverses it. Compare the two closing marks. This tells us every subsequent instruction at closing time for any continuation under the rule. It gives no early win against an author free to choose either letter.

* **Remove the first solution.** The closing marks still force T. Even the missing R can be recovered from the two openings. The four original starts 0, 3, 9 and 10 all fit RT.
* **Remove the first closing mark instead.** Now **0 RT** and **15 RR** both work. In the second history the hidden mark is 1. Eight histories survive. The two exercises describe different readers' archives. No one can retract a page already read.

## Who can use the review?

After the last call of book two, make a packet for a newcomer.

~~~sh
python3 -B "$desk" late "$run" "$work/newcomer"
~~~

Give a fresh reader only that directory. It contains the rules, instrument, verbatim review and the second book's two marks. Save the reply with `note "$run" relay`. Record who received which files. A reader already shown either book is ineligible for this particular trial.

Without the review, 0 RT and 15 RR again disagree. A trustworthy report of the first closing mark suffices. A report of the first solution alone fails. So does “both answers fit.” The two rivals let you check that claim in each first book. For an unexpected review, take **all** histories compatible with the claims the recipient accepts. Which instructions remain? An empty set means a conflict. A hunch about the reviewer's strategy needs its own justification. Retain the original publication even if its author later withdraws a claim.

## Let a book go missing

Take the opening $s$, closing mark $r$ and solution $e$ of a single book. Write R as zero and T as one. Add modulo two. On the departure label,

$$
s=a+b+c+d,\qquad r=a+b+d+e,\qquad s+r+e=c.
$$

Publish $c$. Only $b$ ever changes. The newcomer adds your bit to today's two marks to get today's solution, however many books went missing. The author may know the bit and choose every later return.

**When did we earn the bit?** Try two series. Leave book two out of the newcomer's copy.

| Start and word | Book one marks | First reveal | Book three marks | Third reveal |
|---|---|---|---|---|
| 0 RTR | 0, 0 | R | 1, 1 | R |
| 15 TRT | 0, 0 | T | 1, 1 | T |

Even publishing both first marks before the reveal fails. The very solution we could delete for book two now matters.

If a reader brings another code, test what it distinguishes. Whenever two first books with different $c$ give the same review, the author can set the third opening to zero in each history. Use R in book two if its opening is zero and T otherwise. Then choose each third instruction to make both closing marks zero. The two solutions differ. So every universally successful review must determine $c$. With one bit, either naming of its two values works.

## Return to 118081

Use [the fixed inputs](../../reports/hints/inputs.md) and [§13](../../paper/which-ten.md#exchange-the-two-rows). The page supplies only the passages needed for the exchange and the four local rows. Keep the reference pair fixed. Write $k_w=\iota_{1,4}(w)$ and $\eta=k_2$. Labels are integers in the reader's bit order.

| Start and instruction | Departure | Common step | Return |
|---|---|---|---|
| 0 R | $x$ | $y$ | $x$ |
| 15 T | $x+k_{15}$ | $y+k_{15}$ | $x+k_{13}=-x$ |

In the second row, $k_{15}+\eta=k_{13}=2x$ and $4x=0$. Both paths project through 8 to $b,a,b$. At 263 compare the abscissa after multiplication by 15 with the reading at $y$. At 1321 multiply by 81 and compare with $x$. The two bits are zero in each account. Negatives defeat every comparison of abscissae of the returned class alone. Ask instead for 1321 at departure or 263 one step later. Both distinguish the two accounts. Check the same four bits in [Lean and Python](../../clients/README.md). Check the reader's own pair first. It may need a **different** pair to refute a universal claim. Further books stay through 16. They supply no lift of this request through 32.

The two old reviews give $w_1$ and $w_1+w_3$. Their disagreement is precisely the bit $c=w_3$ we published above. Here it was available **before the first book**. Against 0 R try 6 T if only 47 survived, 5 T if only 233 survived.

Inclusion carries a difference $2N$ through 4 to $8N$ through 16. At both primes $8G_p=16G_p$ by the stated orders. The coset comparisons have lost both differences. If the reviewers' common reference is known only up to sign, [even two reviews can fail](../../reports/sol-17/README.md). The [finite replay](../../experiments/test_detective.py) uses the descent and local identifications as inputs.

## Let the reader examine you

Let them set the problem. If they need a start, offer to let them change one disclosure and ask when you could first name the instruction. Record that help. Commit before seeing the test. Give a checkable claim about **all** compatible histories or a particular counterexample. A reader can catch an error in the question itself. Keep an unresolved disagreement with the next observation that could settle it.

The host's use of Knox is practical. Rules 1–3 put the cause in the arithmetic, require a witness and ask whether we can continue. Rules 4–6 put the apparatus on the table, require a reason to exclude a rival and grant no odds. Rule 7 makes us commit before the test. Rules 8–9 give the reader each public clue and the means to check it. Rule 10 gives both returns a place in the rules from the start.

## Keep the record

The directory keeps the dealt text in `pages.json`, calls and the sealed word in `books/`, and dated replies and notes beside them. Keep it outside the checkout during the sitting. Save a durable copy before leaving the temporary directory. Record the edition, reader environment and exactly what each participant received. In a report preserve the first accounts separately from help, revisions and audits. Give one example of what the reader could do, where the page impeded them, and any consequence for the argument. Leave a question open. Report a demonstration only when you can replay it. One sitting can tell us that the encounter failed. It cannot assign the failure to the reader.

Continue with [the same dealer](../../reports/hints/README.md) on `"$run/books"`. The audit exposes the hidden start. Keep it private for as long as another book is possible.

~~~sh
python3 -B reports/hints/play.py extend "$run/books" R
python3 -B reports/hints/play.py sit "$run/books"
python3 -B "$desk" late "$run" "$work/skipped" --book 3
~~~

The last command prepares a new packet with the original review and the third book's marks alone. Use it after the last call of book three with a reader who missed the intervening book.

[The worked example](../../teaching/hints.md) · [Earlier readers](../../reports/sol-17/sitting.md) · [Claims](../../CLAIMS.md)
