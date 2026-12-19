# What did the two witnesses prove?

18 December 2026 · [Deal the cards](../flight/README.md#sol-and-the-three-later-reports) · [Questions](questions.md) · [Return prompts](return/checks.md) · [Proof and limits](../../notes/witnesses.md)

**Both readers knew which question to ask. Neither first answer showed a way to get a yes on a zero.** Both turned “both magnitudes reached $16K$” into two exact equalities. Given the total, this is correct. It skips the moment when just one lower bound arrives. Asking about that moment led us to reread an inequality in our proof.

## What they did unaided

The [invitation](raw/log.md) supplied ten cards, one at a time. The [opening reviewer](first/marks.csv) read only Tuesday's two sheets. Both readers signed $a\ge b$ immediately and withheld the final date. Both later separated Tuesday's last change from Friday's justification. On the alternate ending they knew as early as Thursday that the final numbers would disagree.

* Both recovered the earlier square by taking the cross term from the last square. Both caught the exception for two reports. When the later magnitudes are $u,4u$ with $u>0$, a nonzero alternative requires $5\mid u$. The [card](full/01.md#later) asked for a general test without mentioning divisibility. This was already in [our proof](../../notes/unsigned.md).
* Both knew where the coefficient five first entered. At **Paths** both explicitly declined to carry the old integer zero over to Bob. At **Heights** both used the complete lists of descendants. The primes need only fix or reflect the classes modulo 125. No correction on either step seems called for.
* Sol II noticed on [Every](raw/02/every.md) that a proof of the *one opposite inequality* $a\le b$ at Tuesday's contact would suffice. This is worth keeping alongside the opening request for two separate bounds.

## What slowed the reading

The readers reported no interruption. These are interpretive choices they identified before seeing the notes. Neither needed a hint to finish.

Reader | Phrase | Change to the cards
---|---|---
[Sol I](return/01-before.md) | “weakest additional observation” could mean the information in the answer or the work needed to get it | Ask for a yes/no question, a measurement and a stopping condition separately.
[Sol II](return/02-before.md) | “total of these two magnitudes” could suggest access to both readings | State that the clerk sees only $A+B$.
[Sol II](return/02-before.md) | “two continuations” could require two actual curves | Thursday asks for invented histories under the worker guarantees.

Both had already used the intended aggregate and distinguished invented histories. The answers of [Sol I](raw/01/balance.md) and [Sol II](raw/02/balance.md) used the two witnesses together. We split their arrival dates. On the [trial wording](return/revision.md) both readers worked out what one witness buys. Sol I asked us to narrow “possible on Stein” to what the bounds alone leave open. [Balance](../../onboarding/unsigned.md#balance) now does so. These were informed rereadings. We have yet to try the new wording cold.

## What they brought back

* **Sol I** first reconstructed the paths from a complete transform. That gives the observer a great deal. After seeing the common-height argument, the reader found a smooth Gaussian change which defeats our earlier decay objection and a test which catches it using observations at one height. Our [check and extension](../../notes/witnesses.md#what-if-we-sample-the-density-itself) correct the coefficient at zero from $-7/16$ to $-5/8$ without changing the verdict, then let the change depend on the finite list of heights the examiner chose.
* **Sol II** split the lower bounds into weak signs of $x$ and identified a boundary report which proves just one sign if a closed error interval is all we know. The positive control rules out equality. The small negative contrast on Stein certifies neither sign. The proof behind the error has a further consequence.

We gave **both** readers Sol II's boundary case and specifically asked about the derivation. Sol I used strictness of the logarithm estimate. Sol II also found strictness in the very first omitted multiplier. Both arguments work. At that boundary the actual estimate would already prove a shortfall. On a true zero, any finite list of these estimates alone leaves *both* signs open. The gap between one witness and two is real for some evidence, but this way of measuring cannot supply even the first witness on a zero.

## A question to take back to either reader

Can you prove just $A\ge16K$ on Stein while allowing a strict excess? How would you tell if your proposed argument simply certified this bound on every file?

The original control has $A>16K$ on 53771. After the visits we found [four paths](../../notes/witnesses.md#make-the-first-witness-fail) that keep both readings unchanged on Stein and give $A<16K$ on 53771. An argument using only the common anchor and the total now has a direct counterexample. We would give the question first and hold back the four paths until the reader has proposed a test.

## Record and recall

Seat | Tuesday | All ten | Wording | First test | After the height note | Revision
---|---|---|---|---|---|---
Sol I · `sol_i` | [01](first/01.md) | [01](full/01.md) | [01](return/01-before.md) | [01](return/01-test.md) | [01](return/01-check.md) | [01](return/01-revision.md)
Sol II · `sol_ii` | [02](first/02.md) | [02](full/02.md) | [02](return/02-before.md) | [02](return/02-test.md) | [02](return/02-check.md) | [02](return/02-revision.md)

The [plan](raw/plan.json) used `38fed54`. The two Sol contexts started separately with identical cards, the same model and a shared filesystem. The seat numbers in the [roster](raw/roster.csv) predate model assignment. The [twenty dated replies](raw/times.csv), first review and comments before the notes were preserved in `28ed581`. The facilitator knew the seats and read the later material before writing the [full review](full/marks.csv). S marks support for the stated conclusion on that card. The last column records qualifications, including steps left implicit. These observations describe two readings.

We called both original contexts back four times, keeping the [additional accounts](return/record.csv) separate. To continue in this conversation, address either name above while the context is available. Both have seen [the height calculation](../../notes/height.md) at `38fed54` and the trial wording. Neither saw the other's answers or the subsequent extension and correction. If the context is lost, give a new seat the indicated material and its predecessor's saved replies and label that visit a reconstruction.

Set `work=$(mktemp -d)` and replay the original questions with blank answers using `python3 -B reports/flight/flight.py prepare "$work/run" --replay unsigned`. Use `--unsigned --seats 2` for the revised cards. Run `python3 -B -m unittest discover -s experiments -p test_sitting.py` to reconstruct both views and check the recorded hashes without calling a model.
