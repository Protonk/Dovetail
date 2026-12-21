From Stdlib Require Import ZArith Lia Reals Lra.
From Dovetail Require Import Connections Anchors Exclusions Transport.
Open Scope Z_scope.

Definition action (move : bool) : Z := if move then 1 else 0.

Definition action_code (rule : Z -> Z -> bool) (l w : Z) :=
  action (rule (2*l) (2*w))-2*action (rule l w).

Section Invitations.
Variables H H' : Z -> Z -> Prop.
Hypothesis eight' : H' 8 0.
Hypothesis four' : H' 0 4.
Hypothesis linear_h : forall a b c d i j, H a b -> H c d ->
  H (i*a+j*c) (i*b+j*d).
Hypothesis linear_h' : forall a b c d i j, H' a b -> H' c d ->
  H' (i*a+j*c) (i*b+j*d).
Variables rule rule' : Z -> Z -> bool.
Hypothesis move_h : forall l w, H l w -> rule l w = true.
Hypothesis move_h' : forall l w, H' l w -> rule' l w = true.
Hypothesis stay_h' : forall l w, H' (l+4) w -> rule' l w = false.

Lemma invited_actions (l w : Z)
    (avoid : ~H 4 0) (avoid' : ~H' 4 0)
    (first : H l w) (second : H' (l+4) w) :
    rule l w = true /\ rule (2*l) (2*w) = true /\
    rule' l w = false /\ rule' (2*l) (2*w) = true.
Proof.
  pose proof (exclusion_multiples H H' eight' four' linear_h linear_h'
    l w 2 avoid avoid' first second) as [twice [_ [twice' _]]].
  change (H' (2*l+0) (2*w)) in twice'. rewrite Z.add_0_r in twice'.
  repeat split.
  - now apply move_h.
  - now apply move_h.
  - now apply stay_h'.
  - now apply move_h'.
Qed.

Lemma invited_codes (l w : Z)
    (avoid : ~H 4 0) (avoid' : ~H' 4 0)
    (first : H l w) (second : H' (l+4) w) :
    action_code rule l w = -1 /\ action_code rule' l w = 1.
Proof.
  pose proof (invited_actions l w avoid avoid' first second) as [a [b [c d]]].
  unfold action_code, action. rewrite a,b,c,d. lia.
Qed.
End Invitations.

Open Scope R_scope.

Definition outside_magnitude (a b c : R) :=
  Rabs ((q a b c 1-q a b c (-1))/2).

Lemma outside_slope (a b c a' b' c' r : R)
    (radius : r <> 0) (record : unordered_anchors a b c a' b' c' r) :
    outside_magnitude a' b' c' = Rabs b.
Proof.
  unfold outside_magnitude.
  replace ((q a' b' c' 1-q a' b' c' (-1))/2)
    with ((1/2)*(q a' b' c' 1-q a' b' c' (-1))) by field.
  rewrite Rabs_mult.
  pose proof (outside_anchored _ _ _ _ _ _ _ radius record 1) as e.
  change (Rabs (q a' b' c' 1-q a' b' c' (-1)) =
          Rabs (q a b c 1-q a b c (-1))) in e.
  rewrite e.
  rewrite (Rabs_right (1/2)) by lra.
  replace (q a b c 1-q a b c (-1)) with (2*b) by (unfold q; ring).
  rewrite Rabs_mult, (Rabs_right 2) by lra. field.
Qed.

Section Combined.
Variables H H' : Z -> Z -> Prop.
Hypothesis eight' : H' 8%Z 0%Z.
Hypothesis four' : H' 0%Z 4%Z.
Hypothesis linear_h : forall a b c d i j : Z, H a b -> H c d ->
  H (i*a+j*c)%Z (i*b+j*d)%Z.
Hypothesis linear_h' : forall a b c d i j : Z, H' a b -> H' c d ->
  H' (i*a+j*c)%Z (i*b+j*d)%Z.
Variables rule rule' : Z -> Z -> bool.
Hypothesis move_h : forall l w, H l w -> rule l w = true.
Hypothesis move_h' : forall l w, H' l w -> rule' l w = true.
Hypothesis stay_h' : forall l w, H' (l+4)%Z w -> rule' l w = false.

Theorem carry_separation (l w n m p : Z)
    (avoid : ~H 4%Z 0%Z) (avoid' : ~H' 4%Z 0%Z)
    (first : H l w) (second : H' (l+4)%Z w)
    (c u d : R) (small : 0 <= d)
    (margin : d < u+IZR p*c) (half : 6*(u+IZR p*c) < c)
    (N : Z -> Prop) (hn : N n) (hm : N m)
    (no_opposite : forall v, N v -> ~N (-v)%Z)
    (a a' b' c' e e' f' g' r s : R)
    (rpos : r <> 0) (spos : s <> 0)
    (record : unordered_anchors a (transported c u n (action_code rule l w)) (-c) a' b' c' r)
    (record' : unordered_anchors e (transported c u m (action_code rule' l w)) (-c) e' f' g' s) :
    d < Rabs (outside_magnitude a' b' c' - outside_magnitude e' f' g').
Proof.
  rewrite (outside_slope _ _ _ _ _ _ _ rpos record).
  rewrite (outside_slope _ _ _ _ _ _ _ spos record').
  pose proof (invited_codes H H' eight' four' linear_h linear_h' rule rule'
    move_h move_h' stay_h' l w avoid avoid' first second) as [k k'].
  rewrite k,k'.
  apply (proj2 (transport_absolute c u d p small margin half N) no_opposite);
    try assumption; lia.
Qed.

Theorem carry_collision (l w : Z)
    (avoid : ~H 4%Z 0%Z) (avoid' : ~H' 4%Z 0%Z)
    (first : H l w) (second : H' (l+4)%Z w)
    (c u a a' b' c' e e' f' g' r s : R)
    (rpos : r <> 0) (spos : s <> 0)
    (record : unordered_anchors a (transported c u 0%Z (action_code rule l w)) (-c) a' b' c' r)
    (record' : unordered_anchors e (transported c u 0%Z (action_code rule' l w)) (-c) e' f' g' s) :
    outside_magnitude a' b' c' = outside_magnitude e' f' g'.
Proof.
  rewrite (outside_slope _ _ _ _ _ _ _ rpos record).
  rewrite (outside_slope _ _ _ _ _ _ _ spos record').
  pose proof (invited_codes H H' eight' four' linear_h linear_h' rule rule'
    move_h move_h' stay_h' l w avoid avoid' first second) as [k k'].
  rewrite k,k'. unfold transported. simpl.
  replace (0*c+-1*u) with (-u) by ring.
  replace (0*c+1*u) with u by ring.
  apply Rabs_Ropp.
Qed.
End Combined.

Definition arrival_class (n : Z) := (n mod 420 = 280)%Z.

Lemma arrival_class_no_opposites : forall n,
    arrival_class n -> ~ arrival_class (-n)%Z.
Proof.
  unfold arrival_class. intros n first second.
  pose proof (Z.div_mod n 420 ltac:(lia)).
  pose proof (Z.div_mod (-n) 420 ltac:(lia)).
  lia.
Qed.
