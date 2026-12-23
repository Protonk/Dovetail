(** The report describes all overlapping consecutive binary strips.
    Independent reversal of each strip loses its orientation. *)
From Stdlib Require Import List Bool PeanoNat Lia.
From Dovetail Require Import RunMarks.
Import ListNotations.
Open Scope nat_scope.

Definition strip_word (n:nat) (marks:list nat) : list bool :=
  map (fun i => existsb (Nat.eqb i) marks) (seq 0 (S n)).

Fixpoint strip_code (word:list bool) : nat :=
  match word with
  | [] => 0
  | b::rest => (if b then 1 else 0) + 2 * strip_code rest
  end.

Definition strip_class (word:list bool) :=
  Nat.min (strip_code word) (strip_code (rev word)).

(** Start at each position for which the full strip fits. *)
Definition strip_windows (k:nat) (word:list bool) :=
  map (fun i => firstn k (skipn i word))
    (if k =? 0 then [] else if k <=? length word then
       seq 0 (S (length word-k)) else []).

Definition strip_count k (pattern word:list bool) :=
  count_occ Nat.eq_dec (map strip_class (strip_windows k word))
    (strip_class pattern).

Definition strip_histogram (k:nat) (word:list bool) :=
  map (fun code =>
    count_occ Nat.eq_dec (map strip_class (strip_windows k word)) code)
    (seq 0 (2^k)).

Definition strip_report (allowance:nat) (word:list bool) :=
  map (fun k => strip_histogram k word) (seq 1 allowance).

Definition strip_A := [0;1;3;4;5;10;12;14;17].
Definition strip_B := [0;1;3;8;10;12;13;14;17].
Definition strip_AR := [0;3;5;7;12;13;14;16;17].
Definition strip_BR := [0;3;4;5;7;9;14;16;17].
Definition strip_candidates := [strip_A;strip_B;strip_AR;strip_BR].
Definition strip_palindrome := [true;true;false;true;true].
Definition strip_overlap := [false;true;false;true;false].
Definition strip_bill marks := postmark_cost 17 marks.

(** Note: All four specified nine-mark rulers have the same complete strip reports through length four, including overlapping strips and allowing each strip to reverse independently. Two have marked cost 10 and two have marked cost 9. *)
Theorem turnpike_four_strips :
  map (fun marks => strip_report 4 (strip_word 17 marks)) strip_candidates =
    repeat (strip_report 4 (strip_word 17 strip_A)) 4 /\
  map strip_bill strip_candidates = [10;9;10;9].
Proof. vm_compute. split; reflexivity. Qed.

(** Note: On those same four rulers, the palindrome 11011 at length five occurs once for both cost-10 rulers and never for either cost-9 ruler. The palindrome 01010 occurs twice for the former and once for the latter. The full reports through five agree for each reflection pair. *)
Theorem turnpike_five_strips :
  map (fun marks => strip_count 5 strip_palindrome (strip_word 17 marks))
    strip_candidates = [1;0;1;0] /\
  map (fun marks => strip_count 5 strip_overlap (strip_word 17 marks))
    strip_candidates = [2;1;2;1] /\
  strip_report 5 (strip_word 17 strip_A) =
    strip_report 5 (strip_word 17 strip_AR) /\
  strip_report 5 (strip_word 17 strip_B) =
    strip_report 5 (strip_word 17 strip_BR).
Proof. vm_compute. repeat split. Qed.

(** A bill determined by every pair of compatible records agrees with
    the bill of any candidate chosen from the nonempty matching file. *)
Theorem strip_bill_available (file:list (list nat))
    (report:list nat -> list (list nat)) (bill:list nat -> nat)
    (receipt:list (list nat)) :
  (exists marks, In marks file /\ report marks = receipt) ->
  (forall x y, In x file -> In y file ->
      report x = receipt -> report y = receipt -> bill x = bill y) <->
  (exists cost, forall x, In x file -> report x = receipt -> bill x = cost).
Proof.
  intros [marks [inside agrees]]. split.
  - intro same. exists (bill marks). intros x member received.
    exact (same x marks member inside received agrees).
  - intros [cost same] x y hx hy rx ry.
    rewrite (same x hx rx), (same y hy ry). reflexivity.
Qed.

(** Note: On a nonempty file, a bill agrees for every pair giving the same report exactly when every received report has one possible bill. *)
Theorem turnpike_bill (file:list (list nat))
    (report:list nat -> list (list nat)) (bill:list nat -> nat)
    (live:exists z, In z file) :
  (forall x y, In x file -> In y file -> report x = report y -> bill x = bill y)
  <-> ((exists z, In z file) /\
      forall r, (exists x, In x file /\ report x = r) ->
      exists! v, forall x, In x file -> report x = r -> bill x = v).
Proof.
  split.
  - intro same. split; [exact live|]. intros r [x [mem eq]].
    exists (bill x). split.
    + intros y present e. apply same; auto. congruence.
    + intros v h. now apply h.
  - intros [_ safe] x y hx hy eq.
    destruct (safe (report y) (ex_intro _ y (conj hy eq_refl))) as [v [h _]].
    now rewrite (h x hx eq), (h y hy eq_refl).
Qed.
