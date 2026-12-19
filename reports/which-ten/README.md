# Which Ten? · returning reader and independent review

18 December 2026 · [First reading](first.md) · [Opening](../../paper/which-ten.md) · [Plan](../../notes/which-ten-input.md)

The web reader who helped frame the project returned after reading the report on `714eb78`. They proposed the two multipliers, their selected primes, the Jacobi identity, the equal-order example, the comparison of fixed and variable primes and the manuscript opening. They supplied [this program](../../experiments/dovetail_check.py) as `dovetail_check.py`, SHA-256 `3ffefcabf99f3db08d693dd95e43d4794b38b3353aefb67f67aa9a91ff258832`. We ran it as supplied before moving it unchanged. From the root use `python3 -B experiments/dovetail_check.py notes/euler-more-run.txt`. [Original output](visitor-run.txt) and the proposed statements were frozen at `dbb67a5`.

The independent reader `reciprocity_reader` first saw only the proposed opening and theorems. After that first response the reader examined the proposed calculation and [twist construction](../../notes/euler.md). Here is the final assessment in full.

> **Assessment.** Both proofs survive the audit under the construction in `notes/euler.md`. I independently recovered 43,200 records and checked all 40 archived twist rows. Twenty gave each Jacobi sign.
>
> **Main objection.** Positive odd $J$ alone does not suffice. Require $J$ coprime to the enlarged query set and $m$, and take the Jacobi symbol with denominators inverted modulo $J$. At the root over 13, leaving $13^2$ in $J$ preserves the square class but makes the symbol zero. The specified lift $u\equiv873\bmod2197$ and division by $c^2=169$ fix this.
>
> - Both multipliers select the advertised degree-one primes, including $t=0$ at 17 for the first multiplier. Their norms and real signs check exactly. Individual real factors can be negative, as for $P_1$. Their product is positive.
> - At 2, the quadratic equation for each multiplier splits at $t=0$ and gives an unramified quadratic extension at $t=1$. The valuations of $\alpha$ are even. For model identification choose $\delta^2=D$, $\delta\equiv1\bmod4$ at 2 and $\delta\equiv1\bmod p$ at odd inspected primes. The integral map $(x,y)\mapsto(Dx,D\delta y+D(\delta-1)x/2)$ reduces to the identity.
> - The root at 13 is $(7,3)$ in the original model. Its sign is positive since $h'(2)\equiv10\equiv6^2$. The opening target $(5,10)$ instead has negative sign.
> - For every finite query set and each requested row, a twist and a point may depend on both. A forbidden row forces a new bad prime of odd valuation in $J$ with negative residue sign. For permitted rows the construction does not itself force a nontrivial twist. One additional congruence at an unqueried simple root can ensure this if desired.
>
> The opening has an explicit affirmative witness $3P_1-7P_2+P_3-5P_4$. The point $-5P_1-10P_3$ starts the other tour at $O$ over 13. No edits made.

## What changed on replay

The second implementation [uses different coordinates and integer minors](../../experiments/which_ten.py). Its [first partial run](partial.txt) failed an unnecessary requirement that the multiplier itself have a simple root modulo 5. The second multiplier has a repeated root there. Its common factor with the separable cubic still has degree one. The [next run](partial-moves.txt) caught our transcription of the move at 11 as $(0,6,0,2)$. Restoring $2P_1$ from [the prior record](../../notes/last-prime.md) fixes it. Both mistakes are controls. Here is the [first complete output](../../notes/which-ten-run.txt).

The independent review contributed both starting points, the integral identification at 2, the explicit failed lift $1211$ at 13, and the optional construction of a nonsquare even for an allowed row. The final theorem states the exact hypotheses on $J$. The worked example at 137 uses the seven-prime run. That prime is already queried in the forty-row experiment.
