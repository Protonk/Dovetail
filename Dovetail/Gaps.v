From Stdlib Require Import ZArith Lia Reals Lra.
From Dovetail Require Import Connections.
Open Scope R_scope.

Lemma centered (a b c d : R) (pos : 0 < c) (middle : -c <= b <= c)
    (left : d < c-b) (right : d < c+b) (outside : d < 2*Rabs b)
    (i j : Z) (ascending : (i < j)%Z) :
    d < Rabs (q a b c (IZR j) - q a b c (IZR i)).
Proof.
  replace (q a b c (IZR j) - q a b c (IZR i))
    with (IZR (j-i) * (b+c*IZR (i+j))) by
    (rewrite minus_IZR, plus_IZR; unfold q; field).
  assert (step : 1 <= IZR (j-i)) by (apply IZR_le; lia).
  destruct (Z_le_gt_dec (i+j) (-1)) as [neg|other].
  - assert (sum : IZR (i+j) <= -1) by (apply (IZR_le _ (-1)); lia).
    assert (b+c*IZR (i+j) <= 0) by nra.
    rewrite Rabs_left1; nra.
  - destruct (Z.eq_dec (i+j) 0) as [zero|nonzero].
    + assert (two : 2 <= IZR (j-i)) by (apply IZR_le; lia).
      rewrite zero. simpl. replace (b+c*0) with b by ring.
      rewrite Rabs_mult, Rabs_right by lra.
      pose proof (Rabs_pos b). nra.
    + assert (sum : 1 <= IZR (i+j)) by (apply IZR_le; lia).
      assert (0 <= b+c*IZR (i+j)) by nra.
      rewrite Rabs_right; nra.
Qed.

Lemma translation (a b c : R) (m t : Z) :
    q a b c (IZR (m+t)) =
    q (q a b c (IZR m)) (b+2*c*IZR m) c (IZR t).
Proof. rewrite plus_IZR. unfold q. ring. Qed.

(** Note: For a quadratic ruler with positive quadratic coefficient and an integer position $m$ whose reading is at most either neighbour, every gap between distinct integer positions exceeds a given real threshold if and only if all three pairwise gaps among $m-1$, $m$ and $m+1$ exceed that threshold. *)
Theorem three_gaps (a b c d : R) (m : Z) (pos : 0 < c)
    (left : q a b c (IZR m) <= q a b c (IZR (m-1)))
    (right : q a b c (IZR m) <= q a b c (IZR (m+1))) :
    (forall i j : Z, (i < j)%Z ->
      d < Rabs (q a b c (IZR j) - q a b c (IZR i))) <->
    (d < Rabs (q a b c (IZR m) - q a b c (IZR (m-1))) /\
     d < Rabs (q a b c (IZR (m+1)) - q a b c (IZR m)) /\
     d < Rabs (q a b c (IZR (m+1)) - q a b c (IZR (m-1)))).
Proof.
  split.
  - intro all. repeat split; apply all; lia.
  - intros [l [r o]] i j ascending.
    replace (m-1)%Z with (m+(-1))%Z in * by lia.
    rewrite !translation in left, right, l, r, o. rewrite translation in o.
    simpl in left, right, l, r, o.
    set (linear := b+2*c*IZR m) in *.
    set (base := q a b c (IZR m)) in *.
    unfold q in left, right, l, r, o.
    assert (mid : -c <= linear <= c) by (split; nra).
    replace (base+linear*(-1)+c*(-1)*(-1)) with (base-linear+c) in * by ring.
    replace (base+linear*1+c*1*1) with (base+linear+c) in * by ring.
    replace (base-(base-linear+c)) with (linear-c) in l by ring.
    replace (base+linear+c-base) with (linear+c) in r by ring.
    replace (base+linear+c-(base-linear+c)) with (2*linear) in o by ring.
    rewrite Rabs_left1 in l by lra.
    rewrite Rabs_right in r by lra.
    rewrite Rabs_mult, (Rabs_right 2) in o by lra.
    replace i with (m+(i-m))%Z by lia.
    replace j with (m+(j-m))%Z by lia.
    rewrite !translation. fold base linear.
    apply centered; try assumption; try lra; lia.
Qed.

(** Note: Let $q$ be a quadratic ruler with positive quadratic coefficient $c$ and linear coefficient $b$. For a nonnegative threshold $d$, every gap between distinct integer positions exceeds $d$ on both $q$ and the ruler obtained by shifting its argument by one half if and only if $|b+cz|$ exceeds $d$ for every integer $z$. *)
Theorem paired_gaps (a b c d : R) (pos : 0 < c) (margin : 0 <= d) :
    ((forall i j : Z, (i < j)%Z ->
      d < Rabs (q a b c (IZR j) - q a b c (IZR i))) /\
     (forall i j : Z, (i < j)%Z ->
      d < Rabs (q a b c (IZR j+1/2) - q a b c (IZR i+1/2))))
    <-> (forall z : Z, d < Rabs (b+c*IZR z)).
Proof.
  split.
  - intros [first shifted] z.
    assert (parity : (exists n : Z, z = 2*n)%Z \/
                     (exists n : Z, z = 2*n+1)%Z).
    { pose proof (Z.div_mod z 2 ltac:(lia)).
      pose proof (Z.mod_pos_bound z 2 ltac:(lia)).
      destruct (Z.eq_dec (z mod 2) 0).
      - left. exists (z/2)%Z. lia.
      - right. exists (z/2)%Z. lia. }
    destruct parity as [[n e]|[n e]].
    + specialize (shifted (n-1)%Z n ltac:(lia)).
      rewrite e, mult_IZR, minus_IZR in *. simpl in *.
      replace (q a b c (IZR n+1/2)-q a b c (IZR n-1+1/2))
        with (b+c*(2*IZR n)) in shifted by (unfold q; field).
      exact shifted.
    + specialize (first n (n+1)%Z ltac:(lia)).
      rewrite e, plus_IZR, mult_IZR in *. simpl in *.
      replace (q a b c (IZR n+1)-q a b c (IZR n))
        with (b+c*(2*IZR n+1)) in first by (unfold q; field).
      exact first.
  - intros all. split; intros i j ascending.
    + replace (q a b c (IZR j)-q a b c (IZR i))
        with (IZR (j-i)*(b+c*IZR (i+j))) by
        (rewrite minus_IZR, plus_IZR; unfold q; field).
      pose proof (all (i+j)%Z).
      assert (step : 1 <= IZR (j-i)) by (apply IZR_le; lia).
      rewrite Rabs_mult, Rabs_right by lra. nra.
    + replace (q a b c (IZR j+1/2)-q a b c (IZR i+1/2))
        with (IZR (j-i)*(b+c*IZR (i+j+1))) by
        (rewrite minus_IZR, !plus_IZR; simpl; unfold q; field).
      pose proof (all (i+j+1)%Z).
      assert (step : 1 <= IZR (j-i)) by (apply IZR_le; lia).
      rewrite Rabs_mult, Rabs_right by lra. nra.
Qed.
