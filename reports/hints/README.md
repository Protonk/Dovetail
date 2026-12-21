# Deal a mystery

For the guided sitting with a review and an oral examination, [start here](../../onboarding/README.md#which-return). The commands below let you write your own series.

Give the reader [the rules](rules.md) and [their instrument](reader.py). The author keeps the desk and shares only the public output. Python 3.9 or later, no installation. Run from the repository root.

## Play at one keyboard

~~~sh
desk=$(mktemp -d)/books
python3 -B reports/hints/play.py deal "$desk" return
python3 -B reports/hints/play.py sit "$desk"
~~~

This is a fixed practice deal. Enter `pause` at either call. Run `sit` again to continue. Keep the directory. For a new series use a new desk.

## Play with someone else

Announce a rule. Privately choose a starting number and a word with one letter per book. For example,

~~~sh
desk=$(mktemp -d)/books
python3 -B reports/hints/play.py deal "$desk" once --root 5 --word TRRT --switch 4
~~~

Use your own choices for a live sitting. Omit `--switch` for a series ending each book at 263. The switch is public from page one. Never pass the author command, the desk or an audit to a fresh reader. The desk separates the roles by custody, with no access controls. The published practice defaults are unsuitable as secrets.

Send the printed page. Record a call, then send the new output. For example,

~~~sh
python3 -B reports/hints/play.py answer "$desk" 1 early '?'
python3 -B reports/hints/play.py answer "$desk" 1 last T
python3 -B reports/hints/play.py view "$desk"
~~~

For a written reading, append `--note path/to/reply.md` to the answer command to preserve the volunteered text with the dated call. Each call has its own file. A repeated or out-of-turn call fails. Notes stay off the public page. The player checks whether the record forces the instruction claimed. A human still has to read any argument offered for it.

Even after a correct deduction, play past the first contact. After the last solution, add another sealed block or open the audit.

~~~sh
python3 -B reports/hints/play.py extend "$desk" RT
python3 -B reports/hints/play.py sit "$desk"
python3 -B reports/hints/play.py audit "$desk"
~~~

Extending retains the starting class, rule, earlier word and replies. The audit gives one possible original offset for each surviving answer at each call, then the actual classes. Showing it to the reader changes the game. Keep it private until all extensions are finished.

## Earlier protocol

[First Sol sitting, 20 December](../sol-17/sitting.md) · [The readers' findings](../sol-17/README.md)

The invitation below belongs to that earlier pair of deals.

Two separate readers. For each, use a clean context with only `rules.md`, `reader.py` and the public pages. Give both the same invitation.

> Play the reader. Keep every earlier page. At each call give your verdict. If you can, show how I could check it with the instrument. You may keep your reasoning private. Tell me when a rule leaves you unable to tell what you are allowed to see.

Prepare one `departure` and one `return` desk, with a common private start and word chosen by the host. Use at least three books. Preserve the first account before the next page, including uncertainty. No scores, audit or other reader's replies. Then give both the schedule they did not see, with a new private start and word. Ask what they could reuse across the books **within** each deal.

After the independent accounts, give both [the arithmetic return](return.md) and the passages of *Which Ten?* linked there. Give them freedom to disprove the proposed rule or find a cheaper one. Keep their replies before sharing [our argument](../../teaching/hints.md).

Record the mathematics, where the instructions impeded a reading, and any part of the argument that the difficulty calls into question.

[Inputs](inputs.md) · [First run](first-run.txt) · [Replay](../../experiments/hints.py) · [Ledger](../../CLAIMS.md)
