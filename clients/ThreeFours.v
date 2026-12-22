(** Consequences for the integer representatives of Q(T) = F(T)/T^2.
    The conversion from the analytic series to congruences is external. *)
From Stdlib Require Import ZArith Lia.
From Dovetail Require Import Receipts.
Open Scope Z_scope.

(** The readings at 25 and 125 together rule out a vanishing quadratic.
    At 25 use only the lower bound. At 125 retain the upper bound. *)
Theorem two_power_readings a b
    (at25 : (625 | a + 25*b))
    (at125 : ~ (3125 | a + 125*b)) : a <> 0.
Proof.
  destruct at25 as [k e]. intro zero. apply at125. exists k. lia.
Qed.

(** The two lower bounds at 50 and -50 recover the quadratic modulo 3125.
    Here a,b,d represent the coefficients of degrees 2,3,4. *)
Theorem two_signed_readings a b d
    (plus : (3125 | a + 50*b + 2500*d))
    (minus : (3125 | a - 50*b + 2500*d)) :
    (3125 | a - 625*d).
Proof.
  destruct plus as [k e], minus as [l f].
  (* 2 times 1563 is 1 modulo 3125. *)
  exists (1563*(k+l-2*d) - (a-625*d)). lia.
Qed.

Theorem signed_digit a d
    (unit : ~ (5 | d)) (known : (3125 | a - 625*d)) :
    (625 | a) /\ ~ (3125 | a).
Proof.
  destruct known as [k e]. split.
  - exists (5*k+d). lia.
  - intros [l f]. apply unit. exists (l-k). lia.
Qed.

(** The reflection at the origin supplies the implication a=0 -> b=0. *)
Theorem one_signed_reading a b d
    (unit : ~ (5 | d)) (reflection : a=0 -> b=0)
    (plus : (3125 | a + 50*b + 2500*d)) : a <> 0.
Proof.
  intro zero. specialize (reflection zero).
  destruct plus as [k e]. apply unit. exists (d-k). lia.
Qed.

(** The two old floors specify both leading coefficients. *)
Theorem five_ten_digits a b c
    (first : (125 | a+5*b+25*c))
    (second : (125 | a+10*b+100*c)) :
    (125 | a-50*c) /\ (25 | b+15*c).
Proof.
  destruct first as [k e], second as [l f]. split.
  - exists (2*k-l). lia.
  - exists (l-k). lia.
Qed.

(** y may represent G(25) after changing the series. *)
Theorem through_twenty_five a b c y
    (unit : ~ (5 | c))
    (first : (125 | a+5*b+25*c))
    (second : (125 | a+10*b+100*c))
    (join : (125 | y-a)) :
    last_digit 5 25 y /\ ~ (25 | b).
Proof.
  destruct (five_ten_digits a b c first second) as [[k e] [l f]].
  split.
  - apply (keep_digit 5 25 a y); [|exact join]. split.
    + exists (5*k+2*c). lia.
    + intros [j h]. apply unit. exists (3*(j-k)-c). lia.
  - intros [j h]. apply unit. exists (2*(l-j)-c). lia.
Qed.

Theorem signed_linear_digit a b c
    (plus : (3125 | a + 50*b + 2500*c))
    (minus : (3125 | a - 50*b + 2500*c)) : (125 | b).
Proof.
  destruct plus as [k e], minus as [l f].
  exists (94*(k-l)-3*b). lia.
Qed.
