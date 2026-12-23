(** Repeating the answer with exactly the information left at the desk. *)
From Stdlib Require Import Reals Lra ZArith Lia.
From Dovetail Require Import Replay ReturnGap.

Open Scope Z_scope.

(** Note: If adjacent marks on $0,1,9,2,8,3,7,4,6,5$ sum to one, rows one through five carry the complement of row zero and all the rest carry its mark. *)
Theorem again_path (b:Z->Z) :
  b 0+b 1=1 -> b 1+b 9=1 -> b 9+b 2=1 -> b 2+b 8=1 ->
  b 8+b 3=1 -> b 3+b 7=1 -> b 7+b 4=1 -> b 4+b 6=1 -> b 6+b 5=1 ->
  b 1=1-b 0 /\ b 2=1-b 0 /\ b 3=1-b 0 /\ b 4=1-b 0 /\ b 5=1-b 0 /\
  b 6=b 0 /\ b 7=b 0 /\ b 8=b 0 /\ b 9=b 0.
Proof. intros. repeat split; lia. Qed.

(** Note: For integers $j,k$ and $t=0$ or $1$, equality of $|2j-t|$ and $|2k-t|$ together with agreement on positivity forces $j=k$. *)
Theorem again_side (j k t:Z) (station:t=0 \/ t=1)
    (same:Z.abs (2*j-t)=Z.abs (2*k-t)) (cut:1<=j <-> 1<=k) : j=k.
Proof. lia. Qed.

Open Scope R_scope.

(** Note: With singleton mass $s$ and all other cells of size two, a uniform redraw in the cell has match rate $p=s+(1-s)/2$, so $s=2p-1$. *)
Theorem again_matches (s p:R) (draw:p=s+(1-s)/2) : s=2*p-1.
Proof. lra. Qed.

(** Note: For masses $a,b,c$ on sizes one, two and ten summing to one, set $p=a+b/2+c/10$ and $q=a+b/4+c/100$. Then $9a=20q-12p+1$. *)
Theorem again_twice (a b c p q:R) (total:a+b+c=1)
    (once:p=a+b/2+c/10) (twice:q=a+b/4+c/100) : 9*a=20*q-12*p+1.
Proof. lra. Qed.

(** Note: If $a=6u$ and $b=6(u-v)$, then $2(a-b)=12v$, while $2a=12v$ exactly when $u=v$. *)
Theorem again_outside (u v a b:R) (left:a=6*u) (middle:b=6*(u-v)) :
    2*(a-b)=12*v /\ (2*a=12*v <-> u=v).
Proof. split; [|split]; lra. Qed.

(** Note: At $x=n/(n+1)$ for $n\ge1$, the two closed error intervals about $6u+6v(x^2-1)$ for $v=1,2$ meet exactly when their common radius is at least $3(1-x^2)$. *)
Theorem again_touch (n u e:R) (date:1<=n) :
    (exists z, Rabs (z-gap_center n u 1)<=e /\ Rabs (z-gap_center n u 2)<=e) <->
    3*(1-(n/(n+1))^2)<=e.
Proof. apply gap_threshold, date. Qed.

(** Note: With radius $12/(n+8)$ at $n/(n+1)$ the two readings for a fixed $u$ cannot coincide for $1\le n\le4$. At five with $u=1$ both allow $13/4$. *)
Theorem again_fifth (n u:R) (date:1<=n<=4) :
    (~exists z, gap_allows n u 1 z /\ gap_allows n u 2 z) /\
    (gap_allows 5 1 1 (13/4) /\ gap_allows 5 1 2 (13/4)).
Proof. split; [rewrite gap_schedule by lra; nra|exact gap_fifth]. Qed.

(** Note: From five on the scheduled intervals share their midpoint. Shrinking both radii to $1-x^2$ separates them again at every such visit. *)
Theorem again_repair (n u:R) (date:5<=n) :
    (gap_allows n u 1 (gap_midpoint n u) /\ gap_allows n u 2 (gap_midpoint n u)) /\
    ~ (exists z, Rabs (z-gap_center n u 1)<=1-(n/(n+1))^2 /\
                 Rabs (z-gap_center n u 2)<=1-(n/(n+1))^2).
Proof.
  split; [now apply gap_late_midpoint|].
  rewrite gap_threshold by lra. pose proof (gap_positive n ltac:(lra)). lra.
Qed.

(** Note: If equal records stay equal, recovery for every history on day $d$ and a pair with equal records but unequal targets the next day certify all days through $d$ and rule out every later day. *)
Theorem again_last {H O A:Type} (read:nat->H->O) (target:H->A) (d:nat) (a b:H) :
    replay_coarsens read -> replay_good read target d ->
    read (S d) a=read (S d) b -> target a<>target b ->
    (forall t, (t<=d)%nat -> replay_good read target t) /\
    (forall t, (d<t)%nat -> read t a=read t b /\ ~replay_good read target t).
Proof. apply replay_last. Qed.

Definition again_day (a b c d:bool) : nat :=
  if a then 39%nat else if b then 40%nat else if c then 41%nat
  else if d then 42%nat else 43%nat.

(** Note: In the first-receipt rule for 40 through 43, last day 41 is equivalent to 40 and 41 absent and 42 present, whatever happened at 43. *)
Theorem again_receipts (a b c d:bool) :
    again_day a b c d=41%nat <-> a=false /\ b=false /\ c=true.
Proof. destruct a,b,c,d; simpl; intuition discriminate. Qed.

(** Note: Checking a single output colour on both endings gives $2u+v=1$ and $u+2v=1$. These force $3u=3v=1$. *)
Theorem again_blind (u v:R) (off:2*u+v=1) (on:u+2*v=1) :
    3*u=1 /\ 3*v=1.
Proof. split; lra. Qed.

(** Note: If two nonnegative rows $(a,b,c)$ and $(x,y,z)$ have corresponding entries summing to $2/3$, then $2a+b+y+2z\le10/3$, with equality exactly at $x=c=0$. *)
Theorem again_pooled (a b c x y z:R) (unused:0<=x /\ 0<=c)
    (w:3*(a+x)=2) (g:3*(b+y)=2) (k:3*(c+z)=2) :
    3*(2*a+b+y+2*z)<=10 /\ (3*(2*a+b+y+2*z)=10 <-> x=0 /\ c=0).
Proof. intuition lra. Qed.

(** Note: For $729\le L\le904$ the square price $81\cdot256^2$ lies strictly between $76^2 L$ and $88^2 L$. *)
Theorem again_pins (L:R) (bounds:729<=L<=904) :
    76^2*L<81*256^2 /\ 81*256^2<88^2*L.
Proof. split; lra. Qed.

Open Scope Z_scope.
Definition again_range (t j:Z) := Z.abs ((88-12*j)-(88-6*t)).

(** Note: The unsigned strip count from station $88-6t$ to pin $88-12j$ is $6|2j-t|$. Equal counts mean $j=k$ or $j+k=t$. *)
Theorem again_station (t j k:Z) :
    again_range t j=6*Z.abs (2*j-t) /\
    (again_range t j=again_range t k <-> j=k \/ j+k=t).
Proof. unfold again_range. lia. Qed.

Definition again_label (j:Z) (v:R) :=
    (j<=0 /\ v=1%R) \/ (1<=j /\ v=2%R).

(** Note: At either station, an equal count and a shared allowed probe reading with the same outside value on days one through four force the same pin. *)
Theorem again_pin_early (t j k:Z) (n u v w z:R)
    (station:t=0 \/ t=1) (same:again_range t j=again_range t k)
    (a:again_label j v) (b:again_label k w)
    (date:(1<=n<=4)%R) (c:gap_allows n u v z) (d:gap_allows n u w z) : j=k.
Proof.
  unfold again_label in *.
  assert (v=w) by (eapply gap_early; [exact date|tauto|tauto|exact c|exact d]).
  apply (again_side j k t station).
  - rewrite (proj1 (again_station t j k)), (proj1 (again_station t k j)) in same. lia.
  - destruct a as [[? e]|[? e]], b as [[? f]|[? f]]; try lia;
      exfalso; lra.
Qed.

(** Note: On every day from five onward the pins indexed by $1$ and $t-1$ are distinct, have equal counts at station $88-6t$ for $t=0,1$, and allow the same midpoint despite opposite labels. *)
Theorem again_pin_late (t:Z) (n u:R) (station:t=0 \/ t=1) (date:(5<=n)%R) :
    1<>t-1 /\ again_range t 1=again_range t (t-1) /\
    again_label 1 2%R /\ again_label (t-1) 1%R /\
    gap_allows n u 1 (gap_midpoint n u) /\ gap_allows n u 2 (gap_midpoint n u).
Proof.
  unfold again_label, again_range.
  pose proof (gap_late_midpoint n u date). intuition (try lia; assumption).
Qed.
