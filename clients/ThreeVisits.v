(** Change the offer or use a different stride in these examples. *)
From Stdlib Require Import ZArith Lia Reals Lra.
From Dovetail Require Import Connections.
Open Scope Z_scope.

Example thirty_five : determined 70 (-35) 35 (fun k => k*k).
Proof. apply boundary; lia. Qed.

Example shifted : ~ determined 70 (-34) 36 (fun k => k*k).
Proof. rewrite boundary by lia. lia. Qed.

Example sign_lost : ~ determined 70 (-35) 35 (fun k => k).
Proof. rewrite narrow by lia. lia. Qed.

Example only_tens {X : Type} (r : Z -> X) (period : Exact r 70) :
  visits r 10 (-3) = visits r 10 4.
Proof.
  apply (proj2 (sampling r 70 10 ltac:(lia) ltac:(lia) period (-3) 4)).
  exists (-1). reflexivity.
Qed.

Example other_score : (score 7 3 2 (-3) <> score 7 3 2 4)%R.
Proof. rewrite !scored. simpl. lra. Qed.

(** Privately choosing a ruler does not communicate its calibration. *)
Example same_window : q 0 (-200) 126 0 = q 74 (-200) 126 1.
Proof. unfold q. ring. Qed.

Open Scope R_scope.

Example hidden_departure (a b c : R) (size : 125 < c)
    (range : 13284*c < -100*b < 13292*c) (i j : Z) (ij : (i < j)%Z) :
  10 < Rabs (q a b c (IZR j) - q a b c (IZR i)).
Proof. apply (between_integers a b c 10 132); simpl; try lra; assumption. Qed.

Example same_public_data {X : Type} (r : Z -> X) (period : Exact r 70)
    (a b c : R) (n : nat) :
  track r 35 n = track r (-35) n /\
    q a b c (INR n * IZR 35) = q a (-b) c (INR n * IZR (-35)).
Proof. apply (reflection r 70 35 period); exists 1%Z; reflexivity. Qed.

(** The choice from two departures is made once for all signed steps. *)
Example prepare (b u c : R) (size : 125 < c) (range : 13284*c < -100*u < 13292*c) :
  cut b c 5 \/ cut (b+u) c 5.
Proof.
  apply either_departure; [lra|]. exists 132%Z. simpl. lra.
Qed.
