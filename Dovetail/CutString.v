(** The ordered rises are the actual runs of the two surviving diaries. *)
From Stdlib Require Import List ZArith Lia Reals Lra.
From Dovetail Require Import RunMarks TurnpikeFile TurnpikeStrips TurnpikeDiary.
Import ListNotations.
Open Scope Z_scope.

Definition cds_rises (z:list nat) :=
   map (fun p => Z.of_nat (snd p) - Z.of_nat (fst p)) (combine z (tl z)).
Definition cds_times (s t:list Z) :=
   map (fun p => fst p * snd p) (combine s t).
Definition cds_sum := fold_right Z.add 0.
Definition cds_steps : list Z := [1;-3;-2;6;1;-1;-4;2].
Definition cds_weights (s:list Z) :=
   map (fun p => fst p - snd p) (combine (0::s) (s++[0])).
Definition cds_charge s z := cds_times s (cds_rises z).
Definition cds_peaks (t:list Z) :=
   let high := fold_right Z.max 0 (map Z.abs t) in
   filter (fun i => Z.eqb (Z.abs (nth (Nat.pred i) t 0)) high) (seq 1 (length t)).

(** Note: On the two surviving diaries, the announced rule gives zero error in both cases. Its unique largest unit price is at cut four. The largest actual charges are at seven on A and four on B. *)
Theorem cut_diaries :
  filter diary_inventory (map tf_marks tf_candidates) = [strip_A;strip_B] /\
  cds_weights cds_steps = [-1;4;-1;-8;5;2;3;-6;2] /\
  cds_sum (cds_charge cds_steps strip_A) = 0 /\
  cds_sum (cds_charge cds_steps strip_B) = 0 /\
  cds_peaks cds_steps = [4%nat] /\
  cds_peaks (cds_charge cds_steps strip_A) = [7%nat] /\
  cds_peaks (cds_charge cds_steps strip_B) = [4%nat].
Proof. vm_compute. repeat split. Qed.

Definition cds_first (s:list Z) :=
  cds_sum (cds_times s [1;2;3;4;5;6;7;8]).

(** Note: The public weights, including minus one at the covered boundary, annihilate constants, linear readings and quadratic readings in the boundary number. *)
Theorem cut_moments :
   cds_sum (cds_weights cds_steps)=0 /\
   cds_sum (cds_times (cds_weights cds_steps) [0;1;2;3;4;5;6;7;8])=0 /\
   cds_sum (cds_times (cds_weights cds_steps) [0;1;4;9;16;25;36;49;64])=0.
Proof. vm_compute. repeat split. Qed.

Definition cds_sharp : list Z := [-3;-22;7;22;16;-20;22;-22].
Definition cds_line : list Z := [13;-13;3;13;14;-8;-9;-13].
Definition cds_both (s:list Z) :=
  cds_sum s = 0 /\ cds_sum (cds_charge s strip_A) = 0 /\
  cds_sum (cds_charge s strip_B) = 0.

(** Note: The row with divisor 29 attains the ratio $8/11$ at five and makes five the sole largest charge on A. With quadratic reproduction dropped, the row with divisor 16 puts the largest unit price at five as well. *)
Theorem cut_attained :
  cds_both cds_sharp /\ cds_first cds_sharp = 0 /\
  nth 2 (cds_weights cds_sharp) 0 = -29 /\
  11 * Z.abs (nth 4 cds_sharp 0) = 8 * fold_right Z.max 0 (map Z.abs cds_sharp) /\
  cds_peaks (cds_charge cds_sharp strip_A) = [5%nat] /\
  cds_both cds_line /\ cds_first cds_line = -97 /\
  nth 2 (cds_weights cds_line) 0 = -16 /\
  cds_peaks cds_line = [5%nat].
Proof. vm_compute. repeat split. Qed.

Open Scope R_scope.
(** Note: For any step row annihilating both run lists, the constant list and the list of indices, the fifth magnitude is at most eight elevenths of any common bound on magnitudes two, four, seven and eight. *)
Theorem cut_obstruction (a b c d e f g h M:R)
   (constant:a+b+c+d+e+f+g+h=0)
   (linear:a+2*b+3*c+4*d+5*e+6*f+7*g+8*h=0)
   (first:a+2*b+c+d+5*e+2*f+2*g+3*h=0)
   (second:a+2*b+5*c+2*d+2*e+f+g+3*h=0)
   (bound:Rabs b<=M /\ Rabs d<=M /\ Rabs g<=M /\ Rabs h<=M) :
   33*e= -9*b+5*d+2*g-8*h /\ 11*Rabs e<=8*M.
Proof.
  assert (eq:33*e= -9*b+5*d+2*g-8*h) by lra.
  split; [exact eq|]. clear first second constant linear.
  unfold Rabs in *. repeat destruct Rcase_abs; lra.
Qed.
