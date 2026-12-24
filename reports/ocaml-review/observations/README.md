# Does the recipient still check the supplied evidence?

On 24 December 2026 we asked Fable 5.2 to review the software at
[`cea9c8e`](https://github.com/Protonk/Dovetail/tree/cea9c8ef02b7492942e52d8e2bac0606e3a70c4d).
The reviewer found no wrong result on inputs satisfying the documented
contract. The most consequential findings concerned which regressions
the installation checks would catch.

## One Berman episode

| Sitting (UTC) | Producer | Fable |
|---|---|---|
| 13:25–13:29 | [Adversarial API review](api-invitation.txt) | [Findings only](api-reply.txt) |
| 13:30–13:34 | [Installed evidence checks](installation-invitation.txt) | [Findings only](installation-reply.txt) |
| 13:34–13:36 | [Request for options](suggestions-invitation.txt) | [Suggestions](suggestions-reply.txt) |

The same session continued through all three sittings. The isolated
packet contained the 45 tracked files under `ocaml/` plus
`scripts/check-recovery` and `scripts/check.sh`. The first prompt limited
the review to `ocaml/`. The second allowed the scripts too. We enabled
only Read, Glob and Grep. The native record shows 44 reads and one glob,
with `claude-fable-5-2` throughout. The packet was clean at both ends.
Fable made no changes and ran no builds. The suggestions remain proposals.

Berman verified `episodes/dovetail-instruments-fable-fjnywx67`, episode
`ec1d783f-445b-4bbc-99a7-432d23529813`, with no reported denials or
coverage limitations. The manifest SHA-256 was
`7b3d425af4beb202e3f82ce760b20e08f9ca3bb888b0fe55489a0c3bdbae2dbe`.
Each text file reproduces the corresponding prompt or response, adding
a final newline. We compared the responses with the native results.

## Producer's checks

We ran [the installation check](../../../scripts/check-recovery) on the
original files and separate disposable copies with each change from the
[second reply](installation-reply.txt). Each copy also had the four
Rocq sources used by the script. We used OCaml 5.5.2, Dune 3.25.0 and
Rocq 9.3.0.

| Input to the check | Outcome | Distinguishing observation |
|---|---|---|
| Unchanged snapshot | Passed | Both evidence clients made zero calls to the three solvers. |
| Generate the ten rows in `strip_evidence.ml` with Reference | Passed | One Reference call in `receive`. |
| Call `Necklaces.run_all` in `verify` | Passed | 40 calls each to Reference, Extracted and Alternative. |
| Register Other, with only the working copy containing `other.ml` | Passed | The archive of the same commit failed at `Unbound module Other`. |
| Publish the representation of `Decoder.t` | Passed | A separately built client supplied its own record and obtained 1 on unseen key 999. The original installed signature rejected the literal at compile time. |

To count calls we separately traced entry to `recover` in
`lib/reference.ml`, `lib/extracted.ml` and `interop/alternative.ml` in
scratch copies. We ran `exchange/receive.exe` and `exchange/verify.exe`
individually. These observations concern those entry points on these
inputs. They cannot rule out a different implementation of search.

We also tried the [first reply's examples](api-reply.txt) in scratch
clients. A counter on the identity reading of 0 through 511 recorded
512 calls to validate the ordered rows with replies modulo two.
Restricting that table to the same file took 131,840 reads including
validation. Restriction to [0,511] took 1,025. If the destination
switches from integer equality to parity, the old keys 0 and 2 with
the same reply both survive filtering. Validation then reports a
duplicate. Dropping one of those rows changes the verdict.

A missing intermediate key outside the destination did block the join.
Restricting the first table before joining succeeded. One detail of
the first reply overstates the diagnosis cost. Given both target
comparisons, one fresh target measurement and the two components of
`Wrong_target` identified the mismatching half without either lookup.
This alone cannot assign blame to a contributor.

Comparing checked decoders with equal rows using polymorphic equality
raised a functional-value exception. Default marshalling failed too.
Comparing an `Ok` against an `Error` never reaches the closure. The
asymmetric comparison example reproduced the lookup miss and the
optional audit rejected the comparison. It violates the caller's
symmetry obligation.

## After the review · 24 December 2026

The table above records the earlier check. We repeated the controls after
9a82638, 88a12b9, d0a723b and b8c4b3a. The unchanged recipients passed.
Rebuilding the submitted table with Stock failed at compile time. Calling
the necklace search tripped Reference. Each of the three solver calls
hit its own exit, and a misdirected probe failed the check. Ignoring
`five` or recomputing the replies in `four` let a corrupted submission
through, so each change failed verification. Publishing the decoder record
also failed the installed-client check. The archive check caught the
missing module and passed on an earlier complete commit.

From the root run [`./scripts/check-recovery`](../../../scripts/check-recovery)
on a plain copy. Repeat the changes above individually in disposable copies.
For the missing module, commit only the registration in a scratch repo and run
[`./scripts/check-recovery-release HEAD`](../../../scripts/check-recovery-release).
See the [verification instructions](../../../ocaml/README.md#verification-from-the-repository-root),
[restriction costs](../../../ocaml/OBSERVATIONS.md#how-much-work-does-restriction-take)
and [claim ledger](../../../CLAIMS.md#restricting-a-decoder-and-checking-a-release--24-december-2026).
