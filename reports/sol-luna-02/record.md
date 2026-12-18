# Record of the second sitting

18 December 2026 · [Findings](README.md) · [Plan](../tie/plan.md) · [First impressions](first/marks.csv) · [Full review](full/marks.csv) · [Log](raw/log.md)

The [desk](raw/plan.json) used revision `61522b2`, prepared at 17:12:02 UTC. Seed 20261219 shuffled seats only. Each combination of model, opening and first changed rule occurred once. [Roster and packet hashes](raw/roster.csv) identify Sol (`gpt-6.2-sol`) and Luna (`gpt-6-luna`). All seats used the requested models with service defaults, no parent history and the [same invitation](../flight/README.md#at-the-first-sitting) with player path and seat substituted.

Seat | Model | First card alone | First change | All eight cards | Separate return
---|---|---|---|---|---
01 | Luna | [Strict](first/01.md) | Price | [01](full/01.md) | [Swap](return/01.md)
02 | Sol | [Tie](first/02.md) | Price | [02](full/02.md) | [Swap](return/02.md)
03 | Luna | [Tie](first/03.md) | Stop | [03](full/03.md) | [Swap](return/03.md)
04 | Sol | [Strict](first/04.md) | Stop | [04](full/04.md) | [Swap](return/04.md)
05 | Sol | [Tie](first/05.md) | Stop | [05](full/05.md) | [Swap](return/05.md)
06 | Luna | [Tie](first/06.md) | Price | [06](full/06.md) | [Swap](return/06.md) · [Check](return/06-check.md)
07 | Luna | [Strict](first/07.md) | Stop | [07](full/07.md) | [Swap](return/07.md)
08 | Sol | [Strict](first/08.md) | Price | [08](full/08.md) | [Swap](return/08.md)

The [player](raw/play.py) returned the next card after saving each reply. Both openings came before the lesson. Stop and price both came before the receipt. Tags and exit followed, without worked solutions. Readers retained earlier replies and were asked to use only their cards. Isolation relied on instructions in a shared workspace. All eight finished. [Save times and hashes](raw/times.csv) run from 17:12:19 through 17:15:51 UTC. Sessions overlapped. The archive was made at 17:15:58.

## Review

One fresh reviewer first received only the first sheets and blank CSV. The initial account, saved at 17:16:26, has no grades. We checked its hash after the later reading and preserved it in `6732b5d` before adding the later marks. The reviewer then received the full numbered sheets and the [guide](../tie/guide.md), without roster or visits. The reviewer reported displaying all eight replies of seat 01 together and marking each using evidence through that stage. Later seats were opened one reply at a time. Order and topic are visible on full sheets. The facilitator knew the assignments.

The second file saved at 17:21:07 contains 138 entries for 64 replies. A single answer can contain a supported statement (S), an incomplete argument (I), a false claim (X) or an omission (O) in different parts. During this review the facilitator separately ran the [swap](return/README.md). Its results are outside the marks. See the [visit dates](return/record.csv) for the additional check with 06.

## Decisions worth keeping visible

* Five readers supplied a supported strict argument before instruction, the four Sol readers and 07. The approach in [01](raw/01/strict.md) works on the event of halting. The reviewer objected to “each sample path”. We preserve that qualification.
* All eight found $5/8$ on the worked example or equivalently half plus $1/8$. [07](raw/07/lesson.md) called first-head sampling always terminating. The [later finite-subcover proof](raw/07/stop.md) correctly handles the stronger demand.
* On stop B both [04](raw/04/stop.md) and [08](raw/08/stop.md) bought depth $K$ after reserving $K=1$ for a free answer. This works. Stop B requires no cost bound.
* The [ceiling sampler from 03](raw/03/exit.md) gives paid survival $1/h$ for $h\ge1$ instead of $1/(h+1)$. That still meets a lower bound. [01](raw/01/exit.md) named the inverse distribution method without its stopping argument. [06](raw/06/exit.md) and [07](raw/07/exit.md) assigned defaults on exceptional tapes. Such assignments give no finite test for those tapes.

## Replay without contacting a reader

~~~sh
python3 -B reports/flight/flight.py status reports/sol-luna-02/raw
python3 -B -m unittest discover -s experiments -p test_sitting.py
python3 -B experiments/test_tie.py
./scripts/check.sh
~~~

The [archive test](../../experiments/test_sitting.py) checks hashes and order, reconstructs both sets of sheets, checks mark coverage and verifies the separate visits. The [desk test](../../experiments/test_flight.py) deals temporary packets. Neither test reproduces model output or grades arguments.
