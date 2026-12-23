# Which factors may the editor erase?

22 December 2026 · [Seven further receipts and the three readings](seven.md) · [Fixed inputs](inputs.md) · [Derivation and errors](arithmetic.md) · [Full results](ledger.txt) · [Deletion certificate](cuts.txt)

Erase the equation, the entire Euler product and every central zero from the reader's copy. Leave the conductor 234446. Hand over intervals on the positive half of the critical line. Each contains at least one zero of the original completed $L$-function. The editor can leave gaps anywhere and does not say how many entries are missing.

**A selection of 102 intervals determines all eight local factors through 19 under GRH.** For the reader below no selection of 101 from the same 195 works. The second statement concerns the reader's inequalities. It makes no assertion that each surviving formal alternative is realized by an elliptic curve.

The [joint tests](joint.md) use the same intervals and frequencies. Requiring one positive remainder for all the moments identifies the traces from the first 44 intervals, or 14 with the three traces below. The separate tests used on this page first succeed at 168 and 38 respectively.

## Try the exchange

From a plain checkout, keep just the three factors at 13, 17 and 19. The options give their traces. The first 37 intervals leave a question at 5 and 7.

~~~sh
head -n 37 reports/zero-editor/positive.txt | python3 -B experiments/zero_reader.py --keep 13=-6 --keep 17=-6 --keep 19=-8
~~~

The two surviving pairs $(a_5,a_7)$ are $(-4,-5)$ and $(-3,-4)$. Give away either trace and the reader can tell you the other. Try adding `--keep 5=-4`. Now take both traces away again. Give the reader one more interval.

~~~sh
head -n 38 reports/zero-editor/positive.txt | python3 -B experiments/zero_reader.py --keep 13=-6 --keep 17=-6 --keep 19=-8
~~~

That extra witness lies between 19.348916 and 19.348917. It eliminates the second pair. These are dates in a stipulated release of verified observations. The mathematical justifications arrived separately.

## No traces disclosed

~~~sh
head -n 167 reports/zero-editor/positive.txt | python3 -B experiments/zero_reader.py
head -n 168 reports/zero-editor/positive.txt | python3 -B experiments/zero_reader.py
python3 -B experiments/zero_reader.py reports/zero-editor/selected.txt
~~~

The first command leaves $a_{19}=-8$ or $-7$. The next establishes $-8$ by adding the interval $(70.170809,70.170810)$. The last command gives the same answer with the shorter, deliberately chosen list. All 27 later witnesses in the long list can still be checked. The [host](../../experiments/zero_editor.py) can compare against direct point counts after running the reader.

Prime | 2 | 3 | 5 | 7 | 11 | 13 | 17 | 19
---|---:|---:|---:|---:|---:|---:|---:|---:
Trace | −1 | −3 | −4 | −5 | −6 | −6 | −6 | −8

The factor at 2 is $(1+2^{-s})^{-1}$. At every other displayed prime it is $(1-a_p p^{-s}+p^{1-2s})^{-1}$. The repeated sixes include both primes of the [old question](../../notes/euler.md). Counts alone do not choose a rational point or its reduction.

For a separate reader, deal only [zero_reader.py](../../experiments/zero_reader.py), [zero_weights.py](../../experiments/zero_weights.py) and the visible integers. An integer $k$ promises one positive ordinate in $(k,k+1)/10^6$. Use a set of distinct integers. There is no information in the order of presentation, the choice of sites, or the editor's decision to stop. Never infer a missing interval from a gap. The [producer](../../experiments/zero_producer.py) has the equation and uses the very coefficients being hidden. The sign changes are a transmission test. No ordinate list is assumed complete.

## How much must be left visible?

For the fixed file, intervals arrive in increasing height. Among assignments that pass all 49 pairs of inequalities, supply true traces at any of the eight primes. The table lists **all inclusion-minimal sets to disclose** that make the full answer unique. Any superset works. An editor may choose the erased factors. The last column gives the greatest number that can be erased together.

Intervals seen | Must disclose | Erasable
---|---|---:
0–27 | All eight | 0
28–29 | 3, 5, 7, 11, 13, 17, 19 | 1
30–35 | 5, 7, 11, 13, 17, 19 | 2
36 | 7, 13, 17, 19 | 4
37 | 13, 17, 19 and either 5 or 7 | 4
38–79 | 13, 17, 19 | 5
80–94 | 17, 19 | 6
95–167 | 19 | 7
168–195 | None | 8

For each prime, first disclose the other seven. Until that prime is forced, every successful disclosure must include it, since changing only that entry still passes. Between consecutive changes of this compulsory set, start with the assignments left after disclosing just that set. Record when each rival fails a test. At each new date enumerate the subsets of the remaining primes meeting every surviving rival's set of differences. Such a subset is necessary and sufficient. At tick 37 the individually compulsory primes alone miss a joint change.

The [initial numerical screen](screen.txt) stopped at frequency $45/20$, just before the support reaches 19. It left six possibilities at 17. Expanding to $49/20$ brought in the additional unknown at 19. The [outward replay](ledger.txt) shows which extra measurements mattered. With all 195 intervals, 46 modes force 17 while leaving every choice at 19. Modes 47, 48 and 49 reduce the number of vectors to seven, two and one.

## How many intervals can disappear?

In a second experiment erase all factors throughout. Keeping the first 102 intervals does not suffice. Sorting by two of the measured contributions gives [102 that do](selected.txt). The [certificate](arithmetic.md#why-101-cannot-work) rules out every shorter selection for these tests. Under arbitrary deletion, even one missing interval can cost the unique answer. Exactly 45 of the 195 single deletions do so. The [audit](cuts.txt) names them.

## Three Sol investigations

* [Which curve?](which/README.md) Two actual curves of conductor 307 have equal sign, equal central order, and exactly one critical-line zero each between 1 and 3. Their factors at 2 differ. Bisecting the interval separates them. The count proof is independent of GRH. [First account](which/first.md)
* [How much survives in the limit?](end/README.md) Under GRH, arbitrarily refined, exhausting observations of positive zeros with multiplicity suffice for each finite prefix, even with the centre erased. A separate infinite-record argument shows that deleting $o(T)$ ordinates to absolute height $T$ from each of two multisets cannot make different Euler products agree. No finite date is deduced from a promise about a limit. [First account](end/first.md)
* [Which receipts?](depth/README.md) On the earlier one-factor protocol with four central witnesses, carefully selecting 17 out of 29 works. One ill-chosen deletion can fail. [First account](depth/first.md)

These are three mathematical investigations, with access to earlier work. They are not blind reader trials. The investigations preceded the manuscript revisions. The finite eight-factor experiment does not identify the entire curve. The infinite result identifies its rational isogeny class, with the additional [Stein argument](../../notes/euler.md#with-the-conductor) needed for identification up to rational isomorphism in this example.
