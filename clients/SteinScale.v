(** The finite implications in the Stein follow-up. Height theory,
    Fourier estimates and the interpretation of each row are external. *)
From Stdlib Require Import List ZArith Reals Lra.
From Dovetail Require Import Comparisons Scale ActiveRows.
Import ListNotations.

Open Scope R_scope.
Definition numerator_234446 (u v : R) :=
  u^4 + 158*u^2*v^2 - 2312*u*v^3 + 7108*v^4.

Theorem lower_quartic_234446 (u v : R) :
    u^4 <= 32*numerator_234446 u v /\ v^4 <= 32*numerator_234446 u v.
Proof.
  assert (sq : 0 <= (220*u*v-1156*v^2)^2) by apply pow2_ge_0.
  assert (cross : 0 <= (u^2-32*v^2)^2) by apply pow2_ge_0.
  assert (left : 0 <= u^4) by (replace (u^4) with ((u^2)^2) by ring; apply pow2_ge_0).
  assert (right : 0 <= v^4) by (replace (v^4) with ((v^2)^2) by ring; apply pow2_ge_0).
  unfold numerator_234446. split; nra.
Qed.

(** For a reduced basis (a,b,c) are the squared lengths and pairing. *)
Theorem short_pair_234446 (a b c : R)
    (least : 12/25 <= a) (ordered : a <= b) (reduced : -a <= 2*c <= a)
    (cost : a*b-c^2 <= 7/25) : b <= 7/9.
Proof.
  assert (square : 4*c^2 <= a^2) by nra.
  assert (det : 3*(a*b) <= 4*(a*b-c^2)) by nra.
  nra.
Qed.

Open Scope Z_scope.
(** Upper bounds and an independent positive quantity. The rows alone
    have a common zero-magnitude reading. *)
Definition two_bills : list (list Z) := [[0;1;-2]; [0;-1;1]].
Example bills_can_wait (d : Z) : ~ closes (sharpen d two_bills).
Proof.
  rewrite (precision_unused two_bills d 2 [1] eq_refl).
  - intros [w h]. exact (alternatives_disjoint _ w [1;2;1] h eq_refl).
  - intros u [<-|[<-|[]]]; vm_compute; discriminate.
Qed.

(** A comparison valid on the nonzero branch could change the answer.
    With an allowance of ten, equality at precision twenty still fits. *)
Definition borrowed_row : list (list Z) := [-10;0;1]::two_bills.
Example equality_at_twenty : survivor (sharpen 20 borrowed_row) [1;20;10] = true.
Proof. reflexivity. Qed.
Example one_step_later : exclusion (sharpen 21 borrowed_row) [1;2;1;0] = true.
Proof. reflexivity. Qed.
