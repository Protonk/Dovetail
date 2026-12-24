(** A reading and its comparison travel together. Lists are supplied only
    when comparing instruments. Membership here means literal membership. *)
From Stdlib Require Import List Bool RelationClasses SetoidList.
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

(** The checker permits equivalent representatives. A generated table has
    the additional property that both fields come from one history. *)
Definition usable {H A B} xs (a : instrument H A) (b : instrument H B)
    (rows : list (A * B)) :=
  NoDupA (recovery_key (agrees a)) rows /\
  (forall p, In p rows -> exists x, In x xs /\
    recovery_rel (agrees a) (fst p) (measure a x)) /\
  (forall x, In x xs -> exists p, In p rows /\
    recovery_rel (agrees a) (measure a x) (fst p)) /\
  (forall x p, In x xs -> In p rows ->
    recovery_rel (agrees a) (measure a x) (fst p) ->
    recovery_rel (agrees b) (measure b x) (snd p)).

Section Decoders.
Context {H A B C : Type} (xs : list H)
        (a : instrument H A) (b : instrument H B) (c : instrument H C).

Lemma generated_usable rows : lawful a ->
  recovery_valid (measure a) (measure b) (agrees a) (agrees b) xs (Recovery_decoder rows) ->
  usable xs a b rows.
Proof.
  intros [r _ _] [u [orig rest]]. split; [exact u|]. split; [|exact rest].
  intros p hp. destruct (orig p hp) as [x [hx ->]]. exists x. split; auto.
Qed.

Lemma usable_answers rows : lawful a -> usable xs a b rows ->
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

Lemma table_answers rows :
  lawful a ->
  recovery_valid (measure a) (measure b) (agrees a) (agrees b) xs (Recovery_decoder rows) ->
  answers_on xs a b (read_table (agrees a) rows).
Proof. intros la valid. apply usable_answers; [exact la|now apply generated_usable]. Qed.

Lemma chain_answers ab bc :
  answers_on xs a b ab -> answers_on xs b c bc ->
  answers_on xs a c (chain ab bc).
Proof.
  intros first second x hx r hr.
  destruct (first x hx r hr) as [s [found good]].
  unfold chain. rewrite found. exact (second x hx s good).
Qed.

Definition pair_answers (ab : A -> option B) (ac : A -> option C) (r : A) :=
  match ab r, ac r with
  | Some s, Some t => Some (s,t)
  | _, _ => None
  end.

Lemma paired_answers ab ac :
  answers_on xs a b ab -> answers_on xs a c ac ->
  answers_on xs a (paired b c) (pair_answers ab ac).
Proof.
  intros first second x hx r hr.
  destruct (first x hx r hr) as [s [ds hs]].
  destruct (second x hx r hr) as [t [dt ht]].
  exists (s,t). split.
  - unfold pair_answers. now rewrite ds, dt.
  - apply andb_true_iff. exact (conj hs ht).
Qed.

Lemma answers_refine d :
  lawful a -> lawful b -> answers_on xs a b d -> refines xs a b.
Proof.
  intros [refl _ _] [_ sym tr] ok x y hx hy same.
  destruct (ok x hx _ same) as [s [hs hit]].
  destruct (ok y hy _ (refl _)) as [t [ht hit']].
  assert (s = t) by congruence. subst t. exact (tr _ _ _ hit (sym _ _ hit')).
Qed.
Theorem usable_iff : lawful a -> lawful b ->
  ((exists rows, usable xs a b rows) <-> refines xs a b).
Proof.
  intros la lb. split.
  - intros [rows ok]. exact (answers_refine _ la lb (usable_answers rows la ok)).
  - intro ref. apply (refinement_decoder xs a b la lb) in ref as [rows found].
    exists rows. apply generated_usable; [exact la|]. rewrite <- found.
    now apply recover_correct.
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

Definition prune_rows {H A B} ys (a : instrument H A) (rows : list (A * B)) :=
  filter (fun p => existsb (fun x => agrees a (fst p) (measure a x)) ys) rows.

Fixpoint join_rows {A B C} (rows : list (A * B)) (d : B -> option C) :
    option (list (A * C)) :=
  match rows with
  | [] => Some []
  | (k,v) :: rest =>
      match d v, join_rows rest d with
      | Some z, Some tail => Some ((k,z) :: tail)
      | _, _ => None
      end
  end.

Section Tables.
Context {H A B C : Type} (xs : list H)
        (a : instrument H A) (b : instrument H B) (c : instrument H C).

Lemma prune_usable ys rows : lawful a -> incl ys xs -> usable xs a b rows ->
  usable ys a b (prune_rows ys a rows).
Proof.
  intros [_ sym _] sub [u [_ [cover correct]]]. unfold prune_rows. split.
  - clear cover correct. induction u as [|p ps fresh unique ih]; cbn; [constructor|].
    destruct (existsb _ ys); [constructor|assumption].
    + intro hit. apply fresh. apply InA_alt in hit as [q [eq mem]].
      apply InA_alt. exists q. split; [exact eq|now apply filter_In in mem as [mem _]].
    + assumption.
  - split.
    + intros p hp. apply filter_In in hp as [_ hit]. now apply existsb_exists in hit.
    + split.
      * intros x hx. destruct (cover x (sub _ hx)) as [p [hp hit]].
        exists p. split; [|exact hit]. apply filter_In. split; [exact hp|].
        apply existsb_exists. exists x. split; [exact hx|now apply sym].
      * intros x p hx hp. apply filter_In in hp as [hp _]. exact (correct x p (sub _ hx) hp).
Qed.

Lemma join_origin (rows : list (A * B)) (d : B -> option C) :
  (forall p, In p rows -> exists z, d (snd p) = Some z) ->
  exists out, join_rows rows d = Some out /\ map fst out = map fst rows /\
    forall q, In q out -> exists p, In p rows /\ fst p = fst q /\ d (snd p) = Some (snd q).
Proof.
  induction rows as [|[k v] ps ih]; intro total.
  - exists []. repeat split. contradiction.
  - destruct (total (k,v) (or_introl eq_refl)) as [z dz]. cbn in dz.
    destruct (ih (fun p hp => total p (or_intror hp))) as [qs [built [keys origin]]].
    exists ((k,z)::qs). cbn. rewrite dz, built, keys. repeat split.
    intros q [<-|hq].
    + exists (k,v). auto.
    + destruct (origin q hq) as [p [hp good]]. exists p. auto.
Qed.

Lemma same_keys_unique (rows : list (A * B)) (out : list (A * C)) :
  map fst out = map fst rows ->
  NoDupA (recovery_key (agrees a)) rows -> NoDupA (recovery_key (agrees a)) out.
Proof.
  intros keys unique. revert out keys.
  induction unique as [|p ps fresh unique ih]; intros [|q qs] keys; try discriminate.
  - constructor.
  - injection keys as key tail. constructor; [|now apply ih].
    intro hit. apply InA_alt in hit as [r [eq hr]]. apply fresh. apply InA_alt.
    assert (mem : In (fst r) (map fst ps)) by (rewrite <- tail; now apply in_map).
    apply in_map_iff in mem as [s [hs mem]]. exists s. split; [|exact mem].
    unfold recovery_key. now rewrite <- key, hs.
Qed.

Theorem join_usable first second : lawful a -> lawful b ->
  usable xs a b first -> usable xs b c second ->
  exists out, join_rows first (read_table (agrees b) second) = Some out /\
    map fst out = map fst first /\ usable xs a c out.
Proof.
  intros [_ sym _] lb [unique [rep [cover correct]]] bc.
  pose proof (usable_answers xs b c second lb bc) as answers.
  assert (total : forall p, In p first -> exists z, read_table (agrees b) second (snd p) = Some z).
  { intros p hp. destruct (rep p hp) as [x [hx hit]].
    destruct (answers x hx _ (correct x p hx hp (sym _ _ hit))) as [z [dz _]]. now exists z. }
  destruct (join_origin first _ total) as [out [built [keys origin]]].
  exists out. split; [exact built|]. split; [exact keys|]. split.
  - exact (same_keys_unique first out keys unique).
  - split.
    + intros q hq. destruct (origin q hq) as [p [hp [key _]]]. rewrite <- key. now apply rep.
    + split.
      * intros x hx. destruct (cover x hx) as [p [hp hit]].
        assert (mem : In (fst p) (map fst out)) by (rewrite keys; now apply in_map).
        apply in_map_iff in mem as [q [eq hq]]. exists q. now rewrite eq.
      * intros x q hx hq hit. destruct (origin q hq) as [p [hp [key val]]].
        rewrite <- key in hit.
        destruct (answers x hx _ (correct x p hx hp hit)) as [z [dz good]].
        rewrite val in dz. now injection dz as <-.
Qed.
End Tables.

(** The two scans keep different first representatives of the same class. *)
Example join_loses_literal_origin :
  let a := parity_instrument in
  let valid := recovery_valid (measure a) (measure a) (agrees a) (agrees a) [0;2] in
  valid (Recovery_decoder [(0,0)]) /\ valid (Recovery_decoder [(2,2)]) /\
  join_rows [(0,0)] (read_table (agrees a) [(2,2)]) = Some [(0,2)] /\
  ~ valid (Recovery_decoder [(0,2)]).
Proof.
  cbn. split.
  - split; [constructor; [intro h; inversion h|constructor]|].
    split; [intros p [<-|[]]; exists 0; auto|]. split.
    + intros x [<-|[<-|[]]]; exists (0,0); split; auto; reflexivity.
    + intros x p [<-|[<-|[]]] [<-|[]]; reflexivity.
  - split.
    + split; [constructor; [intro h; inversion h|constructor]|].
      split; [intros p [<-|[]]; exists 2; auto|]. split.
      * intros x [<-|[<-|[]]]; exists (2,2); split; auto; reflexivity.
      * intros x p [<-|[<-|[]]] [<-|[]]; reflexivity.
    + split; [reflexivity|]. intros [_ [orig _]].
      destruct (orig (0,2) (or_introl eq_refl)) as [x [[<-|[<-|[]]] bad]]; discriminate.
Qed.

(** A coarser source and a finer target retain the very same witnesses. *)
Lemma transport_conflict {H A B C D} xs (a : instrument H A) (b : instrument H B)
    (u : instrument H C) (v : instrument H D) x y :
  refines xs a u -> refines xs v b ->
  recovery_valid (measure a) (measure b) (agrees a) (agrees b) xs (Recovery_conflict x y) ->
  recovery_valid (measure u) (measure v) (agrees u) (agrees v) xs (Recovery_conflict x y).
Proof.
  intros source target [hx [hy [hit miss]]].
  split; [exact hx|]. split; [exact hy|]. split; [exact (source x y hx hy hit)|].
  destruct (agrees v (measure v x) (measure v y)) eqn:eq; [|reflexivity].
  pose proof (target x y hx hy eq) as good. unfold recovery_rel in good. congruence.
Qed.

Example prune_keeps_equivalent_key :
  prune_rows [2] parity_instrument [(1,1);(0,0)] = [(0,0)].
Proof. reflexivity. Qed.
