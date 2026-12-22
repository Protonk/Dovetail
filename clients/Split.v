(** The measurement equivalence only. No estimate or choice of points. *)
From Stdlib Require Import Reals Lra.
From Dovetail Require Import Connections TwoReadings.
Open Scope R_scope.

Theorem joined_price (F : R -> R) (K x a b c A B C : R)
    (gap : forall t, F t = K+x*t^2)
    (pa : 0<=A) (pb : 0<=B) (old : A^2=a*c-b^2)
    (new : B^2=2*(a+2*b+c)*(2*(a-2*b+c))-(2*(a-c))^2) :
  A<=C*Rabs x <-> B<=2*C*Rabs (second (F (-1)) (F 0) (F 1)).
Proof.
  pose proof (proj1 (proj2 (gap_three F K x gap))) as e.
  rewrite ruler_change, <-old in new.
  rewrite (twice_price A C _ _ e), (area_price A B _ pa pb new).
  rewrite Rmult_assoc. reflexivity.
Qed.
