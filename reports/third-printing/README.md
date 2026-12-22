# Did the critic owe us a retraction?

22 December 2026 · [The third printing, as received](the-third-printing.md) · [The sequel in three papers](../sol-22/README.md)

A web agent returned this note about [Hazel's review](../sol-18/sitting.md#the-published-review). It identifies the checkout as 4a2e5b3e. The invitation and the three readers' first accounts precede their different follow-ups. We have the host's description of the separation and the quoted text. We have no independent archive of those three sessions. Cedar's question and review agree with the reader packet regenerated from Hazel's saved desk. The other two reviews were written for this experiment.

## Which assertion survived?

Book two opens at 263 with 0 and closes at 1321 with 1. No hints. Count an original label and the first two letters once. Use the factual claims of each review, without inferring the writer's strategy.

| Review | What the newcomer can use | Histories left at the last call |
|---|---|---|
| Cedar | Hazel reported both marks and R. The first close alone suffices. | 4 RT |
| Birch | Both answers fitted and the author revealed R. | 4 RT and 4 RR |
| Alder | 6 T fitted every printed mark of book one. | 4 RT |
| Set the review aside | Only book two's pair | 4 of each of the four words |

With 6 T the first marks are both zero. Its next opening is 1. The actual opening discards that history. The report of a fit still tells Alder exactly what was printed. Comparing the first close with the second gives T. No retraction is owed.

Alder used that first close in the first reply. The explicit rejection of the proposed history and the note to keep $c=0$ followed the editor's question. Hazel's own text already supplied enough to predict the next opening, as Hazel [later explained](../sol-18/sitting.md#when-did-we-know). Cedar can use Hazel's closing mark without endorsing the sentence about the date.

## What can go into the next printing?

Cedar's proposal to print the first close has a converse. Before the new Sol sitting the host here tested all 255 nonempty sets of first triples (opening, close, letter). For each triple every hidden label admits exactly the same four two-letter continuations with the same printed pages. Fifteen sets leave both letters possible at every first pair they contain. Six of those solve the next book. All six have a single first close. None solves book three.

There is a short way to extract the mark. Hand the promised second reader the review and two zeros. The first reader's right to both letters lets us arrange opening zero while keeping the review and first marks. Then arrange close zero. The reader must give back the first close, with R read as zero. [Kit](../sol-22/return/first.md) gave another proof independently on a page asking for the converse.

For the [bookseller's question](the-third-printing.md#a-move-left-open) begin with a review such as Alder's. Hazel's and Birch's already report the first answer. The correction $c=r_1+s_2$ goes to later readers only. Bound into book one, it solves the first mystery. Even changing its wording cannot restore this protection while guaranteeing book three, provided the correction uses only the first history and the next opening. The web host's [reprint](the-third-printing.md#the-hosts-proof-by-reprinting) preserves both inputs.

## Replay

From the root run the Python block in the note or the two commands below. The independent replay uses the [through-16 class operations](../hints/inputs.md) alongside the reader's instrument. The archive check compares text without executing the incoming file.

~~~sh
python3 -B experiments/reprint.py
python3 -B -m unittest discover -s experiments -p test_reprint.py -v
~~~

[Claims and limitations](../../CLAIMS.md#what-must-the-review-give-away--22-december-2026)
