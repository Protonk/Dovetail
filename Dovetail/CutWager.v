(** Four cuts on five sites. Errors use units of one sixteenth. *)
From Stdlib Require Import ZArith Lia Reals Lra.
Open Scope Z_scope.

Definition cw_rise (x:Z) := x=5 \/ x=25 \/ x=35.

(** Note: With first rise 58 and the other three from the bag 5, 25, 35, zero signed error leaves precisely the orders 35, 25, 5 and 25, 5, 35. *)
Theorem cut_receipts (a b c:Z) (ha:cw_rise a) (hb:cw_rise b)
   (hc:cw_rise c) (total:a+b+c=65) :
   -5*58+11*a-4*b+c=0 <->
   (a=35 /\ b=25 /\ c=5) \/ (a=25 /\ b=5 /\ c=35).
Proof. unfold cw_rise in *. lia. Qed.

(** Note: For the two surviving orders, the largest absolute charges in sixteenths are respectively 385 at the second cut and 290 at the first. The unit charges have their unique largest magnitude at the second. *)
Theorem cut_winners :
  (11>5 /\ 11>4 /\ 11>1) /\
  (11*35=385 /\ 385>5*58 /\ 385>4*25 /\ 385>5) /\
  (5*58=290 /\ 290>11*25 /\ 290>4*5 /\ 290>35).
Proof. lia. Qed.

Open Scope R_scope.

(** Note: The two possible readings at one are 83 and 93. A common estimate with absolute error at most $e$ exists exactly for $e$ at least five. *)
Theorem cut_late (e:R) :
   (exists t, Rabs (t-83)<=e /\ Rabs (t-93)<=e) <-> 5<=e.
Proof.
  split.
  - intros [t [a b]]. unfold Rabs in *. repeat destruct Rcase_abs; lra.
  - intro. exists 88. unfold Rabs. repeat destruct Rcase_abs; lra.
Qed.

Lemma cw_cubic (a b c d y:R) :
  5*y-16*(y+a)+15*(y+a+b)-5*(y+a+b+c)+(y+a+b+c+d)
  = -5*a+11*b-4*c+d.
Proof. ring. Qed.

(** Note: With three nonzero charges summing to zero, if the first two have the same sign, the third has strictly greater magnitude than either. *)
Theorem cut_three (a b c:R) (net:a+b+c=0)
    (same:(0<a /\ 0<b) \/ (a<0 /\ b<0)) :
   Rabs a<Rabs c /\ Rabs b<Rabs c.
Proof. unfold Rabs. repeat destruct Rcase_abs; intuition lra. Qed.

(** Note: If a reading uses weight $w$ at a site which can change by one, with everything else fixed, the two outputs are separated by $|w|$. A common numerical estimate costs exactly $|w|/2$ in worst absolute error. *)
Theorem cut_one_site (r w e:R) :
  Rabs ((r+w)-r) = Rabs w /\
  ((exists z, Rabs (r-z)<=e /\ Rabs (r+w-z)<=e) <-> Rabs w / 2<=e).
Proof.
  split; [f_equal; ring|]. split.
  - intros [z [a b]]. unfold Rabs in *. repeat destruct Rcase_abs; lra.
  - intro. exists (r+w/2). unfold Rabs in *. repeat destruct Rcase_abs; lra.
Qed.

(** Note: A finite weighted average of readings between zero and one stays in that interval when its weights are nonnegative and sum to one. *)
Theorem cut_average (n:nat) (w f:nat->R)
    (mass:sum_f_R0 w n=1) (positive:forall i, (i<=n)%nat -> 0<=w i)
    (bounded:forall i, (i<=n)%nat -> 0<=f i<=1) :
    0<=sum_f_R0 (fun i => w i*f i) n<=1.
Proof.
  rewrite <- mass. clear mass.
  induction n as [|n ih].
  - simpl. specialize (positive O ltac:(lia)). specialize (bounded O ltac:(lia)).
    split; nra.
  - specialize (ih (fun i h => positive i ltac:(lia)) (fun i h => bounded i ltac:(lia))).
    specialize (positive (S n) ltac:(lia)). specialize (bounded (S n) ltac:(lia)).
    simpl. split; nra.
Qed.

(** Note: On the sites 0, 1, 2, 3 the weights 5, 15, minus 5 and 1 reproduce sixteen times the value at one half of any polynomial of degree at most three. *)
Theorem cut_cubic (a b c d:R) :
  5*d+15*(a+b+c+d)-5*(8*a+4*b+2*c+d)+(27*a+9*b+3*c+d)
  = 16*(a*(1/2)^3+b*(1/2)^2+c*(1/2)+d).
Proof. field. Qed.
