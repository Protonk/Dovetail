(** Residues of a transported signed height gap. The arithmetic input
    supplies the linear coefficient u and the curvature c. *)
From Stdlib Require Import ZArith Lia Reals Lra.
Open Scope R_scope.

Definition transported (c u : R) (n k : Z) :=
  IZR n*c + IZR k*u.

Lemma short_residue (c v d : R) (small : 0 <= d) (margin : d < v)
    (half : 6*v < c) (n h : Z) (bound : (-3 <= h <= 3)%Z)
    (different : h <> 0%Z) :
    d < Rabs (transported c v n h).
Proof.
  unfold transported.
  assert (hlo : -3 <= IZR h) by (apply (IZR_le (-3)); lia).
  assert (hhi : IZR h <= 3) by (apply (IZR_le _ 3); lia).
  assert (hp : 0 < v) by lra.
  assert (hc : 0 < c) by lra.
  destruct (Z.lt_trichotomy n 0) as [neg|[zero|positive]].
  - assert (nl : IZR n <= -1) by (apply (IZR_le _ (-1)); lia).
    rewrite Rabs_left1; nra.
  - subst n. simpl.
    destruct (Z.lt_trichotomy h 0) as [neg|[zero|positive]]; [|contradiction|].
    + assert (hl : IZR h <= -1) by (apply (IZR_le _ (-1)); lia).
      rewrite Rabs_left1; nra.
    + assert (hl : 1 <= IZR h) by (apply (IZR_le 1); lia).
      rewrite Rabs_right; nra.
  - assert (nl : 1 <= IZR n) by (apply (IZR_le 1); lia).
    rewrite Rabs_right; nra.
Qed.

Lemma reduced_residue (c u d : R) (p n h : Z) (small : 0 <= d)
    (margin : d < u+IZR p*c) (half : 6*(u+IZR p*c) < c)
    (bound : (-3 <= h <= 3)%Z) (different : h <> 0%Z) :
    d < Rabs (transported c u n h).
Proof.
  replace (transported c u n h)
    with (transported c (u+IZR p*c) (n-p*h) h).
  - apply short_residue; assumption.
  - unfold transported. rewrite minus_IZR, mult_IZR. ring.
Qed.

(** Note: Let $c,u,d$ be real with $d\ge0$ and let an integer $p$ satisfy $d<u+pc<c/6$. Among numbers $nc+ku$ with integers $n$ and $k$ from $-2$ through $1$, any two having different $k$ are separated by more than $d$. *)
Theorem transport_separation (c u d : R) (p : Z) (small : 0 <= d)
    (margin : d < u+IZR p*c) (half : 6*(u+IZR p*c) < c)
    (n m k l : Z) (kb : (-2 <= k <= 1)%Z) (lb : (-2 <= l <= 1)%Z)
    (distinct : k <> l) :
    d < Rabs (transported c u n k - transported c u m l).
Proof.
  replace (transported c u n k - transported c u m l)
    with (transported c u (n-m) (k-l)).
  - apply (reduced_residue c u d p); try assumption; lia.
  - unfold transported. rewrite !minus_IZR. ring.
Qed.

Lemma transport_cross (c u d : R) (p : Z) (small : 0 <= d)
    (margin : d < u+IZR p*c) (half : 6*(u+IZR p*c) < c)
    (n m k l : Z) (kb : (-2 <= k <= 1)%Z) (lb : (-2 <= l <= 1)%Z)
    (distinct : k <> l) (integer_sign : (n+m)%Z <> 0%Z) :
    d < Rabs (transported c u n k + transported c u m l).
Proof.
  replace (transported c u n k + transported c u m l)
    with (transported c u (n+m) (k+l)).
  2: { unfold transported. rewrite !plus_IZR. ring. }
  destruct (Z.eq_dec (k+l) 0) as [zero|nonzero].
  - rewrite zero. unfold transported. simpl.
    destruct (Z.lt_trichotomy (n+m) 0) as [neg|[z|positive]]; [|contradiction|].
    + assert (hn : IZR (n+m) <= -1) by (apply (IZR_le _ (-1)); lia).
      rewrite Rabs_left1; nra.
    + assert (hn : 1 <= IZR (n+m)) by (apply (IZR_le 1); lia).
      rewrite Rabs_right; nra.
  - apply (reduced_residue c u d p); try assumption; lia.
Qed.

Lemma absolute_compare (x y d : R)
    (different : d < Rabs (x-y)) (opposite : d < Rabs (x+y)) :
    d < Rabs (Rabs x-Rabs y).
Proof.
  destruct (Rle_dec 0 x) as [px|nx];
  destruct (Rle_dec 0 y) as [py|ny].
  - rewrite (Rabs_right x), (Rabs_right y) by lra. exact different.
  - rewrite (Rabs_right x), (Rabs_left1 y) by lra.
    replace (x- -y) with (x+y) by ring. exact opposite.
  - rewrite (Rabs_left1 x), (Rabs_right y) by lra.
    replace (-x-y) with (-(x+y)) by ring.
    rewrite Rabs_Ropp. exact opposite.
  - rewrite (Rabs_left1 x), (Rabs_left1 y) by lra.
    replace (-x- -y) with (-(x-y)) by ring.
    rewrite Rabs_Ropp. exact different.
Qed.

(** Note: Under the same bounds $d\ge0$ and $d<u+pc<c/6$ for an integer $p$, restrict $n$ to any set $N$ of integers. The magnitudes of $nc+ku$ for different $k$ from $-2$ through $1$ are separated by more than $d$ if and only if $N$ contains no integer together with its negative. *)
Theorem transport_absolute (c u d : R) (p : Z) (small : 0 <= d)
    (margin : d < u+IZR p*c) (half : 6*(u+IZR p*c) < c)
    (N : Z -> Prop) :
    (forall n m k l : Z, N n -> N m ->
      (-2 <= k <= 1)%Z -> (-2 <= l <= 1)%Z -> k <> l ->
      d < Rabs (Rabs (transported c u n k) - Rabs (transported c u m l)))
    <-> (forall n : Z, N n -> ~N (-n)%Z).
Proof.
  split.
  - intros separation n member negmember.
    specialize (separation n (-n)%Z 1%Z (-1)%Z member negmember ltac:(lia) ltac:(lia) ltac:(lia)).
    assert (eq : transported c u (-n) (-1) = -transported c u n 1).
    { unfold transported. rewrite opp_IZR. simpl. ring. }
    rewrite eq, Rabs_Ropp in separation.
    replace (Rabs (transported c u n 1)-Rabs (transported c u n 1)) with 0 in separation by ring.
    rewrite Rabs_R0 in separation. lra.
  - intros no_opposite n m k l hn hm kb lb distinct.
    apply absolute_compare.
    + apply (transport_separation c u d p); assumption.
    + apply (transport_cross c u d p); try assumption.
      intro eq. apply (no_opposite n hn).
      replace (-n)%Z with m by lia. exact hm.
Qed.

(** Note: For $r>0$, suppose a signed reported change equals $2rT+e_+-e_-$ or its negative. Dividing its magnitude by $2r$ differs from $|T|$ by at most $|e_+-e_-|/(2r)$. *)
Theorem transport_error_bound (r T em ep z : R) (radius : 0 < r)
    (order : z = 2*r*T+ep-em \/ z = -(2*r*T+ep-em)) :
    Rabs (Rabs z/(2*r)-Rabs T) <= Rabs (ep-em)/(2*r).
Proof.
  assert (positive : 0 < 2*r) by lra.
  assert (denominator : 2*r <> 0) by lra.
  assert (reported : Rabs z/(2*r) = Rabs (T+(ep-em)/(2*r))).
  { destruct order as [-> | ->]; rewrite ?Rabs_Ropp;
      replace (T+(ep-em)/(2*r)) with ((2*r*T+ep-em)/(2*r))
        by (field; lra);
      unfold Rdiv; rewrite Rabs_mult, Rabs_inv by lra;
      now rewrite (Rabs_right (2*r)) by lra. }
  assert (error : Rabs ((ep-em)/(2*r)) = Rabs (ep-em)/(2*r)).
  { unfold Rdiv. rewrite Rabs_mult, Rabs_inv by lra.
    now rewrite (Rabs_right (2*r)) by lra. }
  rewrite reported, <- error.
  pose proof (Rabs_triang_inv (T+(ep-em)/(2*r)) T) as upper.
  pose proof (Rabs_triang_inv T (T+(ep-em)/(2*r))) as lower.
  replace (T+(ep-em)/(2*r)-T) with ((ep-em)/(2*r)) in upper by ring.
  replace (T-(T+(ep-em)/(2*r))) with (-((ep-em)/(2*r))) in lower by ring.
  rewrite Rabs_Ropp in lower.
  apply Rabs_le. split; lra.
Qed.
