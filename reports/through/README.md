# When may I pretend a lower bound is exact?

22 December 2026 · [The question from Opus](../opus-03/README.md#change-one-word-in-rues-rules) · [Survey of the project](survey.md) · [Ledger](../../CLAIMS.md)

Try this with a second reader. Give them the old file on the curve of conductor 53771. At five sites the only available report is “at least 9”. Let them write **9 at all five**. They can even build a series that agrees with every old mass and says exactly that.

| Site | 50 | −50 | 175 | 75 | 550 |
|---|---:|---:|---:|---:|---:|
| Their series | 9 | 9 | 9 | 9 | 9 |
| Our next two measurements | 9 | 9 | 9 | $\ge11$ | 10 |

Now ask the reader how many of the 100 unit classes $u\bmod125$ give each answer at $25u$. Let them keep their series. They get **every count right**. Fifty give 8, forty give 9, eight give 10, two give at least 11. The two remaining classes in their file are 17 and 83. Ours are 3 and 97.

They could have certified the counts before building any series. Just two of the old lower bounds force simple roots on two residue classes. Within each class distance to the root determines the answer. Moving the root merely permutes the answers. This works at every finite precision. There is no need for a probability law on the hidden root.

Even the uniform choice of sites can be relaxed. [Exactly one balance is needed](digits.md#how-much-uniformity-do-we-need) to make the law independent of the completion. Each reflected pair in the two exceptional branches must have the same total weight. Either member can carry all of it.

## Give the sites back their names

[One number for all the readings](digits.md) is the main result. Even with **all 3125 old masses fixed exactly**, the central vanishings and the ordinary reflection, every possible valuation function on $5\mathbb Z_5$ among integral formal completions is described by one $d\in\mathbb Z_5$. Every $d$ occurs. In the two exceptional classes the reading is $9+v(d-R(u))$, with $R$ computable from the old file. On either class each table of $R$ is a permutation after removing the common first digit of the site. Reflection identifies the two tables.

This gives the reader a different way to continue. Write a single congruence on $d$ for each further lower bound. For an exact reading cross out one smaller ball. Every further level of exact masses buys precisely one more digit of $d$. The [new calculation](calculation.md) on the actual curve gives $d=5\bmod25$. The series that guessed five nines used $d=4$. Already the old file rules out 75 and 550 both reaching 11 in the same series, even though either could individually be a root.

The families here describe the freedom of a reader with stipulated data. We realize the alternatives by integral series. We have one actual curve. Its arithmetic is a much stronger requirement.

## Three other crossings

* [Two rooms with no common series](change.md). At 5 and 10 take two floors that are incompatible with ordinary reflection. They force an exact 6 at 25. We can change the series, enforce reflection, lose both old roots in the rational 5-adic disc and keep the new digit. Drawing uniformly again changes a joint law. A single relation in the new coordinates recovers the transported table.
* [An outside witness](zeros.md). Under GRH the 37th visible interval for Stein, near 19.029, certifies exactly 24 simple zeros in $[3.5,15.2]$. The cost of an extra occurrence exceeds the entire remaining allowance. The test vanishes at the centre.
* [What the first size leaves open](layers.md). In the 5-primary Tate–Shafarevich groups on 53771 restriction through $r$ more layers has image exactly the subgroup of $5^r$ multiples. The unknown base exponent cancels. On shallow finite Selmer groups a guess about it can give a wrong index.

[The sweep](survey.md) follows this question from the private games through the three papers and their later readers. It includes the connection with Toromi's rule for changing reference paths. A reading can survive a change if we bound the discrepancy at that reading. An exact reading need not reconstruct the old state or settle the date of the last revision.

## Who saw what

Three fresh Sol agents worked as investigators with access to the existing project. These were open investigations, outside the blind detective sittings. Their first accounts were saved before follow-up. Times are Pacific standard time on 22 December.

| Desk | First account | Where it led |
|---|---|---|
| Analytic | [10:05:20](first/analytic.md) | Suggested a divided difference. Tested 5 and 10 independently of the measure desk. On follow-up turned to unused weight on the zero file and found the individual simplicity test. |
| Measure | [10:05:23](first/measure.md) | Gave the two floors and the exact 4 at 15. Extended to 25, where the reading alone settles order two, and compared the two joint digit tables. |
| Layers | [10:05:31](first/layers.md) | Asked for the missing absolute size. Found the two reduction kernels and the description of restriction and norm. The first account's growth distinction is resolved by the full table of precisions. |

The [host's prediction](before.md) followed the first reports. The [three lift attempts](calculation.md#three-attempts) came next. The closed-band test, reflected substitution, choice of stand-in and all-level parameter argument are subsequent work. None was a blind prediction of the new digits. The old reader and three manuscripts are unchanged.

## Replay

~~~sh
python3 -B experiments/through.py
python3 -B experiments/through_zeros.py
python3 -B experiments/through_digits.py
python3 -B -m unittest discover -s experiments -p test_through.py -v
./scripts/connections
~~~

The three records are [finite tables](finite.txt), [zero prices](zeros.txt) and [integer lifts](digits.txt). The tests replay them in full. Rocq checks [the integer and permutation rules](../../Dovetail/Receipts.v#L243) and [the specific congruences](../../clients/ThreeFours.v#L46). The series, arithmetic hypotheses, estimates and identification of the permitted completions are mathematical arguments above. The general offline check is `./scripts/check.sh`.
