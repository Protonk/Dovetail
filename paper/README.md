# Which Ten?

[Read the paper](which-ten.md) · [Typeset copy](which-ten.pdf) · [First reading and corrections](../reports/which-ten/README.md) · [First visit on the descent](../reports/fable-02/README.md) · [Fable's square test](../reports/fable-03/README.md) · [Earlier work on this equation](../notes/which-ten-sources.md)

**Can one rational point supply all four replies?** Try the two starting points on the first page. Then read [Wiles's statement, pp.1–4](https://www.claymath.org/wp-content/uploads/2022/05/birchswin.pdf). The equation and order conventions on pp.2–3 of our paper let you go directly from his $N_p$ to the two classes at 17 and their consequences for the Taylor series.

| Pages | Question |
|---|---|
| 1–3 | What do the four points imply about rank and vanishing? |
| 4–7 | Why do exactly ten replies work? How can we set the first three replies successively? |
| 8–10 | Why do 31 witnesses account for 40 prime ideals? How do four points determine the 2-Selmer group and the class group? |
| 11 | Which 23 prime ideals can the restricted search never reach? How do the original signs detect the same quotient? |
| 12 | Can one square test decide reachability before searching? What does a character of order four see? |
| 13–14 | Which fourteen replies at 19 are possible? Must every sign relation have a multiplier? |
| 15 | What can differ between two groups of order 492? |
| 16–18 | Can the same finite list of local replies admit a different answer on another curve? |
| 19–20 | Why does some finite set see the whole rank? Which functionals can be prescribed? |
| 21–22 | What would a nonzero second derivative have to produce? |
| 23 | What can be replayed independently? |

## What to replay

Run these commands from the repository root. The first computes [the classes and normalizations](../notes/directions-run.txt) directly. The next two check the [31 witnesses](../experiments/cover_primes.py) without a supplied root list, then [enumerate every root](../reports/opus-sol-02/run.txt) and test the restriction at 5. Then check the [three predictions](../reports/fable-03/first-run.txt) and [two ways of reading a point](../reports/fable-03/points-run.txt).

The next three check the [older linear proof and 43,200 records](../reports/fable-02/descent-run.txt), the [root inventory and ideal classes](../reports/fable-02/audit-run.txt) and the [fourteen replies](../reports/fable-02/ray-proof.txt). Then construct a [twist for each of 86,400 requests](../reports/fable-02/prescribe-run.txt). The two earlier checks follow. One assumes the archived forty-row transcript. The other rebuilds the twist points and checks the finite group calculations independently of the visitor's code.

~~~sh
python3 -B experiments/directions.py
python3 -B experiments/cover_primes.py
python3 -B experiments/parents.py
python3 -B experiments/parent_character.py
python3 -B experiments/half_ideal.py
python3 -B experiments/which_descent.py
python3 -B experiments/descent_audit.py
python3 -B experiments/fourteen.py
python3 -B experiments/prescribe.py
python3 -B experiments/dovetail_check.py notes/euler-more-run.txt
python3 -B experiments/which_ten.py
python3 -B experiments/strip.py
./scripts/check.sh
~~~

Compare the [visitor's output](../reports/which-ten/visitor-run.txt), [independent calculation](../notes/which-ten-run.txt) and [complex endpoints](../notes/strip-run.txt). See [the error proof](../notes/strip.md), [the old rank argument](../notes/last-prime.md), [the conductor test](../notes/euler.md) and [two records on one twist](../notes/two-tuples.md). Try the [halves with rational abscissas](../experiments/test_directions.py) and the [changed sign at 17](../experiments/test_which_ten.py). The [ledger](../CLAIMS.md) gives the hypotheses.

## Which parts are in Lean?

For §9 the key statements are `Reports.fixed_iff`, `Reports.equal_iff` and the family application `allInputs`. Under soundness, monotonic accumulation and eventual attainment, the reports are fixed from a date exactly when both true values have been reached there. Universal equality is equivalent to eventual permanent agreement on each input. For §7, `Reader.finiteUse` gives transcript preservation from agreement on the finitely used queries, and `Reader.noYes` gives the obstruction **assuming** matching rivals. The arithmetic constructions supply the premises on paper.

| Lean source | What is checked |
|---|---|
| [Chase](../Dovetail/Chase.lean), [Finality](../Dovetail/Finality.lean), [client](../clients/Client.lean) | Contact, crossing, joint attainment, permanence, the signed remaining difference and conditional examples |
| [Reader](../Dovetail/Reader.lean), [Recognition](../Dovetail/Recognition.lean) | Finite use and transfer, exclusion from a nested observation prefix, reuse of an exclusion |
| [Revision](../Dovetail/Revision.lean) | Online equality display, interval of agreement, necessity of two changes on some legal history |
| [Signs](../Dovetail/Signs.lean), [Unsigned](../Dovetail/Unsigned.lean) | Finite sign choices and their transfer, the squared identity for the integer recurrence and ambiguity of shorter observations |

The [offline script](../scripts/check.sh) builds the client, checks modules and audits named declarations for `sorryAx`. None of these files proves the curve-specific arithmetic, Hilbert reciprocity, the two theorems, the Chebotarev argument or any numerical enclosure. The cited external Lean submissions have their own dependencies and hypotheses.

## Rebuilding the typeset paper

The Markdown is the source. The PDF build is optional and separate from the offline checks. With Pandoc 3.12.1 on the path and Python 3.12 with `typst==0.15.2`, `reportlab==4.4.9` and `pypdf==6.10.0` installed, run `python3 paper/typeset.py`. Typst lays out Pandoc's equations and tables. ReportLab draws the running heads and folios. The PDF metadata can include the build time.
