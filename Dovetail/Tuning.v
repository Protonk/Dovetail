(** An adjacent comparison is a diagonal contrast, with the right
    site visited twice. The earlier hypotheses on the ruler are explicit. *)
From Stdlib Require Import ZArith Lia Reals Lra.
From Dovetail Require Import Exchange DigitOrder Retune Transport.
Open Scope R_scope.

Definition two_sites (a b h k p q u v : R) :=
  diagonal_contrast (b+k+p+u) (a+h+p+v) (a+h+q+u) (b+k+q+v).

Lemma twice_changed (a b h k p q u v : R) :
  two_sites a b h k p q u v = 2*(b-a+k-h).
Proof.
  unfold two_sites. rewrite diagonal_contrast_invariant.
  unfold diagonal_contrast. ring.
Qed.

(** Note: Put $b$ on the diagonal and $a$ off it. With arbitrary row and column offsets and one error of magnitude at most $e\ge0$ per site, reused at both visits, the contrast always has the strict sign of $b-a$ exactly when $|b-a|>2e$. *)
Theorem site_threshold (a b e : R) (nonnegative : 0 <= e) :
  (forall h k p q u v, Rabs h <= e -> Rabs k <= e ->
    0 < (b-a)*two_sites a b h k p q u v) <-> 2*e < Rabs (b-a).
Proof.
  split.
  - intros safe. destruct (Rlt_dec (2*e) (Rabs (b-a))) as [ok|no]; [exact ok|].
    assert (small : Rabs ((b-a)/2) <= e).
    { unfold Rdiv. rewrite Rabs_mult, Rabs_inv, (Rabs_right 2) by lra. lra. }
    specialize (safe ((b-a)/2) (-((b-a)/2)) 0 0 0 0 small
                  ltac:(rewrite Rabs_Ropp; assumption)).
    rewrite twice_changed in safe. nra.
  - intros apart h k p q u v eh ek.
    rewrite twice_changed.
    pose proof (Rle_abs h). pose proof (Rle_abs k).
    pose proof (Rle_abs (-h)). pose proof (Rle_abs (-k)).
    rewrite !Rabs_Ropp in *.
    destruct (Rcase_abs (b-a)) as [neg|pos].
    + rewrite Rabs_left in apart by lra. nra.
    + rewrite Rabs_right in apart by lra. nra.
Qed.

(** Translation to the predicted turn is an identity on quadratics.
    Here p=8T in the uncentred digit_strip, T=n*c+k*u. *)
Lemma tune_translate (a c u : R) (n k t : Z) :
  let m := retune_center n k in
  let p := 8 * transported c u n k in
  digit_strip a c p (m+t) =
  digit_strip (digit_strip a c p m) c (IZR k*(8*(u+133*c)-c)) t.
Proof.
  cbv zeta. unfold digit_strip, transported, retune_center.
  repeat first [rewrite plus_IZR | rewrite minus_IZR | rewrite mult_IZR]. simpl. field.
Qed.

Definition low_at (read : Z -> R) (j : Z) :=
  read j < read (j-1)%Z /\ read j < read (j+1)%Z.

Lemma locate_low (read : Z -> R) (m : Z)
    (steps : forall i : Z,
      ((i<0)%Z -> read (m+(i+1))%Z < read (m+i)%Z) /\
      ((0<=i)%Z -> read (m+i)%Z < read (m+(i+1))%Z)) :
    forall j, low_at read j <-> j = m.
Proof.
  intro j. unfold low_at.
  pose proof (steps (j-m)%Z) as right.
  pose proof (steps (j-m-1)%Z) as left.
  replace (m+(j-m-1+1))%Z with j in left by lia.
  replace (m+(j-m-1))%Z with (j-1)%Z in left by lia.
  replace (m+(j-m+1))%Z with (j+1)%Z in right by lia.
  replace (m+(j-m))%Z with j in right by lia.
  destruct left as [l1 l2]. destruct right as [r1 r2].
  split.
  - intros [a b]. destruct (Z.lt_trichotomy j m) as [lt|[eq|gt]].
    + specialize (r1 ltac:(lia)). lra.
    + exact eq.
    + specialize (l2 ltac:(lia)). lra.
  - intro eq. split; [apply l1|apply r2]; lia.
Qed.

(** Note: Let $T=nc+ku$, $v=u+133c$ and $k=\eta-2\epsilon$ for bits $\epsilon,\eta$ and integer $n$. If $c>126$, $|8v-c|<9$ and the errors in all reported differences on $a+cj^2/4-4Tj$ are at most 14 in magnitude, the unique strict local minimum on the integers is $M=8(n-133k)+k$ and decodes to those bits. *)
Theorem tuned_minimum (read : Z -> R) (a c u : R) (n eps eta : Z)
    (ep : (0<=eps<=1)%Z) (et : (0<=eta<=1)%Z)
    (curve : 126 < c) (near : Rabs (8*(u+133*c)-c) < 9)
    (error : difference_error read a c
               (8*transported c u n (retune_code eps eta)) 14) :
  let m := retune_center n (retune_code eps eta) in
  (forall j, low_at read j <-> j=m) /\ retune_movements m=(eps,eta).
Proof.
  split; [|apply retune_movements_recover; assumption].
  pose proof (retune_code_range _ _ ep et) as kb.
  set (k := retune_code eps eta) in *.
  set (m := retune_center n k).
  set (p := 8*transported c u n k) in *.
  assert (translated : difference_error (fun t => read (m+t)%Z)
        (digit_strip a c p m) c (IZR k*(8*(u+133*c)-c)) 14).
  { intros i j. specialize (error (m+i)%Z (m+j)%Z).
    unfold m, p in *. rewrite !tune_translate in error. exact error. }
  apply (locate_low read m).
  apply (digit_adjacent _ _ _ _ _ translated ltac:(lra)).
  assert (size : Rabs (IZR k) <= 2).
  { apply Rabs_le. split; [apply (IZR_le (-2) k)|apply (IZR_le k 2)]; lia. }
  rewrite Rabs_mult. pose proof (Rabs_pos (8*(u+133*c)-c)). nra.
Qed.
