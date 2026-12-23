(** A diary starts in the left envelope, here represented by true.
    The successive differences of its marks are the run lengths. *)
From Stdlib Require Import List Bool PeanoNat Lia.
From Dovetail Require Import RunMarks TurnpikeFile TurnpikeStrips.
Import ListNotations.
Open Scope nat_scope.

Fixpoint diary_word (left : bool) (marks : list nat) : list bool :=
  match marks with
  | x::((y::_) as rest) =>
    repeat left (y-x) ++ diary_word (negb left) rest
  | _ => []
  end.

Definition diary_A := diary_word true strip_A.
Definition diary_B := diary_word true strip_B.

Definition diary_inventory (marks : list nat) : bool :=
  let '(ls,rs) := by_envelope marks in
  tf_eqb ls [1;1;2;5] && tf_eqb rs [1;2;2;3].

Lemma diary_inventory_spec marks :
  diary_inventory marks = true <->
  by_envelope marks = ([1;1;2;5],[1;2;2;3]).
Proof.
  unfold diary_inventory.
  destruct (by_envelope marks) as [ls rs].
  rewrite andb_true_iff, !tf_eqb_spec.
  split; [intros [-> ->]; reflexivity|intros H; injection H; auto].
Qed.

(** Note: On the four normalized distance-file realizations, keeping the separate sorted left and right run inventories leaves precisely A and B, whose words are 10010111110011000 and 10011111001101000. *)
Theorem turnpike_diaries :
  filter diary_inventory (map tf_marks tf_candidates) = [strip_A;strip_B] /\
  diary_A = [true;false;false;true;false;true;true;true;true;true;
             false;false;true;true;false;false;false] /\
  diary_B = [true;false;false;true;true;true;true;true;false;false;
             true;true;false;true;false;false;false].
Proof. vm_compute. repeat split. Qed.

Corollary diary_surviving_marks marks :
  In marks (map tf_marks tf_candidates) /\
  by_envelope marks = ([1;1;2;5],[1;2;2;3])
  <-> marks = strip_A \/ marks = strip_B.
Proof.
  rewrite <- diary_inventory_spec, <- filter_In, (proj1 turnpike_diaries).
  cbn [In]. intuition congruence.
Qed.

(** Each strip independently permits the selected transformations.
    The representative is the smallest code in its orbit. *)
Definition diary_class (reverse exchange : bool) (strip : list bool) :=
  let orient w := if reverse then strip_class w else strip_code w in
  if exchange then Nat.min (orient strip) (orient (map negb strip))
  else orient strip.

Definition diary_histogram (reverse exchange : bool) (k : nat)
    (word : list bool) :=
  map (fun code =>
    count_occ Nat.eq_dec
      (map (diary_class reverse exchange) (strip_windows k word)) code)
    (seq 0 (2^k)).

Definition diary_report (reverse exchange : bool) (allowance : nat)
    (word : list bool) :=
  map (fun k => diary_histogram reverse exchange k word) (seq 1 allowance).

Definition diary_first_separation reverse exchange width :=
  (forall k, k < width ->
    diary_report reverse exchange k diary_A =
    diary_report reverse exchange k diary_B) /\
  diary_report reverse exchange width diary_A <>
    diary_report reverse exchange width diary_B.

(** Note: For the two surviving diaries, the complete overlapping strip reports first distinguish at allowances 4 with neither permission, 5 with reversal only, 6 with exchange of envelope names only, and 6 with both permissions. *)
Theorem turnpike_permissions :
  diary_first_separation false false 4 /\
  diary_first_separation true false 5 /\
  diary_first_separation false true 6 /\
  diary_first_separation true true 6.
Proof.
  unfold diary_first_separation.
  repeat split.
  all: try solve [intros k H; do 6 (destruct k as [|k]; [first [lia | vm_compute; reflexivity]|]); lia].
  all: vm_compute; discriminate.
Qed.
