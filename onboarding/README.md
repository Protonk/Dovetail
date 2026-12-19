# When was the last revision?

**If Alice and Bob can eventually write down the right numbers, what would entitle them to date their final revision?**

Read [one card at a time](cards.md). Before turning each card, date your entry. Keep earlier entries legible even when you withdraw them. The first three cards need only inequalities. Later cards give the arithmetic evidence you may use.

To keep the cards separate on screen, from the repository root run

~~~sh
work=$(mktemp -d)
python3 -B reports/flight/flight.py prepare "$work/run"
python3 -B "$work/run/play.py" 01
~~~

The player prints the command for saving each answer and showing the next card. Keep the directory for your record. You can also use pencil and paper.

After the last entry, compare the [two dates](../notes/finality.md) with your own. The [facilitator's page](../reports/flight/README.md) has the archive commands.

For a longer sitting, the [unsigned exercise](unsigned.md) follows the first five cards with an old entry and three later reports. Add `--unsigned` to the preparation command before dealing the first card. In this version save all ten replies before opening the comparisons.
