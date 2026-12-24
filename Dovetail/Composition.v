(** A reading and its comparison travel together. Lists are supplied only
    when comparing instruments. Membership here means literal membership. *)
From Stdlib Require Import List Bool RelationClasses.
From Dovetail Require Import Recovery.
Import ListNotations.

Record instrument (H A : Type) := {
  measure : H -> A;
  agrees : A -> A -> bool
}.
Arguments measure {H A} _ _.
Arguments agrees {H A} _ _ _.

Definition indist {H A} (a : instrument H A) x y :=
  recovery_rel (agrees a) (measure a x) (measure a y).

Definition lawful {H A} (a : instrument H A) :=
  Equivalence (recovery_rel (agrees a)).

Definition refines {H A B} (xs : list H) (a : instrument H A) (b : instrument H B) :=
  recovery_constant (measure a) (measure b) (agrees a) (agrees b) xs.

Definition equivalent_on {H A B} xs (a : instrument H A) (b : instrument H B) :=
  refines xs a b /\ refines xs b a.

Definition paired {H A B} (a : instrument H A) (b : instrument H B) :
    instrument H (A * B) :=
  {| measure := fun x => (measure a x, measure b x);
     agrees := fun p q => agrees a (fst p) (fst q) && agrees b (snd p) (snd q) |}.

Definition forgotten {H A B} (a : instrument H A) (f : A -> B) (eqB : B -> B -> bool) :=
  {| measure := fun x => f (measure a x); agrees := eqB |}.

Section Laws.
Context {H A B C : Type} (xs : list H)
        (a : instrument H A) (b : instrument H B) (c : instrument H C).

Lemma refinement_refl : refines xs a a.
Proof. intros x y hx hy same. exact same. Qed.

Lemma refinement_trans : refines xs a b -> refines xs b c -> refines xs a c.
Proof. intros ab bc x y hx hy same. exact (bc x y hx hy (ab x y hx hy same)). Qed.

Lemma equivalent_refl : equivalent_on xs a a.
Proof. split; exact refinement_refl. Qed.

Lemma equivalent_sym : equivalent_on xs a b -> equivalent_on xs b a.
Proof. intros [ab ba]. now split. Qed.

Lemma equivalent_trans :
  equivalent_on xs a b -> equivalent_on xs b c -> equivalent_on xs a c.
Proof.
  intros [ab ba] [bc cb]. split; intros x y hx hy same.
  - exact (bc x y hx hy (ab x y hx hy same)).
  - exact (ba x y hx hy (cb x y hx hy same)).
Qed.

(** For equivalences these are the blocks of the induced partitions. *)
Lemma equivalent_blocks : equivalent_on xs a b <->
  forall x y, In x xs -> In y xs -> (indist a x y <-> indist b x y).
Proof.
  split.
  - intros [ab ba] x y hx hy. split; [apply ab|apply ba]; assumption.
  - intro same. split; intros x y hx hy; apply (same x y hx hy).
Qed.

Lemma refinement_restrict ys :
  incl ys xs -> refines xs a b -> refines ys a b.
Proof. intros sub ab x y hx hy. exact (ab x y (sub x hx) (sub y hy)). Qed.

Lemma conflict_enlarge ys x y :
  incl ys xs ->
  recovery_valid (measure a) (measure b) (agrees a) (agrees b) ys (Recovery_conflict x y) ->
  recovery_valid (measure a) (measure b) (agrees a) (agrees b) xs (Recovery_conflict x y).
Proof. intros sub [hx [hy bad]]. exact (conj (sub _ hx) (conj (sub _ hy) bad)). Qed.

Lemma pair_lawful : lawful a -> lawful b -> lawful (paired a b).
Proof.
  intros [ar asym at'] [br bs bt]. constructor.
  - intros [x y]. apply andb_true_iff. split; [apply ar|apply br].
  - intros [x y] [u v] h. apply andb_true_iff in h as [h k].
    apply andb_true_iff. split; [apply asym|apply bs]; assumption.
  - intros [x y] [u v] [p q] h k. apply andb_true_iff in h as [h1 h2].
    apply andb_true_iff in k as [k1 k2]. apply andb_true_iff. split.
    + exact (at' _ _ _ h1 k1).
    + exact (bt _ _ _ h2 k2).
Qed.

Lemma pair_left : refines xs (paired a b) a.
Proof. intros x y hx hy h. now apply andb_true_iff in h as [h _]. Qed.

Lemma pair_right : refines xs (paired a b) b.
Proof. intros x y hx hy h. now apply andb_true_iff in h as [_ h]. Qed.

Lemma refine_pair : refines xs c a -> refines xs c b -> refines xs c (paired a b).
Proof.
  intros ca cb x y hx hy h. apply andb_true_iff.
  exact (conj (ca x y hx hy h) (cb x y hx hy h)).
Qed.

Lemma pair_assoc :
  equivalent_on xs (paired (paired a b) c) (paired a (paired b c)).
Proof.
  split; intros x y hx hy; unfold recovery_rel; cbn; now rewrite andb_assoc.
Qed.

Lemma pair_comm : equivalent_on xs (paired a b) (paired b a).
Proof. split; intros x y hx hy; unfold recovery_rel; cbn; now rewrite andb_comm. Qed.

Lemma pair_idem : equivalent_on xs (paired a a) a.
Proof. split; intros x y hx hy; unfold recovery_rel; cbn; now rewrite andb_diag. Qed.

Lemma forget_refines (f : A -> B) eqB :
  (forall r s, agrees a r s = true -> eqB (f r) (f s) = true) ->
  refines xs a (forgotten a f eqB).
Proof. intros respects x y hx hy h. now apply respects. Qed.

Theorem refinement_decoder : lawful a -> lawful b ->
  ((exists rows, recover (measure a) (measure b) (agrees a) (agrees b) xs =
                 Recovery_decoder rows) <-> refines xs a b).
Proof. intros la lb. now apply recover_decoder_iff. Qed.

Theorem refinement_conflict : lawful a -> lawful b ->
  ((exists x y, recover (measure a) (measure b) (agrees a) (agrees b) xs =
                Recovery_conflict x y) <-> ~ refines xs a b).
Proof. intros la lb. now apply recover_conflict_iff. Qed.
End Laws.

(** A partial decoder must answer on every representative of an observed
    class. This extra quantifier permits a first decoder to feed a second
    one without requiring that they use identical representatives. *)
Definition answers_on {H A B} (xs : list H) (a : instrument H A) (b : instrument H B)
    (d : A -> option B) :=
  forall x, In x xs -> forall r, recovery_rel (agrees a) (measure a x) r ->
    exists s, d r = Some s /\ recovery_rel (agrees b) (measure b x) s.

Definition read_table {A B} (eqA : A -> A -> bool) (rows : list (A * B)) (r : A) :=
  option_map snd (find (fun p => eqA (fst p) r) rows).

Definition chain {A B C} (ab : A -> option B) (bc : B -> option C) (r : A) :=
  match ab r with Some s => bc s | None => None end.

Section Decoders.
Context {H A B C : Type} (xs : list H)
        (a : instrument H A) (b : instrument H B) (c : instrument H C).

Lemma table_answers rows :
  lawful a ->
  recovery_valid (measure a) (measure b) (agrees a) (agrees b) xs (Recovery_decoder rows) ->
  answers_on xs a b (read_table (agrees a) rows).
Proof.
  intros [_ sym tr] [_ [_ [cover correct]]] x hx r hr. unfold read_table.
  destruct (find _ rows) as [p|] eqn:f.
  - apply find_some in f as [hp hit]. exists (snd p). split; [reflexivity|].
    apply (correct x p hx hp). exact (tr _ _ _ hr (sym _ _ hit)).
  - destruct (cover x hx) as [p [hp hit]].
    pose proof (find_none _ _ f p hp) as miss.
    pose proof (tr _ _ _ (sym _ _ hit) hr) as ok.
    unfold recovery_rel in ok. congruence.
Qed.

Lemma chain_answers ab bc :
  answers_on xs a b ab -> answers_on xs b c bc ->
  answers_on xs a c (chain ab bc).
Proof.
  intros first second x hx r hr.
  destruct (first x hx r hr) as [s [found good]].
  unfold chain. rewrite found. exact (second x hx s good).
Qed.

Lemma answers_refine d :
  lawful a -> lawful b -> answers_on xs a b d -> refines xs a b.
Proof.
  intros [refl _ _] [_ sym tr] ok x y hx hy same.
  destruct (ok x hx _ same) as [s [hs hit]].
  destruct (ok y hy _ (refl _)) as [t [ht hit']].
  assert (s = t) by congruence. subst t. exact (tr _ _ _ hit (sym _ _ hit')).
Qed.
End Decoders.

(** Identity on raw readings can split a previously identified pair. *)
Definition parity_instrument : instrument nat nat :=
  {| measure := fun x => x; agrees := fun x y => Bool.eqb (Nat.even x) (Nat.even y) |}.

Example unlawful_forget :
  ~ refines [0;2] parity_instrument
             (forgotten parity_instrument (fun x => x) Nat.eqb).
Proof.
  intro bad. specialize (bad 0 2 (or_introl eq_refl) (or_intror (or_introl eq_refl)) eq_refl).
  discriminate.
Qed.
