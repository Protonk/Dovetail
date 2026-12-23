(** Reading the third gap from a moving fifth-gap probe. The exterior
    reports fix u. Only the present probe is available to the clerk. *)
From Stdlib Require Import Reals Lra.
Open Scope R_scope.

Definition gap_center (n u v : R) := 6*u + 6*v*((n/(n+1))^2 - 1).
Definition gap_error (n : R) := 12/(n+8).
Definition gap_allows (n u v z : R) := Rabs (z - gap_center n u v) <= gap_error n.

(** The half separation is positive at every finite visit. *)
Lemma gap_positive (n : R) (date : 1 <= n) :
    0 < 1 - (n/(n+1))^2.
Proof.
  apply Rmult_lt_reg_l with ((n+1)^2); [nra|].
  field_simplify; nra.
Qed.

Definition gap_midpoint (n u : R) :=
  (gap_center n u 1 + gap_center n u 2)/2.

Lemma gap_contact (n u e : R) (date : 1 <= n)
    (bound : 3*(1 - (n/(n+1))^2) <= e) :
    Rabs (gap_midpoint n u - gap_center n u 1) <= e /\
    Rabs (gap_midpoint n u - gap_center n u 2) <= e.
Proof.
  pose proof (gap_positive n date).
  unfold gap_midpoint, gap_center. split; apply Rabs_le; lra.
Qed.

(** Contact at the boundary is enough. The midpoint is an admissible
    common report for every radius at least half the separation. *)
Theorem gap_threshold (n u e : R) (date : 1 <= n) :
  (exists z, Rabs (z - gap_center n u 1) <= e /\
             Rabs (z - gap_center n u 2) <= e) <->
  3*(1 - (n/(n+1))^2) <= e.
Proof.
  split.
  - intros [z [a b]]. unfold gap_center, Rabs in a, b.
    repeat destruct Rcase_abs; lra.
  - intro bound. exists (gap_midpoint n u). now apply gap_contact.
Qed.

Lemma gap_budget (n : R) (date : 1 <= n) :
  3*(1 - (n/(n+1))^2) <= gap_error n <->
  (2*n+1)*(n+8) <= 4*(n+1)^2.
Proof.
  unfold gap_error.
  assert (pos : 0 < (n+1)^2*(n+8)) by (apply Rmult_lt_0_compat; nra).
  split.
  - intro h. apply (Rmult_le_compat_l _ _ _ (Rlt_le _ _ pos)) in h.
    field_simplify in h; nra.
  - intro h. apply Rmult_le_reg_l with ((n+1)^2*(n+8)); [exact pos|].
    field_simplify; nra.
Qed.

Theorem gap_schedule (n u : R) (date : 1 <= n) :
  (exists z, gap_allows n u 1 z /\ gap_allows n u 2 z) <->
  (2*n+1)*(n+8) <= 4*(n+1)^2.
Proof.
  unfold gap_allows. rewrite gap_threshold by assumption. now apply gap_budget.
Qed.

Theorem gap_early (n u v w z : R) (date : 1 <= n <= 4)
    (a : v=1 \/ v=2) (b : w=1 \/ w=2)
    (c : gap_allows n u v z) (d : gap_allows n u w z) : v=w.
Proof.
  assert (apart : ~ (exists z, gap_allows n u 1 z /\ gap_allows n u 2 z)).
  { rewrite gap_schedule by lra. nra. }
  destruct a, b; subst; try reflexivity; exfalso; apply apart;
  exists z; split; assumption.
Qed.

Theorem gap_late_midpoint (n u : R) (date : 5 <= n) :
    gap_allows n u 1 (gap_midpoint n u) /\
    gap_allows n u 2 (gap_midpoint n u).
Proof.
  apply gap_contact; [lra|].
  rewrite gap_budget by lra. nra.
Qed.

Theorem gap_late (n u : R) (date : 5 <= n) :
    exists z, gap_allows n u 1 z /\ gap_allows n u 2 z.
Proof. exists (gap_midpoint n u). now apply gap_late_midpoint. Qed.

Example gap_fifth : gap_allows 5 1 1 (13/4) /\ gap_allows 5 1 2 (13/4).
Proof.
  unfold gap_allows, gap_center, gap_error. split; apply Rabs_le; lra.
Qed.
