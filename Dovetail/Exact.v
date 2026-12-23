(** Exact decisions from the observations specified in each footnote. *)
From Stdlib Require Import Reals Lra ZArith Lia.
From Dovetail Require Import Tallies.

Open Scope Z_scope.

(** Note: With balances $a,b,c$ on B, the shortfall from $3l$ is exactly 404262504570 in the stated units. *)
Theorem exact_nine (a b c l:Z)
  (h : a=73123755503 /\ b=55788433282 /\ c=6396526521 /\ l=224959978394) :
  3*l-2*(a+b+c)=404262504570.
Proof. lia. Qed.

Open Scope R_scope.

(** Note: Opposite matrix errors of size at most $d$ cost at most $d(x^2+y^2)$ on coordinates $x,y$. *)
Theorem exact_pair (d e x y:R)
  (h : -d<=e /\ e<=d) :
  -d*(x^2+y^2)<=2*e*x*y.
Proof. destruct h. pose proof (Rle_0_sqr (x+y)). pose proof (Rle_0_sqr (x-y)). unfold Rsqr in *. assert (a:0 <= (d+e)*(x+y)^2) by (apply Rmult_le_pos; nra).   assert (b:0 <= (d-e)*(x-y)^2) by (apply Rmult_le_pos; nra). nra. Qed.

(** Note: Readings at most $8/7$ and at least $2$ can share a report of error at most $e$ only if $7e\ge3$. *)
Theorem exact_gap (u v x e:R)
  (h : 7*u<=8 /\ 2<=v /\ x-u<=e /\ v-x<=e) :
  3<=7*e.
Proof. lra. Qed.

Open Scope Z_scope.

(** Note: For $a$ changes up and $b$ down the two excesses of ones recover the error count as $2t-3s$. *)
Theorem exact_errors (a b s t:Z)
  (h : s=b-a /\ t=2*b-a) :
  a+b=2*t-3*s.
Proof. lia. Qed.

Open Scope R_scope.

(** Note: Two unit arrows and the unit translation give the three cosine terms by expanding a squared distance. *)
Theorem exact_arrows (x y u v:R)
  (h : x^2+y^2=1 /\ u^2+v^2=1) :
  (1-x+u)^2+(v-y)^2=3-2*x+2*u-2*(x*u+y*v).
Proof. nra. Qed.

(** Note: A lower mass and a nonnegative debit per unit bounded by the Taylor estimate cannot overcharge the true pair. *)
Theorem exact_debit (v s d K l p w y:R)
  (h : 0<=l /\ l<=p /\ 0<=w /\ 2*w<=2*v-2*d*s-d^2*K /\ 2*v-2*d*s-d^2*K<=2*y) :
  l*w<=p*y.
Proof. nra. Qed.

Open Scope Z_scope.

(** Note: On a trial with labels $x,y$, the two changes in weighted totals recover the squared error. *)
Theorem exact_books (x y:Z) :
  y^2-x^2-2*x*(y-x)=(x-y)^2.
Proof. ring. Qed.

Open Scope R_scope.

(** Note: If each of $r$ pieces costs at most $3/m$ and the cell allowance is $4T/m$, the stated bound on $r$ gives the time budget. *)
Theorem exact_ray (m E T r z:R)
  (h : r<=3+z*T /\ m*E<=3*r+4*T) :
  m*E<=9+(4+3*z)*T.
Proof. lra. Qed.

(** Note: If the three integrals sum to $V$ with $3M\le2V$, rounding $M$ down and $V$ up preserves this test. *)
Theorem exact_desk (M V l b:R)
  (h : l<=M /\ V<=b /\ 3*M<=2*V) :
  3*l<=2*b.
Proof. lra. Qed.

Open Scope Z_scope.

(** Note: A positive integral index with $3\cdot45^2 I^2<64\cdot619$ is one or two. *)
Theorem exact_index (I:Z)
  (h : 1<=I /\ 3*45^2*I^2<64*619) :
  I=1 \/ I=2.
Proof. nia. Qed.

Open Scope R_scope.

(** Note: If $0<x<d\le b$, the reversed recurrence gives $0<d-x<b$. *)
Theorem exact_turn (x d b:R)
  (h : 0<x /\ x<d /\ d<=b) :
  0<d-x /\ d-x<b.
Proof. lra. Qed.

(** Note: A strict upper estimate on the first charge suffices even if it equals the lower estimate on the second. *)
Theorem exact_strict (x b c y:R)
  (h : x<b /\ b<=c /\ c<=y) :
  x<y.
Proof. lra. Qed.

(** Note: For nonnegative $r,e,m$, $256e^2\le6561m$ and $26r^2\le m$ give $re\le m$. *)
Theorem exact_clock (m e r:R)
  (h : 0<=m /\ 0<=e /\ 0<=r /\ 256*e^2<=6561*m /\ 26*r^2<=m) :
  r*e<=m.
Proof. assert (h1 : 0 <= (6561*m-256*e^2)*r^2) by (apply Rmult_le_pos; nra).
  assert (h2 : 0 <= (m-26*r^2)*m) by (apply Rmult_le_pos; nra). nra. Qed.

(** Note: Matching a colour count for two distinct grey fractions by the same two entries forces both entries to be one third. *)
Theorem exact_mixture (p q u v:R)
  (h : p<>q /\ (1+p)*u+(2-p)*v=1 /\ (1+q)*u+(2-q)*v=1) :
  3*u=1 /\ 3*v=1.
Proof. destruct h as [u1 [u2 u3]]. exact (tally_two_mixtures p q u v u1 u2 u3). Qed.

(** Note: If $r^2=D$, multiplying the pair $(a,b)$ by $1-r$ gives $(a-bD,b-a)$. *)
Theorem exact_root (a b r D:R)
  (h : r^2=D) :
  (1-r)*(a+b*r)=(a-b*D)+(b-a)*r.
Proof. subst D. ring. Qed.

(** Note: A paper strip count at most 74 is within reach and one at least 128 is beyond it throughout $729\le L\le904$. *)
Theorem exact_pins (L:R)
  (h : 729<=L /\ L<=904) :
  74^2*L<81*256^2 /\ 81*256^2<128^2*L.
Proof. lra. Qed.

Open Scope Z_scope.

(** Note: Equal unsigned distances and the same side of the station recover the same signed position. *)
Theorem exact_side (x y:Z)
  (h : x^2=y^2 /\ ((x<=0 /\ y<=0) \/ (0<=x /\ 0<=y))) :
  x=y.
Proof. nia. Qed.

Open Scope R_scope.

(** Note: If $d$ is the positive diagonal with $8d^2=1$ and $x\le d$ or $x\le1/4$, the wet fraction is at least $1-2d$. *)
Theorem exact_diagonal (d x:R)
  (h : 0<d /\ 8*d^2=1 /\ (x<=d \/ 4*x<=1)) :
  1-2*d<=1-2*x.
Proof. nra. Qed.
