(** The clerk receives exactly [read t h] on the return visit.  Here [h]
    runs over the admissible histories and [target h] is the earlier answer.
    Any surviving diary, hint or reply available to the clerk belongs in
    [read].  A separate observer may remember the answer. *)
From Stdlib Require Import List.

Section Return.
Context {H R A : Type} (read : nat -> H -> R) (target : H -> A).

Definition replay_forced (t : nat) (a : H) :=
  forall b, read t a = read t b -> target a = target b.

Definition replay_good (t : nat) := forall a, replay_forced t a.

(** A finite enumeration may contain repeats. Only equality of reports
    needs a decision procedure. The search chooses the first compatible
    history, even when its answer is only a guess. *)
Definition replay_decode (t : nat) (rows : list H)
    (eqR : forall x y : R, {x = y} + {x <> y}) (r : R) : option A :=
  option_map target (find (fun h => if eqR (read t h) r then true else false) rows).

(** Even at a date with ambiguous reports this one rule succeeds on
    at least one history for each report represented in the list. *)
Theorem replay_attains t rows eqR r :
  In r (map (read t) rows) ->
  exists h, In h rows /\ read t h = r /\
    replay_decode t rows eqR r = Some (target h).
Proof.
  intros present. unfold replay_decode.
  destruct (find _ rows) as [b|] eqn:search.
  - apply find_some in search as [member same].
    destruct (eqR (read t b) r) as [equal|]; [|discriminate].
    exists b. split; [exact member|]. split; [exact equal|reflexivity].
  - apply in_map_iff in present as [a [<- member]].
    apply find_none with (x:=a) in search; [|assumption].
    destruct (eqR (read t a) (read t a)); congruence.
Qed.

Theorem replay_decode_at t rows eqR a :
  In a rows -> replay_forced t a ->
  replay_decode t rows eqR (read t a) = Some (target a).
Proof.
  intros present forced.
  destruct (replay_attains t rows eqR (read t a) (in_map (read t) rows a present))
    as [b [_ [same hit]]].
  now rewrite hit, (forced b (eq_sym same)).
Qed.

Theorem replay_decoder_iff t (rows : list H)
    (eqR : forall x y : R, {x = y} + {x <> y}) :
  (forall h, In h rows) ->
  (replay_good t <-> exists f : R -> option A,
    forall h, f (read t h) = Some (target h)).
Proof.
  intro full. split.
  - intro good. exists (replay_decode t rows eqR).
    intro h. apply replay_decode_at; [apply full|apply good].
  - intros [f correct] a b same.
    pose proof (correct a) as answer.
    rewrite same, (correct b) in answer. congruence.
Qed.

(** Once two records coincide, no subsequent change can separate them.
    The assumption extends beyond the last visit in a finite transcript. *)
Definition replay_coarsens :=
  forall t a b, read t a = read t b -> read (S t) a = read (S t) b.

Lemma replay_persists s t a b :
  replay_coarsens -> s <= t -> read s a = read s b -> read t a = read t b.
Proof.
  intros coarse order same. induction order; [assumption|now apply coarse].
Qed.

(** A certificate can arrive after the last date it establishes. The
    witness [b] works on every later visit for this particular [a]. *)
Theorem replay_last_at d a b :
  replay_coarsens -> replay_forced d a ->
  read (S d) a = read (S d) b -> target a <> target b ->
  (forall t, t <= d -> replay_forced t a) /\
  (forall t, d < t -> read t a = read t b /\ ~ replay_forced t a).
Proof.
  intros coarse forced meet differ. split.
  - intros t order c same. apply forced.
    exact (replay_persists t d a c coarse order same).
  - intros t order.
    pose proof (replay_persists (S d) t a b coarse order meet) as same.
    split; [exact same|]. intro later. exact (differ (later b same)).
Qed.

Theorem replay_last d a b :
  replay_coarsens -> replay_good d ->
  read (S d) a = read (S d) b -> target a <> target b ->
  (forall t, t <= d -> replay_good t) /\
  (forall t, d < t -> read t a = read t b /\ ~ replay_good t).
Proof.
  intros coarse good meet differ. split.
  - intros t order x y same. apply good.
    exact (replay_persists t d x y coarse order same).
  - intros t order.
    destruct (proj2 (replay_last_at d a b coarse (good a) meet differ) t order)
      as [same lost].
    split; [exact same|]. intro later. exact (lost (later a)).
Qed.
End Return.

(** Count successful histories with distinct targets under one fixed
    deterministic rule. The list [cells] need only cover the reports on
    these successes. Repeating a target can give extra successful histories.
    No probability law on histories or rules is assumed. *)
Theorem replay_bound {H R A : Type} (obs : H -> R) (target : H -> A)
    (f : R -> A) (hits : list H) (cells : list R) :
  NoDup (map target hits) ->
  (forall h, In h hits -> f (obs h) = target h) ->
  incl (map obs hits) cells -> length hits <= length cells.
Proof.
  intros distinct correct covered. rewrite <- (length_map obs hits).
  apply NoDup_incl_length; [|exact covered].
  apply (NoDup_map_inv f). rewrite map_map.
  now rewrite (map_ext_in _ _ hits correct).
Qed.

(** Distinguish choosing a representative from certifying an answer.
    This test also needs decidable equality of the targets. *)
From Dovetail Require Import RecordReader.
Section CertifiedReturn.
Context {H R A : Type} (read : nat -> H -> R) (target : H -> A)
        (eqR : forall x y : R, {x = y} + {x <> y})
        (eqA : forall x y : A, {x = y} + {x <> y}).

Definition replay_verdict t rows r :=
  @lookup H R unit A eqR eqA rows (read t) (fun h _ => target h) r tt.

Theorem replay_verdict_iff t rows r a :
  replay_verdict t rows r = value a <->
  (exists h, In h rows /\ read t h = r) /\
  (forall h, In h rows -> read t h = r -> target h = a).
Proof. exact (@lookup_iff H R unit A eqR eqA rows (read t) (fun h _ => target h) r tt a). Qed.

Theorem replay_certified t rows h (full : forall x, In x rows) :
  replay_verdict t rows (read t h) = value (target h) <->
  replay_forced read target t h.
Proof.
  rewrite replay_verdict_iff. split.
  - intros [_ agree] x same. symmetry. apply agree; [apply full|now symmetry].
  - intro forced. split.
    + exists h. split; [apply full|reflexivity].
    + intros x _ same. symmetry. apply forced. now symmetry.
Qed.
End CertifiedReturn.

From Stdlib Require Import PeanoNat.
Example replay_disagreement :
  let r := (fun _ _ : nat => 0) in
  let ask := replay_verdict r (fun n => n) Nat.eq_dec Nat.eq_dec 0 in
  let pick := replay_decode r (fun n => n) 0 in
  ask (0::1::nil) 0 = ambiguous /\ ask (1::0::nil) 0 = ambiguous /\
  ask nil 0 = unattained /\ ask (1::1::nil) 0 = value 1 /\
  pick (0::1::nil) Nat.eq_dec 0 = Some 0 /\ pick (1::0::nil) Nat.eq_dec 0 = Some 1.
Proof. repeat split. Qed.
