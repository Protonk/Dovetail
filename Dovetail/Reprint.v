(** The four-bit offset and the public review contract. *)
From Stdlib Require Import Bool.

Record reprint_start := reprint_bits {
  reprint_a : bool; reprint_b : bool;
  reprint_c : bool; reprint_d : bool
}.

Definition reprint_step (w : reprint_start) (e : bool) :=
  reprint_bits (reprint_a w) (xorb (reprint_b w) e)
               (reprint_c w) (reprint_d w).
Definition reprint_open (w : reprint_start) :=
  xorb (xorb (xorb (reprint_a w) (reprint_b w)) (reprint_c w)) (reprint_d w).
Definition reprint_mark (w : reprint_start) :=
  xorb (xorb (reprint_a w) (reprint_b w)) (reprint_d w).
Definition reprint_pair (w : reprint_start) (e : bool) :=
  (reprint_open w, reprint_mark (reprint_step w e)).

Definition reprint_private {M : Type} (review : reprint_start -> bool -> M) :=
  forall w e, exists v, review v (negb e) = review w e /\
    reprint_pair v (negb e) = reprint_pair w e.
Definition reprint_second {M : Type} (review : reprint_start -> bool -> M)
    (decide : M -> bool * bool -> bool) :=
  forall w e f, decide (review w e) (reprint_pair (reprint_step w e) f) = f.
Definition reprint_third {M : Type} (review : reprint_start -> bool -> M)
    (decide : M -> bool * bool -> bool) :=
  forall w e f g,
    decide (review w e) (reprint_pair (reprint_step (reprint_step w e) f) g) = g.

Lemma reprint_open_mark w : reprint_open w = xorb (reprint_mark w) (reprint_c w).
Proof. destruct w as [a b c d]; destruct a,b,c,d; reflexivity. Qed.
Lemma reprint_mark_change w e : reprint_mark (reprint_step w e) = xorb (reprint_mark w) e.
Proof. destruct w as [a b c d]; destruct a,b,c,d,e; reflexivity. Qed.
Lemma reprint_open_change w e : reprint_open (reprint_step w e) = xorb (reprint_open w) e.
Proof. destruct w as [a b c d]; destruct a,b,c,d,e; reflexivity. Qed.
Lemma reprint_same_twice w e : reprint_step (reprint_step w e) e = w.
Proof. destruct w as [a b c d]; destruct b,e; reflexivity. Qed.

Definition reprint_close w e := reprint_mark (reprint_step w e).
Definition reprint_close_reader (r : bool) (p : bool * bool) := xorb r (snd p).

Lemma reprint_close_private : reprint_private reprint_close.
Proof.
  intros [a b c d] e. exists (reprint_bits a (negb b) (negb c) d).
  destruct a,b,c,d,e; split; reflexivity.
Qed.
Lemma reprint_close_second : reprint_second reprint_close reprint_close_reader.
Proof.
  intros [a b c d] e f. destruct a,b,c,d,e,f; reflexivity.
Qed.

Lemma reprint_second_same_open {M : Type} review decide
    (good : @reprint_second M review decide) w v e f
    (same : review w e = review v f)
    (opening : reprint_open (reprint_step w e) = reprint_open (reprint_step v f)) :
    reprint_close w e = reprint_close v f.
Proof.
  pose proof (good w e (reprint_close w e)) as first.
  pose proof (good v f (reprint_close v f)) as second.
  unfold reprint_pair in first, second.
  rewrite (reprint_mark_change (reprint_step w e)) in first.
  rewrite (reprint_mark_change (reprint_step v f)) in second.
  unfold reprint_close in *.
  destruct (reprint_mark (reprint_step w e)), (reprint_mark (reprint_step v f));
    rewrite same, opening in first; simpl in first, second; congruence.
Qed.

(** Note: Any public first review that preserves both first answers and lets the second reader recover the return for every continuation determines the first closing mark. *)
Theorem reprint_close_necessary {M : Type} review decide
    (privacy : @reprint_private M review)
    (good : reprint_second review decide) w v e f
    (same : review w e = review v f) :
    reprint_close w e = reprint_close v f.
Proof.
  destruct (privacy w e) as [u [rival obs]].
  assert (op : reprint_open w = reprint_open u) by (injection obs; auto).
  assert (cl : reprint_close w e = reprint_close u (negb e))
    by (unfold reprint_close; injection obs; auto).
  destruct (Bool.eqb (reprint_open (reprint_step w e))
                    (reprint_open (reprint_step v f))) eqn:E.
  - apply (proj1 (Bool.eqb_true_iff _ _)) in E. exact (reprint_second_same_open review decide good w v e f same E).
  - apply (proj1 (Bool.eqb_false_iff _ _)) in E. rewrite cl.
    apply (reprint_second_same_open review decide good u v (negb e) f); [congruence|].
    rewrite !reprint_open_change in *; rewrite op in E.
    destruct (reprint_open u), (reprint_open v), e, f; simpl in *; congruence.
Qed.

(** Note: A public first review preserving both first answers cannot let the third reader recover the return for every continuation. *)
Theorem reprint_third_impossible {M : Type} review decide
    (privacy : @reprint_private M review) (good : reprint_third review decide) : False.
Proof.
  pose (w := reprint_bits false false false false).
  destruct (privacy w false) as [v [same obs]].
  pose proof (good w false false false) as h.
  pose proof (good v true true true) as k.
  change (review v true = review w false) in same.
  change (reprint_pair v true = reprint_pair w false) in obs.
  rewrite !reprint_same_twice in h,k. rewrite same,obs in k. congruence.
Qed.

Definition reprint_correction (r s : bool) := xorb r s.
Definition reprint_later_reader (c : bool) (p : bool * bool) := xorb c (xorb (fst p) (snd p)).
Lemma reprint_correction_recovers w e :
  reprint_correction (reprint_close w e) (reprint_open (reprint_step w e)) = reprint_c w.
Proof. destruct w as [a b c d]; destruct a,b,c,d,e; reflexivity. Qed.
Lemma reprint_later_correct w e : reprint_later_reader (reprint_c w) (reprint_pair w e) = e.
Proof. destruct w as [a b c d]; destruct a,b,c,d,e; reflexivity. Qed.
Lemma reprint_c_constant w e : reprint_c (reprint_step w e) = reprint_c w.
Proof. reflexivity. Qed.

Definition reprint_fourth_with_second_close {M : Type}
    (review : reprint_start -> bool -> M) (decide : M -> bool -> bool * bool -> bool) :=
  forall w e f g h,
    decide (review w e) (reprint_close (reprint_step w e) f)
      (reprint_pair (reprint_step (reprint_step (reprint_step w e) f) g) h) = h.

Lemma reprint_step_stay w : reprint_step w false = w.
Proof. destruct w as [a b c d]; destruct b; reflexivity. Qed.

(** Note: Even giving the fourth reader the second closing mark in addition to the public first review and the fourth pair cannot guarantee the fourth return while preserving both first answers. *)
Theorem reprint_fourth_impossible {M : Type} review decide
    (privacy : @reprint_private M review)
    (good : reprint_fourth_with_second_close review decide) : False.
Proof.
  pose (w := reprint_bits false false false false).
  destruct (privacy w false) as [v [same obs]].
  change (review v true = review w false) in same.
  change (reprint_pair v true = reprint_pair w false) in obs.
  assert (close : reprint_close v true = reprint_close w false)
    by (unfold reprint_close; injection obs; auto).
  pose proof (good w false false false false) as h.
  pose proof (good v true false true true) as k.
  rewrite !reprint_step_stay in k.
  rewrite (reprint_same_twice v true), same, obs in k.
  unfold reprint_close in close, h, k.
  repeat rewrite reprint_step_stay in h.
  repeat rewrite reprint_step_stay in close.
  repeat rewrite reprint_step_stay in k.
  rewrite close in k. congruence.
Qed.
