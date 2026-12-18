# Read one date at a time

Use [the five cards](../../onboarding/cards.md) to ask when the last change of two numbers can be certified. The default desk gives one reader the same sequence as the [pencil exercise](../../onboarding/README.md). It makes no model calls and needs only Python 3.9 or newer. No repository metadata or sibling checkout is needed.

~~~sh
work=$(mktemp -d)
python3 -B reports/flight/flight.py prepare "$work/run"
python3 -B "$work/run/play.py" 01
~~~

For a group, add `--seats 3` to the preparation command for three numbered seats, for example. Each receives the same cards. Keep the working directory for the session. The plan records UTC preparation time and hashes of the source cards, desk, player and roster. The roster records packet hashes. Reader names are optional. Record the actual reading environment, interruptions, extra information and restarts in `run/log.md`.

Give each reader just their player command and these directions.

> Read only the cards as they are dealt. Save a short public account before taking each next card. A precise uncertainty is useful. Keep your first answer even if you change your mind.

The player prints the command to save each reply. Rerun the initial command to resume. A new context gets a new seat. Card order and exclusive file creation protect against ordinary mistakes. Someone reading files directly can see later cards.

~~~sh
python3 -B reports/flight/flight.py status "$work/run"
python3 -B reports/flight/flight.py archive "$work/run" "$work/review"
~~~

Archive once after everyone finishes. Keep `raw` unchanged. Let a fresh reviewer see only `first` and save what the reader thought could still move. Preserve that account before sharing `full` or the [mathematical notes](../../notes/finality.md). On each later entry record what the additional proof ruled out, which date it justified, and whether the example is a stream or a curve. Keep disagreements. The final card tests whether the reader can say what must hold for **every** curve.

## Recorded sittings

The [first protocol](first.md) and [second protocol](../tie/plan.md) describe earlier questions. Their original packets, dates, first impressions and reviews are kept in [01](../sol-luna-01/record.md) and [02](../sol-luna-02/record.md). To check a saved sitting use `python3 -B reports/flight/flight.py status reports/sol-luna-01/raw` or change 01 to 02. To deal an earlier exercise with blank answers, add `--replay 01` or `--replay 02` to preparation in a new directory. It uses the actual recorded assignments. The old seeds are historical metadata. Rebuilding a saved archive preserves the recorded UTC times.

The [tests](../../experiments/test_flight.py) compare both earlier decks byte for byte and check interruption, a missing answer, reordering and changed content. [Archive checks](../../experiments/test_sitting.py) reconstruct both views and check marks and visits.
