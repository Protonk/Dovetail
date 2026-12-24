# Does the record suffice?

[Use the library](../../ocaml/README.md) · [Public contract](../../ocaml/lib/recovery.mli) · [First contract](first.mli) · [Software review](../ocaml-review/README.md) · [Claim ledger](../../CLAIMS.md)

## Four accounts of recovery

Fix a finite list $L$. A history $h$ has record $R(h)$ and target $T(h)$.
Allow the observer to identify records by an equivalence $E$ and targets
by an equivalence $F$. The condition on [p. 5](../../paper/when-may-i-stop.md#2-recovering-an-earlier-observation)
becomes

$$
\forall h,k\in L,\qquad E(R(h),R(k))\Longrightarrow F(T(h),T(k)).
$$

If it holds, choose one history in each observed record class and enter
its record and target. Every choice works because all the targets in the
class agree. Conversely, take two histories with equivalent records.
Both must agree with the answer at their common entry, so symmetry and
transitivity give agreement with each other. A single contrary pair
refutes every decoder.

| Account | What it establishes |
|---|---|
| [English](../../paper/when-may-i-stop.md#correct-reproduction-without-recovery) | A correct guess for a history can coexist with a conflicting history. The quantifier over compatible histories matters. |
| [OCaml](../../ocaml/lib/recovery.mli) | The type fixes the roles and two evidence forms. [Reference](../../ocaml/lib/reference.ml) and [Extracted](../../ocaml/lib/extracted.ml) produce answers. [Check](../../ocaml/lib/checker.ml) examines both witnesses, or every key and every history, independently of either search. |
| [Lean](../../Dovetail/Recovery.lean) | `decoder_iff` characterizes admissible tables, `alternative` proves existence and `exclusive` excludes simultaneous evidence. This classical argument selects representatives from the graph. The [client](../../clients/Client/Recovery.lean) proves the circle and clock verdicts. |
| [Rocq](../../Dovetail/Recovery.v) | `recover_correct` verifies a terminating construction under the two equivalence laws. The table has no equivalent duplicate keys, entries come from listed histories, and every history is covered and answered. `recover_decoder_iff` and `recover_conflict_iff` give the two directions. |

At fixed time $t$, take $R(h)$ to be the surviving record at $t$.
When the comparisons decide ordinary equality and the list covers the
whole history type, `recover_replay_iff` identifies the decoder verdict with
[`replay_good`](../../Dovetail/Replay.v). Without coverage the theorem is
local to the list. For example, two copies of one Boolean give a decoder
under constant observation. Adding the other Boolean destroys recovery
of the original value.

The construction returns literal listed histories and literal measured
pairs. The checker also accepts equivalent representatives. It resolves
witnesses to list members before measuring them. This extension relies on
the caller's history equivalence respecting both measurements. The two
formal arguments use actual members. Neither requires history equality
to find the pair. A valid table covers exactly the image, so lookup can
return no result outside it.

## First meeting

The public interface was committed at `df1d84d` before implementation.
Separate Sol authors worked on the reference, extraction and checker.
Two fresh Sol readers each received only [the frozen interface](first.mli)
and its compiled interface in separate scratch directories. Neither received a working library or communicated with the other. Their assignments
were to supply a replacement and a new non-arithmetic client.

* [The maker's account](maker.txt) and [first implementation](../../ocaml/interop/alternative.ml) use the first witness of each class. The maker independently chose the same scan as the reference author.
* [The visitor's account](visitor.txt) and [first client](../../ocaml/interop/experiment.ml) use a necklace with three amber and three blue beads. The visitor predicted the results before running a solver.

Both first sources typechecked unchanged. [The small calling program](../../ocaml/interop/meeting.ml)
linked them against the first library and ran the visitor with all three
solvers. [The first output](first-run.txt) preserves the differing witness
orders. There was no implementation disagreement or type repair. A
byte-for-byte comparison of answers would have rejected a valid result.

The microscope takes a clockwise picture starting at every bead. The pile
forgets the order of the pictures and retains multiplicity. Among the 20
marked words, the two middle rotation classes represented by AABABB and
AABBAB have the identical triples AAB, ABA, BAB, ABB, BBA, BAA.
Only the first has the four-letter picture AABA. Up to reflection,
counting AB pairs already distinguishes the three possibilities for the
number of amber runs.

| Width | Target equality | Result |
|---|---|---|
| 2 | Rotation and reflection | Three rows and three targets |
| 3 | Rotation | Conflict between the two middle classes |
| 4 | Rotation | Four rows and four targets |
| 4 | Rotation and reflection | Four rows and three targets |

The last row was a [follow-up](../../ocaml/test/boundaries.ml). It
separates the number of record classes from the number of answers. The
first interface left the calling convention to the reader. The visitor
flagged that omission. The revised documentation gives the first-class
module call, explains both counts, and states which representatives the
callbacks must handle. The original client and replacement still compile.

## Limits and replay

All three original authors chose a scan by representative. Independent authorship
gave little algorithmic diversity. A separate [finite control](../../ocaml/test/exhaustive.ml)
compares every pair of histories and sorts the graph on a small integer
domain. With three records and three targets it checks all 66,430 lists
through length five. On lists through length three it judges 738,820
proposals, including every table through length three and every pair in
the nine-element domain. [Further controls](../../ocaml/test/defects.ml)
use functions as labels and exercise every rejection.
The [subsequent review](../ocaml-review/README.md) added a fourth
solver, an exhaustive check of equivalent representatives and a test of
independently proposed tables. The original submissions remain unchanged.

One failure survives all local evidence checks if a caller breaks an
equality law. Give the histories 1, 0 and 2 one constant record. Declare
targets equal if identical or if either is 1. A table returning 1 passes
each comparison. The pair 0 and 2 also passes as a conflict. Transitivity
is doing work in the proof. Both facts are retained in the test, with the
example explicitly outside the contract.

From the repository root run

~~~sh
./scripts/check-recovery
lake build +Client.Recovery
./scripts/check.sh
~~~

The [first command](../../scripts/check-recovery) compiles the Rocq
dependencies in a fresh directory, replays the kernel, checks the
recovery context for axioms and runs the
[extraction driver](../../ocaml/extract/Extract.v) and compares both
generated files byte for byte. It then builds a standalone copy without
the extraction driver, installs the library under a temporary prefix
and builds the external clients against it. The full suite also checks
the declaration dependencies, kernel replays and existing manuscript
tests. The tested toolchain is Rocq 9.3.0 with Stdlib, Lean 4.33.1,
OCaml 5.5.2 and Dune 3.25.0.

The generated code uses standard lists, products, options and Booleans.
Client data stay polymorphic. The adapter only passes the callbacks and
list, then translates the two constructors. It introduces no integer
encoding of the mathematical objects. Fresh extraction detects an edited
generated file. The extractor, data mappings, compiler, adapter, runtime,
checker, callback laws and population coverage remain outside the proof.
A stronger proof of the same contract can replace this one without
changing the client. A promise of canonical representatives or a
guarantee about omitted histories would need additional information.
