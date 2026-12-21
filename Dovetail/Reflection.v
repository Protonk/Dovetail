(** Reflection of a quadratic on an integer grid. *)
From Stdlib Require Import ZArith Lia Reals Lra.
From Dovetail Require Import Connections.
Open Scope R_scope.

Definition first_signed (a e : R) := e-a.

Definition grid_gap (g : R -> R) (x h : R) (j : Z) :=
  g (x+h*IZR j).

Definition reflection_first (g : R -> R) (x h : R) :=
  first_signed (g (x-h)) (g (x+h)).

Definition reflection_second (g : R -> R) (x h : R) :=
  second (g (x-h)) (g x) (g (x+h)).

Lemma reflection_factor (g : R -> R) (K M C x h : R)
    (gap : forall t, g t = q K M (C/2) t) (i j : Z) :
  2*(grid_gap g x h j-grid_gap g x h i) =
    IZR (j-i) * (reflection_first g x h +
                 IZR (i+j)*reflection_second g x h).
Proof.
  unfold grid_gap, reflection_first, reflection_second, first_signed, second.
  rewrite !gap, minus_IZR, plus_IZR. unfold q. ring.
Qed.

(** Note: For a quadratic gap $g$, set $F=g(x+h)-g(x-h)$ and $B=g(x-h)-2g(x)+g(x+h)$. Distinct integer indices $i,j$ give equal gaps at $x+hi,x+hj$ exactly when $F+(i+j)B=0$. *)
Theorem grid_tie (g : R -> R) (K M C x h : R)
    (gap : forall t, g t = q K M (C/2) t)
    (i j : Z) (distinct : i <> j) :
  grid_gap g x h i = grid_gap g x h j <->
  reflection_first g x h + IZR (i+j)*reflection_second g x h = 0.
Proof.
  pose proof (reflection_factor g K M C x h gap i j) as factor.
  assert (nonzero : IZR (j-i) <> 0).
  { intro zero. apply eq_IZR in zero. lia. }
  split; intro equal.
  - rewrite equal in factor.
    assert (product : IZR (j-i) *
       (reflection_first g x h + IZR (i+j)*reflection_second g x h) = 0) by lra.
    apply Rmult_integral in product. tauto.
  - rewrite equal, Rmult_0_r in factor. lra.
Qed.

Lemma reflection_sum (g : R -> R) (K M C x h : R)
    (gap : forall t, g t = q K M (C/2) t) :
  (exists i j : Z, i <> j /\ grid_gap g x h i = grid_gap g x h j) <->
  (exists s : Z, reflection_first g x h + IZR s*reflection_second g x h = 0).
Proof.
  split.
  - intros (i & j & distinct & equal). exists (i+j)%Z.
    now apply (grid_tie g K M C x h gap i j distinct).
  - intros [s zero].
    destruct (Z.eq_dec s 0) as [->|nonzero].
    + exists (-1)%Z, 1%Z. split; [lia|].
      now apply (grid_tie g K M C x h gap (-1)%Z 1%Z ltac:(lia)).
    + exists 0%Z, s. split; [lia|].
      apply (grid_tie g K M C x h gap 0%Z s ltac:(lia)).
      now rewrite Z.add_0_l.
Qed.

Theorem reflection_subgrid (g : R -> R) (K M C x h : R)
    (gap : forall t, g t = q K M (C/2) t)
    (r m : Z) (positive : (0 < m)%Z) :
  (exists i j : Z, i <> j /\
      grid_gap g x h (r+m*i)%Z = grid_gap g x h (r+m*j)%Z) <->
  (exists s : Z, reflection_first g x h + IZR s*reflection_second g x h = 0
      /\ (m | s-2*r)%Z).
Proof.
  split.
  - intros (i & j & distinct & equal).
    assert (different : (r+m*i <> r+m*j)%Z) by nia.
    exists (r+m*i+(r+m*j))%Z. split.
    + now apply (grid_tie g K M C x h gap _ _ different).
    + exists (i+j)%Z. ring.
  - intros (s & zero & n & sum).
    assert (fits : (s = 2*r+m*n)%Z) by nia.
    destruct (Z.eq_dec n 0) as [->|nonzero].
    + exists (-1)%Z, 1%Z. split; [lia|].
      apply (grid_tie g K M C x h gap (r+m*(-1))%Z (r+m*1)%Z ltac:(nia)).
      replace (r+m*(-1)+(r+m*1))%Z with s by nia. exact zero.
    + exists 0%Z, n. split; [lia|].
      apply (grid_tie g K M C x h gap (r+m*0)%Z (r+m*n)%Z ltac:(nia)).
      replace (r+m*0+(r+m*n))%Z with s by nia. exact zero.
Qed.

Theorem reflection_forward (g : R -> R) (K M C x h : R)
    (gap : forall t, g t = q K M (C/2) t) :
  (exists i j : Z, (0 <= i < j)%Z /\ grid_gap g x h i = grid_gap g x h j) <->
  (exists s : Z, (0 < s)%Z /\
    reflection_first g x h + IZR s*reflection_second g x h = 0).
Proof.
  split.
  - intros (i & j & ordered & equal). exists (i+j)%Z. split; [lia|].
    now apply (grid_tie g K M C x h gap i j ltac:(lia)).
  - intros (s & positive & zero). exists 0%Z, s. split; [lia|].
    apply (grid_tie g K M C x h gap 0%Z s ltac:(lia)).
    now rewrite Z.add_0_l.
Qed.

(** Note: For a quadratic gap, moving the common centre from $x$ to $x+h/2$ while keeping the spacing $h$ changes the signed outside difference $F$ and second difference $B$ to $F+B$ and $B$. *)
Theorem reflection_half_step (g : R -> R) (K M C x h : R)
    (gap : forall t, g t = q K M (C/2) t) :
  reflection_first g (x+h/2) h =
    reflection_first g x h + reflection_second g x h /\
  reflection_second g (x+h/2) h = reflection_second g x h.
Proof.
  unfold reflection_first, reflection_second, first_signed, second.
  rewrite !gap. unfold q. split; field.
Qed.
