# Can another solver use this contract?

[Library](../../ocaml/README.md) · [First submissions](../ocaml/README.md) · [Claim ledger](../../CLAIMS.md)

The [follow-up on composable observations](observations/README.md)
records three sittings with Fable 5.2 on 24 December, including the
producer's independent checks of the proposed failure cases.

The [design visit](../ocaml-design/README.md) asks how another program
can reuse an instrument's readings before it knows the next target.

## Fable 5.2 on 8d95806

[Invitation](fable-invitation.txt) · [First account](fable-reply.txt)

The second step of the README failed exactly as predicted. Changing
the record from an integer to a character left two integer print formats.
The first failed at `e.observe x`. We now compile and execute both stages
against a temporary installation. The first must produce a conflict.
The second must recover ash and report the missing initial z.

The original checker held observations of all n histories. At b05e8a7
we kept one used flag per proposed row instead. We compared each unordered
pair of keys for duplicates before checking every history at its matching
row. This removed a scan through the histories for each proposed row.
The second review led to a further reduction below.

A different issue arose in the extracted table conversion. The new
[Rocq lemma](../../Dovetail/Recovery.v) `recovery_entries_map` proves
the tail-recursive conversion returns the same rows in the same order
as `map snd`. This costs a temporary reversed list. No new extraction
mapping was introduced.

The [test register](../../ocaml/test/solvers.ml) includes a fourth solver
that groups a class at a time starting from the last history. On the list
`[(0,0); (0,1); (1,0); (1,1)]` it witnesses a conflict at key 1.
The three original solvers witness one at key 0. The independent graph
accepts both. It rejects all 59,796 false decoders from a solver that
ignores target disagreements in the [finite comparison](../../ocaml/test/exhaustive.ml).
Only the two installed solvers are held to the implementation cost bounds.

We kept the public module name `Recovery` so the original contributions
compile unchanged. The README documents file name collisions. Polymorphism
alone cannot enforce which operations an OCaml implementation uses.
The contract prohibits relying on structural equality, order or hashing
of client values. The checker resolves proposed conflict witnesses against
the list before measuring them. Interpreting a measured member as evidence
about an equivalent witness requires the caller's laws.

## Opus 5.5 on b05e8a7

### Evidence

[Invitation](evidence-invitation.txt) · [First account](evidence-reply.txt)

The first Opus reader pointed out that the submitter controls the number
of rows m. Even one history could demand a quadratic duplicate check.
The [checker](../../ocaml/lib/checker.ml) now always marks the **first**
matching row. A later equivalent row cannot receive a mark, since every
history matching it also matches the earlier row. After every history has
found a row with the correct answer, the marked keys represent precisely
the observed classes. An unused row therefore either duplicates a marked
key or represents an unobserved class. Comparing one unused key against
the marked keys distinguishes the two errors. No marks survive the call.

On success the number of record comparisons is exactly the sum of the
one-based matching positions. In case of failure the diagnosis adds at
most one comparison per marked row to the search cost. A one-history
proposal with 4,096 distinct keys and the match first takes two record
comparisons. Preparing the flags still takes space and time linear in m.

| [520 histories and eight rows](../../ocaml/test/defects.ml) | Common key first | Common key last |
|---|---:|---:|
| Original checker | 4,196 | 7,780 |
| After Fable | 576 | 4,160 |
| After Opus | 548 | 4,132 |

The middle row's 4,160 is below the earlier upper bound of 4,188.
Each of the seven other keys also has to occur in a valid table.

The interface now identifies which diagnostic values can be measured.
Tests guard each experiment's own list and try all 393,125 proposals in
a second finite comparison. The 85 input lists have length at most three
over pairs of bits. Each component in a proposed row or witness ranges
from 0 to 3, identified modulo two. The oracle reduces these proposals
to the graph on bits. It accepts 1,073 tables and 1,280 pairs of witnesses.
All four possible queries are checked on every accepted table. The checker
also rejects all 59,796 deliberately false decoders from the original
integer comparison.

### Installation and proof checks

[Invitation](package-invitation.txt) · [First account](package-reply.txt)

In a scratch copy of b05e8a7 we replaced the proof of
`recovery_scan_correct` by `Admitted.` and changed the README's Dune
dependency to `recovery`. The standalone check passed. The full repository
already [audits assumptions](../../scripts/connections). Extracted bytes
alone cannot reveal the loss of a proof.

The [standalone verification script](../../scripts/check-recovery) now
requires an axiom-free recovery context in the Rocq 9.3.0 kernel report.
It also builds the two literal Dune files in the README in a separate
client. Repeating each edit separately failed as intended. The first
named the admitted lemma. The second reported a missing library.
We kept `RecordReader` because [Replay.v](../../Dovetail/Replay.v)
imports it at line 124. We tested a fifth solver from a scratch file
through the documented registration step. The supported installation
route here uses Dune and a prefix. We have not tested opam packaging
or a minimum-version toolchain.

## Two resource probes

[The probe](probe.ml) checks a one-row decoder for 16,384 histories,
each observation allocating a fresh 4,096-byte string. It then supplies
250,000 already collected representatives to the extracted worker with
no histories left. This isolates finalization from the quadratic scan.
The second call uses a private implementation detail in a source copy.

| OCaml 5.5.2 bytecode | Peak heap words before and after checking | Table conversion |
|---|---|---|
| 8d95806 | 303,802 to 8,700,934 | Stack overflow |
| b05e8a7 | 303,802 to 307,930 | All 250,000 rows in order |
| 1c472a8 | 303,802 to 307,930 | All 250,000 rows in order |

These are observations on one runtime. Heap figures depend on the
allocator and collection schedule. To replay from a checkout with all three
revisions, use a fresh process for each run.

~~~sh
set -e
for revision in 8d95806 b05e8a7 1c472a8; do
  dir=$(mktemp -d)
  git archive "$revision" ocaml/lib | tar -x -C "$dir"
  cp reports/ocaml-review/probe.ml "$dir/ocaml/lib"
  (cd "$dir/ocaml/lib" &&
    ocamlc -o probe contract.ml checker.ml reference.ml recovery_core.mli recovery_core.ml extracted.ml recovery.mli recovery.ml probe.ml &&
    OCAMLRUNPARAM=l=65536 ./probe)
done
~~~

## Records

On 23 December 2026 Pacific time each visitor received a fresh isolated
copy of the files in its invitation. No visitor edited files or ran a
build. We checked each invitation and first reply against the session,
preserving the text with a final newline. Neither Opus visitor received
the previous replies. Berman reported no denials or limitations. The
native sessions recorded the requested models throughout. Three Sol
contributors worked with the host on repairs. These are the verified
Berman records.

| Episode under `episodes/` | Record SHA-256 |
|---|---|
| dovetail-ocaml-fable-bnj9zkju | `931dfb126b2041457aab6057fd6deee592463056232b81c1eeebb7a5a48944fe` |
| dovetail-ocaml-evidence-bnj9zkju | `dac088c152992b7d4bedaa5f7f384dbff93af110e761f9e9d1374de05a9c3a0a` |
| dovetail-ocaml-package-bnj9zkju | `0ab60f78cb432ef87df089d73915c0c68d17e5d46e47a1371437ed5c885ff351` |
