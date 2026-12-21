(** A length reading already contains its own rounding error. Copy the
    two reports into opposite rows, then allow offsets for each question.
    Can a listener using only signs and a phase recover both choices? *)
From Stdlib Require Import ZArith Lia Reals Lra.
From Dovetail Require Import Transport Retune Exchange DigitOrder Tuning.
Open Scope R_scope.

Definition audible (read p q u v : Z -> R) (j : Z) :=
  two_sites (read j) (read (j+1)%Z) 0 0 (p j) (q j) (u j) (v j).

Lemma audible_change (read p q u v : Z -> R) (j : Z) :
  audible read p q u v j = 2*(read (j+1)%Z-read j).
Proof. unfold audible. rewrite twice_changed. ring. Qed.

Definition heard_low (read p q u v : Z -> R) (j : Z) :=
  audible read p q u v (j-1)%Z < 0 /\ 0 < audible read p q u v j.

Theorem heard_turn (read p q r s : Z -> R) (a c u : R) (n eps eta : Z)
    (ep : (0<=eps<=1)%Z) (et : (0<=eta<=1)%Z)
    (curve : 126 < c) (near : Rabs (8*(u+133*c)-c) < 9)
    (error : difference_error read a c
               (8*transported c u n (retune_code eps eta)) 14) :
  forall j, (heard_low read p q r s j <->
             j=retune_center n (retune_code eps eta)) /\
    (heard_low read p q r s j ->
      retune_movements j = (eps,eta) /\
      phase_decode j = retune_code eps eta).
Proof.
  pose proof (tuned_minimum read a c u n eps eta ep et curve near error)
    as [found answer].
  intro j. specialize (found j).
  assert (change : heard_low read p q r s j <-> low_at read j).
  { unfold heard_low, low_at. rewrite !audible_change.
    replace (j-1+1)%Z with j by lia. split; intros [h k]; split; lra. }
  rewrite change, found. split; [reflexivity|].
  intro eq. subst j. split; [exact answer|].
  apply phase_at_turn. apply retune_code_range; assumption.
Qed.

(** A clip starts at a known phase. Count the down steps, including
    repetitions, up to the first up. No absolute label is needed. *)
Lemma phase_from_clip (start downs j : Z)
    (turn : (start+downs=j)%Z) :
    phase_decode (start mod 4+downs)%Z = phase_decode j.
Proof.
  unfold phase_decode. subst j.
  replace (start mod 4 + downs + 2)%Z with
    (start + downs + 2 + (-(start / 4))*4)%Z
    by (pose proof (Z.div_mod start 4 ltac:(lia)); lia).
  rewrite Z.mod_add by lia. reflexivity.
Qed.

Example six_beats_collide :
  (retune_center (-265) (-2) mod 6 = retune_center 0 0 mod 6)%Z /\
  phase_decode (retune_center (-265) (-2)) <> phase_decode (retune_center 0 0).
Proof. split; [reflexivity|discriminate]. Qed.
