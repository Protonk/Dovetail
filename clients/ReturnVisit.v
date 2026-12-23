(** Can two pins leave one report? Interval overlap in general need
    not be transitive. Here we first prove it coincides with equality
    of a particular record. Only then do we use the desk theorem. *)
From Stdlib Require Import Reals Lra ZArith Lia.
From Dovetail Require Import Replay ReturnGap Again.

Open Scope R_scope.

Definition rv_label (j:Z) := if Z.leb 1 j then 2 else 1.

Lemma rv_side j : again_label j (rv_label j).
Proof.
  unfold rv_label, again_label. destruct (Z.leb_spec 1 j).
  - right. auto.
  - left. split; [lia|reflexivity].
Qed.

Definition rv_share (t:Z) (u:R) (d:nat) (j k:Z) :=
  again_range t j = again_range t k /\
  exists z, gap_allows (INR d) u (rv_label j) z /\
            gap_allows (INR d) u (rv_label k) z.

(** Day zero is the maker's original choice. The record represents
    the relation of possible confusion, not the reading itself. *)
Definition rv_record (t:Z) (d:nat) (j:Z) :=
  if Nat.leb d 4 then j else again_range t j.

Lemma rv_fades t : replay_coarsens (rv_record t).
Proof.
  intros d a b. unfold rv_record. destruct (Nat.leb_spec0 d 4).
  - intros ->. reflexivity.
  - destruct (Nat.leb_spec0 (S d) 4); [lia|auto].
Qed.

Lemma rv_perfect (n u v:R) (date:1<=n) :
  gap_allows n u v (gap_center n u v) /\
  Rabs (gap_center n u v-gap_center n u v)<=1-(n/(n+1))^2.
Proof.
  unfold gap_allows, gap_error. rewrite Rminus_diag, Rabs_R0.
  split; [apply Rlt_le, Rdiv_lt_0_compat; lra|].
  apply Rlt_le, gap_positive, date.
Qed.

Theorem rv_partition (t:Z) (u:R) d j k (station:t=0%Z \/ t=1%Z)
    (date:(1<=d)%nat) :
    rv_share t u d j k <-> rv_record t d j=rv_record t d k.
Proof.
  assert (pos:1<=INR d) by (apply (le_INR 1 d date)).
  unfold rv_record, rv_share. destruct (Nat.leb_spec0 d 4) as [early|late].
  - assert (bound:INR d<=4) by (pose proof (le_INR d 4 early); simpl in *; lra).
    split.
    + intros [same [z [a b]]].
      exact (again_pin_early t j k (INR d) u _ _ z station same
        (rv_side j) (rv_side k) (conj pos bound) a b).
    + intros ->. split; [reflexivity|].
      eexists. split; apply (proj1 (rv_perfect _ _ _ pos)).
  - split; [tauto|]. intro same. split; [assumption|].
    assert (bound:5<=INR d) by (pose proof (le_INR 5 d ltac:(lia)); simpl in *; lra).
    destruct (gap_late (INR d) u bound) as [z [a b]].
    exists z. unfold rv_label. split; destruct Z.leb; assumption.
Qed.

Theorem rv_calendar (t:Z) (u:R) (station:t=0%Z \/ t=1%Z) :
  (forall d, (1<=d<=4)%nat -> forall j k, rv_share t u d j k -> j=k) /\
  (forall d, (4<d)%nat -> rv_share t u d 1%Z (t-1)%Z /\ (1<>t-1)%Z).
Proof.
  destruct (again_pin_late t 5 u station (Rle_refl 5)) as [diff [pair _]].
  destruct (again_last (rv_record t) (fun j=>j) 4 1%Z (t-1)%Z
    (rv_fades t) (fun a b same=>same) pair diff) as [before after].
  split.
  - intros d [one four] j k evidence. apply (before d four j k).
    now apply (rv_partition t u d j k station one).
  - intros d later. split; [|assumption].
    apply (rv_partition t u d _ _ station ltac:(lia)). exact (proj1 (after d later)).
Qed.

(** The same exact diary is possible with the repaired allowance.
    In that contract all late ambiguities disappear. *)
Theorem rv_repaired (t j k:Z) (n u z:R) (station:t=0%Z \/ t=1%Z)
    (date:6<=n) (count:again_range t j=again_range t k)
    (a:Rabs (z-gap_center n u (rv_label j))<=1-(n/(n+1))^2)
    (b:Rabs (z-gap_center n u (rv_label k))<=1-(n/(n+1))^2) : j=k.
Proof.
  apply (again_side j k t station).
  - rewrite (proj1 (again_station t j k)), (proj1 (again_station t k j)) in count. lia.
  - pose proof (proj2 (again_repair n u ltac:(lra))) as apart.
    unfold rv_label in *. destruct (Z.leb_spec 1 j), (Z.leb_spec 1 k); try lia;
      exfalso; apply apart; exists z; split; assumption.
Qed.
