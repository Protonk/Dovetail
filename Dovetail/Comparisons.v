(** Homogeneous integer rows, each read as row . x <= 0 over the reals.
    The rival must have a strictly positive first coordinate. All internal
    coordinates are signed. Missing trailing entries are zero. *)
From Stdlib Require Import List Bool ZArith Reals Lra Lia.
Import ListNotations.
Open Scope Z_scope.

Fixpoint row_sum (u v : list Z) : list Z :=
  match u,v with
  | [],_ => v
  | _,[] => u
  | a::s,b::t => (a+b)::row_sum s t
  end.

Fixpoint weighted_rows (m : list (list Z)) (w : list Z) : list Z :=
  match m,w with
  | a::s,k::t => row_sum (map (Z.mul k) a) (weighted_rows s t)
  | _,_ => []
  end.

Definition positive_axis (r : list Z) :=
  match r with
  | [] => false
  | k::s => (0 <? k) && forallb (Z.eqb 0) s
  end.

Definition exclusion (m : list (list Z)) (w : list Z) :=
  Nat.eqb (length m) (length w) &&
  forallb (Z.leb 0) w && positive_axis (weighted_rows m w).

Fixpoint integer_dot (u v : list Z) : Z :=
  match u,v with
  | a::s,b::t => a*b+integer_dot s t
  | _,_ => 0
  end.

Definition survivor (m : list (list Z)) (v : list Z) :=
  (0 <? hd 0 v) && forallb (fun u => integer_dot u v <=? 0) m.

Open Scope R_scope.
Fixpoint real_dot (u : list Z) (x : list R) : R :=
  match u,x with
  | a::s,b::t => IZR a*b+real_dot s t
  | _,_ => 0
  end.

Definition rival_vector (m : list (list Z)) (x : list R) :=
  0 < hd 0 x /\ forall u, In u m -> real_dot u x <= 0.

Lemma row_sum_eval u v x :
  real_dot (row_sum u v) x = real_dot u x + real_dot v x.
Proof.
  revert v x. induction u as [|a u ih]; intros [|b v] [|c x]; simpl; try ring.
  rewrite plus_IZR, ih. ring.
Qed.

Lemma row_scale_eval k u x :
  real_dot (map (Z.mul k) u) x = IZR k * real_dot u x.
Proof.
  revert x. induction u as [|a u ih]; intros [|c x]; simpl; try ring.
  rewrite mult_IZR, ih. ring.
Qed.

Lemma row_nonpositive m w x
    (fits : forall u, In u m -> real_dot u x <= 0)
    (nonnegative : forallb (Z.leb 0) w = true) :
    real_dot (weighted_rows m w) x <= 0.
Proof.
  revert w nonnegative. induction m as [|a m ih]; intros [|k w] pos; simpl; try lra.
  apply andb_true_iff in pos as [hk hw]. apply Z.leb_le in hk.
  apply IZR_le in hk. change (0 <= IZR k) in hk.
  rewrite row_sum_eval, row_scale_eval.
  specialize (ih (fun u hu => fits u (or_intror hu)) w hw).
  specialize (fits a (or_introl eq_refl)). nra.
Qed.

Lemma axis_eval r x (h : positive_axis r = true) (pos : 0 < hd 0 x) :
    0 < real_dot r x.
Proof.
  destruct r as [|a r]; [discriminate|]. destruct x as [|z x]; simpl in pos; [lra|].
  apply andb_true_iff in h as [ha hr]. apply Z.ltb_lt in ha.
  apply IZR_lt in ha. change (0 < IZR a) in ha.
  assert (zero : real_dot r x = 0).
  { clear -hr. revert x. induction r as [|b r ih]; intros [|t x]; simpl; try lra.
    apply andb_true_iff in hr as [hb hr]. apply Z.eqb_eq in hb. subst b.
    rewrite ih by exact hr. ring. }
  simpl. rewrite zero. nra.
Qed.

Theorem exclusion_sound m w (pass : exclusion m w = true) :
    forall x, rival_vector m x -> False.
Proof.
  intros x [pos fits]. unfold exclusion in pass.
  repeat rewrite andb_true_iff in pass. destruct pass as [[_ nn] h].
  pose proof (row_nonpositive m w x fits nn).
  pose proof (axis_eval _ _ h pos). lra.
Qed.

Lemma integer_dot_eval u v :
  real_dot u (map IZR v) = IZR (integer_dot u v).
Proof.
  revert v. induction u as [|a u ih]; intros [|b v]; simpl; try reflexivity.
  rewrite plus_IZR, mult_IZR, ih. reflexivity.
Qed.

Theorem survivor_sound m v (pass : survivor m v = true) :
    rival_vector m (map IZR v).
Proof.
  apply andb_true_iff in pass as [p f]. split.
  - apply Z.ltb_lt in p. destruct v; simpl in *; [lia|]. now apply IZR_lt.
  - intros u hu. rewrite integer_dot_eval.
    rewrite forallb_forall in f. specialize (f u hu).
    apply Z.leb_le in f. now apply IZR_le.
Qed.

(** The two finite answers already contradict each other over integers. *)
Open Scope Z_scope.
Lemma integer_dot_add u a b :
    integer_dot u (row_sum a b) = integer_dot u a + integer_dot u b.
Proof.
  revert a b. induction u as [|i u ih]; intros [|j a] [|k b];
    simpl; try ring. rewrite ih. ring.
Qed.

Lemma integer_dot_scale u a k :
    integer_dot u (map (Z.mul k) a) = k * integer_dot u a.
Proof.
  revert a. induction u as [|i u ih]; intros [|j a]; simpl; try ring.
  rewrite ih. ring.
Qed.

Lemma integer_dot_sym u v : integer_dot u v = integer_dot v u.
Proof.
  revert v. induction u as [|i u ih]; intros [|j v]; simpl; try ring.
  rewrite ih. ring.
Qed.

Lemma integer_bound m w v
    (fits : forallb (fun u => integer_dot u v <=? 0) m = true)
    (nonneg : forallb (Z.leb 0) w = true) :
    integer_dot v (weighted_rows m w) <= 0.
Proof.
  revert w nonneg. induction m as [|a m ih]; intros [|k w] nn;
    try (destruct v; simpl; lia).
  simpl in fits, nn. apply andb_true_iff in fits as [p fits], nn as [h nn].
  apply Z.leb_le in p, h. specialize (ih fits w nn).
  cbn [weighted_rows]. rewrite integer_dot_add, integer_dot_scale, (integer_dot_sym v a). nia.
Qed.

Theorem alternatives_disjoint m w v :
    exclusion m w = true -> survivor m v = true -> False.
Proof.
  unfold exclusion, survivor. rewrite !andb_true_iff.
  intros [[_ nn] axis] [pos fits].
  pose proof (integer_bound _ _ _ fits nn) as bound.
  destruct v as [|a v], (weighted_rows m w) as [|b u]; try discriminate.
  apply andb_true_iff in axis as [p zeros]. apply Z.ltb_lt in pos, p.
  assert (tail : integer_dot v u = 0).
  { clear -zeros. revert v. induction u as [|c u ih]; intros [|d v]; try reflexivity.
    cbn [forallb] in zeros. apply andb_true_iff in zeros as [z zeros].
    apply Z.eqb_eq in z. cbn [integer_dot]. rewrite <- z, ih by assumption. ring. }
  cbn [hd integer_dot] in *. nia.
Qed.
Open Scope R_scope.

(** The link from a specific question is a separate proof obligation.
    No assumption about the availability of certificates appears here. *)
Theorem via_comparisons (goal : Prop) m w
    (translate : ~ goal -> exists x, rival_vector m x)
    (pass : exclusion m w = true) : ~ ~ goal.
Proof.
  intro bad. destruct (translate bad) as [x hx]. exact (exclusion_sound m w pass x hx).
Qed.

Theorem zero_from_table (t : R) m w
    (translate : t <> 0 -> exists x, rival_vector m x)
    (pass : exclusion m w = true) : t = 0.
Proof.
  destruct (Req_dec t 0) as [yes|no]; [exact yes|].
  exact (False_rect _ (via_comparisons (t = 0) m w translate pass no)).
Qed.

(** The interchange format names columns by their UTF-8 bytes.
    The integer lemmas above still allow implicit trailing zeroes. *)
Open Scope Z_scope.
Definition column_eqb (a b : list Z) :=
  if list_eq_dec Z.eq_dec a b then true else false.

Fixpoint distinct_columns (names : list (list Z)) :=
  match names with
  | [] => true
  | c::rest => negb (column_eqb c []) &&
               negb (existsb (column_eqb c) rest) && distinct_columns rest
  end.

Definition row_width (names : list (list Z)) (row : list Z) :=
  Nat.eqb (length names) (length row).

Definition named_table (names m : list (list Z)) :=
  column_eqb (hd [] names) [109;97;103;110;105;116;117;100;101] &&
  distinct_columns names && forallb (row_width names) m.

Definition integer_slack (m : list (list Z)) (v : list Z) :=
  map (fun r => - integer_dot r v) m.

Example short_row_zero_padding :
  let names := [[109;97;103;110;105;116;117;100;101];[120]] in
  survivor [[0]] [1;1] = true /\ named_table names [[0]] = false /\
  named_table names [[0;0]] = true /\ named_table (names ++ [[120]]) [] = false.
Proof. repeat split. Qed.
