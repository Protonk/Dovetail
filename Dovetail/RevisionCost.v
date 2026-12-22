From Stdlib Require Import List Bool ZArith Lia.

(** A different question. Can either entry of a dated pair ever change?
    All quantities except the number of revisions have common scale D.
    Any local error, including a change of reference, goes into charge.
    The two inequalities imply L(here) <= 2^(-moves) L(there).
    No positive charge can be silently renewed on a loop. *)
Open Scope Z_scope.
Record quote := Q { trial : Z; reserve : Z }.
Definition L (q : quote) := trial q - reserve q.
Record row := Row { here : quote; there : quote; moves : nat; charge : Z }.
Definition ok (D : Z) (q : quote) :=
  (0 <=? trial q) && (trial q <=? D) && (0 <=? reserve q).
Definition allowed (D : Z) (r : row) :=
  let f := 2 ^ Z.of_nat (moves r) in
  ok D (here r) && ok D (there r) && (0 <=? charge r) &&
  (f*(trial (here r)-charge r) <=? trial (there r)) &&
  (reserve (there r) <=? f*(reserve (here r)-charge r)).
Definition check (D : Z) (start : quote) (rows : list row) :=
  (0 <? D) && ok D start && (D <? 2*L start) && forallb (allowed D) rows.

Lemma advance D x y k e (pos : 0 < D) (paid : allowed D (Row x y k e) = true)
    (strict : D < 2*L x) : k = 0%nat /\ D < 2*L y.
Proof.
  unfold allowed, ok in paid. cbn [here there moves charge] in paid.
  repeat rewrite andb_true_iff in paid. repeat rewrite Z.leb_le in paid.
  assert (h : 2 ^ Z.of_nat k * L x <= L y) by (unfold L; nia).
  assert (hy : L y <= D) by (unfold L; lia).
  destruct k as [|k].
  - change (1*L x <= L y) in h. lia.
  - rewrite Nat2Z.inj_succ, Z.pow_succ_r in h by lia.
    pose proof (Z.pow_pos_nonneg 2 (Z.of_nat k) ltac:(lia) ltac:(lia)).
    nia.
Qed.

(** This obligation belongs to the application. Every actual transition
    must be covered. A finite list of trials alone cannot supply it. *)
Definition covers (rows : list row) (q : nat -> quote) (units : nat -> nat) :=
  forall n, exists e, In (Row (q n) (q (S n)) (units n) e) rows.

Theorem no_revision D rows q units
    (accepted : check D (q 0%nat) rows = true) (bridge : covers rows q units) :
    forall n, units n = 0%nat.
Proof.
  unfold check in accepted. repeat rewrite andb_true_iff in accepted.
  destruct accepted as [[[hp _] hs] ho].
  apply Z.ltb_lt in hp. apply Z.ltb_lt in hs. rewrite forallb_forall in ho.
  assert (step : forall n, D < 2*L (q n) ->
                     units n = 0%nat /\ D < 2*L (q (S n))).
  { intros n gt. destruct (bridge n) as [e he].
    exact (advance D _ _ _ e hp (ho _ he) gt). }
  assert (all : forall n, D < 2*L (q n)).
  { induction n as [|n hn]. exact hs. exact (proj2 (step n hn)). }
  intro n. exact (proj1 (step n (all n))).
Qed.

(** Connect the previous rule to two dated entries after the first finite
    upper report. A unit is one unit of improvement, on either side. *)
Definition improvements (A B : nat -> nat) (n : nat) :=
  ((A (S n) - A n) + (B n - B (S n)))%nat.
Theorem both_fixed D rows q (A B : nat -> nat)
    (monotone : forall n, (A n <= A (S n) /\ B (S n) <= B n)%nat)
    (accepted : check D (q 0%nat) rows = true)
    (bridge : covers rows q (improvements A B)) :
    forall n, A n = A 0%nat /\ B n = B 0%nat.
Proof.
  intro n. induction n as [|n ih]. auto.
  pose proof (no_revision D rows q _ accepted bridge n) as h.
  unfold improvements in h. specialize (monotone n). lia.
Qed.
