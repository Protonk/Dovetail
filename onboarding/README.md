# Play one page at a time

## May I lift the string?

Give a reader [one page](lantern/reader.md). Keep [the host's instructions and cutouts](lantern/README.md) separate. To play on your own, run these commands from the repository root and leave the deal file closed.

~~~sh
desk=$(mktemp -d)/visit
python3 -B experiments/lantern_game.py deal "$desk"
python3 -B experiments/lantern_game.py sit "$desk"
~~~

## Which return?

An author has written a book. You see a mark on the way out and another when you come back. Can you name the return instruction before the author tells you? Keep your copy. The next book starts where this one ends.

**With a host**, take [the rules](../reports/hints/rules.md), [your instrument](../reports/hints/reader.py) and the page the host gives you. Keep your first call even if the next mark changes your mind. You can ask the host to make a prediction of their own.

**On your own**, try a practice deal. From the root with Python 3.9 or later, run

~~~sh
desk=$(mktemp -d)/practice
python3 -B reports/hints/play.py deal "$desk" return
python3 -B reports/hints/play.py sit "$desk"
~~~

Type `pause` to leave the book open. Run the last command again to resume. The [dealer](../reports/hints/README.md) can add books.

**Hosting a reader?** Open the [host's book](detective/README.md) for the guided sitting. It gives away the answers.

## When was the last revision?

**If Alice and Bob can eventually write down the right numbers, what would entitle them to date their final revision?**

Read [one card at a time](cards.md). Before turning each card, date your entry. Keep earlier entries legible even when you withdraw them. The first three cards need only inequalities. Later cards give the arithmetic evidence you may use.

To keep the cards separate on screen, run these commands from the repository root.

~~~sh
work=$(mktemp -d)
python3 -B reports/flight/flight.py prepare "$work/run"
python3 -B "$work/run/play.py" 01
~~~

The player prints the command for saving each answer and showing the next card. Keep the directory for your record. You can also use pencil and paper.

After the last entry, compare the [two dates](../notes/finality.md) with your own. The [facilitator's page](../reports/flight/README.md) has the archive commands.

For a longer sitting, the [unsigned exercise](unsigned.md) follows the first five cards with an old entry and three later reports. Add `--unsigned` to the preparation command before dealing the first card. Save all fourteen replies before opening the comparisons.
