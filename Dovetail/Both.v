(** Multiplying both the departure and the step preserves this ambiguity. *)
From Stdlib Require Import ZArith Lia Reals Lra.
From Dovetail Require Import DigitOrder.
Open Scope R_scope.

(** Note: Let $0\le e<v$ and $v+e<c/4$. For any real $s\ge1$, two rulers $K+sc t^2/4+svt/2$ and $K'+sc t^2/4+svt$ at integer sites have identical complete order of reported readings, provided the errors in all differences of each set of reports have magnitude at most $e$. *)
Theorem both_scaled_order (first second : Z -> R) (K K' c v e s : R)
    (small : 0<=e) (slope : e<v) (margin : v+e<c/4) (scale : 1<=s)
    (error : difference_error first K (s*c) (-s*v) e)
    (error' : difference_error second K' (s*c) (-2*s*v) e) :
    forall i j, (first i<first j <-> second i<second j) /\
                (first i=first j <-> second i=second j).
Proof.
  assert (negative : -s*v<0) by nra.
  assert (negative' : -2*s*v<0) by nra.
  assert (margin1 : Rabs (-s*v)/2+e<s*c/4).
  { rewrite Rabs_left1 by lra.
    assert (s*e>=e) by nra.
    assert (s*v+s*e<s*c/4) by nra. nra. }
  assert (margin2 : Rabs (-2*s*v)/2+e<s*c/4).
  { rewrite Rabs_left1 by lra.
    assert (s*e>=e) by nra.
    assert (s*v+s*e<s*c/4) by nra. nra. }
  assert (slope1 : e<Rabs (-s*v)).
  { rewrite Rabs_left1 by lra. nra. }
  assert (slope2 : e<Rabs (-2*s*v)).
  { rewrite Rabs_left1 by lra. nra. }
  assert (same : forall i j, first i<first j <-> second i<second j).
  { apply (same_signed_order first second K K' (s*c) (s*c)
       (-s*v) (-2*s*v) e e error error' small small
       margin1 margin2 slope1 slope2). lra. }
  intros i j. split; [apply same|].
  pose proof (same i j). pose proof (same j i).
  split; intro equality; lra.
Qed.
