(** What the distances and the packets certify. *)
From Stdlib Require Import Reals Lra ZArith Lia.
Open Scope R_scope.

(** Note: If $(m+j)b=(m-j)a$, then $(m+j)((2j+1)b-(2j-1)a)=2(m-2j^2)a$. *)
Theorem near_slope (m j a b:R) (recurrence:(m+j)*b=(m-j)*a) :
  (m+j)*((2*j+1)*b-(2*j-1)*a)=2*(m-2*j^2)*a.
Proof. pose proof (f_equal (Rmult (2*j+1)) recurrence). nra. Qed.

(** A packet fixes each of four values in z. After their common factor
    H is removed, the three even Chebyshev modes act on the remaining
    cubic by these three rows, scaled by 4608. *)
Definition near_null (a b c d:R) :=
  192*a+144*b+124*c+108*d=0 /\
  192*a+208*b+184*c+162*d=0 /\
  64*a+32*b+32*c+35*d=0.

(** Note: The three displayed rows vanish together precisely when $61b=-1332a$, $61c=2400a$ and $61d=-1088a$. *)
Theorem near_rank (a b c d:R) :
  near_null a b c d <-> 61*b= -1332*a /\ 61*c=2400*a /\ 61*d= -1088*a.
Proof. unfold near_null. split; intros; repeat split; lra. Qed.

Theorem near_degree (a b c:R) (low:near_null a b c 0) :
  a=0 /\ b=0 /\ c=0 /\ near_null 61 (-1332) 2400 (-1088).
Proof. apply near_rank in low. unfold near_null. repeat split; lra. Qed.

(** The remaining uncertainty in the magnified limit for the two
    specified histories. Add a condition if the estimate must be realized. *)
(** Note: For possible values one and three the least common absolute allowance is one. If the estimate must be one of those two values the least allowance is two. *)
Theorem near_quote (e:R) :
  ((exists z, Rabs (1-z)<=e /\ Rabs (3-z)<=e) <-> 1<=e) /\
  ((exists z, (z=1 \/ z=3) /\ Rabs (1-z)<=e /\ Rabs (3-z)<=e) <-> 2<=e).
Proof.
  split; split.
  - intros [z [a b]]. unfold Rabs in *. repeat destruct Rcase_abs; lra.
  - intro. exists 2. unfold Rabs. repeat destruct Rcase_abs; lra.
  - intros [z [[a|a] [b c]]]; unfold Rabs in *; repeat destruct Rcase_abs; lra.
  - intro. exists 1. unfold Rabs. repeat destruct Rcase_abs; intuition lra.
Qed.

(** On the angular ruler the same crest is index one or index n. *)
(** Note: If $n>0$, $nu=1$ and $n^2s=1$, one interval of length $u$ is $n$ intervals of length $s$. *)
Theorem near_crest (n u step:R) (pos:0<n) (old:n*u=1)
    (fine:n^2*step=1) : u=n*step.
Proof. apply Rmult_eq_reg_l with n; nra. Qed.

(** For n around, n^3 up, let b=n^2 a. Short and long are squared
    paper lengths for n and n^2 strips. The long chord has length h. *)
(** Note: For $n\ge4$, $27\le b\le30$, $nh=8$ and $n^2 S=L=h^2+b^2$, we have $S<81$ and $729\le L\le904$. *)
Theorem near_strip (n b h short long:R) (count:4<=n) (bounds:27<=b<=30)
    (chord:n*h=8) (first:n^2*short=h^2+b^2) (second:long=h^2+b^2) :
  0<h<=2 /\ short<81 /\ 729<=long<=904 /\ long=n^2*short.
Proof.
  assert (0<h) by (apply Rmult_lt_reg_l with n; nra).
  assert (h<=2) by (apply Rmult_le_reg_l with n; nra).
  assert (729<=long<=904) by nra.
  assert (short<81) by (apply Rmult_lt_reg_l with (n^2); nra).
  intuition lra.
Qed.

(** A normalized Runge rise across a gap of width at most one in grid
    units is at most 5/m. The inequality includes the two shortened pieces. *)
(** Note: For $m>0$ and $0\le x\le y\le x+1$, the drop of $1/(1+25t^2)$ between $x/m$ and $y/m$ lies between zero and $5/m$. *)
Theorem near_rise (m x y:R) (hm:0<m) (xy:0<=x<=y) (step:y<=x+1) :
  0 <= 25/m^2*((y^2-x^2)/((1+25*x^2/m^2)*(1+25*y^2/m^2))) <= 5/m.
Proof.
  assert (p:0<m^2) by nra.
  assert (q:0<(m^2+25*x^2)*(m^2+25*y^2)) by
    (apply Rmult_lt_0_compat; nra).
  replace (25/m^2*((y^2-x^2)/((1+25*x^2/m^2)*(1+25*y^2/m^2))))
    with (25*m^2*(y^2-x^2)/((m^2+25*x^2)*(m^2+25*y^2)))
    by (field; repeat split; nra).
  split.
  - unfold Rdiv. apply Rmult_le_pos; [apply Rmult_le_pos; nra|].
    left. now apply Rinv_0_lt_compat.
  - assert (b:5*m*(y^2-x^2)<=m^2+25*x^2+25*y^2).
    { assert (e:5*m*(x+y)<=m^2+25*x^2+25*y^2) by
        (pose proof (Rle_0_sqr (5*x-m/2)); pose proof (Rle_0_sqr (5*y-m/2));
         unfold Rsqr in *; nra).
      assert (y^2-x^2<=x+y) by nra.
      nra. }
    pose proof (Rmult_le_compat_l _ _ _ (Rlt_le _ _ p) b).
    apply Rmult_le_reg_r with ((m^2+25*x^2)*(m^2+25*y^2)); [exact q|].
    apply Rmult_le_reg_r with m; [exact hm|].
    field_simplify; nra.
Qed.

(** Note: If $mx=j$ and $s=1-2x^2$, then $m^2(1-s)=2j^2$. Measuring the folded distance in units of $1/m$ gives $2j^2/m$ for positive $m$. *)
Theorem near_ruler (m j x s:R) (grid:m*x=j) (fold:s=1-2*x^2) :
  m^2*(1-s)=2*j^2 /\ (0<m -> m*(1-s)=2*j^2/m).
Proof. subst j s. split; [ring|intro; field; lra]. Qed.

(** Note: If $z\ge0$, $e>0$, $eB\le1$ and $x\ge-Bz$, then $2z+e(1+x)\ge z+e$. *)
Theorem near_drop (z e B x:R) (start:0<=z) (small:0<e)
    (budget:e*B<=1) (loss: -B*z<=x) :
  z+e<=2*z+e*(1+x).
Proof.
  pose proof (Rmult_le_compat_r _ _ _ start budget).
  pose proof (Rmult_le_compat_l _ _ _ (Rlt_le _ _ small) loss).
  nra.
Qed.

(** Note: For $w=(s+t)d-v$, the new discrepancy $w-t$ equals $(s+t)(d-1)-(v-s)$. *)
Theorem near_local (v w s t d:R) (step:w=(s+t)*d-v) :
  w-t=(s+t)*(d-1)-(v-s).
Proof. rewrite step. ring. Qed.

(** Note: If an alternating remainder lies between zero and the next magnitude $b$, subtracting it from a leading magnitude $a\ge b$ gives a result between zero and $a$. *)
Theorem near_tail (a b x:R) (rest:0<=x<=b) (lead:b<=a) :
  0<=a-x<=a.
Proof. lra. Qed.

(** Note: For integers $0\le k\le d$ and $2L>N+d$, both $2L-k$ and $2L+k$ exceed $N$. *)
Theorem near_mask (N L d k:Z) (inside:(0<=k<=d)%Z) (high:(N+d<2*L)%Z) :
  (N<2*L-k /\ N<2*L+k)%Z.
Proof. lia. Qed.

(** Note: When $h=b-a$, a revision $d$ leaves $a+d$ below $b$ exactly for $d<h$ and puts them level exactly for $d=h$. *)
Theorem near_lead (a b h d:R) (gap:h=b-a) :
  (a+d<b <-> d<h) /\ (a+d=b <-> d=h).
Proof. split; split; lra. Qed.

(** Note: The difference $(m+i)(A-i^2)-(m-i+1)(A-(i-1)^2)$ factors as $(2i-1)(A-i^2-(m-i+1))$. *)
Theorem near_order (m i A:R) :
  (m+i)*(A-i^2)-(m-i+1)*(A-(i-1)^2)=(2*i-1)*(A-i^2-(m-i+1)).
Proof. ring. Qed.

(** Note: If $h,b,c$ bound the magnitudes of $x,y,z$ respectively, the magnitude of $x-y-2z$ is at most $h+b+2c$. *)
Theorem near_reverse (x y z h b c:R) (mass:Rabs x<=h)
    (outer:Rabs y<=b) (rest:Rabs z<=c) :
  Rabs (x-y-2*z)<=h+b+2*c.
Proof. unfold Rabs in *. repeat destruct Rcase_abs; lra. Qed.

(** Note: Two successive changes of at most a twelfth each in the same units cost at most a sixth together. *)
Theorem near_errors (x y z:R) (first:Rabs (x-y)<=1/12)
    (second:Rabs (y-z)<=1/12) : Rabs (x-z)<=1/6.
Proof. unfold Rabs in *. repeat destruct Rcase_abs; lra. Qed.

(** Note: For $j\ge1$ the increase $j^4-(j-1)^4$ is at most $4j^3$. *)
Theorem near_fourth (j:R) (index:1<=j) : j^4-(j-1)^4<=4*j^3.
Proof. nra. Qed.

(** Note: Given $(2j^2-m)^2\le C^2m$ and $m\ge(Cr)^2$ with $m,r>0$, one has $r|2j^2-m|\le m$. *)
Theorem near_clock (m j C r:R) (grid:0<m) (accuracy:0<r)
    (bound:(2*j^2-m)^2<=C^2*m) (late:(C*r)^2<=m) :
  r*Rabs (2*j^2-m)<=m.
Proof.
  pose proof (Rmult_le_compat_l _ _ _ (Rle_0_sqr r) bound) as h.
  unfold Rsqr in h.
  pose proof (Rmult_le_compat_r _ _ _ (Rlt_le _ _ grid) late).
  assert (q:(r*(2*j^2-m))^2<=m^2) by nra.
  unfold Rabs. destruct Rcase_abs; nra.
Qed.

(** Note: At a positive root $2x^2=p-1$, the factor $p-1-2y^2$ equals $2(x-y)(x+y)$ and changes sign there for positive $y$. *)
Theorem near_peak (p x y:R) (pos:0<x) (trial:0<y) (peak:2*x^2=p-1) :
   p-1-2*y^2=2*(x-y)*(x+y) /\
   (y<x -> 0<p-1-2*y^2) /\ (x<y -> p-1-2*y^2<0).
Proof. repeat split; intros; nra. Qed.

(** Note: If $m>0$, $mu=2j^2$ and $12|2j^2-m(p-1)|\le m$, then $12|u-(p-1)|\le1$. *)
Theorem near_scale (m j p u:R) (pos:0<m) (price:m*u=2*j^2)
    (receipt:12*Rabs (2*j^2-m*(p-1))<=m) :
  12*Rabs (u-(p-1))<=1.
Proof. apply Rmult_le_reg_l with m; [exact pos|]. unfold Rabs in *. repeat destruct Rcase_abs; nra. Qed.

(** Note: If the lead over a rival exceeds 2521 millionths of a positive winning magnitude, errors of at most one thousandth of that magnitude in each estimate preserve the order. *)
Theorem near_leads (a b u v:R) (winner:0<a) (lead:2521*a<1000000*(a-b))
    (first:1000*Rabs (a-u)<=a) (second:1000*Rabs (b-v)<=a) :
  v<u.
Proof. unfold Rabs in *. repeat destruct Rcase_abs; lra. Qed.

(** Note: For squared lengths $S=n^2d$ and $L=n^4d$, the longer count gives $L=n^2S$. *)
Theorem near_steps (n d S L:R) (short:S=n^2*d) (long:L=n^4*d) : L=n^2*S.
Proof. rewrite short,long. ring. Qed.

(** Note: With $n\ge8$, $n^2v=4q$ and $|4q-n^2u|\le4$, the error $|v-u|$ is at most a twelfth. *)
Theorem near_round (n q u v:R) (count:8<=n) (place:n^2*v=4*q)
    (nearest:Rabs (4*q-n^2*u)<=4) : Rabs (v-u)<=1/12.
Proof.
  apply Rmult_le_reg_l with (n^2); [nra|].
  unfold Rabs in *. repeat destruct Rcase_abs; nra.
Qed.

(** Note: If $729\le L\le904$ and $16Y=v^2L$, then $5\le6v\le7$ implies $Y<81$ and $17\le6v\le19$ implies $Y>81$. *)
Theorem near_bit (v L Y:R) (bounds:729<=L<=904) (price:16*Y=v^2*L) :
    (5<=6*v<=7 -> Y<81) /\ (17<=6*v<=19 -> 81<Y).
Proof.
  destruct bounds as [lo hi].
  assert (p:0<=v^2) by nra.
  pose proof (Rmult_le_compat_l _ _ _ p lo).
  pose proof (Rmult_le_compat_l _ _ _ p hi).
  split; intros; nra.
Qed.

(** Note: Throughout $729\le L\le904$ one has $18^2L<81\cdot256^2<162^2L$. *)
Theorem near_rehearse (L:R) (bounds:729<=L<=904) :
   18^2*L<81*256^2 /\ 81*256^2<162^2*L.
Proof. split; lra. Qed.
