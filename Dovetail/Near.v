(** What the distances and the packets certify. No printed routes yet. *)
From Stdlib Require Import Reals Lra.
Open Scope R_scope.

Theorem near_slope (m j a b:R) (recurrence:(m+j)*b=(m-j)*a) :
  (m+j)*((2*j+1)*b-(2*j-1)*a)=2*(m-2*j^2)*a.
Proof. pose proof (f_equal (Rmult (2*j+1)) recurrence). nra. Qed.

(** A packet fixes each of four values in z. After their common factor
    H is removed, the three even Chebyshev modes act on the remaining
    cubic by these three rows, scaled by 4608. *)
Definition near_null (a b c d:R) :=
  192*a+144*b+124*c+108*d=0 /\
  192*a+208*b+184*c+162*d=0 /\
  64*a+32*b+32*c+35*d=0.

Theorem near_rank (a b c d:R) :
  near_null a b c d <-> 61*b= -1332*a /\ 61*c=2400*a /\ 61*d= -1088*a.
Proof. unfold near_null. split; intros; repeat split; lra. Qed.

Theorem near_degree (a b c:R) (low:near_null a b c 0) :
  a=0 /\ b=0 /\ c=0 /\ near_null 61 (-1332) 2400 (-1088).
Proof. apply near_rank in low. unfold near_null. repeat split; lra. Qed.

(** The remaining uncertainty in the magnified limit for the two
    specified histories. Add a condition if the estimate must be realized. *)
Theorem near_quote (e:R) :
  ((exists z, Rabs (1-z)<=e /\ Rabs (3-z)<=e) <-> 1<=e) /\
  ((exists z, (z=1 \/ z=3) /\ Rabs (1-z)<=e /\ Rabs (3-z)<=e) <-> 2<=e).
Proof.
  split; split.
  - intros [z [a b]]. unfold Rabs in *. repeat destruct Rcase_abs; lra.
  - intro. exists 2. unfold Rabs. repeat destruct Rcase_abs; lra.
  - intros [z [[a|a] [b c]]]; unfold Rabs in *; repeat destruct Rcase_abs; lra.
  - intro. exists 1. unfold Rabs. repeat destruct Rcase_abs; intuition lra.
Qed.

(** On the angular ruler the same crest is index one or index n. *)
Theorem near_crest (n u step:R) (pos:0<n) (old:n*u=1)
    (fine:n^2*step=1) : u=n*step.
Proof. apply Rmult_eq_reg_l with n; nra. Qed.

(** For n around, n^3 up, let b=n^2 a. Short and long are squared
    paper lengths for n and n^2 strips. The long chord has length h. *)
Theorem near_strip (n b h short long:R) (count:4<=n) (bounds:27<=b<=30)
    (chord:n*h=8) (first:n^2*short=h^2+b^2) (second:long=h^2+b^2) :
  0<h<=2 /\ short<81 /\ 729<=long<=904 /\ long=n^2*short.
Proof.
  assert (0<h) by (apply Rmult_lt_reg_l with n; nra).
  assert (h<=2) by (apply Rmult_le_reg_l with n; nra).
  assert (729<=long<=904) by nra.
  assert (short<81) by (apply Rmult_lt_reg_l with (n^2); nra).
  intuition lra.
Qed.

(** A normalized Runge rise across a gap of width at most one in grid
    units is at most 5/m. The inequality includes the two shortened pieces. *)
Theorem near_rise (m x y:R) (hm:0<m) (xy:0<=x<=y) (step:y<=x+1) :
  0 <= 25/m^2*((y^2-x^2)/((1+25*x^2/m^2)*(1+25*y^2/m^2))) <= 5/m.
Proof.
  assert (p:0<m^2) by nra.
  assert (q:0<(m^2+25*x^2)*(m^2+25*y^2)) by
    (apply Rmult_lt_0_compat; nra).
  replace (25/m^2*((y^2-x^2)/((1+25*x^2/m^2)*(1+25*y^2/m^2))))
    with (25*m^2*(y^2-x^2)/((m^2+25*x^2)*(m^2+25*y^2)))
    by (field; repeat split; nra).
  split.
  - unfold Rdiv. apply Rmult_le_pos; [apply Rmult_le_pos; nra|].
    left. now apply Rinv_0_lt_compat.
  - assert (b:5*m*(y^2-x^2)<=m^2+25*x^2+25*y^2).
    { assert (e:5*m*(x+y)<=m^2+25*x^2+25*y^2) by
        (pose proof (Rle_0_sqr (5*x-m/2)); pose proof (Rle_0_sqr (5*y-m/2));
         unfold Rsqr in *; nra).
      assert (y^2-x^2<=x+y) by nra.
      nra. }
    pose proof (Rmult_le_compat_l _ _ _ (Rlt_le _ _ p) b).
    apply Rmult_le_reg_r with ((m^2+25*x^2)*(m^2+25*y^2)); [exact q|].
    apply Rmult_le_reg_r with m; [exact hm|].
    field_simplify; nra.
Qed.
