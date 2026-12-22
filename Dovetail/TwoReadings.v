(** Consequences of earlier printed comparisons. The curve supplies a
    lattice, a quadratic gap after agreement, and a height pairing. *)
From Stdlib Require Import ZArith Lia Reals Lra.
From Dovetail Require Import Connections Observations.

Open Scope Z_scope.

(** Note: The sum and difference of two integers are exactly the pairs of readings compatible on clocks of lengths 18 and 20. Each compatible pair has unique halves. *)
Theorem clock_halves (s t : Z) :
  ((exists p q, s=p+q /\ t=p-q) <-> (exists x, (18 | x-s) /\ (20 | x-t))) /\
  (forall p q r u, s=p+q -> t=p-q -> s=r+u -> t=r-u -> p=r /\ q=u).
Proof.
  rewrite clock_pair. split; [split|lia].
  - intros [p [q [a b]]]. exists q. lia.
  - intros [q h]. exists (t+q), q. lia.
Qed.

(** Note: A nonzero two-row minor rules out every nontrivial integer relation. Passing from two columns to their sum and difference multiplies that minor by $-2$. *)
Theorem minor_pair (i j k l : Z) :
  ((i+k)*(j-l)-(j+l)*(i-k) = -2*(i*l-j*k)) /\
  (i*l-j*k <> 0 -> forall r s, r*i+s*k=0 -> r*j+s*l=0 -> r=0 /\ s=0).
Proof.
  split; [ring|]. intros ne r s h g.
  assert (a : r*(i*l-j*k) = 0).
  { replace (r*(i*l-j*k)) with ((r*i+s*k)*l-(r*j+s*l)*k) by ring.
    rewrite h, g. ring. }
  assert (b : s*(i*l-j*k) = 0).
  { replace (s*(i*l-j*k)) with (i*(r*j+s*l)-j*(r*i+s*k)) by ring.
    rewrite h, g. ring. }
  apply Z.mul_eq_0 in a, b. tauto.
Qed.

(** Note: The four displayed old rows span precisely the integer vectors satisfying $3\mid(i-j-k+l)$. *)
Theorem third_lattice (i j k l : Z) :
  (3 | i-j-k+l) <->
  exists a b c d, i= -a+c-d /\ j=a+b-d /\ k=c /\ l= -a+b.
Proof.
  split.
  - intros [t h]. exists (-t), (l-t), k, (l-2*t-j). lia.
  - intros [a [b [c [d h]]]]. exists (-a). lia.
Qed.

Definition second_parity (b : bool) := (if b then 1 else -1) mod 2.

(** Note: In the two cases $(1,\pm1,0,0)$ the second coordinates have the same parity. No function of that parity can tell which sign occurred. *)
Theorem third_hidden :
  ~ exists read : Z -> bool, read (second_parity true)=true /\
                            read (second_parity false)=false.
Proof.
  exact (proj1 (no_common_lift second_parity (fun x => x) true false
    ltac:(discriminate) eq_refl)).
Qed.

Open Scope R_scope.

(** Note: For $K+xt^2$ the readings at $-1,1$ agree. The second difference is twice the change from zero to one. That change vanishes exactly for $x=0$. *)
Theorem gap_three (F : R -> R) (K x : R) (gap : forall t, F t = K+x*t^2) :
  F 1-F (-1)=0 /\ second (F (-1)) (F 0) (F 1)=2*x /\
  F 1-F 0=x /\ (F 1=F 0 <-> x=0).
Proof.
  assert (g : forall t, F t-0 = q K 0 (2*x/2) t).
  { intro t. rewrite gap. unfold q. field. }
  pose proof (fifth F (fun _ => 0) K 0 (2*x) g 0 1) as e.
  replace (0-1) with (-1) in e by ring.
  replace (0+1) with 1 in e by ring.
  split; [rewrite !gap; ring|]. split; [unfold second in *; nra|].
  pose proof (unit_probe K (2*x)) as [test _].
  rewrite !gap. split; [ring|]. split; intro h.
  - assert (2*x=0) by (apply test; nra). lra.
  - nra.
Qed.

(** Note: If $b=2x$, the comparison $A\le C|x|$ holds exactly when $2A\le C|b|$, including equality and either sign. *)
Theorem twice_price (A C b x : R) (eq : b=2*x) :
  A <= C*Rabs x <-> 2*A <= C*Rabs b.
Proof. rewrite eq, Rabs_mult, (Rabs_right 2) by lra. split; nra. Qed.

(** Note: Between zero and $6/25$, with a tie going left, zero wins exactly for $25u\le3$. This test also works outside the interval. *)
Theorem nearest_midpoint (u : R) :
  25*u <= 3 <-> (25*u)^2 <= (25*u-6)^2.
Proof. split; nra. Qed.

(** Note: Taking the sum and difference and doubling the form together have exactly the effect on the Gram determinant of multiplying one original generator by four. *)
Theorem ruler_change (a b c : R) :
  2*(a+2*b+c)*(2*(a-2*b+c))-(2*(a-c))^2=16*(a*c-b^2).
Proof. rewrite <- (scale_area a b c). ring. Qed.

(** Note: The old ruler on the new pair gives the very same squared area as the new ruler on the old pair. *)
Theorem one_change (a b c : R) :
  (a+2*b+c)*(a-2*b+c)-(a-c)^2=(2*a)*(2*c)-(2*b)^2.
Proof. ring. Qed.

(** Note: For nonnegative areas with $B^2=16A^2$, the test $2A\le y$ is equivalent to $B\le2y$. *)
Theorem area_price (A B y : R) (a : 0<=A) (b : 0<=B) (eq : B^2=16*A^2) :
  2*A <= y <-> B <= 2*y.
Proof. assert (B=4*A) by nra. split; lra. Qed.

(** Note: If a different abscissa of denominator $v$ can tie or beat zero at distance $t$ from the origin, $1/v\le2t$. For $t<1/(2M)$ this forces $v>M$. *)
Theorem winner_size (v u r M : R) (den : 0<v) (bound : 0<M)
    (least : 1/v <= Rabs r) (wins : Rabs (r-u) <= Rabs u) :
  1/v <= 2*Rabs u /\ (Rabs u<1/(2*M) -> v>M).
Proof.
  pose proof (Rabs_triang (r-u) u) as triangle.
  replace (r-u+u) with r in triangle by ring.
  split; [lra|]. intro h.
  assert (s : 1/v < 1/M).
  { replace (1/M) with (2*(1/(2*M))) by (field; lra). lra. }
  unfold Rdiv in s. rewrite !Rmult_1_l in s.
  apply Rnot_le_lt. intro le.
  destruct (Req_dec v M) as [->|ne]; [lra|].
  pose proof (Rinv_lt_contravar v M ltac:(nra) ltac:(lra)). lra.
Qed.

(** Note: Adding any multiple of the first vector to the second leaves the Gram determinant unchanged. *)
Theorem shear_keeps (a b c n : R) :
  a*(c+2*n*b+n^2*a)-(b+n*a)^2=a*c-b^2.
Proof. ring. Qed.

Open Scope Z_scope.

(** Note: The two replies modulo eight determine both halves modulo four. Adding four to both halves preserves both replies modulo eight. *)
Theorem halves_mod (p q r s : Z) :
  ((8 | p+q-(r+s)) -> (8 | p-q-(r-s)) -> (4 | p-r) /\ (4 | q-s)) /\
  (8 | p+4+(q+4)-(p+q)) /\ (8 | p+4-(q+4)-(p-q)).
Proof.
  split; [|split; [exists 1|exists 0]; lia].
  intros sum diff.
  assert (h : (4 | q-s)).
  { apply (proj1 (paired_residues q (p-q) s (r-s))); [|exact diff].
    destruct sum as [k h]. exists k. lia. }
  split; [|exact h]. destruct h as [k h], diff as [l d]. exists (k+2*l). lia.
Qed.

Open Scope R_scope.

(** Note: With a least positive area $W$ and the diagonal area law, the least full-height area is $2W$ for arbitrary independent replies and $4W$ for independent replies agreeing modulo doubles. *)
Theorem matched_minimum {I : Type} (A : (I -> Z) -> (I -> Z) -> R) (W y : R)
    (law : forall s t p q, (forall i, s i=(p i+q i)%Z /\ t i=(p i-q i)%Z) ->
                           A s t=2*A p q)
    (pos : 0<W) (attained : exists p q, A p q=W)
    (least : forall p q, 0<A p q -> W<=A p q) :
  ((exists s t, 0<A s t /\ 2*A s t<=y) <-> 2*W<=y) /\
  ((exists s t, (forall i, (2 | s i-t i)%Z) /\ 0<A s t /\ 2*A s t<=y) <-> 4*W<=y).
Proof.
  destruct attained as [p [q e]]. split; split.
  - intros [s [t [h g]]]. specialize (least s t h). lra.
  - intro h. exists p,q. lra.
  - intros [s [t [same [h g]]]].
    set (v := fun i => ((s i-t i)/2)%Z).
    set (u := fun i => (t i+v i)%Z).
    assert (a : A s t=2*A u v).
    { apply law. intro i. unfold u, v. destruct (same i) as [k hk].
      rewrite hk, Z.div_mul by lia. split; lia. }
    specialize (least u v ltac:(lra)). lra.
  - intro h. exists (fun i => (p i+q i)%Z), (fun i => (p i-q i)%Z).
    split; [intro i; exists (q i); ring|].
    rewrite (law _ _ p q (fun _ => conj eq_refl eq_refl)). split; lra.
Qed.

(** Note: The interval $526<1000W<527$ puts $3/2$ strictly between $2W$ and $4W$. *)
Theorem separating_allowance (W : R) (h : 526<1000*W<527) :
  4*W<3 /\ 3<8*W.
Proof. lra. Qed.

(** Note: Doubling one reading and quadrupling another permits a change of coefficients multiplying the whole comparison by four. The sign and the equality case survive. *)
Theorem same_comparison (a c u w t : R) :
  2*a*(2*u)+c*(4*w)+4*t=4*(a*u+c*w+t) /\
  (2*a*(2*u)+c*(4*w)+4*t<0 <-> a*u+c*w+t<0) /\
  (2*a*(2*u)+c*(4*w)+4*t=0 <-> a*u+c*w+t=0).
Proof. split; [ring|]. split; split; nra. Qed.
