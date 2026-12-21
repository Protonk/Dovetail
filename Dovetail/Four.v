From Stdlib Require Import ZArith Lia.
Open Scope Z_scope.

Section Lift.
Variable H : Z -> Z -> Prop.
Hypothesis eight : H 8 0.
Hypothesis four : H 0 4.
Hypothesis linear : forall a b c d i j : Z,
    H a b -> H c d -> H (i*a+j*c) (i*b+j*d).

Lemma scale_h a b n : H a b -> H (n*a) (n*b).
Proof.
  intro h. pose proof (linear a b a b n 0 h h) as e.
  now rewrite !Z.mul_0_l, !Z.add_0_r in e.
Qed.

Lemma translate_h a b i j : H a b -> H (a+8*i) (b+4*j).
Proof.
  intro h.
  pose proof (linear a b 8 0 1 i h eight) as e.
  replace (1*a+i*8) with (a+8*i) in e by ring.
  replace (1*b+i*0) with b in e by ring.
  pose proof (linear (a+8*i) b 0 4 1 j e four) as f.
  replace (1*(a+8*i)+j*0) with (a+8*i) in f by ring.
  replace (1*b+j*4) with (b+4*j) in f by ring.
  exact f.
Qed.

Lemma reduce_h a b : H a b -> H (a mod 8) (b mod 4).
Proof.
  intro h. pose proof (translate_h a b (-(a/8)) (-(b/4)) h) as e.
  pose proof (Z.div_mod a 8 ltac:(lia)).
  pose proof (Z.div_mod b 4 ltac:(lia)).
  now replace (a+8*(-(a/8))) with (a mod 8) in e by lia;
      replace (b+4*(-(b/4))) with (b mod 4) in e by lia.
Qed.

Lemma no_kernel (avoid : ~H 4 0) a : H a 0 -> a mod 8 = 0.
Proof.
  intro ha. pose proof (reduce_h a 0 ha) as h.
  change (0 mod 4) with 0 in h.
  pose proof (Z.mod_pos_bound a 8 ltac:(lia)).
  assert (cases : a mod 8=0 \/ a mod 8=1 \/ a mod 8=2 \/
    a mod 8=3 \/ a mod 8=4 \/ a mod 8=5 \/
    a mod 8=6 \/ a mod 8=7) by lia.
  destruct cases as [e|[e|[e|[e|[e|[e|[e|e]]]]]]]; [exact e| | | | | | |];
    rewrite e in h; exfalso; apply avoid.
  - exact (scale_h 1 0 4 h).
  - exact (scale_h 2 0 2 h).
  - exact (translate_h 12 0 (-1) 0 (scale_h 3 0 4 h)).
  - exact h.
  - exact (translate_h 20 0 (-2) 0 (scale_h 5 0 4 h)).
  - exact (translate_h 12 0 (-1) 0 (scale_h 6 0 2 h)).
  - exact (translate_h 28 0 (-3) 0 (scale_h 7 0 4 h)).
Qed.

Lemma graph_difference (avoid : ~ H 4 0) a b p q :
   H a b -> H p q -> (b-q) mod 4 = 0 -> (a-p) mod 8 = 0.
Proof.
  intros h h' modq.
  pose proof (linear a b p q 1 (-1) h h') as e.
  replace (1*a+-1*p) with (a-p) in e by ring.
  replace (1*b+-1*q) with (b-q) in e by ring.
  pose proof (translate_h (a-p) (b-q) 0 (-((b-q)/4)) e) as f.
  pose proof (Z.div_mod (b-q) 4 ltac:(lia)).
  replace (a-p+8*0) with (a-p) in f by ring.
  replace (b-q+4*(-((b-q)/4))) with 0 in f by lia.
  exact (no_kernel avoid _ f).
Qed.

Lemma mod_same a b : (a-b) mod 8=0 -> a mod 8=b mod 8.
Proof.
  intro e. apply Z.mod_divide in e; [|lia].
  destruct e as [n e].
  replace a with (b+n*8) by lia.
  apply Z.mod_add. lia.
Qed.

Lemma graph_odd (avoid : ~H 4 0) a :
  H a 1 -> exists k : Z, 0<=k<4 /\
  forall l w, H l w -> l mod 8 = (2*k*w) mod 8.
Proof.
  intro h.
  pose proof (scale_h a 1 4 h) as f.
  replace (4*1) with 4 in f by ring.
  pose proof (translate_h (4*a) 4 0 (-1) f) as f'.
  replace (4*a+8*0) with (4*a) in f' by ring.
  replace (4+4*(-1)) with 0 in f' by ring.
  pose proof (no_kernel avoid _ f') as mod4.
  pose proof (Z.div_mod (4*a) 8 ltac:(lia)).
  assert (a = 2*((4*a)/8)) by lia.
  exists (((4*a)/8) mod 4). split.
  - apply Z.mod_pos_bound. lia.
  - intros l w hl.
    pose proof (scale_h a 1 w h) as hw.
    rewrite Z.mul_1_r in hw.
    pose proof (graph_difference avoid l w (w*a) w hl hw ltac:(rewrite Z.sub_diag; reflexivity)) as eq.
    apply Z.mod_divide in eq; [|lia].
    pose proof (Z.div_mod ((4*a)/8) 4 ltac:(lia)).
    apply mod_same.
    apply Z.mod_divide; [lia|].
    destruct eq as [n eq].
    exists (n+w*(((4*a)/8)/4)). nia.
Qed.

Lemma graph_even (avoid : ~H 4 0)
    (no_odd : forall a, ~H a 1) a :
    H a 2 -> exists k : Z, 0<=k<4 /\
       forall l w, H l w -> l mod 8 = (2*k*w) mod 8.
Proof.
  intro h.
  pose proof (scale_h a 2 2 h) as f.
  pose proof (translate_h (2*a) 4 0 (-1) f) as f'.
  replace (2*a+8*0) with (2*a) in f' by ring.
  replace (4+4*(-1)) with 0 in f' by ring.
  pose proof (no_kernel avoid _ f') as e.
  pose proof (Z.div_mod (2*a) 8 ltac:(lia)).
  assert (a = 4*((2*a)/8)) by lia.
  exists (((2*a)/8) mod 2). split.
  - pose proof (Z.mod_pos_bound ((2*a)/8) 2 ltac:(lia)). lia.
  - intros l w hl.
    pose proof (reduce_h l w hl) as hr.
    pose proof (Z.mod_pos_bound w 4 ltac:(lia)).
    assert (cases : w mod 4=0 \/ w mod 4=1 \/ w mod 4=2 \/ w mod 4=3) by lia.
    pose proof (Z.div_mod w 4 ltac:(lia)).
    pose proof (Z.div_mod ((2*a)/8) 2 ltac:(lia)).
    destruct cases as [e0|[e1|[e2|e3]]].
    + rewrite e0 in hr. pose proof (no_kernel avoid _ hr) as k0.
      rewrite Z.mod_mod in k0 by lia. rewrite k0.
      symmetry. apply Z.mod_divide; [lia|].
      exists ((((2*a)/8) mod 2)*(w/4)). nia.
    + rewrite e1 in hr. exfalso. exact (no_odd _ hr).
    + pose proof (graph_difference avoid l w a 2 hl h ltac:(apply Z.mod_divide; [lia|]; exists (w/4); lia)) as g.
      apply Z.mod_divide in g; [|lia]. destruct g as [n g].
      apply mod_same. apply Z.mod_divide; [lia|].
      exists (n+((2*a)/8)/2-(((2*a)/8) mod 2)*(w/4)). nia.
    + rewrite e3 in hr.
      pose proof (scale_h _ _ (-1) hr) as neg.
      pose proof (translate_h _ _ 0 1 neg) as neg'.
      replace (-1*3+4*1) with 1 in neg' by ring.
      exfalso. exact (no_odd _ neg').
Qed.

Lemma column (w : Z)
    (member : forall a : Z, {H a w}+{~H a w}) :
    (exists a, H a w) \/ (forall a, ~H a w).
Proof.
  destruct (member 0) as [p0|n0]; [left; now exists 0|].
  destruct (member 1) as [p1|n1]; [left; now exists 1|].
  destruct (member 2) as [p2|n2]; [left; now exists 2|].
  destruct (member 3) as [p3|n3]; [left; now exists 3|].
  destruct (member 4) as [p4|n4]; [left; now exists 4|].
  destruct (member 5) as [p5|n5]; [left; now exists 5|].
  destruct (member 6) as [p6|n6]; [left; now exists 6|].
  destruct (member 7) as [p7|n7]; [left; now exists 7|].
  right. intros a ha.
  pose proof (translate_h a w (-(a/8)) 0 ha) as h.
  pose proof (Z.div_mod a 8 ltac:(lia)).
  replace (a+8*(-(a/8))) with (a mod 8) in h by lia.
  replace (w+4*0) with w in h by ring.
  pose proof (Z.mod_pos_bound a 8 ltac:(lia)).
  assert (cases : a mod 8=0 \/ a mod 8=1 \/ a mod 8=2 \/
    a mod 8=3 \/ a mod 8=4 \/ a mod 8=5 \/
    a mod 8=6 \/ a mod 8=7) by lia.
  destruct cases as [e|[e|[e|[e|[e|[e|[e|e]]]]]]]; rewrite e in h;
    tauto.
Qed.

(** Note: For a decidable subgroup $H$ of $(\mathbb Z/8)\times(\mathbb Z/4)$, the element $(4,0)$ lies outside $H$ if and only if some integer $k$ with $0\le k<4$ satisfies $l=2kw$ modulo eight for every $(l,w)$ in $H$. *)
Theorem four_marks (member : forall a b : Z, {H a b}+{~H a b}) :
   ~H 4 0 <-> exists k : Z, 0<=k<4 /\
      forall l w, H l w -> l mod 8 = (2*k*w) mod 8.
Proof.
  split.
  - intro avoid.
    destruct (column 1 (fun a => member a 1)) as [[a h]|no_odd].
    + exact (graph_odd avoid a h).
    + destruct (column 2 (fun a => member a 2)) as [[a h]|no_even].
      * exact (graph_even avoid no_odd a h).
      * exists 0. split; [lia|].
        intros l w hl.
        pose proof (reduce_h l w hl) as hr.
        pose proof (Z.mod_pos_bound w 4 ltac:(lia)).
        assert (cases : w mod 4=0 \/ w mod 4=1 \/ w mod 4=2 \/ w mod 4=3) by lia.
        destruct cases as [e|[e|[e|e]]]; rewrite e in hr.
        -- pose proof (no_kernel avoid _ hr) as k0.
           rewrite Z.mod_mod in k0 by lia. now simpl.
        -- exfalso. exact (no_odd _ hr).
        -- exfalso. exact (no_even _ hr).
        -- pose proof (scale_h _ _ (-1) hr) as neg.
           pose proof (translate_h _ _ 0 1 neg) as neg'.
           replace (-1*3+4*1) with 1 in neg' by ring.
           exfalso. exact (no_odd _ neg').
  - intros [k [hk h]] contains.
    specialize (h 4 0 contains). rewrite Z.mul_0_r in h.
    discriminate.
Qed.
End Lift.

(* A graph whose generator requires k=3, and the horizontal order-two
   subgroup which contains the forbidden element. *)
Definition graph_three (l w : Z) := (l-6*w) mod 8 = 0.
Definition horizontal_two (l w : Z) := l mod 4=0 /\ w mod 4=0.

Example graph_three_control :
   ~ graph_three 4 0 /\
   (forall l w, graph_three l w -> l mod 8=(2*3*w) mod 8) /\
   (forall k, 0<=k<3 -> ~ (forall l w, graph_three l w ->
                                   l mod 8=(2*k*w) mod 8)).
Proof.
  split; [unfold graph_three; discriminate|].
  split.
  - intros l w h. apply mod_same. exact h.
  - intros k hk pred.
    specialize (pred 6 1 eq_refl).
    assert (k=0 \/ k=1 \/ k=2) by lia.
    destruct H as [e|[e|e]]; rewrite e in pred; discriminate.
Qed.

Example horizontal_two_control :
    horizontal_two 4 0 /\
    ~ (exists k, 0<=k<4 /\ forall l w, horizontal_two l w ->
                                      l mod 8=(2*k*w) mod 8).
Proof.
  assert (h : horizontal_two 4 0) by (split; reflexivity).
  split; [exact h|].
  intros [k [_ impossible]]. specialize (impossible 4 0 h).
  rewrite Z.mul_0_r in impossible. discriminate.
Qed.

Lemma graph_three_subgroup :
  graph_three 8 0 /\ graph_three 0 4 /\
  (forall a b c d i j, graph_three a b -> graph_three c d ->
    graph_three (i*a+j*c) (i*b+j*d)).
Proof.
  split; [reflexivity|]. split; [reflexivity|].
  unfold graph_three. intros a b c d i j h g.
  apply Z.mod_divide in h, g; [|lia|lia].
  destruct h as [m h]. destruct g as [n g].
  apply Z.mod_divide; [lia|]. exists (i*m+j*n). nia.
Qed.

Lemma horizontal_two_subgroup :
  horizontal_two 8 0 /\ horizontal_two 0 4 /\
  (forall a b c d i j, horizontal_two a b -> horizontal_two c d ->
    horizontal_two (i*a+j*c) (i*b+j*d)).
Proof.
  repeat split; try reflexivity.
  all: destruct H as [ha hb]; destruct H0 as [hc hd].
  - apply Z.mod_divide in ha, hc; [|lia|lia].
    destruct ha as [m h]; destruct hc as [n g].
    apply Z.mod_divide; [lia|]. exists (i*m+j*n). nia.
  - apply Z.mod_divide in hb, hd; [|lia|lia].
    destruct hb as [m h]; destruct hd as [n g].
    apply Z.mod_divide; [lia|]. exists (i*m+j*n). nia.
Qed.

Definition choose_k (r : Z -> Z -> bool) : Z :=
  if r 0 2 then (if r 0 1 then 0 else 2)
  else (if r 2 1 then 1 else 3).

Section Reader.
Variable H : Z -> Z -> Prop.
Hypothesis eight : H 8 0.
Hypothesis four : H 0 4.
Hypothesis linear : forall a b c d i j : Z,
    H a b -> H c d -> H (i*a+j*c) (i*b+j*d).
Variable r : Z -> Z -> bool.
Hypothesis move : forall a b, H a b -> r (a mod 8) (b mod 4) = true.
Hypothesis stay : forall a b, H a b -> r ((a+4) mod 8) (b mod 4) = false.

Lemma reader_avoids : ~ H 4 0.
Proof.
  intro h. pose proof (move 4 0 h) as yes.
  pose proof (scale_h H linear 4 0 0 h) as origin.
  pose proof (stay 0 0 origin) as no.
  cbn in yes,no; congruence.
Qed.

Lemma even_l (l w : Z) : H l w -> l mod 2 = 0.
Proof.
  intro hl.
  pose proof (scale_h H linear l w 4 hl) as h.
  pose proof (translate_h H eight four linear (4*l) (4*w) 0 (-w) h) as h'.
  replace (4*l+8*0) with (4*l) in h' by ring.
  replace (4*w+4*(-w)) with 0 in h' by ring.
  pose proof (no_kernel H eight four linear reader_avoids _ h') as no.
  pose proof (Z.div_mod (4*l) 8 ltac:(lia)).
  apply Z.mod_divide; [lia|]. exists ((4*l)/8). lia.
Qed.

Lemma marked_normal (l w : Z) (bounds : 0<=l<8) (wb : 0<=w<4)
  (hl : H l w) : l=(2*choose_k r*w) mod 8.
Proof.
  pose proof (even_l l w hl) as even.
  pose proof (Z.div_mod l 2 ltac:(lia)).
  assert (lc : l=0 \/ l=2 \/ l=4 \/ l=6) by lia.
  assert (wc : w=0 \/ w=1 \/ w=2 \/ w=3) by lia.
  pose proof (move l w hl) as m1.
  pose proof (stay l w hl) as s1.
  pose proof (scale_h H linear l w 2 hl) as h2.
  pose proof (move _ _ h2) as m2.
  pose proof (stay _ _ h2) as s2.
  pose proof (scale_h H linear l w (-1) hl) as hn.
  pose proof (move _ _ hn) as mn.
  pose proof (stay _ _ hn) as sn.
  pose proof (scale_h H linear l w (-2) hl) as hn2.
  pose proof (move _ _ hn2) as mn2.
  pose proof (stay _ _ hn2) as sn2.
  destruct lc as [e|[e|[e|e]]]; destruct wc as [f|[f|[f|f]]];
    subst l w; cbn in m1,s1,m2,s2,mn,sn,mn2,sn2.
  all: unfold choose_k; destruct (r 0 2) eqn:p;
       destruct (r 0 1) eqn:q; destruct (r 2 1) eqn:t;
       try reflexivity; try congruence;
       exfalso; apply reader_avoids.
  all: try exact hl.
  all: try exact (scale_h H linear _ _ 2 hl).
  all: try exact (translate_h H eight four linear 4 2 0 (-1) hl).
Qed.

(** Note: Let $H$ be a subgroup of $(\mathbb Z/8)\times(\mathbb Z/4)$. Suppose a rule moves on $H$ and stays on $H+(4,0)$. Read the rule at $(0,2)$. If it says move, take $k=0$ or $2$ according as the rule at $(0,1)$ says move or stay. Otherwise take $k=1$ or $3$ according as the rule at $(2,1)$ says move or stay. Then $l=2kw$ modulo eight for every $(l,w)$ in $H$. *)
Theorem read_four_marks :
  0<=choose_k r<4 /\ forall l w, H l w ->
      l mod 8 = (2*choose_k r*w) mod 8.
Proof.
  split.
  - unfold choose_k. destruct (r 0 2), (r 0 1), (r 2 1); lia.
  - intros l w hl.
    pose proof (reduce_h H eight four linear l w hl) as h.
    pose proof (marked_normal _ _ (Z.mod_pos_bound l 8 ltac:(lia))
      (Z.mod_pos_bound w 4 ltac:(lia)) h) as m.
    rewrite m. apply mod_same.
    pose proof (Z.div_mod w 4 ltac:(lia)).
    apply Z.mod_divide; [lia|].
    exists (-(choose_k r)*(w/4)). nia.
Qed.
End Reader.

Definition graph_rule (k a b : Z) := Z.eqb ((a-2*k*b) mod 8) 0.

Example choose_all_four : forall k, 0<=k<4 -> choose_k (graph_rule k)=k.
Proof.
  intros k hk. assert (k=0 \/ k=1 \/ k=2 \/ k=3) by lia.
  destruct H as [e|[e|[e|e]]]; rewrite e; reflexivity.
Qed.
