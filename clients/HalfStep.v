From Stdlib Require Import ZArith Lia Reals Lra.
From Dovetail Require Import Connections Paired Reflection Gaps.
Open Scope R_scope.

(* v shifts the real argument of the ruler. In the height application
   adding U changes the linear term by u = 2 <U,D>; take v=u/(2c).
   The new ruler may also differ by an additive constant, which cancels
   from every comparison and both signed differences. *)
Definition choose_center (r s : Z) (x v : R) :=
  if Z.eqb (label r s) 0 then x+v else x.

Lemma same_choice (r s : Z) (x v : R) :
  choose_center (r+1)%Z (s+2)%Z (x+1/2) v =
  choose_center r s x v + 1/2.
Proof.
  assert (same : label (r+1)%Z (s+2)%Z = label r s).
  { rewrite label_add. change (label 1 2) with 0%Z.
    unfold label. rewrite Z.add_0_r, Z.mod_mod by lia. reflexivity. }
  unfold choose_center. rewrite same.
  destruct (Z.eqb (label r s) 0); ring.
Qed.

Theorem half_step_choice (a b c d x v : R) (r s : Z)
    (positive : 0 < c) (margin : 0 <= d) :
    let y := choose_center r s x v in
    let w := choose_center (r+1)%Z (s+2)%Z (x+1/2) v in
    let g := q a b c in
    w = y+1/2 /\
    (reflection_first g w 1 =
       reflection_first g y 1 + reflection_second g y 1 /\
     reflection_second g w 1 = reflection_second g y 1) /\
    (((forall i j : Z, (i < j)%Z ->
      d < Rabs (grid_gap g y 1 j-grid_gap g y 1 i)) /\
      (forall i j : Z, (i < j)%Z ->
      d < Rabs (grid_gap g w 1 j-grid_gap g w 1 i))) <->
     forall z : Z, 2*d < Rabs
       (reflection_first g y 1 + IZR z*reflection_second g y 1)).
Proof.
  cbv zeta. rewrite same_choice. split; [reflexivity|].
  set (y := choose_center r s x v).
  split.
  - apply (reflection_half_step (q a b c) a b (2*c) y 1).
    intro t. unfold q. field.
  - assert (translated : forall t, q a b c (y+t) =
                                 q (q a b c y) (b+2*c*y) c t).
    { intro t. unfold q. ring. }
    assert (F : reflection_first (q a b c) y 1 = 2*(b+2*c*y)).
    { unfold reflection_first, first_signed, q. ring. }
    assert (B : reflection_second (q a b c) y 1 = 2*c).
    { unfold reflection_second, second, q. ring. }
    rewrite F, B. unfold grid_gap.
    split.
    + intros [first shifted] z.
      assert (sep : forall z : Z, d < Rabs (b+2*c*y+c*IZR z)).
      { apply (proj1 (paired_gaps (q a b c y) (b+2*c*y) c d positive margin)).
        split; intros i j ordered.
        - specialize (first i j ordered).
          rewrite !Rmult_1_l, !translated in first. exact first.
        - specialize (shifted i j ordered).
          rewrite !Rmult_1_l in shifted.
          replace (y+1/2+IZR j) with (y+(IZR j+1/2)) in shifted by ring.
          replace (y+1/2+IZR i) with (y+(IZR i+1/2)) in shifted by ring.
          rewrite !translated in shifted. exact shifted. }
      specialize (sep z).
      replace (2*(b+2*c*y)+IZR z*(2*c)) with
        (2*(b+2*c*y+c*IZR z)) by ring.
      rewrite Rabs_mult, (Rabs_right 2) by lra. lra.
    + intro sep.
      assert (filter : forall z : Z, d < Rabs (b+2*c*y+c*IZR z)).
      { intro z. specialize (sep z).
        replace (2*(b+2*c*y)+IZR z*(2*c)) with
          (2*(b+2*c*y+c*IZR z)) in sep by ring.
        rewrite Rabs_mult, (Rabs_right 2) in sep by lra. lra. }
      destruct (proj2 (paired_gaps (q a b c y) (b+2*c*y) c d
                      positive margin) filter) as [first shifted].
      split; intros i j ordered.
      * rewrite !Rmult_1_l, !translated. now apply first.
      * rewrite !Rmult_1_l.
        replace (y+1/2+IZR j) with (y+(IZR j+1/2)) by ring.
        replace (y+1/2+IZR i) with (y+(IZR i+1/2)) by ring.
        rewrite !translated. now apply shifted.
Qed.
