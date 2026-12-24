(** Recover a target from a finite list of histories. The Boolean comparisons
    describe the caller's record and target classes. The algorithm keeps
    actual histories, so it needs no equality test on histories. *)
From Stdlib Require Import List SetoidList RelationClasses.
From Dovetail Require Import Replay.
Import ListNotations.

Inductive recovery_answer (H R T : Type) :=
| Recovery_decoder (table : list (R * T))
| Recovery_conflict (left right : H).

Arguments Recovery_decoder {H R T} _.
Arguments Recovery_conflict {H R T} _ _.

Definition recovery_rel {X : Type} (same : X -> X -> bool) (x y : X) :=
  same x y = true.

Section Recovery.
Context {H R T : Type}
        (observe : H -> R) (target : H -> T)
        (equal_record : R -> R -> bool) (equal_target : T -> T -> bool).

(** Drop the witness from each row without growing the extracted call stack.
    Accumulate the entries backwards, then restore the order of [seen]. *)
Definition recovery_entries (seen : list (H * (R * T))) :=
  rev_append (fold_left (fun acc item => snd item :: acc) seen []) [].

Lemma recovery_entries_map seen : recovery_entries seen = map snd seen.
Proof.
  unfold recovery_entries.
  assert (step : forall acc, fold_left (fun acc item => snd item :: acc) seen acc =
                             rev_append (map snd seen) acc).
  { induction seen as [|item rest ih]; intro acc; cbn; [reflexivity|apply ih]. }
  now rewrite step, <- !rev_alt, rev_involutive.
Qed.

(** Keep one listed witness beside each entry until the last comparison.
    A repeated class either agrees with that witness or refutes recovery. *)
Fixpoint recovery_scan (todo : list H) (seen : list (H * (R * T))) : recovery_answer H R T :=
  match todo with
  | [] => Recovery_decoder (recovery_entries seen)
  | h :: rest =>
      let r := observe h in
      let t := target h in
      match find (fun item => equal_record r (fst (snd item))) seen with
      | Some item =>
          if equal_target t (snd (snd item))
          then recovery_scan rest seen
          else Recovery_conflict h (fst item)
      | None => recovery_scan rest ((h,(r,t)) :: seen)
      end
  end.

Definition recover (rows : list H) := recovery_scan rows [].

Definition recovery_key (p q : R * T) :=
  recovery_rel equal_record (fst p) (fst q).

Definition recovery_constant (rows : list H) :=
  forall x y, In x rows -> In y rows ->
    recovery_rel equal_record (observe x) (observe y) ->
    recovery_rel equal_target (target x) (target y).

(** Uniqueness is modulo the record comparison. Each table entry is even
    the literal observation and target of some listed history. Every listed
    history is covered, and every matching entry answers it correctly. *)
Definition recovery_valid (rows : list H) (out : recovery_answer H R T) :=
  match out with
  | Recovery_decoder table =>
      NoDupA recovery_key table /\
      (forall p, In p table -> exists h, In h rows /\ p = (observe h, target h)) /\
      (forall h, In h rows -> exists p, In p table /\
          recovery_rel equal_record (observe h) (fst p)) /\
      (forall h p, In h rows -> In p table ->
          recovery_rel equal_record (observe h) (fst p) ->
          recovery_rel equal_target (target h) (snd p))
  | Recovery_conflict x y =>
      In x rows /\ In y rows /\ equal_record (observe x) (observe y) = true /\
        equal_target (target x) (target y) = false
  end.

Hypotheses (record_laws : Equivalence (recovery_rel equal_record))
           (target_laws : Equivalence (recovery_rel equal_target)).

Lemma recovery_unique table :
  NoDupA recovery_key table ->
  forall p q, In p table -> In q table -> recovery_key p q -> p = q.
Proof.
  intros distinct. induction distinct as [|a tail fresh _ ih].
  - intros p q [].
  - intros p q [<-|hp] [<-|hq] same.
    + reflexivity.
    + exfalso. apply fresh. apply InA_alt. now exists q.
    + exfalso. apply fresh. apply InA_alt. exists p. split; [|assumption].
      destruct record_laws as [_ sym _]. now apply sym.
    + now apply ih.
Qed.

(** Every listed history has either yet to be seen, or already has a
    matching entry with an equivalent target. No order or uniqueness of
    the input list is assumed. *)
Lemma recovery_scan_correct (rows todo : list H) (seen : list (H * (R * T))) :
  incl todo rows ->
  NoDupA recovery_key (map snd seen) ->
  (forall item, In item seen -> In (fst item) rows /\
      snd item = (observe (fst item), target (fst item))) ->
  (forall h, In h rows -> In h todo \/
      exists p, In p (map snd seen) /\ recovery_rel equal_record (observe h) (fst p)
                                 /\ recovery_rel equal_target (target h) (snd p)) ->
  recovery_valid rows (recovery_scan todo seen).
Proof.
  destruct record_laws as [rr rs rt].
  destruct target_laws as [tr ts tt].
  revert seen. induction todo as [|h todo ih]; intros seen incls distinct from_rows cover.
  - cbn [recovery_scan]. rewrite recovery_entries_map.
    cbn [recovery_valid]. split; [assumption|]. split.
    + intros p mem. apply in_map_iff in mem as [item [<- mem]].
      exists (fst item). now apply from_rows.
    + split.
      * intros h mem. destruct (cover h mem) as [impossible|[p [hp [ok _]]]].
        -- contradiction.
        -- exists p. auto.
      * intros h p mem hp hit. destruct (cover h mem) as [impossible|[q [hq [matchq answer]]]].
        -- contradiction.
        -- assert (p=q) as ->.
           { apply (recovery_unique _ distinct); try assumption.
             unfold recovery_key. exact (rt _ _ _ (rs _ _ hit) matchq). }
           exact answer.
  - apply incl_cons_inv in incls as [member subset].
    cbn [recovery_scan].
    destruct (find _ seen) as [item|] eqn:search.
    + apply find_some in search as [present hit].
      destruct (equal_target (target h) (snd (snd item))) eqn:answer.
      * apply ih; try assumption. intros x hx.
        destruct (cover x hx) as [[<-|later]|done]; [|now left|now right].
        right. exists (snd item). split; [now apply in_map|]. auto.
      * destruct (from_rows item present) as [other actual].
        rewrite actual in hit, answer. cbn in hit, answer.
        cbn [recovery_valid]. auto.
    + apply ih; [assumption| | | ].
      * constructor; [|assumption]. intro dup.
        apply InA_alt in dup as [p [hit mem]].
        apply in_map_iff in mem as [item [<- mem]].
        unfold recovery_key, recovery_rel in hit. cbn in hit.
        rewrite (find_none _ _ search item mem) in hit. discriminate.
      * intros item [<-|old]; [now split|now apply from_rows].
      * intros x hx. destruct (cover x hx) as [[<-|later]|[p [hp good]]].
        -- right. exists (observe h,target h). split; [now left|].
           split; [apply rr|apply tr].
        -- now left.
        -- right. exists p. split; [now right|exact good].
Qed.

Theorem recover_correct rows : recovery_valid rows (recover rows).
Proof.
  unfold recover. apply recovery_scan_correct.
  - apply incl_refl.
  - constructor.
  - intros item [].
  - intros h mem. now left.
Qed.

Theorem recover_decoder_iff rows :
  (exists table, recover rows = Recovery_decoder table) <-> recovery_constant rows.
Proof.
  pose proof (recover_correct rows) as ok.
  destruct (recover rows) as [table|x y]; cbn [recovery_valid] in ok.
  - split; [|intro; now exists table].
    intros _ x y hx hy same. destruct ok as [_ [_ [cover answer]]].
    destruct (cover y hy) as [p [hp hit]].
    destruct record_laws as [_ _ rt]. destruct target_laws as [_ ts tt].
    eapply tt.
    + apply (answer x p hx hp). now apply (rt _ _ _ same hit).
    + apply ts. now apply (answer y p hy hp).
  - destruct ok as [hx [hy [same different]]]. split.
    + intros [table bad]. discriminate.
    + intro good. specialize (good x y hx hy same).
      unfold recovery_rel in good. congruence.
Qed.

Theorem recover_conflict_iff rows :
  (exists x y, recover rows = Recovery_conflict x y) <-> ~recovery_constant rows.
Proof.
  rewrite <- recover_decoder_iff. destruct (recover rows) as [table|x y].
  - split; [intros [a [b bad]]; discriminate|].
    intro bad. exfalso. apply bad. now exists table.
  - split; [intros _ [t bad]; discriminate|]. intro. now exists x, y.
Qed.
End Recovery.

Section Complete.
Context {H R T : Type} (read : nat -> H -> R) (target : H -> T)
        (equal_record : R -> R -> bool) (equal_target : T -> T -> bool)
        (record_exact : forall x y, equal_record x y = true <-> x = y)
        (target_exact : forall x y, equal_target x y = true <-> x = y).

Lemma recovery_exact {X : Type} (test : X -> X -> bool)
    (exact_test : forall x y, test x y = true <-> x = y) :
  Equivalence (recovery_rel test).
Proof.
  split.
  - intro x. apply exact_test. reflexivity.
  - intros x y h. apply exact_test. symmetry. now apply exact_test.
  - intros x y z xy yz. apply exact_test. transitivity y; now apply exact_test.
Qed.

Theorem recover_replay_iff t rows (full : forall h, In h rows) :
  (exists table, recover (read t) target equal_record equal_target rows =
      Recovery_decoder table) <-> replay_good read target t.
Proof.
  rewrite (recover_decoder_iff _ _ _ _ (recovery_exact _ record_exact)
                                       (recovery_exact _ target_exact)).
  split.
  - intros good x y same. apply target_exact.
    apply good; [apply full|apply full|now apply record_exact].
  - intros good x y _ _ same. apply target_exact. apply good. now apply record_exact.
Qed.
End Complete.

(** A restricted list can succeed even when the whole population cannot.
    Repeating a history does not supply the missing one. *)
Example recovery_missing_history :
  let read := fun (_ : nat) (_ : bool) => false in
  let target := fun b : bool => b in
  let run := recover (read 0) target Bool.eqb Bool.eqb in
  run [] = Recovery_decoder [] /\
  run [true;true] = Recovery_decoder [(false,true)] /\
  run [true;false] = Recovery_conflict false true /\
  ~replay_good read target 0.
Proof.
  cbn. repeat split. intro good. specialize (good true false eq_refl). discriminate.
Qed.

(** Distinct values can belong to the same class on both sides. *)
Example recovery_classes :
  let first := fun p : bool * bool => fst p in
  let second := fun p : bool * bool => snd p in
  let one := fun _ _ : bool => true in
  let rows := [(true,false); (false,true)] in
  recover first second one one rows = Recovery_decoder [(true,false)] /\
  recover first second one Bool.eqb rows =
    Recovery_conflict (false,true) (true,false).
Proof. split; reflexivity. Qed.

(** A symmetric, reflexive comparison can match the latest representative
    and disagree with an earlier one. Transitivity excludes this case. *)
Example recovery_needs_transitivity :
  let near := fun x y => orb (Nat.eqb x y) (orb (Nat.eqb x 1) (Nat.eqb y 1)) in
  let observe := fun x : nat => x in
  let target := fun x => Nat.eqb x 0 in
  let rows := [0;2;1] in
  recover observe target near Bool.eqb rows = Recovery_decoder [(2,false);(0,true)] /\
  ~recovery_constant observe target near Bool.eqb rows.
Proof.
  cbn. split; [reflexivity|]. intro good.
  specialize (good 0 1 (or_introl eq_refl) (or_intror (or_intror (or_introl eq_refl))) eq_refl).
  discriminate.
Qed.

(** Dropping witnesses preserves newest class first, even when a history
    from the earliest class occurs again at the end. *)
Example recovery_entry_order :
  recover (fun b => b) negb Bool.eqb Bool.eqb [false;true;false] =
    Recovery_decoder [(true,false);(false,true)].
Proof. reflexivity. Qed.
