(** The price comparison needs the complete file and the actual
    bound on the price, even if a single bit settles the grid bill. *)
From Stdlib Require Import List Reals Lra Sorting.Sorted Sorting.Permutation.
From Dovetail Require Import TurnpikeFile TurnpikeStrips TurnpikeNoise.
Import ListNotations.
Open Scope nat_scope.

Definition tp_hits xs :=
  strip_count 5 strip_palindrome (strip_word 17 (tf_marks xs)).

Lemma tp_read xs (live : In xs tf_candidates) :
  (tp_hits xs = 0 /\ tf_cost (tf_marks xs) = 9) \/
  (tp_hits xs = 1 /\ tf_cost (tf_marks xs) = 10).
Proof.
  unfold tf_candidates in live. cbn [In] in live.
  destruct live as [<-|[<-|[<-|[<-|[]]]]].
  all: first [left; split; reflexivity | right; split; reflexivity].
Qed.

Open Scope R_scope.

(** Note: For every increasing seven-mark interior realizing the 36 slips between 0 and 17, if an attained price is within $e$ of its grid price and $2e<1$, that price is below $19/2$ exactly when the grid has no 11011. *)
Theorem turnpike_cut xs (p e : R)
    (len : length xs = 7%nat) (sorted : StronglySorted lt xs)
    (inside : forall x, In x xs -> (1 <= x <= 16)%nat)
    (bag : Permutation (tf_distances (tf_marks xs)) tf_slips)
    (fine : 2*e<1)
    (close : Rabs (p-IZR (Z.of_nat (tf_cost (tf_marks xs))))<=e) :
    2*p < 19 <-> tp_hits xs = 0%nat.
Proof.
  apply (turnpike_file_exhaustive xs len sorted inside) in bag.
  destruct (tp_read xs bag) as [[hits bill]|[hits bill]];
    rewrite hits; rewrite bill in close;
    unfold Rabs in close; destruct Rcase_abs;
    simpl in *; split; intro h; try reflexivity; try discriminate; lra.
Qed.
