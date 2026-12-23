(** On an ordered file, include the true value as one more site, with
    weight -1, merging it with an existing site when necessary. The sum
    of the resulting weights vanishes for a constant-preserving reader. *)
From Stdlib Require Import List PeanoNat Reals Lra Lia.
Import ListNotations.
Open Scope R_scope.

Definition sr_mass (w:list R) := fold_right Rplus 0 w.

Fixpoint sr_read (w:list R) (f:nat -> R) : R :=
  match w with
  | [] => 0
  | c::s => c*f O + sr_read s (fun i => f (S i))
  end.

Definition sr_step (cut i:nat) : R := if cut <=? i then 1 else 0.

Lemma sr_cut w cut :
  sr_read w (sr_step cut) = sr_mass (skipn cut w).
Proof.
  revert cut. induction w as [|c s ih]; intros [|cut]; simpl; try reflexivity.
  - change (c*1 + sr_read s (sr_step 0) = c+sr_mass s).
    rewrite ih. simpl. ring.
  - change (c*0 + sr_read s (sr_step cut) = sr_mass (skipn cut s)).
    rewrite ih. ring.
Qed.

Fixpoint sr_account (w:list R) (f:nat -> R) (prev:R) : R :=
  match w with
  | [] => 0
  | _::s => (f O-prev)*sr_mass w +
              sr_account s (fun i => f (S i)) (f O)
  end.

Lemma sr_parts w f prev :
  sr_read w f = prev*sr_mass w + sr_account w f prev.
Proof.
  revert f prev. induction w as [|c s ih]; intros f prev; simpl.
  - unfold sr_mass. simpl. ring.
  - rewrite (ih _ (f O)). unfold sr_mass. simpl. ring.
Qed.

(** Note: For every finite signed row of total weight zero, the reading equals the sum of successive increments times suffix weights. Any starting level gives the same result. *)
Theorem sr_zero w f prev (unit : sr_mass w = 0) :
  sr_read w f = sr_account w f prev.
Proof. rewrite (sr_parts w f prev), unit. ring. Qed.

Definition sr_safe (w:list R) (b:R) :=
  forall i, Rabs (sr_mass (skipn i w)) <= b.

Fixpoint sr_variation (w:list R) (f:nat -> R) (prev:R) : R :=
  match w with
  | [] => 0
  | _::s => Rabs (f O-prev) + sr_variation s (fun i => f (S i)) (f O)
  end.

Lemma sr_account_bound w b f prev (safe : sr_safe w b) :
  Rabs (sr_account w f prev) <= b * sr_variation w f prev.
Proof.
  revert safe f prev. induction w as [|c s ih]; intros safe f prev; simpl.
  - rewrite Rabs_R0. lra.
  - eapply Rle_trans; [apply Rabs_triang|].
    rewrite Rabs_mult, Rmult_plus_distr_l.
    apply Rplus_le_compat.
    + rewrite Rmult_comm. apply Rmult_le_compat_r; [apply Rabs_pos|exact (safe O)].
    + apply ih. exact (fun i => safe (S i)).
Qed.

Definition sr_rising (f:nat -> R) :=
  forall i, 0 <= f i /\ f i <= f (S i) /\ f i <= 1.

Lemma sr_rising_budget w f prev (rising : sr_rising f) (start : prev <= f O) :
  sr_variation w f prev <= 1-prev.
Proof.
  revert f prev rising start. induction w as [|c s ih]; intros f prev rising start.
  - simpl. specialize (rising O). lra.
  - simpl. rewrite Rabs_right by lra.
    specialize (ih (fun i => f (S i)) (f O) (fun i => rising (S i)) (proj1 (proj2 (rising O)))).
    lra.
Qed.

(** All monotone unit-scale tests cost exactly as much as all the
    single steps. No sign or cancellation assumption on the row. *)
(** Note: An absolute bound holds on every nondecreasing input between zero and one exactly when it holds on every unit step, for any fixed finite row of real weights. *)
Theorem sr_sharp w b :
  sr_safe w b <->
  (forall f, sr_rising f -> Rabs (sr_read w f) <= b).
Proof.
  split.
  - intros safe f rising.
    pose proof (sr_account_bound w b f 0 safe) as bound.
    pose proof (sr_rising_budget w f 0 rising (proj1 (rising O))) as budget.
    assert (0 <= b) by (eapply Rle_trans; [apply Rabs_pos|apply (safe O)]).
    rewrite (sr_parts w f 0), Rmult_0_l, Rplus_0_l.
    nra.
  - intros tests i. rewrite <- sr_cut. apply tests.
    intros j. unfold sr_step.
    destruct (i <=? j)%nat eqn:a, (i <=? S j)%nat eqn:d;
      try (repeat split; lra).
    apply Nat.leb_le in a. apply Nat.leb_gt in d. lia.
Qed.
