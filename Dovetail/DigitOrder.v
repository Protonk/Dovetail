(** Order of integer samples of a quadratic with bounded pairwise errors. *)
From Stdlib Require Import ZArith Lia Reals Lra.
Open Scope R_scope.

Definition digit_strip (K c p : R) (t : Z) :=
  K+c*(IZR t)^2/4-p*IZR t/2.

Definition difference_error (read : Z -> R) (K c p e : R) :=
  forall i j, Rabs ((read j-read i)-
    (digit_strip K c p j-digit_strip K c p i)) <= e.

Lemma strip_factor (K c p : R) (i j : Z) :
  digit_strip K c p j-digit_strip K c p i =
  IZR (j-i)*(c*IZR (i+j)/4-p/2).
Proof.
  unfold digit_strip. rewrite minus_IZR, plus_IZR. field.
Qed.

Lemma difference_bounds (read : Z -> R) (K c p e : R)
    (error : difference_error read K c p e) (i j : Z) :
  -e <= (read j-read i)-
        (digit_strip K c p j-digit_strip K c p i) <= e.
Proof.
  specialize (error i j).
  set (delta := (read j-read i)-
        (digit_strip K c p j-digit_strip K c p i)) in *.
  pose proof (Rle_abs delta).
  pose proof (Rle_abs (-delta)). rewrite Rabs_Ropp in H0. lra.
Qed.

Lemma digit_nonsymmetric (read : Z -> R) (K c p e : R)
    (error : difference_error read K c p e) (small : 0 <= e)
    (margin : Rabs p/2+e < c/4)
    (i j : Z) (ascending : (i<j)%Z) :
  ((i+j<0)%Z -> read j < read i) /\
  ((0<i+j)%Z -> read i < read j).
Proof.
  pose proof (difference_bounds read K c p e error i j) as bound.
  rewrite strip_factor in bound.
  assert (step : 1 <= IZR (j-i)) by (apply IZR_le; lia).
  pose proof (Rle_abs p).
  pose proof (Rle_abs (-p)). rewrite Rabs_Ropp in H0.
  pose proof (Rabs_pos p).
  assert (cp : 0 < c) by lra.
  split; intro sum.
  - assert (left : IZR (i+j) <= -1) by (apply (IZR_le _ (-1)); lia).
    assert (factor : c*IZR (i+j)/4-p/2 < -e) by nra.
    assert (product : IZR (j-i)*(c*IZR (i+j)/4-p/2) < -e) by nra.
    lra.
  - assert (right : 1 <= IZR (i+j)) by (apply IZR_le; lia).
    assert (factor : e < c*IZR (i+j)/4-p/2) by nra.
    assert (product : e < IZR (j-i)*(c*IZR (i+j)/4-p/2)) by nra.
    lra.
Qed.

(** Note: For a ruler $K+ct^2/4-pt/2$ at integer sites, suppose the errors in all differences of reported readings have magnitude at most $e\ge0$. If $|p|/2+e<c/4$, the reports strictly decrease up to zero and strictly increase thereafter. *)
Theorem digit_adjacent (read : Z -> R) (K c p e : R)
    (error : difference_error read K c p e) (small : 0 <= e)
    (margin : Rabs p/2+e < c/4) :
  forall i : Z, ((i<0)%Z -> read (i+1)%Z < read i) /\
                ((0<=i)%Z -> read i < read (i+1)%Z).
Proof.
  intros i. destruct (digit_nonsymmetric read K c p e error small
    margin i (i+1)%Z ltac:(lia)) as [left right].
  split; intro direction; [apply left|apply right]; lia.
Qed.

Lemma digit_symmetric (read : Z -> R) (K c p e : R)
    (error : difference_error read K c p e) (small : 0 <= e)
    (slope : e < Rabs p) (i j : Z) (ascending : (i<j)%Z)
    (symmetric : (i+j=0)%Z) :
    (0<p -> read j < read i) /\ (p<0 -> read i < read j).
Proof.
  pose proof (difference_bounds read K c p e error i j) as bound.
  rewrite strip_factor, symmetric in bound. simpl in bound.
  assert (step : 2 <= IZR (j-i)) by (apply IZR_le; lia).
  split; intro sign.
  - rewrite (Rabs_right p) in slope by lra.
    assert (product : IZR (j-i)*(c*0/4-p/2)< -e) by nra.
    lra.
  - rewrite (Rabs_left1 p) in slope by lra.
    assert (product : e < IZR (j-i)*(c*0/4-p/2)) by nra.
    lra.
Qed.

(** Note: For the same integer ruler and difference errors with $|p|/2+e<c/4$, if also $e<|p|$, then for every pair of integers $i<j$ the report at $i$ is smaller exactly when $i+j>0$ or both $i+j=0$ and $p<0$. No two distinct reports are equal. *)
Theorem digit_order (read : Z -> R) (K c p e : R)
    (error : difference_error read K c p e) (small : 0 <= e)
    (margin : Rabs p/2+e < c/4) (slope : e < Rabs p)
    (i j : Z) (ascending : (i<j)%Z) :
    (read i < read j <-> (0<i+j)%Z \/ ((i+j=0)%Z /\ p<0)) /\
    read i <> read j.
Proof.
  destruct (digit_nonsymmetric read K c p e error small margin i j ascending)
    as [left right].
  destruct (Z.lt_trichotomy (i+j) 0) as [neg|[zero|pos]].
  - specialize (left neg). split; [|lra]. split; [lra|intros [h|[h _]]; lia].
  - destruct (digit_symmetric read K c p e error small slope i j ascending zero)
      as [positive negative].
    destruct (Rlt_dec p 0) as [pn|nonneg].
    + specialize (negative pn). split; [|lra]. split; [intro; right; auto|auto].
    + assert (pp : 0<p).
      { rewrite Rabs_right in slope by lra. lra. }
      specialize (positive pp). split; [|lra].
      split; [lra|intros [h|[h pneg]]; [lia|lra]].
  - specialize (right pos). split; [|lra]. split; [intro; now left|auto].
Qed.

Lemma same_signed_order
    (first second : Z -> R) (K K' c c' p p' e e' : R)
    (err : difference_error first K c p e)
    (err' : difference_error second K' c' p' e')
    (small : 0<=e) (small' : 0<=e')
    (margin : Rabs p/2+e<c/4) (margin' : Rabs p'/2+e'<c'/4)
    (slope : e<Rabs p) (slope' : e'<Rabs p')
    (signs : p<0 <-> p'<0) :
    forall i j, first i<first j <-> second i<second j.
Proof.
  intros i j.
  destruct (Z.lt_trichotomy i j) as [lt|[eq|gt]].
  - destruct (digit_order first K c p e err small margin slope i j lt) as [f _].
    destruct (digit_order second K' c' p' e' err' small' margin' slope' i j lt) as [s _].
    rewrite f,s,signs. reflexivity.
  - subst j. lra.
  - destruct (digit_order first K c p e err small margin slope j i gt) as [f fn].
    destruct (digit_order second K' c' p' e' err' small' margin' slope' j i gt) as [s sn].
    assert (same : first j<first i <-> second j<second i).
    { rewrite f,s,signs. reflexivity. }
    split; intro h.
    + destruct (Rlt_dec (second j) (second i)); [apply same in r; lra|lra].
    + destruct (Rlt_dec (first j) (first i)); [apply same in r; lra|lra].
Qed.

Definition zero_slope_report (offset : R) (i : Z) :=
  digit_strip 0 16 0 i + if Z.eqb i 1 then offset else 0.

Lemma zero_slope_error (offset : R) (bounded : Rabs offset <= 1) :
  difference_error (zero_slope_report offset) 0 16 0 1.
Proof.
  intros i j. unfold zero_slope_report.
  set (a := digit_strip 0 16 0 i).
  set (b := digit_strip 0 16 0 j).
  destruct (Z.eqb i 1), (Z.eqb j 1).
  - replace (b+offset-(a+offset)-(b-a)) with 0 by ring.
    rewrite Rabs_R0. lra.
  - replace (b+0-(a+offset)-(b-a)) with (-offset) by ring.
    now rewrite Rabs_Ropp.
  - replace (b+offset-(a+0)-(b-a)) with offset by ring.
    exact bounded.
  - replace (b+0-(a+0)-(b-a)) with 0 by ring.
    rewrite Rabs_R0. lra.
Qed.

Example zero_symmetric_control :
  difference_error (zero_slope_report 1) 0 16 0 1 /\
  difference_error (zero_slope_report (-1)) 0 16 0 1 /\
  zero_slope_report 1 (-1)%Z < zero_slope_report 1 1%Z /\
  zero_slope_report (-1) 1%Z < zero_slope_report (-1) (-1)%Z.
Proof.
  repeat split.
  - apply zero_slope_error. rewrite Rabs_right; lra.
  - apply zero_slope_error. rewrite Rabs_left1; lra.
  - unfold zero_slope_report, digit_strip. simpl. lra.
  - unfold zero_slope_report, digit_strip. simpl. lra.
Qed.

Lemma tune_residue (m k l : Z)
    (kb : (-2<=k<=1)%Z) (lb : (-2<=l<=1)%Z)
    (first : ((m+133*k) mod 3=1)%Z)
    (second : ((m+133*l) mod 3=1)%Z)
    (signs : (k<0)%Z <-> (l<0)%Z) :
    k=l.
Proof.
  pose proof (Z.div_mod (m+133*k) 3 ltac:(lia)).
  pose proof (Z.div_mod (m+133*l) 3 ltac:(lia)).
  assert (k=l \/ (k=-2 /\ l=1)%Z \/ (k=1 /\ l=-2)%Z) by lia.
  destruct H1 as [same|[[ek el]|[ek el]]]; [exact same| |];
    subst k l; lia.
Qed.
