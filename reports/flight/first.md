# A first class at Dovetail · 18 December 2026

Historical protocol. The commands and invitations below describe the first desk. Use [today's desk](README.md) with `--replay 01` to deal the saved packets. The former Python shuffle chose the order of two blocks, then permuted the four seats in each. For block $h$, model $i$ and topic $j$, each indexed by 0 and 1, the opening order was $(i+j+h)\bmod 2$. The exact result is in the [roster](../sol-luna-01/raw/roster.csv). No regeneration of that shuffle is needed.

Start a reader at the desk. Give a person with pencil and paper [Thursday](cards/README.md). This page is for the facilitator.

Can a reader learn a useful move and also find where to stop using it? Keep a reader's testable objection even when it misses the intended question. A conjecture earns its place here if it gives someone else something to try.

1. **Unlearn.** Get a dated entry for the file before anyone offers a theorem. Ask for a prediction on a second problem before supplying the missing information.
2. **Learn.** Give one worked move with its hypotheses. Change one price or one bound. Then put the reader in charge of the observation schedule. On leaving, each reader can set the next problem.
3. **Leave something out.** No literature tour, software setup, proof search or curve database. Ask which detail could be deleted. When making the next version, remove a detail only after checking whether someone used it for a different valid argument.

The design owes two things to *One Bit Is All You Need, And You Ain't Got It* (sections 4, 8b, 9–10, 15 in the Markdown at c69eaa2 of Underhand). Ask for the proposed measurement before disclosing its result. Change what can be observed at the join and see whether the earlier reasoning survives. The analogy supplies questions. It supplies no arithmetic premise.

The [first sitting](../sol-luna-01/record.md) used the wording at `f11dfeb`. Later packets name Tuesday's agreement explicitly on the return card. The archive preserves the original prompts and the three separate visits.

## What changes across seats

Eight initial seats cross two models, two topics and two orders exactly once. Each model gets both orders on each topic. Each half of the roster balances all pairs of these factors. The first dry shuffle put every offer-first reader before every meeting-first reader, so we changed the allocation before inviting anyone. The order swaps just the first two cards. Both openings precede the tool. A reader seeing the meeting first may carry its vocabulary into the offer. A reader seeing the offer first may instead invent a new way to buy information for Thursday. Look for the words and the construction in their accounts. This is a pilot with one observation per cell. It cannot estimate model effects.

Card | Purpose
---|---
Meeting and offer | A first public account for each, in assigned order
Tool | Spend one new fact on the original question
Transfer | Change the derivative order or loosen the size bound, then propose a real test
Wait | Let the reader choose how far to skip
Twists | Give the arithmetic existence premise and ask for the adaptive argument
Return | Revisit Thursday and leave a conjecture or an obstacle for a peer

The only texts at the desk come from [the opening](cards/README.md), [a zero](cards/zero.md), [two companions](cards/companions.md) and [waiting](cards/delay.md). The run uses Swirl's one-card desk, roster and review pattern, adapted from `reports/flight` at `a480d95b88e4ec67f6be274c98e5c291d15c2d9f`. No sibling checkout or service is needed to run the desk.

## Prepare without contacting a reader

From a clean Dovetail checkout run the following with Python 3.9 or newer. Keep the work directory outside the checkout. Use an unused path. Keep its location for the session.

~~~sh
work=$(mktemp -d)
python3 reports/flight/flight.py prepare "$work/run" --seed 20261218
python3 reports/flight/flight.py status "$work/run"
cat "$work/run/roster.csv"
~~~

The seed shuffles seats only. The plan records the source revision, UTC preparation date and digests of the roster and player. The roster fixes the requested model, packet digest and order. Each packet includes the literal prompts. Preserve leading zeros. Preparing and checking a desk makes no model calls.

## At the first sitting

When authorized, seat each reader once, with no parent history. In Codex use `fork_turns="none"` and the model in that row, `gpt-6.2-sol` or `gpt-6-luna`. Use available slots in roster order and wait for a free slot before continuing. Substitute the absolute path and two-digit seat in this invitation. Send only the invitation.

> You are a fresh reader in a pencil-and-paper exercise. This is a card-only reading outside the repository. The cards are your entire assignment. Run only `python3 /absolute/path/run/play.py 01` and the answer commands it gives until DONE in this turn. Work alone with the cards you have seen. No other files, network or agents. Give short public mathematical answers for the record. A reason, a counterexample or a precise uncertainty is useful. No private reasoning. Finish with your seat number and one snag, if any.

Isolation in the shared workspace relies on instructions. A seat has a packet on disk. Exclusive creation prevents ordinary revisions through the player. The hashes are checks for accidental change. They do not protect against a participant editing files directly. Record any exposure in `run/log.md` with UTC time, seat, actual model, last card seen and what the facilitator supplied. Also log interruptions, refusals, lost context, and any resumption. Do not score service failures or replace them silently. A reader with intact context may rerun the initial command to resume. A fresh context needs a new seat in a separately recorded run.

## Preserve first, then review

~~~sh
python3 reports/flight/flight.py status "$work/run"
python3 reports/flight/flight.py archive "$work/run" "$work/review"
~~~

Archive refuses missing or out-of-order answers, changed packets or reuse of an existing report. Leave a partial run intact. The `raw` folder contains prompts, full replies, roster, log, checksums and file modification dates in UTC. Keep it separate.

* Give a first reviewer **only** `first`. Each numbered sheet contains exactly the first prompt and reply. Save a description of what the reader tried and where the reviewer first hesitated. No answer key yet.
* Then give that reviewer `full` and [the guide](rubric.md). Both review folders omit model labels. The full exchange necessarily shows order and topic. Record marks and reasons alongside the original first description. Preserve disagreements before reconciling them. Only then consult the roster.
* Choose two contrasting pupil questions for a later sitting. Pass on the exact question and its stated assumptions with the author's proposed answer covered. Ask a new reader to try the cheapest test and state what would make them abandon it. Keep this exchange separate from the eight independent accounts.

Keep the next edit small. Record one belief worth giving up, one method a reader successfully used elsewhere, and one line worth removing or restoring. A refusal, a missing premise and a failed construction call for different edits.
