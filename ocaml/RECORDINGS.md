# Use a measurement again

[Install](README.md) · [Observations](OBSERVATIONS.md) · [Recording interface](observation/observation.mli) · [Witness interface](observation/witness.mli)

A worker can publish **one column** of `(history, reading)` pairs before
anyone chooses a target. A recipient supplies the histories it cares about,
their comparison and the comparison on readings. Replay turns the column
back into an observation for those histories. Two independently recorded
columns can play either role in an ordinary experiment.
To request readings only for jobs that remain unresolved, see
[the screen reader example](PARTIAL.md#what-to-send-another-contributor).

## A complete client

A label maker measured the length of each plant name. Later a clerk
asks whether length identifies the shipping container and then whether
it identifies the plant. Both names have three letters. Each grower
can identify its own plant. Together they exhibit a conflict.

After [installation](README.md) with `OCAMLPATH` set, put these files
in a fresh directory. Save this as `dune-project`.

~~~dune
(lang dune 3.0)
~~~

Save this as `dune`.

~~~dune
(executable (name sample) (libraries dovetail-recovery dovetail-recovery.observation))
~~~

Save this as `sample.ml`.

~~~ocaml
open Observation

let ok = function Ok x -> x | Error _ -> failwith "rejected evidence"
let length = { read = String.length; equal = Int.equal }
let lengths = Recording.take length ["ASH"; "ELM"]

let same x y = String.equal (String.lowercase_ascii x) (String.lowercase_ascii y)
let order = { members = ["elm"; "ash"; "elm"]; same }
let source = ok (Recording.replay order ~equal:Int.equal lengths)
let target rows = ok (Recording.replay order ~equal:String.equal rows)

let () =
  let container = target ["ash","box"; "elm","box"] in
  let shipping = experiment order source container in
  let d = ok (Decoder.validate shipping [3,"box"]) in
  (match Decoder.lookup d 3 with
   | Some "box" -> print_endline "Length 3 ships in a box."
   | _ -> failwith "wrong container");
  let plants = experiment order source (target ["ash","ash"; "elm","elm"]) in
  let grower name =
    let own = ok (restrict plants [name]) in
    match ok (Witness.attach own [3,name]) with
    | [row] -> row
    | _ -> failwith "one row expected"
  in
  let evidence = ok (Witness.conflict plants (grower "ash") (grower "elm")) in
  ok (Recovery.check plants evidence);
  print_endline "Length 3 cannot distinguish ash from elm."
~~~

Run `dune exec --root . ./sample.exe`. Both messages should print.
The two submitted tables in this example are explicit. To search a
recording instead, pass the replayed observations to `refines` with
any `Recovery.RECOVERY` implementation and check the resulting evidence.

## What a recipient needs

* **The intended population.** Obtain the job list independently of
  the workers’ returns. If both omit elm, their lists agree about ash.
  Only a recipient expecting elm will notice the missing job.
* **One recording per instrument.** `Recording.take a hs` calls `a.read`
  once per occurrence in list order. Give each provider spellings its
  reader accepts. `take` retains those spellings and all retries.
* **The comparisons.** Agree on the meaning and version of each. The
  rows carry no comparison. A finer reading comparison may distinguish
  values the original instrument treated as interchangeable.
  `Recording.replay p ~equal rows` uses `p.same` to match histories
  and `equal` to compare their submitted readings. They must be stable
  equivalences covering every representative they will receive.
* **The proposed evidence.** Use `Recovery.check` for a table or a
  conflict. Use `Decoder.validate` for subsequent lookup. Send raw data
  and rebuild checked values locally. The client chooses the encoding.
  Even a raw list can contain closures or mutable objects. No copying,
  serialization or authentication is implicit.

Replay visits intended classes in first occurrence order. It reports
`Missing h` if a class has no reading. `Disagree (first, other)` retains
the first matching submission and the first one that differs from it.
An inconsistent recording fails before recovery. This differs from two
distinct histories legitimately sharing a key and requiring different
answers.

A successful reader uses the first submitted representative in each
class. It raises `Invalid_argument` outside the audited classes. Other
classes in the recording can be inconsistent without affecting this
request. Replay again for a larger population or a changed comparison.
If a consumer needs exact bytes, use bytewise comparison. A coarser
comparison can let the order of retries change the bytes returned.

## Sharing work

From the package directory run `dune exec --root . recordings/parallel.exe`
on OCaml 5. The
[cache client](recordings/parallel.ml) launches a domain, measures a
second batch locally and appends the two results in a chosen order.
Both installed solvers use the four saved key readings. Key 17 selects
the right bundle and fails to distinguish terminal from desktop.
The recipient rebuilds its experiment for each answer.

Only measurement runs in parallel here. Independent calls to the
supplied checker keep their marks private. Keep shared values stable
and ensure shared callbacks are safe to invoke concurrently. Synchronize
any shared mutable cache. A sequential memoization scheme using
`Lazy.force` can fail on simultaneous first use. Scheduling, failures
and retries belong to the caller. Do not infer callback order from a
pair of instruments or the order of worker completion.

Repeated jobs need only one agreed reading per class. Include slot IDs
in histories and compare them as well when a missed occurrence matters.
A copied slot label cannot establish that a job ran. A recorded answer
is about the data the recipient actually checked.

## When two workers disagree

`Witness.attach e rows` validates the entire local table and then finds
the first listed history using each row. It preserves row order, keys
and replies. The extra searches can repeat measurements. Use recordings
if measurements are expensive. `Witness.check_row` resolves a submitted
history in the recipient’s own list and checks that one key and reply.
It leaves the other jobs open. `Witness.conflict` checks both rows and
their proposed conflict on the receiving experiment. Success supplies
ordinary raw evidence. Rejection leaves other proposals open.

Try these programs from the package directory.

| Command after `dune exec --root .` | What it checks |
|---|---|
| `transfer/capture.exe` | The [providers](transfer/capture.ml) compare the [packet](transfer/packet.ml) with new readings. Two local face tables pass. |
| `transfer/replay.exe` | The [recipient](transfer/replay.ml) needs only the packet and the package. Three rows recover aperture. The face witnesses are `aababb` and `aabbab`. |
| `diagnostics/witnesses.exe` | [Row checks](diagnostics/witnesses.ml) reject a missing history, a forged key or reply, and a spurious conflict. |
| `diagnostics/destination.exe` | [Pairing and composition trials](diagnostics/destination.ml) query each destination reading, then validate the proposal. |

The packet is a trusted OCaml source fixture. A program receiving data
from another party needs its own data reader. To compare with live work,
measure on **each provider’s own list** and check its coverage of the
intended population. The service’s spelling may be outside the domain
of a provider’s callback. Audit each recording separately before
checking agreement between them. Concatenating first can fill a hole in
one recording with the other provider’s value.

In the installation check a changed aperture of five and a matching
decoder row pass offline together. Measuring again finds four.
A recipient can verify consistency without paying for measurement.
Establishing the origin of the readings takes additional evidence.

## Which keys should a join use?

The existing `Decoder.pair` and `Decoder.compose` start from rows of
the first table. The experimental client uses the destination’s listed
readings as queries. It checks each lookup even when an earlier key
already represents the same class, keeps one row per class and validates
the final table. It runs no solver and introduces no new public join.

For exact keys 0 and 1 and parity keys 2 and 3, the existing pair can
miss 2 when the parity table comes first. The experimental pair accepts
the tables in either order on inputs 0 and 1. Adding input 2 exposes
the exact table’s gap. For
sequential composition, an unused intermediate 1 can be skipped on the
smaller file. An absent intermediate that the destination actually needs
still blocks composition. If replies disagree at equivalent destination
keys, keep both histories and check them. In the trial the very same
two histories refute one destination and fail to refute another.
