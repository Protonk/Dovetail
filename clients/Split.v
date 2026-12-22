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

Theorem joined_stride (K M H N u v h k x a b c A B C : R)
    (common : k^2=h^2) (nz : h<>0)
    (pa : 0<=A) (pb : 0<=B) (old : A^2=a*c-b^2)
    (new : B^2=2*(a+2*b+c)*(2*(a-2*b+c))-(2*(a-c))^2) :
  A<=C*Rabs x <-> bendAt H N B v k<=4*C*Rabs (bendAt K M x u h).
Proof.
  rewrite ruler_change, <-old in new.
  assert (e : B=4*A) by nra.
  rewrite (shared_stride H N K M v u h k A x C common nz), e.
  unfold bendAt at 1 3. rewrite !bend. split; nra.
Qed.

(** The two numerical bounds must come from outside. *)
Theorem local_exclusion (a b c z : R)
    (shortest : 47/100<a) (ordered : a<=b) (red : -a<=2*c<=a)
    (six : b<77/100 -> 1088639/1000000<=4*(a*b-c^2))
    (old : z<=1082768/1000000) :
  z<4*(a*b-c^2).
Proof.
  apply (reduced_receipt a b c z (47/100) (77/100)); try lra.
Qed.
