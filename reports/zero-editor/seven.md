# What will let the next reader continue?

22 December 2026 · [First question](seven-inputs.md) · [All 128 selections](seven.txt) · [Arithmetic](arithmetic.md) · [Proofs](../../Dovetail/Connections.md#seven-more-receipts)

Give the reader [lines 1–37](positive.txt), the conductor 234446, and $a_{13}=a_{17}=-6,\ a_{19}=-8$. A printed integer $k$ supplies a positive zero ordinate in the open interval $(k,k+1)/10^6$. Every occurrence is used at most once. The names on the lines identify which observations can be sent. They carry no information about the missing zeros.

Keep the same [reader](../../experiments/zero_reader.py) throughout. Its two remaining vectors are A and B,
$$
(-1,-3,-4,-5,-6,-6,-6,-8),\qquad
(-1,-3,-3,-4,-6,-6,-6,-8).
$$
The columns correspond to $2,3,5,7,11,13,17,19$. Direct counts give A on the fixed input. B is a formal rival.

At 36 five vectors passed. At 37 we know the count at 7 exceeds the count at 5 by three, even though the two counts remain individually unsettled. A disclosure of either actual count or the separate observation numbered 38 would resolve both.

## Before and after the cut

Keep any subset of the next seven lines. They arrive in file order. Fix the cut publicly after considering lines through $c$ for $37\le c\le44$. Before the cut, the person handing on the desk knows the selected early lines. They send one message. The new reader sees it and only the later selections. Every subset of the later lines is legal, including the empty subset. The requested answer is the surviving list after those selections. No information travels in the binding, timing or policy used to select receipts.

The reader can compute the answer from the message for every continuation exactly when any two histories sharing a message give identical answers to every later choice. Necessity follows by giving the same continuation to both readers. For sufficiency in this finite game, enumerate early histories, take the first giving the message and apply the actual later choices. An unused message can be rejected after enumeration. Equivalently send the row number of the vector of responses to all choices. This gives the least number of distinct messages.

| Cut | 37 | 38 | 39 | 40 | 41 | 42 | 43 | 44 |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| Minimum | 1 | 2 | 3 | 3 | 3 | 3 | 3 | 2 |

At the intermediate cuts from 39 through 43, compare nothing, just 39, and just 38. Ask first to stop and then to receive 44 alone. The three rows are $(AB,AB),(AB,A),(A,A)$. Send which row applies. Any other later receipt is decisive. In particular two histories agreeing now can be separated later.

## Two indispensable inequalities

Use integer units of $10^{-12}$. The minus test at $26/20$ leaves B a balance of 6396526521. Alone, 39 costs 3548124247 and 44 costs 5744627519. Together they leave a balance of $-2896225245$. Lines 40 to 43 each overdraw that account alone. The plus test at $32/20$ leaves B a balance of 55788433282. Receipt 38 costs 61052504461 on that test.

With 38 alone, only plus 32 rejects B. Receipt 42 alone defeats B solely by minus 26. Hence both tests are necessary among the original 98 for preserving all 128 decisions after 37. They suffice. The only selections keeping both A and B are the empty selection, 39 alone and 44 alone. Every other selection keeps A alone. The minimum surplus for A on the full seven is 49470847334. The comparison permits equality.

[Rocq](../../clients/SevenSlips.v) checks both rows on all 128 selections of the seven receipts using the 98 rows of integer prices. Its tests 26 and 81 are minus 26 and plus 32. It checks the reduction to two tests, the witnesses forcing each, and the Boolean rule used in the [three-message proofs](../../Dovetail/Receipts.v). The integer table, the preceding candidate search and analytic justification are separate inputs. The [host replay](../../experiments/zero_seven.py) computes each answer with the original reader. The [controls](../../experiments/test_zero_seven.py) independently check the later reader, reject a duplicate and compare every integer of the Rocq table with the calculated one.

~~~sh
python3 -B experiments/zero_seven.py
python3 -B -m unittest discover -s experiments -p test_zero_seven.py -v
./scripts/connections
~~~

## Three returning readers

These readers knew their earlier investigations. They chose their routes on the first draft and kept their accounts before the corrections. None was asked to guess without prior knowledge.

* [Which Ten? p.97](which/reading.md) led to the analytic weight on p.27, the desk on p.35 and the decision on p.99. The printed units and the traveller's choice now appear again on arrival.
* [Start at the Other End p.27](end/reading.md) led from p.29 to p.99 and back to p.30. The revised argument accounts for rounding as well as omitted zeros. It uses the compact integral for the refinement proof. The reader records a correction to the first subtraction.
* [How Deep? p.35](depth/reading.md) led to pp.29–30 and back at p.37. The reader could resume the payment calculation but had to look back for the support radius. The receiving page now gives the radius, separates the prime sum from the row label and restores the hypotheses.

These are dates of observations in a chosen release. The proof and the reader reports arrive separately. No inference about a rank or order follows from the number of messages.
