(** Reviews on the two independently shifted seven-position counts. *)
From Stdlib Require Import ZArith Lia.
Open Scope Z_scope.

Definition seven_move (k : Z) := -2 <= k <= 1.
Definition seven_eq (x y : Z) := (7 | x-y).

Lemma seven_eq_trans x y z : seven_eq x y -> seven_eq y z -> seven_eq x z.
Proof. intros [a ha] [b hb]. exists (a+b). lia. Qed.

Lemma seven_eq_small x y : seven_move x -> seven_move y -> seven_eq x y -> x = y.
Proof. intros hx hy [a ha]. unfold seven_move in *. lia. Qed.

Lemma seven_overlap x y : exists k l, seven_move k /\ seven_move l /\ seven_eq (x+k) (y+l).
Proof.
  pose proof (Z.mod_pos_bound (x-y) 7 ltac:(lia)) as h.
  pose proof (Z.div_mod (x-y) 7 ltac:(lia)) as e.
  set (r := (x-y) mod 7) in *. set (q := (x-y)/7) in *.
  destruct (Z_le_gt_dec r 3).
  - exists (-2), (r-2). unfold seven_move, seven_eq. repeat split; try lia. exists q. lia.
  - exists 1, (r-6). unfold seven_move, seven_eq. repeat split; try lia. exists (q+1). lia.
Qed.

Section Review.
Context (R : Type).
(* A compatible triple is the first opening, closing and move, in residue form.
   A review has privacy when each such pair admits all four legal first moves. *)
Variable compatible : R -> Z -> Z -> Z -> Prop.
Variable private : forall r x y k l,
  compatible r x y k -> seven_move l -> compatible r x y l.
Variable second_safe : forall r x y k x' y' k' h h',
  compatible r x y k -> compatible r x' y' k' ->
  seven_move h -> seven_move h' ->
  seven_eq (x+k) (x'+k') -> seven_eq (y+h) (y'+h') -> h = h'.

(** Note: If a public review preserves all four possible first moves at every compatible first pair, and the review with any second pair determines the second move, then the review alone determines the first closing residue modulo seven. *)
Theorem seven_review_close r x y k x' y' k' :
  compatible r x y k -> compatible r x' y' k' -> seven_eq y y'.
Proof.
  intros c c'. destruct (seven_overlap x x') as [i [j [hi [hj eqx]]]].
  destruct (seven_overlap y y') as [h [h' [hh [hh' eqy]]]].
  assert (h = h') by (apply (second_safe r x y i x' y' j h h'); [eapply private; eauto|eapply private; eauto|exact hh|exact hh'|exact eqx|exact eqy]).
  subst h'. destruct eqy as [a ha]. exists a. lia.
Qed.

Lemma seven_review_third r x y k : compatible r x y k ->
  compatible r x y (-1) /\ compatible r x y 0 /\
  seven_eq (x+(-1)+0) (x+0+(-1)) /\
  seven_eq (y+0+(-1)) (y+(-1)+0) /\ (-1 <> 0).
Proof.
  intro c. repeat split; try (eapply private; [exact c|unfold seven_move; lia]);
  try (exists 0; lia); lia.
Qed.

(** Note: Given a compatible first pair and a review preserving all four moves, two continuations share their second closing residue and their fourth printed pair while having different fourth moves. *)
Theorem seven_review_gap r x y k : compatible r x y k ->
  compatible r x y (-1) /\ compatible r x y 0 /\
  seven_eq (y+0) (y+0) /\
  seven_eq (x+(-1)+0+0) (x+0+0+(-1)) /\
  seven_eq (y+0+0+(-1)) (y+0+(-1)+0) /\ (-1 <> 0).
Proof.
  intro c. repeat split; try (eapply private; [exact c|unfold seven_move; lia]);
  try (exists 0; lia); lia.
Qed.
End Review.

(** Note: For legal moves, knowing the previous closing residue determines the current move from the current closing residue. Knowing the initial closing residue and the next opening residue determines the permanent offset modulo seven. *)
Theorem seven_review_recover y d u h h' :
  seven_move h -> seven_move h' -> seven_eq (y+h) (y+h') -> h = h' /\
  (seven_eq y (u+d) -> seven_eq d (y-u)).
Proof.
  intros hb hb' [a ha]. split.
  - apply seven_eq_small; try assumption. exists a. lia.
  - intros [b hb'']. exists (-b). lia.
Qed.
