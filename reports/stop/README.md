# When May I Stop?

[Paper](../../paper/when-may-i-stop.pdf) · [Manuscript](../../paper/when-may-i-stop.md) · [Inputs](before.md) · [First combined run](first.txt) · [First reading](reader.md) · [Ledger](../../CLAIMS.md#when-may-i-stop--23-december-2026)

The paper gives its arguments directly. Its reader needs no proof software. The checks below distinguish what was proved in each kernel, what was calculated on the given inputs and what requires external mathematics.

## Reproduction

Run at the repository root.

~~~sh
python3 -B experiments/stop.py
python3 -B -m unittest discover -s experiments -p 'test_stop.py'
./scripts/connections
lake build Client.Stop
python3 -B experiments/printed.py --show when-may-i-stop
python3 -B experiments/printed.py --paper when-may-i-stop
./scripts/check.sh
~~~

The [calculation](../../experiments/stop.py) performs both circle experiments, the six stages of the score estimate and the [release for 389](../../experiments/dated389.py). The [controls](../../experiments/test_stop.py) compare the whole run with the saved record, the two drawings with their generating functions, the table entries with exact fractions, and the printed enclosures with the outward-rounded results. The last control also changes the release date of the positive coefficient. The [typesetting instructions](../../paper/README.md) apply with `when-may-i-stop` as the article argument.

## Scope

* **Abstract and introduction, pp. 1–2.** The criterion for a final pair is [signed_close](../../Dovetail/Finality.lean). Under soundness, accumulation and eventual attainment, [allInputs](../../clients/Client.lean) gives the equivalence for a family of searches. Its quantifiers allow a different date for each curve. If the reports agree permanently from some date, monotonicity makes every earlier agreement final as well. The arithmetic construction of the searches is external to these proofs.
* **Starting positions, pp. 3–4.** [Rocq](../../clients/Stopping.v) specializes [the two deadlines](../../Dovetail/Seam.v) in turns with $z=16/55$, $e=2/55$, $d=1/55$. It verifies the start $15/55$ and proves the failure for every finite horizon at zero with $z=9/31$, $e=1/31$. The full record keeps both the integer cuts and the open unit cells following them, represented by their midpoints. All boundary crossings are at integers. In a word `.` is outside, `=` at the disputed edge and `+` inside. Each period includes the initial position and readings after the first yes. `None` means no hit in the complete period. The proofs concerning length use finite additivity for intervals and zero length for finite sets.
* **Recovery, pp. 5–6.** [Replay](../../Dovetail/Replay.v) supplies the finite construction and criterion under complete enumeration and decidable equality of records. The on-paper definition on the image also covers arbitrary sets. A promised compatible input suffices for the enumerative search. The counting result assumes a deterministic record for each original, equal priors on the originals and independent fresh randomization. No probability assumption enters the stopping dates.
* **Estimated scores, pp. 7–8.** [Stopping](../../Dovetail/Stopping.lean) uses any consistent closed interval of possible limits and any nonnegative future error allowances with the largest first. Every continuation respecting the allowances around a single compatible limit is permitted. The proof constructs continuations realizing either extreme next reading. It gives both stopping thresholds and the optimal radius given a midpoint and half-width. [The client](../../clients/Client/Stop.lean) uses sixteenths. It checks the interval through stage 2, the rival extension and the permanent positive sign after stage 3 given the indicated interval. The paper derives the interval model and convergence from the prescribed errors.
* **Reports, pp. 9–10.** [Finality](../../Dovetail/Finality.lean) proves the signed identity, its monotonicity and the finality criterion. [Chase](../../Dovetail/Chase.lean) treats contact and crossing. [The two dates](../../notes/finality.md) gives the computational equivalences and the scope of a uniform statement. The observer may simulate a fixed effective schedule from the beginning. Running until the signed difference equals an upper bound strictly above the truth will not terminate. A mere equality answer does not supply the inputs required for that search unless it implies the actual signed difference.
* **Arithmetic, pp. 11–15.** [The construction](../../notes/arithmetic.md) explains the underlying searches. They run on full signed equations of nonzero discriminant. The universal rank assertion is used as an explicit hypothesis in the last comparison. The [pre-existing calculation](../../notes/389.md) and [its date order](../../notes/389-run.txt) supply the evidence on the individual curve, independently of that hypothesis. See the [finite checks and descent](../../notes/small.md#can-either-side-finish) and [period exclusion](../../notes/four.md#a-successful-purchase).

The printed Lean comparisons cover the two mark identities on p. 4 and the signed difference on p. 9. [The reader](../../experiments/printed.py) parses the former as integer arithmetic and expands the definitions of $D,d_t$ for the latter. [Mutations](../../experiments/test_printed.py) change one at a time. No claim of formal verification of prose, of a translation between kernels, or of the external elliptic curve theorems is made.

## Arithmetic inputs and dates

Sources use the [pinned editions](../../sources/README.md). Wiles [WILES@2] and [WILES@4] gives the question and the result in orders zero and one. Stein [STEIN@9]–[STEIN@11] gives the two searches and heights, printed pp. 3–5. The coefficients and symmetry use [STEIN@12]–[STEIN@14], printed pp. 6–8, with local signs from [PARITY@5]. The descent bound is Brumer–Kramer as stated in [KSW@5], Prop. 3.1. The class group calculation uses the cubic Minkowski bound. The period normalization and denominator are [NUMSYM@1] and [NUMSYM@4]. These are imported results. No private file is required by the checks.

The equation is $y^2+y=x^3+x^2-2x$. Take $c=2\pi/\sqrt{389}$ and the completed function $F(s)=c^{1-s}\Gamma(s)L(E,s)$. Use sign $+1$ and $u_j=F^{(j)}(1)/(2j!)$. [The enclosure](../../experiments/small.py) uses 48 terms, $10^{-16}$ directed rounding for products, and mesh $1/64$ through 32. With $q$ an upper enclosure of $e^{-c}$, pay $2q^{49}/(1-q)$ for the remaining series and additionally $8q^{32}/(1-q^{32})$ for the remaining integral at order two. The intervals in millionths are $[371891,387582]$ at two and $[-4,5]$ at zero. The latter remains unresolved numerically.

All dates are relative to the supplied information. The point and coefficient reports first read $(2,2)$ at stage 1. Descent caps rank at stage 3. The low-order theorem permits certification then. Using the period route permits it at 4. With the rank assertion admitted, the equality of reports suffices at 1. Delay only the enclosure of $u_2$ to 6. With equality, the rank cap and the points then fix both target integers by 3, but the analytic search has produced no qualifying report until 6. The two records have identical final pairs. [The schedule test](../../experiments/test_stop.py) keeps the independent upper and lower bounds distinct from the search entries throughout.
