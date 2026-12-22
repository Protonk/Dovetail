# Host a walk

[Reader's page](reader.md) · [Two cutouts and a string gauge](sheets.svg) · [Author's book](../../reports/lantern/README.md)

Give a fresh reader only the reader's page. Save their first account before helping. With two readers, seat one on each surface. Either may ask the other for any part of the diary. Keep the models, the assignments, this page and both files below at the host's desk.

## One desk

From the repository root with Python 3.9 or later, make a new file. The solo deal picks a sheet once. Nothing in the argument uses a distribution.

~~~sh
desk=$(mktemp -d)/visit
python3 -B experiments/lantern_game.py deal "$desk"
python3 -B experiments/lantern_game.py sit "$desk"
~~~

The program prints the reader's page. Pass through the reader's words, including reasons after each call. Each saved line has a visit number. A measurement also carries a fraction of the walk. Pause and resume with the same sit command. After the last call the reader may put further observations on record before opening the file. Reopening a completed sitting plays it back.

## Two desks

To give one copy to each of two readers, the host uses separate files. Keep the choice of names and which reader goes first independent of the answers.

~~~sh
room=$(mktemp -d)
python3 -B experiments/lantern_game.py deal "$room/left" --sheet roll
python3 -B experiments/lantern_game.py deal "$room/right" --sheet fold
~~~

Run the sit command for each file. Give the readers only the terminal dialogue, without command lines. This is an honour system. The files contain the assignments. Give each reader the same menu, the same hint if requested and the same delivery schedule. Relay a partner's written words with the note command. Preserve an early call and the proposed rival on each desk before giving any help. If readers want to compare just the intrinsic diaries, hold all lift requests until both have saved their predictions. Otherwise a partner's lifted reply may answer the other desk's question.

## Try the paper

Print the [sheet](sheets.svg) on A4. At full size one unit is 6 mm. Both rectangles and the gauge scale together under uniform printing. Cut the two rectangles, leaving the string gauge with the host. Tape the short edges of the first rectangle together without overlap and round out the rims. On the other rectangle score the slanting lines as ridges and the middle ring as a valley, looking at the ink. Form the two triangular rims with corresponding corners aligned. Turn the triangle in the middle by half a spacing. Close the seam without pinching a new ridge along it. The heavy line is the route.

A physical edge can flex and a knot can use up some string. Try the endpoints first. Use the exact protocol to score ties. A reader who handles the model can feel the folds and is playing a different game. Save that observation too.
