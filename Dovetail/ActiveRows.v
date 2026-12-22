(** Erasing every row strict at a common zero-magnitude reading.
    Either keep an exclusion or lift an integer rival by adding copies
    of that reading. Missing coordinates are padded by zeros. *)
From Stdlib Require Import List Bool ZArith Lia.
From Dovetail Require Import Comparisons Scale.
Import ListNotations.
Open Scope Z_scope.

Definition fits_at (m : list (list Z)) (z : list Z) :=
  forall u, In u m -> integer_dot u z <= 0.

Definition active_at (m : list (list Z)) (z : list Z) :=
  filter (fun u => integer_dot u z =? 0) m.

(** Any successful weights must ignore *every* row with slack. *)
Lemma zero_bill m w z
    (nn : forallb (Z.leb 0) w = true)
    (size : length m = length w)
    (fits : fits_at m z)
    (bill : integer_dot z (weighted_rows m w) = 0) :
    Forall2 (fun u k => integer_dot u z < 0 -> k = 0) m w.
Proof.
  revert w nn size bill fits. induction m as [|u m ih];
    intros [|k w] nn size bill fits; try discriminate; [constructor|].
  apply andb_true_iff in nn as [pos nn]. apply Z.leb_le in pos.
  assert (tail : fits_at m z) by (intros r h; apply fits; now right).
  assert (cost : integer_dot z (weighted_rows m w) <= 0).
  { apply integer_bound; [|exact nn]. apply forallb_forall.
    intros r h. apply Z.leb_le. exact (tail r h). }
  specialize (fits u (or_introl eq_refl)).
  cbn [weighted_rows] in bill.
  rewrite integer_dot_add, integer_dot_scale, integer_dot_sym with (u:=z) (v:=u) in bill.
  constructor; [nia|]. apply ih; [exact nn|now injection size|nia|exact tail].
Qed.

Theorem unused_if_strict m w z (pass : exclusion m w = true)
    (zero : hd 0 z = 0) (fits : fits_at m z) :
    Forall2 (fun u k => integer_dot u z < 0 -> k = 0) m w.
Proof.
  unfold exclusion in pass. rewrite !andb_true_iff in pass.
  destruct pass as [[len nn] axis]. apply Nat.eqb_eq in len.
  apply zero_bill; try assumption.
  destruct (weighted_rows m w) as [|a u]; try discriminate.
  apply andb_true_iff in axis as [_ zeros].
  destruct z as [|b z]; [reflexivity|].
  cbn [hd] in zero. subst b. cbn [integer_dot]. rewrite Z.mul_0_l, Z.add_0_l.
  clear -zeros. revert z. induction u as [|c u ih]; intros [|d z]; try reflexivity.
  cbn [forallb] in zeros. apply andb_true_iff in zeros as [e rest].
  apply Z.eqb_eq in e. cbn [integer_dot]. rewrite <- e, ih by assumption. ring.
Qed.

Fixpoint copies (m : list (list Z)) (v : list Z) : Z :=
  match m with
  | [] => 0
  | u::tail => Z.max (integer_dot u v) (copies tail v)
  end.

Lemma enough_copies m v :
    0 <= copies m v /\ forall u, In u m -> integer_dot u v <= copies m v.
Proof.
  induction m as [|a m [nn ih]]; cbn [copies].
  - split; [lia|contradiction].
  - split; [lia|]. intros u [<-|h]; [lia|]. specialize (ih u h). lia.
Qed.

Theorem lift_active m z v (zero : hd 0 z = 0) (fits : fits_at m z)
    (live : survivor (active_at m z) v = true) :
    survivor m (row_sum v (map (Z.mul (copies m v)) z)) = true.
Proof.
  apply andb_true_iff in live as [pos check]. apply andb_true_iff. split.
  - destruct v as [|a r]; try discriminate.
    destruct z as [|b z]; [exact pos|].
    cbn [hd] in zero. subst b. cbn [row_sum map hd]. now rewrite Z.mul_0_r, Z.add_0_r.
  - apply forallb_forall. intros u h. apply Z.leb_le.
    destruct (enough_copies m v) as [nn bound].
    specialize (bound u h). specialize (fits u h).
    rewrite integer_dot_add, integer_dot_scale.
    destruct (Z.eq_dec (integer_dot u z) 0) as [e|e]; [|nia].
    rewrite forallb_forall in check. specialize (check u).
    assert (member : In u (active_at m z)).
    { apply filter_In. split; [exact h|now apply Z.eqb_eq]. }
    specialize (check member). apply Z.leb_le in check. nia.
Qed.

Theorem active_criterion m z (zero : hd 0 z = 0) (fits : fits_at m z) :
    closes m <-> closes (active_at m z).
Proof.
  split.
  - intros [w pass]. destruct (finite_alternative (active_at m z)) as [yes|[v live]].
    + exact yes.
    + exfalso. exact (alternatives_disjoint m w _ pass (lift_active m z v zero fits live)).
  - apply closes_by_survival. intros x h.
    unfold survivor in *. rewrite andb_true_iff, forallb_forall in h |- *.
    split; [tauto|]. intros u h'. apply filter_In in h'. exact (proj2 h u (proj1 h')).
Qed.

(** A precision comparison has slack at every positive scale with
    magnitude zero. A nonzero-branch gap row can fail the premise. *)
Corollary precision_unused m d h t (pos : 0 < h)
    (fits : fits_at m (0::h::t)) :
    closes (sharpen d m) <-> closes m.
Proof.
  assert (strict : integer_dot [d;-1] (0::h::t) < 0) by (cbn [integer_dot]; lia).
  assert (ok : fits_at (sharpen d m) (0::h::t)).
  { intros u [<-|hu]; [lia|now apply fits]. }
  rewrite (active_criterion _ (0::h::t) eq_refl ok), (active_criterion _ (0::h::t) eq_refl fits).
  assert (neg : (integer_dot [d;-1] (0::h::t) =? 0) = false) by (apply Z.eqb_neq; lia).
  unfold active_at. cbn [sharpen filter]. now rewrite neg.
Qed.
