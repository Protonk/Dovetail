(** Real scalar version of Toromi's two-segment handoff, closed at
    the original observable. The reading on an elliptic curve and both
    comparisons must be supplied independently. *)
From Stdlib Require Import Reals Lra.
Open Scope R_scope.

Definition within (u e : R) := -e <= u <= e.
Definition route (x y z p q a b c : R) :=
  0 <= p /\ 0 <= q /\ p*q < 1 /\
  within (x-p*y) a /\ within (y-z) b /\ within (z-q*x) c.

Theorem joined x y z p q a b c (h : route x y z p q a b c) :
  within ((1-p*q)*x) (a+p*(b+c)).
Proof.
  destruct h as [hp [_ [_ [[hl hu] [[bl bu] [cl cu]]]]]].
  change (-a <= x-p*y) in hl.
  unfold within. split; nra.
Qed.

(** One checkable relative bound can suffice. All three errors, including
    the discrepancy between the middle references, are in the bill. *)
Theorem relative_zero x y z p q a b c k
    (path : route x y z p q a b c)
    (margin : p*q + k < 1)
    (bound : a+p*(b+c) <= k*Rabs x) : x = 0.
Proof.
  pose proof (joined _ _ _ _ _ _ _ _ path) as [lo hi].
  destruct (Rle_dec 0 x) as [pos|neg].
  - rewrite Rabs_right in bound by lra. nra.
  - rewrite Rabs_left in bound by lra. nra.
Qed.

(** A finite proof valid for every requested accuracy is also sufficient.
    The certificate is the uniform rule. Sampling it finitely often will
    not establish the universal hypothesis. *)
Theorem uniform_zero (x : R)
    (build : forall eps : R, 0 < eps ->
      exists y z p q a b c, route x y z p q a b c /\
                           a+p*(b+c) <= eps*(1-p*q)) : x = 0.
Proof.
  destruct (Req_dec x 0) as [zero|nz]; [exact zero|].
  assert (pos : 0 < Rabs x) by (apply Rabs_pos_lt; exact nz).
  destruct (build (Rabs x/2) ltac:(lra)) as
    (y & z & p & q & a & b & c & h & bound).
  apply (relative_zero x y z p q a b c ((1-p*q)/2) h).
  - destruct h as [_ [_ [less _]]]. lra.
  - nra.
Qed.

(** A nonzero reading passes every absolute tolerance if the multiplier
    is allowed to approach one just as fast as the residual decreases. *)
Theorem small_cost_can_fail (e : R) (he : 0 < e <= 1) :
  route 1 1 1 1 (1-e) 0 0 e /\
  0+1*(0+e) = 1-1*(1-e).
Proof. unfold route, within. repeat split; lra. Qed.

(** Suppose a nonzero answer has been normalized to a sign, and the
    three estimates are justified in those units. A necessary inequality
    on the prices no longer involves either intermediate value. *)
Theorem cost_of_a_sign s y z p q a b c
    (sign : s = 1 \/ s = -1) (path : route s y z p q a b c) :
    1 <= p*q + a+p*(b+c).
Proof.
  destruct (joined _ _ _ _ _ _ _ _ path) as [lo hi].
  destruct sign; subst s; nra.
Qed.

(** Common integer denominator. These are the two scaled real estimates
    for s = +/-1 with internal readings y,z. The budget is an upper bound
    for both possible signs, or must be supplied for each separately. *)
From Stdlib Require Import Bool ZArith.
Open Scope bool_scope.
Definition excludes (D P Q A B C : Z) :=
  ((0 <? D) && (0 <=? P) && (0 <=? Q) &&
   (0 <=? A) && (0 <=? B) && (0 <=? C) &&
   (P*Q + D*A + P*(B+C) <? D*D))%Z.

Theorem no_sign D P Q A B C (pass : excludes D P Q A B C = true)
    (s y z : R) (sign : s = 1 \/ s = -1)
    (first : within (IZR D*s - IZR P*y) (IZR A))
    (jump : within (IZR D*(y-z)) (IZR B))
    (last : within (IZR D*z - IZR Q*s) (IZR C)) : False.
Proof.
  unfold excludes in pass.
  repeat rewrite Bool.andb_true_iff in pass.
  repeat rewrite Z.ltb_lt in pass. repeat rewrite Z.leb_le in pass.
  destruct pass as [[[[[[d p] q] a] b] c] bill].
  apply IZR_lt in bill.
  repeat (rewrite plus_IZR in bill || rewrite mult_IZR in bill).
  apply IZR_lt in d. apply IZR_le in p.
  change (0 < IZR D) in d. change (0 <= IZR P) in p.
  destruct first as [f1 f2], jump as [j1 j2], last as [l1 l2].
  pose proof (Rmult_le_compat_l _ _ _ (Rlt_le _ _ d) f1) as h1.
  pose proof (Rmult_le_compat_l _ _ _ (Rlt_le _ _ d) f2) as h2.
  pose proof (Rmult_le_compat_l _ _ _ p j1) as h3.
  pose proof (Rmult_le_compat_l _ _ _ p j2) as h4.
  pose proof (Rmult_le_compat_l _ _ _ p l1) as h5.
  pose proof (Rmult_le_compat_l _ _ _ p l2) as h6.
  destruct sign; subst s; nra.
Qed.
