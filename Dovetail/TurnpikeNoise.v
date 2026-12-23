(** Calibrated distances on a line with a fixed unit grid. *)
From Stdlib Require Import Reals ZArith Lra Lia.
Open Scope R_scope.

Lemma turnpike_integer_gap (x y z : Z) :
  (x+y=z)%Z \/ 1 <= Rabs (IZR x + IZR y - IZR z).
Proof.
  destruct (Z.eq_dec (x+y) z) as [same|different]; [now left|right].
  rewrite <- plus_IZR, <- minus_IZR.
  destruct (Z_lt_le_dec (x+y-z) 0) as [neg|pos].
  - assert (h : IZR (x+y-z) <= -1) by (apply (IZR_le _ (-1)); lia).
    rewrite Rabs_left1 by lra. lra.
  - assert (h : 1 <= IZR (x+y-z)) by (apply (IZR_le 1); lia).
    rewrite Rabs_right by lra. lra.
Qed.

(** Note: If three true lengths add and each is within $e$ of an integer label, the labels also add whenever $3e<1$. *)
Theorem turnpike_label_addition (x y z : Z) (a b c e : R)
    (fine : 3*e<1) (add : a+b=c)
    (ha : Rabs (a-IZR x)<=e)
    (hb : Rabs (b-IZR y)<=e)
    (hc : Rabs (c-IZR z)<=e) : (x+y=z)%Z.
Proof.
  destruct (turnpike_integer_gap x y z) as [same|gap]; [exact same|].
  unfold Rabs in *. repeat destruct Rcase_abs; lra.
Qed.

Theorem turnpike_threshold_control :
  Rabs (4/3-IZR 1)<=1/3 /\ Rabs (4/3-IZR 1)<=1/3 /\
  Rabs (8/3-IZR 3)<=1/3 /\ (1+1<>3)%Z.
Proof.
  simpl. repeat split; try lia;
  unfold Rabs; destruct Rcase_abs; lra.
Qed.

Section Grid.
Context {I : Type}.
Variable point : I -> R.
Variable label : I -> I -> Z.
Variable origin : I.
Variable e : R.
Hypothesis fine : 3*e<1.
Hypothesis leftmost : forall i, point origin <= point i.
Hypothesis diagonal : forall i, label i i = 0%Z.
Hypothesis symmetric : forall i j, label i j = label j i.
Hypothesis positive : forall i j, i<>j -> (0<label i j)%Z.
Hypothesis reading : forall i j, Rabs (Rabs (point j-point i)-IZR (label i j))<=e.

Definition turnpike_coordinate i := label origin i.

Lemma turnpike_grid_order i j (ordered : point i<=point j) :
  (turnpike_coordinate i+label i j=turnpike_coordinate j)%Z.
Proof.
  unfold turnpike_coordinate.
  pose proof (reading origin i) as a.
  pose proof (reading i j) as b.
  pose proof (reading origin j) as c.
  rewrite (Rabs_right (point i-point origin)) in a by (pose proof (leftmost i); lra).
  rewrite (Rabs_right (point j-point i)) in b by lra.
  rewrite (Rabs_right (point j-point origin)) in c by (pose proof (leftmost j); lra).
  eapply turnpike_label_addition; [exact fine| |exact a|exact b|exact c]. lra.
Qed.

Theorem turnpike_grid_distances i j :
  Rabs (IZR (turnpike_coordinate j)-IZR (turnpike_coordinate i))=IZR (label i j).
Proof.
  assert (nonnegative : forall a b, (0<=label a b)%Z).
  { intros a b. destruct (Z_le_gt_dec 0 (label a b)); [assumption|].
    exfalso. apply Z.lt_irrefl with (x:=0%Z).
    assert (a<>b) by (intro same; subst; rewrite diagonal in g; lia).
    pose proof (positive a b H). lia. }
  destruct (Rle_dec (point i) (point j)) as [ordered|reverse].
  - pose proof (turnpike_grid_order i j ordered) as h.
    apply (f_equal IZR) in h. rewrite plus_IZR in h.
    pose proof (IZR_le _ _ (nonnegative i j)) as n.
    rewrite Rabs_right by lra. lra.
  - pose proof (turnpike_grid_order j i ltac:(lra)) as h.
    apply (f_equal IZR) in h. rewrite plus_IZR in h.
    pose proof (IZR_le _ _ (nonnegative j i)) as n.
    rewrite Rabs_left1 by lra. rewrite symmetric. lra.
Qed.
End Grid.

(** A bill is an attained minimax price, over all marked centres. *)
Definition turnpike_optimum {I : Type} (distance : I -> I -> R) (p : R) :=
  (exists i, forall j, distance i j<=p) /\
  (forall i, exists j, p<=distance i j).

(** Note: If every corresponding marked distance differs by at most $e$, the two attained optimal marked prices differ by at most $e$. *)
Theorem turnpike_grid_price {I : Type} (d g : I -> I -> R) (p q e : R)
    (close : forall i j, Rabs (d i j-g i j)<=e)
    (real_price : turnpike_optimum d p)
    (grid_price : turnpike_optimum g q) : Rabs (p-q)<=e.
Proof.
  destruct real_price as [[i hi] hd].
  destruct grid_price as [[k hk] hg].
  destruct (hd k) as [j hj].
  destruct (hg i) as [l hl].
  pose proof (close k j) as first.
  pose proof (close i l) as second.
  specialize (hi l). specialize (hk j).
  unfold Rabs in *. repeat destruct Rcase_abs; lra.
Qed.

Theorem turnpike_estimate_gap (x y z a b c e : R)
    (fine : 6*e<1) (gap : x+y=z \/ 1<=Rabs (x+y-z))
    (ha : Rabs (a-x)<=e) (hb : Rabs (b-y)<=e)
    (hc : Rabs (c-z)<=e) :
    Rabs (a+b-c)<=3*e <-> x+y=z.
Proof.
  unfold Rabs in *. repeat destruct Rcase_abs;
  destruct gap; split; intro h; lra.
Qed.

(** Note: If three real estimates are each within $e$ of their respective integers, their signed addition residual has absolute value at most $3e$ exactly when those integers add, provided $6e<1$. *)
Theorem turnpike_estimated_equality (x y z : Z) (a b c e : R)
    (fine : 6*e<1)
    (ha : Rabs (a-IZR x)<=e) (hb : Rabs (b-IZR y)<=e)
    (hc : Rabs (c-IZR z)<=e) :
    Rabs (a+b-c)<=3*e <-> (x+y=z)%Z.
Proof.
  assert (gap : IZR x+IZR y=IZR z \/ 1<=Rabs (IZR x+IZR y-IZR z)).
  { destruct (turnpike_integer_gap x y z) as [same|apart]; [left|now right].
    rewrite <- plus_IZR, same. reflexivity. }
  rewrite (turnpike_estimate_gap _ _ _ _ _ _ _ fine gap ha hb hc).
  rewrite <- plus_IZR.
  split; [apply eq_IZR|intro same; now rewrite same].
Qed.

Corollary turnpike_coordinate_price {I : Type} (point : I -> R)
    (label : I -> I -> Z) (origin : I) (e p q : R)
    (fine : 3*e<1)
    (leftmost : forall i, point origin<=point i)
    (diagonal : forall i, label i i=0%Z)
    (symmetric : forall i j, label i j=label j i)
    (positive : forall i j, i<>j -> (0<label i j)%Z)
    (reading : forall i j, Rabs (Rabs (point j-point i)-IZR (label i j))<=e)
    (real_price : turnpike_optimum (fun i j => Rabs (point j-point i)) p)
    (grid_price : turnpike_optimum
      (fun i j => Rabs (IZR (label origin j)-IZR (label origin i))) q) :
    Rabs (p-q)<=e.
Proof.
  eapply turnpike_grid_price; [|exact real_price|exact grid_price].
  intros i j.
  change (Rabs (Rabs (point j-point i) -
    Rabs (IZR (turnpike_coordinate label origin j)-
          IZR (turnpike_coordinate label origin i)))<=e).
  rewrite (turnpike_grid_distances point label origin e fine leftmost diagonal
    symmetric positive reading i j).
  apply reading.
Qed.

Theorem turnpike_estimate_boundary_control :
  let e := 1/6 in
  let a := 1+e in let b := 1+e in let c := 3-e in
  Rabs (a-1)<=e /\ Rabs (b-1)<=e /\ Rabs (c-3)<=e /\
  Rabs (a+b-c)<=3*e /\ (1+1<>3)%Z.
Proof.
  cbv zeta. repeat split; try lia;
  unfold Rabs; destruct Rcase_abs; lra.
Qed.
