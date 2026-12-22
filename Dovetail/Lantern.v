(** The reader can ask the next question on the basis of the whole diary.
    Public permissions and delivery times belong in the response. *)
From Stdlib Require Import Reals Lra ZArith Lia List.
From Dovetail Require Import Connections TwoReadings.

Fixpoint diary {X A B : Type} (answer : X -> A -> B)
    (ask : list B -> A) (x : X) (past : list B) (n : nat) : list B :=
  match n with
  | O => past
  | S k => diary answer ask x (answer x (ask past) :: past) k
  end.

(** Note: If every permitted request has the same answer on two sheets, any rule choosing the next request from the diary gives identical diaries for any finite number of visits. *)
Theorem same_diary {X A B : Type} (answer : X -> A -> B) (x y : X)
    (same : forall a, answer x a = answer y a)
    (ask : list B -> A) (n : nat) (past : list B) :
  diary answer ask x past n = diary answer ask y past n.
Proof. revert past. induction n; intros; simpl; [reflexivity|rewrite same; apply IHn]. Qed.

Open Scope R_scope.

(** Note: If the base has half-length $s$ and the rise and inset are $h,a$, the squared side $s^2+h^2+a^2$ leaves exactly $h^2+a^2$ for the squared altitude after unfolding. *)
Theorem unfolded_strip (s h a : R) :
  s^2+h^2+a^2-s^2=h^2+a^2.
Proof. ring. Qed.

Open Scope Z_scope.

(** Note: The signed sum $(0,8)$ and difference $(-6,0)$ force the two columns $(-3,4),(3,4)$. Two zero columns give the same reports modulo two. *)
Theorem signed_steps (i j k l : Z)
    (s : i+k=0) (v : j+l=8) (u : i-k= -6) (w : j-l=0) :
  (i= -3 /\ j=4 /\ k=3 /\ l=4) /\
  (2 | i+k) /\ (2 | j+l) /\ (2 | i-k) /\ (2 | j-l).
Proof.
  split; [lia|]. repeat split; [exists 0|exists 4|exists (-3)|exists 0]; lia.
Qed.

Open Scope R_scope.

Definition chord_square (p c q t : R) := p+2*c*t+q*t^2.

(** Note: For Gram entries $p,c,q$ the excess of the proposed discrepancy over $t(p-2c+q)$ is $t(1+t)(p-q)$. At a positive fraction the proposed identity holds exactly when $p=q$. *)
Theorem gram_remainder (p c q t : R) :
  (1+t)^2*p-chord_square p c q t-t*(p-2*c+q)=t*(1+t)*(p-q) /\
  (0<t -> ((1+t)^2*p-chord_square p c q t=t*(p-2*c+q) <-> p=q)).
Proof.
  unfold chord_square.
  assert (e : (1+t)^2*p-(p+2*c*t+q*t^2)-t*(p-2*c+q)=t*(1+t)*(p-q)) by ring.
  split; [exact e|]. intros gt. split; [intro f|intros ->; ring].
  assert (z : t*(1+t)*(p-q)=0) by lra.
  apply Rmult_integral in z. destruct z; nra.
Qed.

(** Note: For equal squared lengths $p$ and squared final chord $D$, the squared chord at fraction $t$ is $(1-t)^2p+tD$. *)
Theorem one_lift (p c t : R) :
  chord_square p c p t=(1-t)^2*p+t*(2*p+2*c).
Proof. unfold chord_square. ring. Qed.

(** Note: For the mirrored steps the discrepancy at every fraction is $t$ times the square of the second difference of $r,r-a,r$. *)
Theorem hinge_message (a h r t : R) :
  (1+t)^2*(a^2+h^2)-((t-1)^2*a^2+(1+t)^2*h^2)=t*(second r (r-a) r)^2.
Proof. unfold second. ring. Qed.

(** Note: When $a>0$, both $2ah\le Ca$ and $8ah\le 2C(2a)$ say precisely $2h\le C$. *)
Theorem price_of_rise (a h C : R) (pos : 0<a) :
  (2*a*h<=C*a <-> 2*h<=C) /\ (8*a*h<=2*C*(2*a) <-> 2*h<=C).
Proof. split; split; nra. Qed.

(** Note: For $0\le t\le1$ the two squared chords agree exactly at zero. The folded chord always reaches with nine units, the rolled one exactly through $5t=4$. *)
Theorem nine_units (t : R) (bounds : 0<=t<=1) :
  (25+14*t+25*t^2=25*(1+t)^2 <-> t=0) /\
  25+14*t+25*t^2<=81 /\ (25*(1+t)^2<=81 <-> 5*t<=4).
Proof. split; [split; nra|]. split; [nra|split; nra]. Qed.

(** Note: Whenever a mark is strictly after a cut, there is an earlier mark still strictly after that cut. *)
Theorem no_first_mark (u v : R) (order : u<v) : exists w, u<w<v.
Proof. exists ((u+v)/2). lra. Qed.

(** Note: For two distances $d\le D$ a slack string gives different answers exactly for lengths in $[d,D)$. *)
Theorem string_window (d D l : R) (order : d<=D) :
  (~ (d<=l <-> D<=l)) <-> d<=l<D.
Proof.
  split.
  - intro h. split.
    + apply Rnot_lt_le. intro. apply h. split; lra.
    + apply Rnot_le_lt. intro. apply h. split; lra.
  - intros [a b] [f _]. specialize (f a). lra.
Qed.

(** Note: On a semicircle of unit diameter, $v>0$ and $(uv)^2=v(1-v)$ are equivalent to the positive solution of $(1+u^2)v=1$. *)
Theorem semicircle_reading (u v : R) :
  (0<v /\ (u*v)^2=v*(1-v)) <-> (1+u^2)*v=1.
Proof.
  split.
  - intros [p eq].
    assert (e : v*((1+u^2)*v-1)=0) by nra.
    apply Rmult_integral in e. destruct e; lra.
  - intro e. split.
    + apply Rnot_le_lt. intro h. assert (q : 0<=u^2) by nra. nra.
    + replace ((u*v)^2) with (v*((1+u^2)*v-v)) by ring. rewrite e. ring.
Qed.

(** Note: With $a=uh$ and $(1+u^2)v=1$, multiplying $a^2+h^2$ by $v$ gives $h^2$. The same fraction works for any number of strips. *)
Theorem retained_fraction (a h u v m : R) (slope : a=u*h) (curve : (1+u^2)*v=1) :
  v*(a^2+h^2)=h^2 /\ v*m^2*(a^2+h^2)=(m*h)^2.
Proof.
  subst a. replace ((u*h)^2+h^2) with ((1+u^2)*h^2) by ring.
  split.
  - rewrite <- Rmult_assoc, (Rmult_comm v), curve. ring.
  - replace (v*m^2*((1+u^2)*h^2)) with (((1+u^2)*v)*(m*h)^2) by ring.
    rewrite curve. ring.
Qed.

(** Note: The excess of the squared developed height over the squared axial height is $(ma)^2$ for $m$ identical strips of inset $a$. *)
Theorem slant_accumulates (m a h : R) :
  m^2*(a^2+h^2)-(m*h)^2=(m*a)^2.
Proof. ring. Qed.

(** Note: If $0\le e\le1$, $1-e\le p\le1$, $z\ge0$, $z^2=1+w^2$ and $w^2\le 2e+e^2$, both $z$ and $pz$ are within $e$ of one. *)
Theorem mesh_ticket (p z w e : R) (err : 0<=e<=1) (base : 1-e<=p<=1)
    (pos : 0<=z) (sq : z^2=1+w^2) (limit : w^2<=2*e+e^2) :
  1<=z /\ z<=1+e /\ 1-e<=p*z /\ p*z<=1+e.
Proof.
  assert (l : 1<=z) by nra. assert (b : z<=1+e) by nra.
  repeat split; nra.
Qed.

(** Note: A squared length of $64+w^2$ is at most $81$ for $0\le w\le10/3$ and exceeds $81$ for $w\ge6$. *)
Theorem two_schedules (w : R) :
  (0<=w<=10/3 -> 64+w^2<=81) /\ (6<=w -> 81<64+w^2).
Proof. split; nra. Qed.

(** Note: For positive counts $n,m$, doubling both halves the ratio $m/n^2$. Doubling the first and multiplying the second by eight then restores that ratio. *)
Theorem alternating_strips (n m : R) (pos : 0<n) (up : 0<m) :
  (2*m)/(2*n)^2=(m/n^2)/2 /\ (16*m)/(4*n)^2=m/n^2.
Proof. split; field; lra. Qed.

(** Note: For $0\le r\le1$ the rescaled clearance $16+r$ lies above every $u^2$ with $0\le3u\le10$ and below every $u^2$ with $u\ge6$. *)
Theorem writing_clearance (r u : R) (scale : 0<=r<=1) :
  (8+r)^2-64=r*(16+r) /\
  (0<=3*u<=10 -> u^2<16+r) /\ (6<=u -> 16+r<u^2).
Proof. split; [ring|]. split; nra. Qed.

Definition dated_match (E : nat -> Prop) (j : nat) :=
  j=1%nat \/ exists k, E k /\ j=(k+2)%nat.

Definition final_match (E : nat -> Prop) (j : nat) :=
  dated_match E j /\ forall i, dated_match E i -> (i<=j)%nat.

(** Note: Give agreement at visit one and at $k+2$ for each event at $k$. One is the last agreement exactly when no event occurs. A unique event at $k$ gives last agreement $k+2$. *)
Theorem last_pulse (E : nat -> Prop) :
  (final_match E 1 <-> ~ exists k, E k) /\
  (forall k, E k -> (forall i, E i -> i=k) -> final_match E (k+2)%nat).
Proof.
  split.
  - split.
    + intros [_ stop] [k h]. specialize (stop (k+2)%nat (or_intror (ex_intro _ k (conj h eq_refl)))). lia.
    + intro no. split; [left; reflexivity|].
      intros i [->|[k [h _]]]; [lia|]. exfalso. apply no. now exists k.
  - intros k h only. split.
    + right. now exists k.
    + intros i [->|[j [g ->]]]; [lia|]. rewrite (only j g). lia.
Qed.
