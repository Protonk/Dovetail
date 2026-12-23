# Reading the release

**External to the Dovetail checks.** The reading copy is [openai/math PR 10](https://github.com/openai/math/pull/10), commit [da599f2cecbc41da346df8a6f7af76ef37f27771](https://github.com/openai/math/tree/da599f2cecbc41da346df8a6f7af76ef37f27771). We inspected statements, selected arguments and Lean interfaces. No external proof was compiled or used in the Dovetail build.

The supplied [alphaXiv PDF](https://www.alphaxiv.org/abs/2612.birch-and-swinnerton-dyer-rank-conjecture.pdf) and the Git rank PDF had identical bytes on acquisition, SHA-256 `3f159abc3488649cae83cd96397c596d8ed66684a8a33dc85411d2880c05e465`. Both have **896 pages**. We have no authenticated copy of the 893-page version described in the invitation. The following crosswalk uses subject matter, without assuming a constant page offset. Printed and one-based PDF page numbers coincide at the cited locations.

| What to look for | Pinned edition |
|---|---|
| Rank equality over the rationals | [OAIRANK@1] OpenAI, [Theorem 1.1](https://github.com/openai/math/blob/da599f2cecbc41da346df8a6f7af76ef37f27771/preprints/On-the-Birch-and-Swinnerton-Dyer-Conjecture-for-elliptic-curves-over-Q-December-19-2026/paper.pdf#page=1), 19 December 2026. Wiles gives the formulation [WILES@2] and distinguishes the leading-coefficient formula in Remark 1. |
| From points, from vanishing | [OAIRANK@2] Theorems 1.2, 1.3. The two directions are stated separately. |
| [Stopping at agreement](computing.md) | [OAIRANK@892] [Corollary 16.9](https://github.com/openai/math/blob/da599f2cecbc41da346df8a6f7af76ef37f27771/preprints/On-the-Birch-and-Swinnerton-Dyer-Conjecture-for-elliptic-curves-over-Q-December-19-2026/paper.pdf#page=892) and [OAIRANK@893] [Determining the rank](https://github.com/openai/math/blob/da599f2cecbc41da346df8a6f7af76ef37f27771/preprints/On-the-Birch-and-Swinnerton-Dyer-Conjecture-for-elliptic-curves-over-Q-December-19-2026/paper.pdf#page=893). The proof goes on to compute generators. |
| Joint image and congruences, requested p.4 | [OAIRANK@3] Example 1.4 *Restricting to two curves*, last paragraph on p.3, translation and two bounds p.4 |
| Two graphs of Frobenius, requested Example 1.4 | [OAIRANK@5] Example 1.5 and the evaluation map just below it |
| The inequality used here | [OAIRANK@17] Theorem 2.8, [OAIRANK@21] proof of 1.2 and start of Proposition 3.1 |
| What a chosen family supplies | [OAIRANK@32] Def. 3.10, Lemma 3.11, [OAIRANK@36] equation (3.5), [OAIRANK@118] §4.1 and [the formal inputs](../reports/third-direction/source.md) |
| [Which diagonal did we measure?](rectangles.md) | [OAIRANK@190] §4.6.2.7, [OAIRANK@191] vertical midpoints, [OAIRANK@192] four-point comparison and sign expansion, [OAIRANK@193] disjoint copies, [OAIRANK@217] repeated shifts. Here the parameters are log variances. |
| [Which transports must work together?](../reports/third-direction/shift-lifts.md) | [OAIRANK@198] Theorem 4.63, [OAIRANK@205] Definition 4.66, [OAIRANK@210]–211 joint representatives, [OAIRANK@215]–217 live rotations, Definition 4.82 and repeated shifts |
| [Who needs the angle?](orthogonality.md) | [OAIRANK@128] §4.4, [OAIRANK@337] Def. 5.19, [OAIRANK@452] Cor. 7.32 and [OAIRANK@476] its proof. [OAIRANK@481] §7.6.2 uses the Gram identity. Compare [OAIRANK@484] with [OAIRANK@488] and [a pair of formal tests](../reports/third-direction/source.md#one-direction-or-all-combinations). |
| From a dimension to the two estimates | [OAIRANK@338] Prop. 5.20, [OAIRANK@382] interpolation, [OAIRANK@430] Prop. 7.9, [OAIRANK@452] Thm 7.29, [OAIRANK@482] Def. 7.47, §§7.6.4–7.6.7, [OAIRANK@498] §7.8 through p.505. [Read with three directions](three-labels.md). |
| [The price of uniform shifts](origins.md) | [OAIRANK@15] Definitions 2.3, 2.5, [OAIRANK@18] Example 2.11 to Lemma 2.13, [OAIRANK@19] Proposition 2.16 pp.19–20 |
| Return at one prime and comparison at a second | [OAIRANK@828] Ch.14 *Local conditions for recovering a point*, Theorem 14.3 pp.828–829 |
| Rationality and independence | [OAIRANK@873] Ch.15 *Construction of independent rational points*, Theorem 15.1, §§15.5–8 pp.880–888, proof of 1.3 p.888 |
| The analytic companion cited as [36] in the rank paper | [OAIRH@3] Corollary 1.4 and [OAIRH@981] Theorem 12.3 |
| Finiteness over number fields | [OAISHA@1] Theorem 1.1. Its first reduction uses finiteness at each fixed level and seeks a bound on element orders. |
| What else is in this release? | [OAITATE@1] Positive characteristic. [OAI386] distinguishes the formalized scopes from the stronger claims in the two companion manuscripts. |

## Open a passage

The [catalogue](../sources/README.md) and [manifest](../sources/manifest.json) give immutable download locations, file hashes and both page systems. All four PDFs, TeX sources (including six figure files for the Tate paper), the guide, selected declarations and three comparator statement/configuration pairs were acquired under the ignored cache. In a new copy with curl and Poppler, fetch only the keys wanted.

~~~sh
./scripts/fetch-sources OAIRANK OAISHA OAIRH OAITATE OAI386
./scripts/read OAIRANK 21 --render
./scripts/read OAIRANK --file 2 --find 'Uniform lower bound for the score'
./scripts/read OAI386 --file 3
./scripts/read --check
~~~

For [the formalization guide](https://github.com/openai/math/blob/da599f2cecbc41da346df8a6f7af76ef37f27771/lean/docs/386.md), file 1 is the guide. Files 2–7 are `WeakBSD`, `EllipticRank.Statement`, `EllipticRank`, `BSD.RADCOM` and the comparators for abelian varieties and rational elliptic curves. Files 8–13 are the three challenges and their configurations.

### Is a local check cheap?

No reliable cost estimate yet. The full pinned `lean/` tree contains 235,902 Lean source files. We acquired a [sparse selection](../sources/release-paths.txt) for reading. To reproduce that **separate** checkout in an empty cache from the Dovetail root, with network access,

~~~sh
mkdir -p sources/local/oai
dest=sources/local/oai/math
rev=da599f2cecbc41da346df8a6f7af76ef37f27771
git init "$dest"
git -C "$dest" remote add origin https://github.com/openai/math.git
git -C "$dest" sparse-checkout set --no-cone --stdin < sources/release-paths.txt
git -C "$dest" fetch --depth=1 --filter=blob:none origin "$rev"
git -C "$dest" checkout --detach "$rev"
python3 -B scripts/release-scope.py
~~~

[The scan](../scripts/release-scope.py) follows simple lines importing OAI modules. It stops at the first missing file on each path. These are observations of this selection, with no estimate of the remaining dependency sizes.

| Entry under OAI.NumberTheory | Local modules reached | Distinct missing OAI imports at the boundary |
|---|---:|---:|
| EllipticRank | 6,816 | 46 |
| BSD.WeakBSD | 13,309 | 239 |
| ShaFiniteness.Comparator | 4,285 | 53 |
| ShaAV.Comparator | 4,825 | 53 |

The host has Lean 4.33.1, about 143 GiB free when inspected, and none of `comparator`, `landrun` or `lean4export` on PATH. The release pins Lean 4.34.1 and mathlib `d13f23b723b8a846827a245b89c10fc7d3f11612`. The [build notes](https://github.com/openai/math/blob/da599f2cecbc41da346df8a6f7af76ef37f27771/lean/README.md) flag a Linux mapping limit. A first pilot belongs in an isolated environment with a complete checkout, that toolchain and the locked dependencies. Measure the statement module first, then the closure of `EllipticRank.upper`. Budget disk, peak memory and time before scheduling the full [comparator run](https://github.com/openai/math/blob/da599f2cecbc41da346df8a6f7af76ef37f27771/lean/ComparatorChallenges/README.md). Preserve a diff if updating dependencies. The permitted axiom lists name `propext`, `Quot.sound` and `Classical.choice`. A configuration is no record of a successful run.

### What did the sources actually say?

* [EllipticRank.Statement](https://github.com/openai/math/blob/da599f2cecbc41da346df8a6f7af76ef37f27771/lean/OAI/NumberTheory/EllipticRank/Statement.lean#L41) uses integer module rank on the affine curve's point group including infinity. The function is entire and agrees with the full Euler product on $\Re s>3/2$. [EllipticRank.upper](https://github.com/openai/math/blob/da599f2cecbc41da346df8a6f7af76ef37f27771/lean/OAI/NumberTheory/EllipticRank.lean#L10) bounds point rank by the natural number giving `analyticOrderAt L 1`. It applies `upper_of_arithmetic` to completion and arithmetic inputs. The latter bundles `HW.RankBound` with elliptic RH and a radial statement in `RankCircuits/Arithmetic.lean`. The interface does not certify a line-by-line match to the printed proof.
* [RADCOM.independent](https://github.com/openai/math/blob/da599f2cecbc41da346df8a6f7af76ef37f27771/lean/OAI/NumberTheory/BSD/RADCOM.lean#L20) delivers **one** family indexed by `Fin m` that works for **every** integer relation modulo torsion. Its implementation refers to `EllipticRank.upper`. The separation of directions in the printed statements does not imply disjoint Lean imports. [WeakBSD.lean](https://github.com/openai/math/blob/da599f2cecbc41da346df8a6f7af76ef37f27771/lean/OAI/NumberTheory/BSD/WeakBSD.lean#L96) packages the full rank claim for the comparator using a meromorphic order.
* The two different target declarations are [SAV.AbVar.finite_tateShafarevich](https://github.com/openai/math/blob/da599f2cecbc41da346df8a6f7af76ef37f27771/lean/OAI/NumberTheory/ShaAV/Comparator.lean#L107) and [WeierstrassCurve.Affine.Rat.finite_tateShafarevich](https://github.com/openai/math/blob/da599f2cecbc41da346df8a6f7af76ef37f27771/lean/OAI/NumberTheory/ShaFiniteness/Comparator.lean#L113). For our second search the single 2-primary component suffices.

[Follow 234446.a1](vanishing.md) · [Try the return and comparison questions](joint.md) · [What termination costs](computing.md)
