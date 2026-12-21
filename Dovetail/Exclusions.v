From Stdlib Require Import ZArith Lia.
From Dovetail Require Import Four.
Open Scope Z_scope.

Section Lift.
Variable H : Z -> Z -> Prop.
Hypothesis eight : H 8 0.
Hypothesis four : H 0 4.
Hypothesis linear : forall a b c d i j : Z,
  H a b -> H c d -> H (i*a+j*c) (i*b+j*d).

Lemma exclusion_column_four
    (horizontal : ~H 4 0) (odd : ~H 4 1) (even : ~H 4 2)
    (w : Z) : ~H 4 w.
Proof.
  intro h.
  pose proof (reduce_h H eight four linear 4 w h) as reduced.
  change (H 4 (w mod 4)) in reduced.
  pose proof (Z.mod_pos_bound w 4 ltac:(lia)).
  assert (cases : w mod 4=0 \/ w mod 4=1 \/
                  w mod 4=2 \/ w mod 4=3) by lia.
  destruct cases as [e|[e|[e|e]]]; rewrite e in reduced;
    try contradiction.
  apply odd.
  pose proof (scale_h H linear 4 3 (-1) reduced) as neg.
  pose proof (reduce_h H eight four linear _ _ neg) as normal.
  exact normal.
Qed.

Lemma exclusion_three_columns
    (horizontal : ~H 4 0) (odd : ~H 4 1) (even : ~H 4 2) :
  forall l w, H l w -> l mod 8 = 0.
Proof.
  intros l w h.
  pose proof (reduce_h H eight four linear l w h) as reduced.
  pose proof (Z.mod_pos_bound l 8 ltac:(lia)).
  assert (cases : l mod 8=0 \/ l mod 8=1 \/ l mod 8=2 \/
      l mod 8=3 \/ l mod 8=4 \/ l mod 8=5 \/
      l mod 8=6 \/ l mod 8=7) by lia.
  destruct cases as [e|[e|[e|[e|[e|[e|[e|e]]]]]]]; [exact e| | | | | | |];
    rewrite e in reduced; exfalso.
  - pose proof (scale_h H linear _ _ 4 reduced) as f.
    exact (exclusion_column_four horizontal odd even _ f).
  - pose proof (scale_h H linear _ _ 2 reduced) as f.
    exact (exclusion_column_four horizontal odd even _ f).
  - pose proof (scale_h H linear _ _ 4 reduced) as f.
    pose proof (reduce_h H eight four linear _ _ f) as normal.
    exact (exclusion_column_four horizontal odd even _ normal).
  - exact (exclusion_column_four horizontal odd even _ reduced).
  - pose proof (scale_h H linear _ _ 4 reduced) as f.
    pose proof (reduce_h H eight four linear _ _ f) as normal.
    exact (exclusion_column_four horizontal odd even _ normal).
  - pose proof (scale_h H linear _ _ 2 reduced) as f.
    pose proof (reduce_h H eight four linear _ _ f) as normal.
    exact (exclusion_column_four horizontal odd even _ normal).
  - pose proof (scale_h H linear _ _ 4 reduced) as f.
    pose proof (reduce_h H eight four linear _ _ f) as normal.
    exact (exclusion_column_four horizontal odd even _ normal).
Qed.

End Lift.

Section Certificate.
Variable H : Z -> Z -> Prop.
Hypothesis eight : H 8 0.
Hypothesis four : H 0 4.
Hypothesis linear : forall a b c d i j : Z,
  H a b -> H c d -> H (i*a+j*c) (i*b+j*d).

(** Note: For a subgroup $H$ of $(\mathbb Z/8)\times(\mathbb Z/4)$, put $s=(4,0)$ and $b=(2k+4,1)$ for an integer $k$. The label $l-2kw$ modulo eight vanishes on all of $H$ if and only if $s$, $b$ and $2b+s$ all lie outside $H$. *)
Theorem exclusion_certificate (k : Z) :
  (forall l w, H l w -> (l-2*k*w) mod 8=0) <->
  ~H 4 0 /\ ~H (2*k+4) 1 /\ ~H (4*k+12) 2.
Proof.
  split.
  - intro label. repeat split; intro h.
    + specialize (label 4 0 h). rewrite Z.mul_0_r in label. discriminate.
    + specialize (label _ _ h).
      replace (2*k+4-2*k*1) with 4 in label by ring. discriminate.
    + specialize (label _ _ h).
      replace (4*k+12-2*k*2) with 12 in label by ring. discriminate.
  - intros [hs [hb ha]].
    set (K := fun l w : Z => H (l+2*k*w) w).
    assert (ke : K 8 0).
    { unfold K. replace (8+2*k*0) with 8 by ring. exact eight. }
    assert (kf : K 0 4).
    { unfold K. pose proof (translate_h H eight four linear 0 4 k 0 four) as f.
      replace (0+2*k*4) with (0+8*k) by ring.
      now rewrite Z.mul_0_r, Z.add_0_r in f. }
    assert (kl : forall a b c d i j, K a b -> K c d ->
                     K (i*a+j*c) (i*b+j*d)).
    { unfold K. intros a b c d i j h g.
      pose proof (linear _ _ _ _ i j h g) as f.
      replace (i*a+j*c+2*k*(i*b+j*d))
        with (i*(a+2*k*b)+j*(c+2*k*d)) by ring. exact f. }
    assert (k0 : ~K 4 0).
    { unfold K. replace (4+2*k*0) with 4 by ring. exact hs. }
    assert (k1 : ~K 4 1).
    { unfold K. replace (4+2*k*1) with (2*k+4) by ring. exact hb. }
    assert (k2 : ~K 4 2).
    { unfold K. intro offending. apply ha.
      pose proof (translate_h H eight four linear _ _ 1 0 offending) as f.
      replace (4+2*k*2+8*1) with (4*k+12) in f by ring.
      now replace (2+4*0) with 2 in f by ring. }
    intros l w h.
    apply (exclusion_three_columns K ke kf kl k0 k1 k2 (l-2*k*w) w).
    unfold K. now replace (l-2*k*w+2*k*w) with l by ring.
Qed.

(** Note: If a subgroup $H$ of $(\mathbb Z/8)\times(\mathbb Z/4)$ omits $s=(4,0)$, then it cannot contain both $b$ and $2b+s$ for any $b$. *)
Theorem exclusion_at_most_one (x y : Z) :
  ~H 4 0 -> ~ (H x y /\ H (2*x+4) (2*y)).
Proof.
  intros avoid [hb ha]. apply avoid.
  pose proof (linear _ _ _ _ (-2) 1 hb ha) as f.
  replace (-2*x+1*(2*x+4)) with 4 in f by ring.
  replace (-2*y+1*(2*y)) with 0 in f by ring. exact f.
Qed.
End Certificate.

Section Multiples.
Variables H H' : Z -> Z -> Prop.
Hypothesis eight' : H' 8 0.
Hypothesis four' : H' 0 4.
Hypothesis linear_h : forall a b c d i j : Z,
  H a b -> H c d -> H (i*a+j*c) (i*b+j*d).
Hypothesis linear_h' : forall a b c d i j : Z,
  H' a b -> H' c d -> H' (i*a+j*c) (i*b+j*d).

(** Note: Let two subgroups $H,H'$ of $(\mathbb Z/8)\times(\mathbb Z/4)$ omit $s=(4,0)$. If $x\in H$ and $x+s\in H'$, then for every integer $n$ we have $nx\in H$ and $nx+(n\bmod2)s\in H'$, and their respective translates by $s$ lie outside those subgroups. *)
Theorem exclusion_multiples (l w n : Z)
    (avoid : ~H 4 0) (avoid' : ~H' 4 0)
    (first : H l w) (second : H' (l+4) w) :
  H (n*l) (n*w) /\ ~H (n*l+4) (n*w) /\
  H' (n*l+4*(n mod 2)) (n*w) /\
  ~H' (n*l+4*(n mod 2)+4) (n*w).
Proof.
  pose proof (scale_h H linear_h l w n first) as h.
  pose proof (scale_h H' linear_h' (l+4) w n second) as hn.
  pose proof (translate_h H' eight' four' linear_h' _ _ (-(n/2)) 0 hn)
    as translated.
  pose proof (Z.div_mod n 2 ltac:(lia)) as div.
  replace (n*(l+4)+8*(-(n/2))) with (n*l+4*(n mod 2)) in translated by nia.
  replace (n*w+4*0) with (n*w) in translated by ring.
  repeat split; try assumption.
  - intro opposed. apply avoid.
    pose proof (linear_h _ _ _ _ 1 (-1) opposed h) as f.
    replace (1*(n*l+4)+(-1)*(n*l)) with 4 in f by ring.
    replace (1*(n*w)+(-1)*(n*w)) with 0 in f by ring. exact f.
  - intro opposed. apply avoid'.
    pose proof (linear_h' _ _ _ _ 1 (-1) opposed translated) as f.
    replace (1*(n*l+4*(n mod 2)+4)+(-1)*(n*l+4*(n mod 2))) with 4 in f by ring.
    replace (1*(n*w)+(-1)*(n*w)) with 0 in f by ring. exact f.
Qed.
End Multiples.
