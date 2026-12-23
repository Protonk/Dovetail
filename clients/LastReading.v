(** A separate tail certificate for the reader who sees winning indices.
    The unit response at zero is one. Adding delta to the value at
    zero therefore adds delta to the normalized central charge. *)
From Stdlib Require Import Reals Lra Lia.
From Dovetail Require Import Near.
Require Import CutDistance.
Open Scope R_scope.

Definition lr_charge (n i:nat) := 25/(INR n)^2 * cd_cost n i.

Lemma lr_gap (n i:nat) (hn:(3<=n)%nat) (hi:(0<i<=n)%nat) :
    exists x y, 0<=x<=y /\ y<=x+1 /\
      cd_cost n i = cd_unit n i * cd_gap (INR n) x y.
Proof.
  assert (room:3<=INR n) by (pose proof (le_INR 3 _ hn); simpl in *; lra).
  pose proof (pos_INR i).
  unfold cd_cost.
  destruct (Nat.eqb i n) eqn:h.
  - exists (INR n-1/2), (INR n). repeat split; lra.
  - destruct (Nat.eqb (S i) n) eqn:g.
    + apply Nat.eqb_eq in g. subst n. rewrite S_INR.
      exists (INR i), (INR i+1-1/2). repeat split; lra.
    + exists (INR i), (INR i+1). repeat split; try lra.
      unfold cd_unit, cd_score, cd_gap. rewrite h.
      replace ((INR i+1)^2-INR i^2) with (2*INR i+1) by ring.
      unfold Rdiv. ring.
Qed.

Theorem lr_other (n i:nat) (hn:(3<=n)%nat) (hi:(0<i<=n)%nat) :
  lr_charge n i <= 5/INR n.
Proof.
  destruct (lr_gap n i hn hi) as [x [y [h [step eq]]]].
  pose proof (cd_top n i hn hi) as u.
  assert (pos:0<INR n) by (apply lt_0_INR; lia).
  pose proof (near_rise (INR n) x y pos h step).
  unfold lr_charge. rewrite eq. unfold cd_gap. nra.
Qed.

Theorem lr_centre (n:nat) (hn:(3<=n)%nat) :
  0<lr_charge n O.
Proof.
  assert (pos:0<INR n) by (apply lt_0_INR; lia).
  assert (a:Nat.eqb O n=false) by (apply Nat.eqb_neq; lia).
  assert (b:Nat.eqb 1 n=false) by (apply Nat.eqb_neq; lia).
  unfold lr_charge, cd_cost. rewrite a,b. unfold cd_score.
  change (Rabs (cd_v (INR n) O)) with (Rabs 1). rewrite Rabs_R1.
  replace (INR O) with 0 by reflexivity.
  replace (25/INR n^2*(1*(2*0+1)/
    ((1+25*0^2/INR n^2)*(1+25*(0+1)^2/INR n^2))))
    with (25/(INR n^2+25)) by (field; repeat split; nra).
  unfold Rdiv. apply Rmult_lt_0_compat; [lra|apply Rinv_0_lt_compat; nra].
Qed.

Theorem lr_return (n i:nat) (hn:(3<=n)%nat) (hi:(0<i<=n)%nat)
    (delta:R) (late:5<=INR n*delta) :
  lr_charge n i < lr_charge n O + delta.
Proof.
  pose proof (lr_other n i hn hi).
  pose proof (lr_centre n hn).
  assert (5/INR n<=delta).
  { apply Rmult_le_reg_l with (INR n); [apply lt_0_INR; lia|].
    replace (INR n*(5/INR n)) with 5 by (field; apply not_0_INR; lia). lra. }
  lra.
Qed.

Theorem lr_hundredth (n i:nat) (hn:(500<=n)%nat) (hi:(0<i<=n)%nat) :
  lr_charge n i < lr_charge n O + 1/100.
Proof.
  apply lr_return; try lia.
  assert (500<=INR n) by (pose proof (le_INR 500 _ hn) as u; rewrite INR_IZR_INZ in u at 1; exact u). lra.
Qed.
