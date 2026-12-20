# Which journey did I make?

20 December 2026 · [§13, pp.47–51](../../paper/which-ten.md#can-you-give-me-my-entry-back) · [Order of the trials](inputs.md)

In [*Back Where?*, sheet 6b](https://github.com/Protonk/widdershins/blob/82939e6ed4f86fb5c4df3985f94eec694b41100f/papers/back-where/back-where.pdf#page=8) Dido gives every instruction. Three starts still fit. See also sheet 8a, PDF pages 8 and 11 respectively, at `82939e6`. Here we can give someone the entire journey in order and still leave some of the instructions undecided.

The starting calculation is *Which Ten?* at `5225d77`, pp.41–46. Take $d=118081$ throughout. Through 16 we are still entertaining an impossible request at 5, 19 and 13. All the walks stay at that precision. Further steps in a walk do not raise it. Through 32 the request fails.

## How the classes are represented

In [the first program](../../experiments/return_entry.py), coordinates $(s,t,u,v)$ give the class
$$
sK+tT+uZ_0+vX.
$$
Use the rational Kummer classes of $K,T$ at the current level. Include the other two classes from the test through 4. Here $X$ is the signed lift of $L$ on p.45. Choose $Z_0$ above $P_2$ using $W_2=W$. The $Z$ on p.46 lifts $P_2+L$.

* The classes of $K,T$ form a basis modulo doubles. Successive division of the remainder by two shows that they generate every rational quotient by $2^n$. Its order is $4^n$ by rank two and absence of rational 2-torsion. The coefficients are unique modulo $2^n$.
* On $\mathcal X[4]$, use the coordinates at 19 and 13 of pp.42–43. The columns for $Z_0,X$ reduce modulo two to $(1,0),(0,1)$. They give a basis modulo four since the determinant is odd. The two lifts are killed by four, and inclusion preserves their images. They therefore supply representatives for all sixteen images at every later level. This choice of representatives uses the exponent calculation of §11.
* The coefficients $u,v$ here are in that lifted basis. They need not literally be the local coordinates on p.43. Through 8, a match requires the local pair to be $(0,2)$ or $(2,2)$. A change of basis equal to the identity modulo two fixes both. Through 16 only parity of the second coordinate matters. The [checks](../../experiments/test_return_entry.py) try all sixteen matrices.
* From 8 to 16 inclusion doubles $s,t$ and keeps $u,v$. Projection reduces $s,t$ modulo eight and doubles $u,v$ modulo four. The identity $ip=pi=[2]$ uses the appropriate group on each side. For the maps see [PAIRING@2](../../sources/README.md), (1.1)–(1.2), pp.1–2. The twist comparison uses [LOCAL2@7](../../sources/README.md), Lemma 2.10, p.7. PDF and printed pages agree in each case.

Thus $a=(0,0,2,2)$ and $b=(0,0,0,2)$ through 8. Through 16 the difference after two translations is $\eta=(0,0,2,0)$. The [first run](first.txt) takes the journey from the row over $a$ to the row over $b$ first. The paper starts in the opposite direction. The change replaces $\eta$ by $-\eta=\eta$.

The calculation uses the paper's global descent. It does not produce models of the individual 16-coverings. The 128-entry recovery assumes access to the whole output class and the fixed $X_4$. Keeping only the three replies loses the entry immediately.

## Which prime can see the difference?

The [first search](first.txt) transports $P_2$ by a square root of $d$ at good odd one-root primes below 500. All 21 group orders lack a factor of sixteen. At 113 the bit on $P_2$ is 1 but eight already kills the 2-part.

The [second search](next.txt) uses the common local 2-Selmer condition. For a single root the quotient by doubles has size two. To make the image of $8P$ nonzero modulo $16G$ we need a non-double and a cyclic 2-part of order at least sixteen. A unique point of order two gives cyclicity. The order at 179 is 160, but the bit is zero. At 263 both conditions hold. The first success in the search with a square root is 1321. The smaller root 466 transports $P_2$ to $(62,401)$. Multiplying by $81\cdot8$ gives $(826,0)$. At 263 there is no such transport over the residue field. Use the non-double on p.49 instead.

The [adjacent visits](adjacent.txt) use the primes with order exactly $16$ times an odd number in this second run. For such a prime, multiply by the odd part to remove all ambiguity in the local representative. On a row over $b$, twice the result is the point of order two if the bit on $L$ is 1 and $O$ otherwise. In the former case the two possible readings are negatives with identical abscissa. In the latter the two marks are distinct. On a row over $a$ replace $L$ by $P_2+L$.

The output lists the kernels in the integer labelling of the paper. The departure tests leave $0,13$ and the next tests leave $0,15$. These are precisely the sign ambiguities at the two visits. The first move carries the offset unchanged. The two kernels meet only at zero. If we were to draw a new offset at the second visit, that intersection would tell us nothing about the first.

## Count the journeys

Fix the two classes $x,y$. At the second row call the entry $x+k$. Either instruction takes it to $y+k$. For successive pairs of visits the only changes of offset are zero and $\eta$. Thus for $2n$ moves, $n\ge1$, and a fixed start there are $4^n$ words and $2^n$ sequences of visited classes. Keeping just the abscissae at 263 gives $2^{n-1}$ distinct records. The comparisons of successive odd marks give the first $n-1$ changes. The even marks are all 145. One extra move records the last change, whichever instruction is given.

With the start hidden, after that extra move there are exactly eight journeys per record. Each initial mark admits eight starts and the later comparisons prescribe every change. The [four-move run](words.txt) counts four-letter words even when the indicated fifth instruction is appended. The tests run every pair of lifts and both choices of the first-row reference mark at 263. They also negate both references and the start together. All the classes change while the abscissae agree.

To remove the eightfold ambiguity, use the three departure marks on p.51 and the first odd mark. Compare with the **known reference marks** at the indicated places. The four differences give the offset itself. The checks cover either calibration and every allowed local multiple. They use no assertion about which calibration a particular globally chosen lift has.

## Replay

From the repository root run

~~~sh
python3 -B experiments/return_entry.py
python3 -B experiments/return_entry.py --next
python3 -B experiments/exchange_walk.py
python3 -B experiments/exchange_walk.py --adjacent
python3 -B -m unittest discover -s experiments -p test_return_entry.py -v
lake build Client.Exchange
~~~

Try the [walk](../../experiments/exchange_walk.py) with another word in Python from `experiments/`. The three zeros and a one below put us at $-x$. The record through move five alone leaves eight possible starting classes.

~~~python
from exchange_walk import FIRST, X4, read, reconstruct, recover_start, walk

x, y = X4, FIRST[0]
z = recover_start(x, (0, 0, 0, 1))
path = walk(x, y, z, "RTRTT")
marks = read(y, path, at_y=0)
assert reconstruct(x, y, marks, 0, z) == path
assert reconstruct(x, y, marks, 3, path[3]) == path
~~~

[`Dovetail.Exchange`](../../Dovetail/Exchange.lean) proves the criterion for a verdict with a complete destination and a departure reading. For any finite sequence whose steps keep the offset or apply the same involution, `at_visit` recovers an arbitrary offset from any one disclosed offset and their readings, provided the reading separates each pair. The [client](../../clients/Client/Exchange.lean) proves the four-bit decoding formulas with the rows as inputs. The arithmetic that supplies them is on paper. All the experiments here are finite and exact.
