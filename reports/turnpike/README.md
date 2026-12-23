# Which bill can I send?

22 December 2026. [Take the page](page.md) before reading further. No distribution on the hidden ruler. The seller has all the marks. The buyer has all pair distances with multiplicities and can buy an additional report. A bill is a function of the seller's marks. It can be determined before we know their names.

## What the three readers saw

The host already knew two rows and had tried local tests. [Before the joint replay](before.md) records that information. Three fresh Sol agents received the same mathematical [page](page.md) at separate desks. We kept the [handoff times in UTC](times.csv) and all first accounts before asking for further checks. The mathematical first answers were preserved even where they failed.

| Desk | First | Follow-up |
|---|---|---|
| Author | [Two compatible bills](author-first.md) | [Overlaps and all equally spaced triples](author-test.md) |
| Reader | [The discarded branches matter](reader-first.md) | [Largest remaining distance, with the cost of each refusal](reader-test.md) |
| Auditor | [A proposed presence test](auditor-first.md) | [What subtraction had hidden and what a displaced mark costs](auditor-test.md) |

Both rivals have one, two, zero, zero, one, zero, one and zero equally spaced triples at spacings one through eight respectively. That second check still lets the buyer send the wrong bill. The auditor's difference of histograms gave one *extra* copy of 01010. Count the starts before subtracting. The extra copy makes two against one. Both have the pattern. The palindrome 11011 really is present against absent. The class of 00011 works too.

After the first accounts the reader checked the exhaustive file in Rocq, the author the two ends and the auditor the price estimates. They had access to the project for those proofs. After we had the first three papers the reader checked the diaries and the auditor the adjacent changes. Those later checks carry no claim of independence from the earlier work.

## A file and a verdict

Run `python3 -B experiments/turnpike.py`. Compare [the saved replay](first.txt). Start at zero, retain reflections and use no rounding in the search. At each node every distance between two placed marks has already been deducted exactly once. A zero in the deficit column means an attempt to place a mark twice. The largest residual distance must run to an outside endpoint or its missing end would have a larger remaining distance. Thus the two children cover every completion. A new mark strictly decreases the number of unused copies. An empty residual gives exactly the required bag. This check agrees with enumeration by subsets in [run_distances.py](../../experiments/run_distances.py).

[TurnpikeFile](../../Dovetail/TurnpikeFile.v) checks the filter on all $\binom{16}{7}=11440$ increasing interiors and proves coverage and soundness with multiset equality. Its input is this file, after translating the leftmost mark to zero. [TurnpikeStrips](../../Dovetail/TurnpikeStrips.v) counts every overlapping occurrence. The two implementations choose opposite bit orders to name the classes. Both retain exactly reversal at fixed width. The two lists of candidates also use different orders. [TurnpikeJoin](../../Dovetail/TurnpikeJoin.v) uses the actual marks from the exhaustive theorem.

There is no time variable hidden in the width. With the file fixed, the first report deciding the bill is at width five. Direction remains open even at full width. The reader can certify the bill when the completeness proof and the report are both available. The date the proof is delivered need not be the date the strip was sent.

## When a million zeros cost nothing

For each binary pattern $p$ count it in both orientations of a word, obtaining $Q(p)$. A palindrome gets two counts per occurrence. Write $E(p)$ for how many of the two inward ends start with $p$. The empty pattern occurs in every gap including both outside gaps, per orientation. Subtract $Q(0p)+Q(1p)$ from $Q(p)$ to recover $E(p)$.

For equal lengths and equal numbers of ones, [turnpike_word_ends](../../Dovetail/TurnpikeEnds.v) proves equivalence of the full profiles through $k$ and the following two comparisons. Compare the inward ends through length $k-1$, and compare strips of lengths two through $k$ starting and ending in one. To reconstruct the missing counts proceed by length, first recovering the patterns with one unmarked end, then those with two. Symmetry and the extension formula are proved on overlapping occurrences in concrete words. The shorter end counts follow by truncating the two longest inward words, with repetition. At $k=0$ the report is empty.

Encode a strip between two marks by the tuple of gaps inside it up to reversal. Enumerate all such pairs of span less than $k$. A singleton contributes the empty tuple once per mark. Record the two inward ends as two sorted lists of relative coordinates, keeping their lengths implicit in $k$. This is the representation in `signature`. Equality is equivalent to agreement on the original experiment. Neither part suffices on arbitrary words of the same span and weight. At width two compare marks $(0,1,4)$ and $(0,2,4)$ for identical ends. At three compare $(0,1,3,5)$ and $(0,2,3,5)$ for identical marked strips. These controls do not assume a common distance bag.

**Consequence of the external listing theorem.** Theorem 1.1 [BUHAI@2] [BUHAI@7] supplies deterministic enumeration in polynomial time in the bit length of a **list** of natural distances. Use its special case of nonempty, positive distances. Coincident marks are then excluded. Every normalized coordinate is one of the distances or zero. The theorem bounds the entire output. For any fixed polynomial-time target with comparable outputs, compute the two entries above for each realization and group equal entries. Reject an inconsistent file. A mixed group supplies rival witnesses. If no group is mixed, each feasible report determines one target value. The partition refines with increasing width by the full-report equivalence. At width $D+1$ the word itself survives up to reversal. Report impossibility if that still leaves a conflict. Otherwise binary search from zero through $D+1$ takes $O(\log(D+2))$ trials. Each uses at most quadratically many pairs per realization, with at most linearly many binary gaps per pair. This gives a polynomial-time test for the **first sufficient width**, even for a target other than the bill. It does not require receiving an exponentially long literal strip file.

The external [Lean specification](https://github.com/raresbuhai/ai-papers-lean-turnpike/blob/078ff29e8059ac767db5ac0997a88d94324d6e1a/Turnpike/Challenge.lean#L228-L257) and [proof entry point](https://github.com/raresbuhai/ai-papers-lean-turnpike/blob/078ff29e8059ac767db5ac0997a88d94324d6e1a/Turnpike/Solution.lean#L20-L24) were inspected. The challenge file leaves the statement open by design. The solution invokes the algorithm, its running time and its enumeration proof. We did not rebuild that development. Our local listing code is elementary and can branch exponentially. The complexity conclusion uses the imported theorem, independently of the four-row proof. We make no priority claim.

**Stretch control.** Multiply all the distances by $a>0$ integral. Every possible mark divides back down because it appears as a distance from zero. Through width $4a$ a marked strip spans at most three old spacings, and the first and last four old letters agree between the displayed A and B. Both entries therefore agree. At $4a+1$ the stretched 11011, with its ones spaced according to the old marks, separates. The proof uses the marker at zero. The test includes $a=10^{30}$ without building the words.

## Two uses of the pencil

[TurnpikeNoise](../../Dovetail/TurnpikeNoise.v) distinguishes two hypotheses.

* When measuring integer distances with absolute errors at most $e$, the signed residual for a triple moves by at most $3e$. For $6e<1$, the observed residual lies within $3e$ of zero iff the integers add. At equality two different triples can give the same residual. Rounding the three measurements individually works up to $2e<1$. Theorem 15 [WABIT@10] treats representatives, multiplicities, separation and a general additive gap. We use only its gap argument, on a given triple. No stochastic independence or claim of unique reconstruction.
* When integer labels are within $e$ of real distances, $3e<1$ transfers every true addition to the labels. For each compatible assignment the labels from the leftmost site give an increasing grid realizing every label. The drawer does not reveal that assignment. The corresponding price changes by at most $e$, since either winning site can be tried on the other ruler. Conditional on the grid report, a half-unit margin suffices. Nine itself fails for arbitrarily small positive $e$ by moving the winning mark. The two ties and a missed lower bound are retained in the proofs and replay.

[Lean's joint client](../../clients/Client/Turnpike.lean) combines the centre, transfer and table statements on the listed rows. Its premises supply an optimal centre, common units and a price bound. Rocq separately certifies exhaustiveness. `python3 -B experiments/printed.py` checks the registered displays against the individual clients. These are independent proof obligations. Neither kernel reads the other's proof terms or certifies all the surrounding prose.

## Visits or changes

Run `python3 -B experiments/diary_strips.py` and compare [the four permissions](diary.txt). A visit is one letter. The marker word includes both endpoints. The change word omits them. [TurnpikeDiary](../../Dovetail/TurnpikeDiary.v) reinstates the separate run inventories, which remove both reflections, and computes complete histograms at each smaller allowance as well as the first separating one. Without permission to rename or reverse, agreement is ordinary $k$-abelian equivalence [KABEL@1]. Each permission applies independently to each strip.

[TurnpikeChanges](../../Dovetail/TurnpikeChanges.v) proves the exact conversion from strips with both permissions to reversible changes, including the equal-length hypothesis. Replacing each letter by $a$ copies makes the first separating length $(k-2)a+2$ for $k\ge2$. Both kernels check the minimum length to touch $k$ blocks and its equality case. The counting argument on page 24 uses all offsets and both implications. The control exhausts all pairs of words of common length up to five at stretch factors two and three. The two bills differ by $a$ visits, still $1/17$ of the duration. If distances are decoded from reset shares, the price in absolute precision changes with the duration as well.

[The next experiment](chebyshev.md) asks what can be learned by retaining the response to every single step.
