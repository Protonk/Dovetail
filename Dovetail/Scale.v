(** When would greater absolute precision suffice? The first two
    coordinates are magnitude and scale. Keep the other rows fixed.
    A new row d*magnitude <= scale needs separate authorization. *)
From Stdlib Require Import List Bool ZArith Lia.
From Dovetail Require Import Comparisons Elimination.
Import ListNotations.
Open Scope Z_scope.

Definition sharpen (d : Z) (m : list (list Z)) := [d;-1] :: m.
Definition directions (m : list (list Z)) := map (@tl Z) m.
Definition closes m := exists w, exclusion m w = true.

(** The original magnitude stays positive. A direction adds zero
    magnitude, positive scale and possibly signed auxiliary readings. *)
Theorem scale_escape m v y (base : survivor m v = true)
    (ray : survivor (directions m) y = true) :
    forall d, exists z, survivor (sharpen d m) z = true.
Proof.
  apply andb_true_iff in base as [pos fits], ray as [up along].
  destruct v as [|a x], y as [|b r]; try discriminate.
  apply Z.ltb_lt in up. cbn [hd] in up.
  rewrite forallb_forall in fits, along.
  intro d. set (k := Z.max 0 (d*a - hd 0 x)).
  assert (nonneg : 0 <= k) by (unfold k; lia).
  assert (enough : d*a <= hd 0 x + k*b).
  { assert (k <= k*b) by nia. unfold k in *. lia. }
  exists (row_sum (a::x) (0::map (Z.mul k) (b::r))).
  apply andb_true_iff. split.
  - cbn [row_sum hd]. now rewrite Z.add_0_r.
  - apply forallb_forall. intros u [<-|member]; apply Z.leb_le.
    + destruct x; cbn [integer_dot row_sum map hd] in *; nia.
    + rewrite integer_dot_add. specialize (fits u member). apply Z.leb_le in fits.
      specialize (along (tl u) (in_map _ _ _ member)). apply Z.leb_le in along.
      assert (e : integer_dot u (0 :: map (Z.mul k) (b::r)) =
                  k * integer_dot (tl u) (b::r)).
      { rewrite <- integer_dot_scale. destruct u; cbn [integer_dot tl]; ring. }
      rewrite e. nia.
Qed.

Lemma direction_weights m w :
    weighted_rows (directions m) w = tl (weighted_rows m w).
Proof.
  revert w. induction m as [|u m ih]; intros [|k w]; try reflexivity.
  cbn [directions map weighted_rows] in *. rewrite ih.
  destruct u as [|i u], (weighted_rows m w); try reflexivity.
  cbn [tl map row_sum]. destruct (map (Z.mul k) u); reflexivity.
Qed.

(** The same weights on the original rows give a*magnitude + b*scale
    <= 0 with b positive. Buy a new row with b copies, at a price d
    high enough to give a strictly positive remaining coefficient. *)
Theorem scale_price m w (pass : exclusion (directions m) w = true) :
    exists d, 1 <= d /\ closes (sharpen d m).
Proof.
  unfold exclusion in pass. rewrite direction_weights in pass.
  apply andb_true_iff in pass as [checks axis].
  apply andb_true_iff in checks as [size paid].
  unfold directions in size. rewrite length_map in size.
  destruct (weighted_rows m w) as [|a [|b rest]] eqn:total; try discriminate.
  cbn [tl positive_axis] in axis. apply andb_true_iff in axis as [pos zeros].
  apply Z.ltb_lt in pos. set (d := Z.max 1 (1-a)).
  exists d. split; [unfold d; lia|]. exists (b::w).
  unfold exclusion. cbn [sharpen length weighted_rows map forallb].
  rewrite total. cbn [row_sum positive_axis].
  assert (p : (0 <? b*d+a) = true) by (apply Z.ltb_lt; unfold d; nia).
  assert (nn : (0 <=? b) = true) by (apply Z.leb_le; lia).
  replace (b * -1 + b) with 0 by ring.
  rewrite nn, paid, p. simpl. rewrite zeros. now rewrite size.
Qed.

Lemma finite_alternative m : closes m \/ exists x, survivor m x = true.
Proof.
  assert (bound : forall u, In u m -> (length u <= length (concat m))%nat).
  { induction m as [|a m ih]; intros u h; [contradiction|].
    cbn [concat]. rewrite length_app. destruct h as [<-|h]; [lia|].
    specialize (ih u h). lia. }
  destruct (comparison_complete m (length (concat m))
            ltac:(intros u h; specialize (bound u h); lia)) as [yes|(x & _ & hx)].
  - now left.
  - right. now exists x.
Qed.

Lemma closes_by_survival m n
    (lift : forall x, survivor n x = true -> survivor m x = true)
    (yes : closes m) : closes n.
Proof.
  destruct (finite_alternative n) as [h|[x hx]]; [exact h|].
  destruct yes as [w hw]. exact (False_rect _ (alternatives_disjoint m w x hw (lift x hx))).
Qed.

Lemma closes_before_precision m d (yes : closes m) : closes (sharpen d m).
Proof.
  refine (closes_by_survival m _ _ yes). intros x h.
  unfold survivor in *. cbn [sharpen forallb] in h.
  repeat rewrite andb_true_iff in *. tauto.
Qed.

Theorem scale_criterion m :
    (exists d, 1 <= d /\ closes (sharpen d m)) <->
    closes m \/ closes (directions m).
Proof.
  split.
  - intros (d & _ & w & hw).
    destruct (finite_alternative m) as [yes|[v hv]]; [now left|].
    destruct (finite_alternative (directions m)) as [yes|[y hy]]; [now right|].
    destruct (scale_escape m v y hv hy d) as [z hz].
    exact (False_rect _ (alternatives_disjoint _ w z hw hz)).
  - intros [yes|[w hw]].
    + exists 1. split; [lia|now apply closes_before_precision].
    + exact (scale_price _ _ hw).
Qed.

Lemma closes_later m n d e (more : incl m n) (tighter : d <= e)
    (yes : closes (sharpen d m)) : closes (sharpen e n).
Proof.
  refine (closes_by_survival _ _ _ yes). intros x h.
  unfold survivor in *. cbn [sharpen forallb] in *.
  repeat rewrite andb_true_iff in *. destruct h as [pos [p fits]].
  split; [exact pos|]. split.
  - apply Z.leb_le in p. apply Z.ltb_lt in pos. apply Z.leb_le.
    destruct x as [|a x]; cbn [hd integer_dot] in *; nia.
  - rewrite forallb_forall in fits |- *. intros u hu. exact (fits u (more u hu)).
Qed.

(** Separate measurements from all other comparisons. The precision need
    only improve without bound on true inputs, after any given release.
    No bound on the time, number of rows or number of columns is assumed. *)
Theorem scale_coverage {I : Type} (send : I -> nat -> list (list Z))
    (precision : I -> nat -> Z) (goal : I -> Prop)
    (retained : forall i t u, (t <= u)%nat -> incl (send i t) (send i u))
    (honest : forall i u, closes (sharpen (precision i u) (send i u)) -> goal i)
    (refine : forall i, goal i -> forall t k,
       exists u, (t <= u)%nat /\ k <= precision i u) :
    (forall i, exists u, closes (sharpen (precision i u) (send i u))) <->
    (forall i, goal i) /\
    (forall i, exists t, closes (send i t) \/ closes (directions (send i t))).
Proof.
  split.
  - intro all. split; intro i; destruct (all i) as [u yes].
    + exact (honest i u yes).
    + exists u. apply scale_criterion. exists (Z.max 1 (precision i u)).
      split; [lia|]. exact (closes_later _ _ _ _ (incl_refl _) (Z.le_max_r _ _) yes).
  - intros [true_goals paid] i. destruct (paid i) as [t h].
    apply scale_criterion in h. destruct h as (d & _ & close).
    destruct (refine i (true_goals i) t d) as (u & later & tighter).
    exists u. exact (closes_later _ _ _ _ (retained i t u later) tighter close).
Qed.
