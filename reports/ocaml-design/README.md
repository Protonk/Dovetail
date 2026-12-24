# Can we keep Monday’s work for a question we get on Tuesday?

[Public OCaml interface](../../ocaml/OBSERVATIONS.md) · [Previous review](../ocaml-review/observations/README.md) · [Ledger](../../CLAIMS.md)

**Keep the readings of one instrument. Let the recipient supply the job
list.** That is the design I would try with a second user. The
[recording experiment](recordings.ml) and [composition probes](probe.ml)
run against the existing installation. The visit changed no library API
or guarantees.

## What changed during the visit

On 24 December 2026 two Sol contributors and the host turned three
questions about reuse, composition and parallel work into
[thirteen small prompts](opus-invitation.txt). Sol One started with the
outside caller and Sol Two with execution and ownership. Both asked what
a long-lived lookup keeps alive. The host added the nested option case
and invited an unexpected use.

[Opus 5.5](opus-reply.txt) proposed saving the progress of checking a
particular table. [Sol One](sol-one-opus.txt) and [Sol Two](sol-two-opus.txt)
independently tried the same counterexample. Two workers each process
only 0 against identity rows for 0 and 1. Reversing the second worker’s
rows makes positions 0 and 1 both look exercised. The combined file
`[0;0]` still leaves key 1 unused. We gave Fable the client situation
without showing the earlier proposals or critiques.

| Fable 5.2 sitting (UTC) | Question | What came back |
|---|---|---|
| 14:35:28–14:37:25 | [What would an outside service compose?](fable1-invitation.txt) | [Record each history with both readings.](fable1-reply.txt) |
| 14:37:46–14:38:42 | [What if Monday’s workers have never heard of Tuesday’s target?](fable2-invitation.txt) | [Let each instrument contribute its own list.](fable2-reply.txt) |
| 14:39:00–14:39:38 | [Who notices a job absent from both lists?](fable3-invitation.txt) | [Take the intended population separately.](fable3-reply.txt) |

The two readers changed seats. [Sol One as maintainer](sol-one-fable.txt)
asked whether the service could actually serve the returned bytes.
[Sol Two as recipient](sol-two-fable.txt) asked what a complete set of
job labels could establish. They independently chose the same first test.
Drop `v` from *both* submissions.

## What I would keep

The Sol readers’ strongest point is that the service has information the
workers lack. With only their two shortened lists, a recipient can
reproduce a perfectly good answer about the wrong jobs. It needs an
independent basis for the intended list. Who chooses that list matters
even if all the files arrive in one envelope.

I tried a smaller unit of reuse than a two-list join. In
[recordings.ml](recordings.ml), `replay p equal rows` prepares **one**
column of readings for the recipient’s population. For each intended
history, find all matching entries using `p.same`. Report a missing
history or return both submissions if their readings disagree. Ignore
classes outside this request. Only then use a representative. Run the
same adapter for the second column and use `Observation.experiment`
and the existing checker. The temporary reader is defined on this file.
Applying it to a larger population requires a fresh coverage check.

Monday’s key reader ran on two domains. Tuesday’s artifact reader saw
different spellings in a different order. The recipient checked the
submitted table and a second contributor’s licence table using the same
Monday readings, with zero new live measurements and no solver calls.
The recipient needs the intended list, recordings, agreed comparisons
and raw evidence. These checks concern the supplied readings. Someone
who doubts them can check the original proposal against live instruments.

| Change in the client | Observed result |
|---|---|
| Drop `v` on both sides | The shorter file passed. Each column reported missing `v` on `[u;v;u]`. |
| Add `U` with a different key under case-insensitive job comparison | The source audit returned both conflicting entries. A first-match-only reader can conceal this. |
| Repeat slot 0 and omit slot 2 for `u` | Job coverage passed. Using `(job, slot)` as the history exposed slot 2. |
| Reverse retries with artifacts `"A"` and `"a"` | The chosen bytes changed. Exact comparison rejected the disagreement. |

Sol One’s byte test decides whether a cache can serve a particular
consumer. If the bytes matter, compare bytes throughout. Sol Two’s slot
test catches incomplete submissions. Even perfect slot labels can be
copied without executing jobs. The scheduler owns evidence of execution.
A function-valued reading also needs an agreed representation before
another process can use it. For example, a client can publish its two
tested outputs if those are all the consumer needs.

**One correction beyond the conversation.** Fable withdrew a predicted
conflict after we checked the spellings. Under exact comparison Tuesday
had no entry for `v`. A separate issue survived the last reply.
`Recovery.check` resolves a witness against the list in *its* experiment.
A service listing `u,v` cannot thereby call a contributor that accepts
only `U,V`. In [probe.ml](probe.ml) this raised `Unlisted`. Resolving
the jobs in the provider’s list first worked. A live recheck needs
callbacks that accept the intended members or a justified adaptation
for each provider. Missing matches require new inputs.

## What I would defer

* **A general reader from a checked decoder.** The checked callback in
  the probe returned 12 at input 10 while the measured one returned 10.
  They agreed at the only comparison points, 0 and 1. Keeping the reply
  comparison would help callers interpret representatives. It cannot
  supply coverage. Even preserving `None` versus `Some None` can leave
  a reader that splits equivalent histories when the decoder recognizes
  only one spelling. Revalidating on the destination fixed our example.
* **Changing `Decoder.pair`.** The left table supplies keys. Reversing the
  exact and parity tables in the probe missed key 2, although both
  answered at listed inputs 0 and 1. A client can try `Decoder.restrict`
  under the destination comparison first. It worked here. For future
  clients needing both answers on particular inputs I would try reading
  those inputs and validating the resulting proposal separately.
* **A public merge of progress or a trusted incremental decoder.** Even
  with one agreed row order, all rows can be used before a missed input
  exposes a wrong reply. An in-process check would need to bind the
  ordered proposal, callbacks and assigned inputs to one run. Worker
  marks are poor evidence to exchange. I would keep Opus’s cheaper
  suggestion of one listed witness per contributed row when diagnosing
  disagreement. Submit the candidate conflict on the recipient’s file.
  Two witnesses alone cannot establish membership in that file.

Independent checks used private marks and returned the expected answers
in 10,000 trials per domain on shared immutable rows. A lookup allowed a
history payload to be collected when its comparison was independent and
kept the payload alive when the comparison captured it. These are
observations on this build. Clients still own callback stability, safe
concurrent use, value lifetimes and scheduling. I would document these
conditions before adding a parallel API. My next test would give the
same recordings to a separate client with different callback domains
and a new target. Keep the adapter outside the package until that client
shows what needs to be shared.

## Replay

From the repository root with OCaml 5.5.2 and Dune 3.25.0, using a
temporary installation and assertions enabled, run the following.

~~~sh
set -eu
out=$(mktemp -d)
(cd ocaml && dune build --root . @install && dune install --root . --prefix "$out/pkg")
cp reports/ocaml-design/dune reports/ocaml-design/dune-project reports/ocaml-design/*.ml "$out"
cd "$out"
export OCAMLPATH="$out/pkg/lib"
dune exec --root . ./probe.exe
dune exec --root . ./recordings.exe
~~~

These finite controls include deliberately invalid callbacks and one
runtime-dependent collection observation. They exercise specific inputs.
The installed API and the obligations in [Recovery](../../ocaml/lib/recovery.mli)
and [Observation](../../ocaml/observation/observation.mli) govern other uses.

## Records

Each Berman visitor received a separate copy of the 48 tracked files in
`ocaml/` and both `scripts/check-recovery` and `scripts/check-recovery-release`
from [cc84456](https://github.com/Protonk/Dovetail/tree/cc8445600e21fd7d5e1c0465ccacad4b99bb068e).
The packets were clean at opening and closing. Only Read, Glob and Grep
were enabled. Native records show one `claude-opus-5-5` visit at maximum
effort and one `claude-fable-5-2` session with two continuations. The
visitors ran no builds. We compared each published prompt and reply
with the sitting and each reply with the native result, adding a final
newline. Berman verified both records without reported denials or
coverage limitations.

| Episode under `episodes/` | Manifest SHA-256 |
|---|---|
| `dovetail-design-opus-mlc3m1yp` | `dcf0a35bcfec8badd3cec697019bec695167178bcbd87f38ea1b2677ea3c955c` |
| `dovetail-design-fable-mlc3m1yp` | `c5801bde8fe95558cf6314902b91fdb8602bef350b6e5cc6c08b00928e4825d4` |
