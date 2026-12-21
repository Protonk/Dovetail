# Before asking for one more prime

21 December 2026 · [Starting point](https://github.com/Protonk/Dovetail/tree/cd690c9) · [The earlier exchange](interchange.md) · [The two cuts, Theorem 6](https://github.com/Protonk/underhand/blob/c69eaa2eb7c180082600a93f8e328518caab34f1/paper/one-bit-is-all-you-need-and-you-aint-got-it.md#15-the-two-cuts)

Use the same twist and signs as on pp.28–35 of *Which Ten?*. All calculations are exact, including the point at infinity.
$$
Y'^2=X'^3-3dX'^2-1264d^2X'+18496d^3,\qquad d=118081 .
$$
Write $(x,y,e)$ for $(x/e^2,y/e^3)$. Take
$$
K=(3073803620,81934764268439308,247),\quad
T=(726084106992,178143960147476552,481).
$$
The input from §11 is that these classes form a basis modulo doubles. The movement has to exchange the need for an ordinate at 809 and 1321. Require its reduction to be $O$ at every protected prime. A subsequent request may use a new point of the same rational class. Check separately what happens if we insist on the very same point.

## Cut at the vacancy

In [*One Bit*, §15, printed p.32, PDF 32](https://github.com/Protonk/underhand/blob/c69eaa2eb7c180082600a93f8e328518caab34f1/paper/one-bit-is-all-you-need-and-you-aint-got-it.pdf#page=32), write 1 between disagreeing switches and 0 between agreeing ones, including the last and first. A move exchanges a neighbouring 10 for 01 in this circular list of places. [Join three pieces](https://github.com/Protonk/underhand/blob/c69eaa2eb7c180082600a93f8e328518caab34f1/Underhand/Finite/Join.lean) of the form 101 or 010 at once. Some neighbouring ends agree. There is a vacancy and the occupied internal places guarantee a move.

Use the three pieces 101, 010, 101, then complement them all. Both rings give 111111110. In both cases the vacancy is at the closing seam. Cut there and insert 101.

| Switches after insertion | Places | Switches that may move, from zero |
|---|---|---|
| 101010101101 | 111111110110 | 8, 11 |
| 010101010101 | 111111111111 | none |

This fourth insertion is our trial. The arithmetic question asks whether a record sufficient to make one movement can decide the next request. The arithmetic proof uses the reductions below.

## The pilot on 20 December

The [first search](another-first.txt) tried all good odd primes through 6000, one root of $h$, row $1000$ and group order divisible by eight. Here $c$ means the coefficient of the multiple of $T$ giving the multiple of $K$, after multiplying both by one eighth of the order. Retain every match. The next search required the order to be eight times an odd number. Continue in prime order to two occurrences of each residue, then three. The second search stopped at 14699 and the third at 23081. Use the first two at each residue for the old pair. Choose the new prime freely among the four third occurrences.

The writer sees a successful pair before the new prime is named. The recipient knows the menu, the guarantee of earlier success and the new prime, but receives only the writer's entry about the previous calculation. In particular the old names, the point and its coefficients cannot be consulted. Count distinct entries under a guarantee for every play. For a separate test give the writer just a successful point.

## Further trials on 21 December

1. Test every pairing, including the failed continuations. Try to reconstruct a working point from the entry alone, using only public data. Try an odd multiple of the old point when it is still available. Check the full reductions and try the unaltered point.
2. Withhold the coefficients. Read the abscissae of the odd multiples at 47 and 991, always distinguishing $O$. Test all odd $i$, even $j$ modulo eight in $iK+jT$. Try keeping just one reading. Then allow a single good odd prime with three roots. Search in increasing order through 10000. Remove the odd part of the group order by multiplication. Require eight to kill the remaining multiples of both points and their combined abscissa to determine the entry on all sixteen coefficient pairs. Retain the first success. A search bound cannot prove that a single reading is inadequate.
3. Keep the same tests on rational movements but let the order have a different power of two. Determine when later requests can force us to distinguish previous successes. Do not assume every possible local relation is realized by some prime.

## Records and replay

The [continued search](another-search.txt) prints the prime, pairs (root, row mask), group order and $c=2b$. Keep even the fourth occurrence of 6 at 18713. The [search with three roots](another-split.txt) prints the prime, order, odd part, two multiples, number of pairs (entry, abscissa), number of distinct abscissae and whether the reading determines the entry. The last sixteen lines give both coefficients, entry and point at 2833. In the [calculation](another-record.txt), the pair following each prime's two multiples gives the residue and modulus for $z$. In point columns None denotes $O$. In the condition column it means no solution.

~~~sh
python3 -B experiments/another.py --first
python3 -B experiments/another.py --search
python3 -B experiments/another.py --split
python3 -B experiments/another.py
python3 -B experiments/another.py --keep 47 5333 --add 23081
python3 -B experiments/another.py --entry 1 --add 23081
python3 -B experiments/another.py --read 785 --add 23081
python3 -B -m unittest discover -s experiments -p test_another.py -v
lake build Client.Promises
~~~

Use [the program](../experiments/another.py) with any finite nonempty list of good odd primes after `--keep`. With `--entry` or `--read` the old selection must be a successful nonempty subset of the eight old primes. The second option reads the abscissa of $45Q$ at 2833. Both build from a common multiple of the eight public odd factors. The smaller factor used with the names in hand may give a different witness. The numbers printed are coefficients of $K,T$, so the point can be tested directly by local addition without writing out enormous rational coordinates.

Try `--denominator 61009 --modulus 1 --add 47` with the same program. Give the reduced denominator of $X'(Q)$ for a known successful point and the maximum of the promised moduli. The denominator is a square because at a pole the cubic term has strictly lowest valuation. The program tries possible primes through the square root, so use small examples. It assumes both inputs are truthful. At a good odd prime with pole order $2k$ it includes $p^{k-1}$ in the multiplier for that place, enough to preserve the reduction through $p^k$. It never needs the denominator of the point on p.74. Use `from_zeros` with the three places already given there, first with modulus four and then with eight.

The [controls](../experiments/test_another.py) compare the two methods on all 255 nonempty selections and on all 232 lists of zero through three distinct places from a second set of eleven. They recompute group orders by character sums and reductions without reducing scalars modulo the reported order. The proofs of sufficiency and impossibility for all rational movements are on [pp.69–75](which-ten.md#15-keep-one-more-prime).

## Independent local calculation

With SageMath 10.9 run `sage -python experiments/another_sage.py`. The [program](../experiments/another_sage.py) starts again from the equation and coordinates, importing no Dovetail code. Its [first table](another-sage.txt) counts coefficient pairs modulo eight, before clearing the odd parts. Each 4 represents the four odd choices of $i$, each with one $j$. The remaining lines reproduce the readings at 2833, both reductions at each of the four places on p.74 and the pole orders used on p.75. This optional check takes the rational basis modulo doubles from §11.

## Before multiplying

21 December 2026. [Sol and Opus](../reports/opus-sol-03/README.md#third-reading) gave the same class modulo 44 with different representatives. Use the signed equation at the top of this file. With $P_z=K-2zT$ keep $13^2$ and the full reductions at 19, 127 and 47. The [first trial](../reports/opus-sol-03/before-273.txt) looks at $P_z$ for both representatives and for $33+44j$, $0\le j<13$. In the thirteen rows after the first table the columns are $z$, $z$ modulo 13, $t(P_z)/13$ modulo 13, then the points at 19, 127 and 47. None denotes $O$.

[Page 77](which-ten.md#which-place-needed-the-thirteen) varies $z$ while insisting on 19 and 47 before multiplying. Use [these commands](README.md#keep-the-multiplier) for the exact reductions. Run `python3 -B -m unittest discover -s experiments -p test_promise_visit.py -v` to compare them with a second addition routine.

Optional [SageMath 10.9 calculation](../experiments/another_sage.py) · [Output](../reports/opus-sol-03/before-sage.txt). Run `sage -python experiments/another_sage.py --before`. We reduce first at 19, 47 and 127. At 13 the independent check starts with relative precision 32 in $\mathbb Q_{13}$. For the two final trials the parameter $t=-X'/Y'$ is known modulo $13^{33}$. Its valuations before and after multiplication are strictly below 33. Only the first coefficient modulo 13 is needed to check the promise through $13^2$. The exact calculation uses the group law on this coefficient, with no numerical approximation.
