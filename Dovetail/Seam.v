(** A rotating strip. The indices start at zero, the observation
    numbers at one. A true flag requires a strict passage at the left
    edge. The right edge is excluded in both experiments. *)
From Stdlib Require Import Reals Lra ZArith Lia.
Open Scope Z_scope.

Definition seam_spec (a b p r:Z) (z e d:R) :=
  0<a /\ 0<b /\ a*r-b*p=1 /\
  e=(IZR a*z-IZR p)%R /\ d=(IZR r-IZR b*z)%R /\ (0<d<e /\ e<1)%R.

Definition seam_edge (strict:bool) (e y:R) :=
  ((if strict then -e<y else -e<=y) /\ y<0)%R.

Definition seam_hit (strict:bool) (z e x:R) (j:Z) :=
  exists l:Z, seam_edge strict e (x+IZR j*z-IZR l).

Definition seam_by (strict:bool) (z e x:R) (n:Z) :=
  exists j, 0<=j<n /\ seam_hit strict z e x j.

Definition seam_first (strict:bool) (z e x:R) (n:Z) :=
  seam_by strict z e x n /\ ~seam_by strict z e x (n-1).

Definition seam_exception (a b:Z) (z x:R) (i:Z) :=
  a<=i<a+b /\ exists l:Z, (x+IZR i*z=IZR l)%R.

Lemma seam_weaken z e x n :
  seam_by true z e x n -> seam_by false z e x n.
Proof.
  intros [j [date [l edge]]]. exists j. split; [assumption|].
  exists l. unfold seam_edge in *. simpl in *. intuition lra.
Qed.

Lemma seam_later s z e x n m :
  n<=m -> seam_by s z e x n -> seam_by s z e x m.
Proof. intros le [j [date hit]]. exists j. split; [lia|assumption]. Qed.

Lemma seam_unique s z e x n m :
  seam_first s z e x n -> seam_first s z e x m -> n=m.
Proof.
  intros [an bn] [am bm].
  destruct (Z_lt_ge_dec n m); [exfalso; apply bm; eapply seam_later; [|exact an]; lia|].
  destruct (Z_lt_ge_dec m n); [exfalso; apply bn; eapply seam_later; [|exact am]; lia|lia].
Qed.

(** The two neighbouring fractions give an integral change of basis. *)
(** Note: If $ar-bp=1$, every integral pair $(h,l)$ is $u(a,p)+v(b,r)$ for integers $u,v$. *)
Theorem seam_basis (a b p r h l:Z) (det:a*r-b*p=1) :
  exists u v, h=a*u+b*v /\ l=p*u+r*v.
Proof.
  exists (r*h-b*l), (a*l-p*h).
  split; [replace (a*_+b*_) with ((a*r-b*p)*h) by ring |
          replace (p*_+r*_) with ((a*r-b*p)*l) by ring]; rewrite det; ring.
Qed.

(** Note: For $ar-bp=1$, positive denominators and $0<d=r-bz<e=az-p<1$, the only integer pairs with $-a-b<h<b$ and $-e\le hz-l<d$ are $(-a,-p)$ and $(0,0)$. *)
Theorem seam_lattice (a b p r h l:Z) (z e d:R)
    (spec:seam_spec a b p r z e d)
    (window: -(a+b)<h<b)
    (strip:(-e<=IZR h*z-IZR l<d)%R) :
  (h= -a /\ l= -p) \/ (h=0 /\ l=0).
Proof.
  destruct spec as [pa [pb [det [edef [ddef [[pd de] small]]]]]].
  destruct (seam_basis a b p r h l det) as [u [v [hu lu]]].
  assert (price:(-e<=IZR u*e-IZR v*d<d)%R).
  { rewrite hu,lu in strip. rewrite !plus_IZR, !mult_IZR in strip.
    subst e d. nra. }
  destruct (Z_lt_ge_dec u 0) as [neg|pos].
  - assert (nu:(IZR u<= -1)%R) by (apply (IZR_le u (-1)); lia).
    assert (nv:(0<=IZR v)%R) by (apply (IZR_le 0 v); nia).
    assert (eq:(IZR u= -1 /\ IZR v=0)%R) by (split; nra).
    assert (u= -1) by (apply eq_IZR; tauto).
    assert (v=0) by (apply eq_IZR; tauto).
    left. split; nia.
  - assert (nu:(0<=IZR u)%R) by (apply (IZR_le 0 u); lia).
    assert (nv:(IZR v<=0)%R) by (apply (IZR_le v 0); nia).
    assert (v=0).
    { destruct (Z_lt_ge_dec v 0).
      - assert ((IZR v<= -1)%R) by (apply (IZR_le v (-1)); lia). nra.
      - nia. }
    subst v. simpl in price.
    assert (u=0).
    { destruct (Z_lt_ge_dec 0 u).
      - assert ((1<=IZR u)%R) by (apply (IZR_le 1 u); lia). nra.
      - lia. }
    right. split; nia.
Qed.

Lemma seam_min (f:Z->R) (n:Z) (pos:0<n) :
  exists i, 0<=i<n /\ forall j, 0<=j<n -> (f i<=f j)%R.
Proof.
  refine (Z.le_ind (fun m=>exists i, 0<=i<m /\ forall j, 0<=j<m -> (f i<=f j)%R)
     _ 1 _ _ n ltac:(lia)).
  - exists 0. split; [lia|]. intros j h. assert (j=0) by lia. subst. lra.
  - intros m hm [i [bound best]].
      destruct (Rle_dec (f i) (f m)).
      * exists i. split; [lia|]. intros j ind.
        destruct (Z.eq_dec j m); [now subst|apply best; lia].
      * exists m. split; [lia|]. intros j ind.
        destruct (Z.eq_dec j m); [subst; lra|].
        specialize (best j ltac:(lia)). lra.

Qed.

Lemma seam_floor (y:R) (l:Z) (pos:(0<=y-IZR l)%R) :
    (frac_part y<=y-IZR l)%R.
Proof.
  pose proof (base_fp y). unfold frac_part in *.
  destruct (Z_lt_ge_dec (Int_part y) l).
  - pose proof (IZR_le (Int_part y+1) l ltac:(lia)). rewrite plus_IZR in H0. lra.
  - pose proof (IZR_le l (Int_part y) ltac:(lia)). lra.
Qed.

Lemma seam_below (y v g:R) (l:Z) (pos:(0<g<1)%R)
    (best:(frac_part v<=frac_part y)%R)
    (shift:(y-IZR l=frac_part v-g)%R) : (frac_part v<g)%R.
Proof.
  destruct (Rlt_dec (frac_part v) g); [assumption|].
  pose proof (seam_floor y l ltac:(lra)). lra.
Qed.

(** Take the least phase among the first a+b. It has a predecessor
    d or e behind it. Only an exact zero after step a can escape. *)
(** Note: For the stated neighbours, if no strict hit occurs in the first $a+b$ observations, the start is $-iz$ modulo one for some $a\le i<a+b$. *)
Theorem seam_cover (a b p r:Z) (z e d x:R)
    (spec:seam_spec a b p r z e d) :
  seam_by true z e x (a+b) \/ exists i, seam_exception a b z x i.
Proof.
  destruct spec as [pa [pb [det [ed [dd [[pd de] small]]]]]].
  destruct (seam_min (fun i=>(frac_part (x+IZR i*z))) (a+b) ltac:(lia))
    as [i [hi best]].
  set (y:=(x+IZR i*z)%R) in *.
  pose proof (base_fp y) as hy.
  destruct (Z_lt_ge_dec i a).
  - assert (idx:0<=i+b<a+b) by lia.
    assert (move:(x+IZR (i+b)*z-IZR (Int_part y+r)=frac_part y-d)%R).
    { rewrite !plus_IZR. unfold frac_part, y. nra. }
    pose proof (seam_below _ y d (Int_part y+r) ltac:(split; lra) (best _ idx) move).
    left. exists (i+b). split; [lia|]. exists (Int_part y+r). unfold seam_edge. simpl. lra.
  - assert (idx:0<=i-a<a+b) by lia.
    assert (move:(x+IZR (i-a)*z-IZR (Int_part y-p)=frac_part y-e)%R).
    { rewrite !minus_IZR. unfold frac_part, y. nra. }
    pose proof (seam_below _ y e (Int_part y-p) ltac:(split; lra) (best _ idx) move).
    destruct (Req_dec (frac_part y) 0) as [zero|nz].
    + right. exists i. split; [lia|]. exists (Int_part y). unfold frac_part in zero. change (y=IZR (Int_part y))%R. lra.
    + left. exists (i-a). split; [lia|]. exists (Int_part y-p). unfold seam_edge. simpl. lra.
Qed.

(** Note: At a start $-iz$ modulo one with $a\le i<a+b$, the first inclusive and strict hits are observations $i-a+1$ and $i+b+1$ respectively. *)
Theorem seam_two_dates (a b p r i:Z) (z e d x:R)
    (spec:seam_spec a b p r z e d) (at0:seam_exception a b z x i) :
  seam_first false z e x (i-a+1) /\ seam_first true z e x (i+b+1).
Proof.
  destruct at0 as [idx [l zero]].
  pose proof spec as [pa [pb [det [ed [dd [[pd de] small]]]]]].
  assert (only:forall j m:Z, 0<=j<i+b -> seam_edge false e (x+IZR j*z-IZR m) ->
       j=i-a /\ (x+IZR j*z-IZR m= -e)%R).
  { intros j m hj edge. unfold seam_edge in edge. simpl in edge.
    assert (eq:(IZR (j-i)*z-IZR (m-l)=x+IZR j*z-IZR m)%R).
    { rewrite !minus_IZR. nra. }
    destruct (seam_lattice a b p r (j-i) (m-l) z e d spec ltac:(lia) ltac:(lra))
      as [[u v]|[u v]]; rewrite u,v in eq.
    - rewrite !opp_IZR in eq. split; [lia|nra].
    - simpl in eq. lra. }
  split; split.
  - exists (i-a). split; [lia|]. exists (l-p). unfold seam_edge.
    rewrite !minus_IZR. simpl. split; nra.
  - intros [j [hj [m edge]]]. specialize (only j m ltac:(lia) edge). lia.
  - exists (i+b). split; [lia|]. exists (l+r). unfold seam_edge.
    rewrite !plus_IZR. simpl. split; nra.
  - intros [j [hj [m edge]]].
    specialize (only j m ltac:(lia)). unfold seam_edge in *. simpl in *. intuition lra.
Qed.

(** A positive displacement to the left of the last exceptional start
    gives a last first contact even with the left edge included. *)
(** Note: Under the same hypotheses, the start $-(a+b-1)z-d/2$ first meets the left-closed strip on observation $a+b$. *)
Theorem seam_sharp (a b p r:Z) (z e d:R) (spec:seam_spec a b p r z e d) :
  seam_first false z e (-IZR (a+b-1)*z-d/2) (a+b).
Proof.
  pose proof spec as [pa [pb [det [ed [dd [[pd de] small]]]]]].
  split.
  - exists (a+b-1). split; [lia|]. exists 0. unfold seam_edge. simpl. split; nra.
  - intros [j [hj [m edge]]]. unfold seam_edge in edge. simpl in edge.
    destruct (seam_lattice a b p r (j-(a+b-1)) m z e d spec ltac:(lia)
      ltac:(rewrite minus_IZR; nra)) as [[u v]|[u v]]; [|lia].
    assert (q:(IZR j-IZR (a+b-1)= -IZR a)%R).
    { rewrite <-minus_IZR, u, opp_IZR. reflexivity. }
    rewrite v,opp_IZR in edge. nra.
Qed.

(** Note: Under the stated hypotheses every start is caught within $n$ observations precisely for $n\ge a+b$ with the left end included and $n\ge a+2b$ with it excluded. *)
Theorem seam_deadlines (a b p r n:Z) (z e d:R) (spec:seam_spec a b p r z e d) :
  ((forall x, seam_by false z e x n) <-> a+b<=n) /\
  ((forall x, seam_by true z e x n) <-> a+2*b<=n).
Proof.
  pose proof spec as [pa [pb rest]].
  split; split.
  - intro all. destruct (Z_le_gt_dec (a+b) n); [lia|].
    exfalso. apply (proj2 (seam_sharp _ _ _ _ _ _ _ spec)).
    eapply seam_later; [|apply all]. lia.
  - intros date x. destruct (seam_cover a b p r z e d x spec) as [yes|[i at0]].
    + apply seam_weaken. eapply seam_later; [|exact yes]. lia.
    + pose proof (seam_two_dates _ _ _ _ _ _ _ _ _ spec at0) as [[yes _] _].
      destruct at0. eapply seam_later; [|exact yes]. lia.
  - intro all. destruct (Z_le_gt_dec (a+2*b) n); [lia|].
    assert (at0:seam_exception a b z (-IZR (a+b-1)*z) (a+b-1)).
    { split; [lia|]. exists 0. simpl. ring. }
    destruct (seam_two_dates _ _ _ _ _ _ _ _ _ spec at0) as [_ [_ no]].
    exfalso. apply no. eapply seam_later; [|apply all]. lia.
  - intros date x. destruct (seam_cover a b p r z e d x spec) as [yes|[i at0]].
    + eapply seam_later; [|exact yes]. lia.
    + pose proof (seam_two_dates _ _ _ _ _ _ _ _ _ spec at0) as [_ [yes _]].
      destruct at0. eapply seam_later; [|exact yes]. lia.
Qed.

(** Characterize the difference between the two reports at any
    horizon, including dates before the first universal guarantee. *)
(** Note: Under these strip hypotheses, through $n$ observations the two verdicts differ exactly at starts $-iz$ modulo one with $a\le i<a+b$ and $i-a<n\le i+b$. *)
Theorem seam_difference (a b p r n:Z) (z e d x:R)
    (spec:seam_spec a b p r z e d) :
    (seam_by false z e x n /\ ~seam_by true z e x n) <->
    exists i, seam_exception a b z x i /\ i-a<n<=i+b.
Proof.
  pose proof spec as [pa [pb [det [ed [dd [[pd de] small]]]]]].
  split.
  - intros [[j [hj [l hit]]] no].
    assert (edge:(x+IZR j*z-IZR l= -e)%R).
    { unfold seam_edge in hit. simpl in hit.
      destruct (Req_dec (x+IZR j*z-IZR l) (-e)); [assumption|].
      exfalso. apply no. exists j. split; [lia|].
      exists l. unfold seam_edge. simpl. intuition lra. }
    assert (j<b).
    { destruct (Z_lt_ge_dec j b); [lia|]. exfalso. apply no.
      exists (j-b). split; [lia|]. exists (l-r).
      unfold seam_edge. rewrite !minus_IZR. simpl. split; nra. }
    assert (at0:seam_exception a b z x (j+a)).
    { split; [lia|]. exists (l+p). rewrite !plus_IZR. nra. }
    exists (j+a). split; [assumption|]. split; [lia|].
    destruct (seam_two_dates _ _ _ _ _ _ _ _ _ spec at0) as [_ [yes _]].
    destruct (Z_lt_ge_dec (j+a+b) n); [|lia]. exfalso. apply no.
    eapply seam_later; [|exact yes]. lia.
  - intros [i [at0 limits]].
    destruct (seam_two_dates _ _ _ _ _ _ _ _ _ spec at0) as [[yes _] [_ no]].
    split; [|intro late; apply no]; eapply seam_later; [|exact yes| |exact late]; lia.
Qed.

Theorem seam_distinct (a b p r i j:Z) (z e d x:R)
    (spec:seam_spec a b p r z e d) (a0:seam_exception a b z x i)
    (b0:seam_exception a b z x j) : i=j.
Proof.
  pose proof (proj1 (seam_two_dates _ _ _ _ _ _ _ _ _ spec a0)) as m.
  pose proof (proj1 (seam_two_dates _ _ _ _ _ _ _ _ _ spec b0)) as n.
  pose proof (seam_unique _ _ _ _ _ _ m n). lia.
Qed.

Definition seam_aperiodic (z:R) :=
  forall n l:Z, 0<n -> (IZR n*z<>IZR l)%R.

(** Note: For an irrational step and the stated strip, the two tests agree at every visit from every positive forward multiple of the step. *)
Theorem seam_forward (a b p r k j:Z) (z e d:R)
    (spec:seam_spec a b p r z e d) (free:seam_aperiodic z) (start:0<k)
    (time:0<=j) :
    seam_hit false z e (IZR k*z) j <-> seam_hit true z e (IZR k*z) j.
Proof.
  destruct spec as [pa [pb [det [ed rest]]]].
  split; intros [l hit]; exists l; unfold seam_edge in *; simpl in *.
  - pose proof (free (k+j+a) (l+p) ltac:(lia)) as sep.
    rewrite !plus_IZR in sep. split; nra.
  - intuition lra.
Qed.

Open Scope R_scope.

Lemma seam_read (s:bool) (y e:R) (width:0<e<1) :
  (exists l:Z, seam_edge s e (y-IZR l)) <->
  (if s then 1-e<frac_part y else 1-e<=frac_part y).
Proof.
  pose proof (base_fp y). unfold frac_part in *. unfold seam_edge.
  split.
  - intros [l h].
    assert (eq:l=(Int_part y+1)%Z).
    { destruct (Z_lt_ge_dec (Int_part y) l).
      - destruct (Z_lt_ge_dec (Int_part y+1) l); [|lia].
        pose proof (IZR_le (Int_part y+2) l ltac:(lia)).
        rewrite plus_IZR in H0. destruct s; simpl in *; lra.
      - pose proof (IZR_le l (Int_part y) ltac:(lia)). lra. }
    rewrite eq,plus_IZR in h. destruct s; simpl in *; lra.
  - intro h. exists (Int_part y+1)%Z. rewrite plus_IZR. destruct s; simpl in *; split; lra.
Qed.

Definition seam_pin (z e x:R) (j:Z) := 10-e-frac_part (x+IZR j*z).

(** Note: For $0<e<1$, the two strip tests at observation $j+1$ agree with testing the paper distance $10-e-\{x+jz\}$ against nine with the corresponding inequalities. *)
Theorem seam_string (z e x:R) (j:Z) (s:bool) (width:0<e<1) :
  seam_hit s z e x j <-> (if s then seam_pin z e x j<9 else seam_pin z e x j<=9).
Proof.
  unfold seam_hit, seam_pin. rewrite seam_read by assumption.
  destruct s; split; lra.
Qed.

(** Use just the order and power laws of a logarithm. The concrete
    Stdlib instantiation lives in clients/SeamLog.v. *)
Definition seam_log (f:R->R) :=
  f 1=0 /\ (forall x y, 0<x -> x<y -> f x<f y) /\
  (forall x, 0<x -> forall n:nat, f (x^n)=INR n*f x).

Section Halvings.
Variable log_scale : R -> R.
Hypothesis laws : seam_log log_scale.

Lemma seam_log_inv x y (a:0<x) (b:0<y) (eq:log_scale x=log_scale y) : x=y.
Proof.
  destruct laws as [_ [inc _]].
  destruct (Rtotal_order x y) as [lt|[same|gt]]; [|assumption|].
  - pose proof (inc x y a lt). lra.
  - pose proof (inc y x b gt). lra.
Qed.

(** The normalized step of the halving reports, in one return turn. *)
Definition seam_pitch := 2-log_scale 2/(log_scale 3-log_scale 2).

Lemma seam_logs : 0<log_scale 2<log_scale 3.
Proof.
  pose proof ((proj1 (proj2 laws)) 1 2 ltac:(lra) ltac:(lra)).
  rewrite (proj1 laws) in H. split; [assumption|apply (proj1 (proj2 laws)); lra].
Qed.

Lemma seam_unit : (2-seam_pitch)*(log_scale 3-log_scale 2)=log_scale 2.
Proof. unfold seam_pitch. field. pose proof seam_logs. lra. Qed.

Lemma seam_log_power (a n:Z) (pa:(0<a)%Z) (pn:(0<n)%Z) :
  log_scale (IZR (a^n))=IZR n*log_scale (IZR a).
Proof.
  pose proof ((proj2 (proj2 laws)) (IZR a) (IZR_lt 0 a pa) (Z.to_nat n)) as price.
  rewrite pow_IZR, INR_IZR_INZ, Z2Nat.id in price by lia. exact price.
Qed.

Lemma seam_log_order (a n b m:Z) (pa:(0<a)%Z) (pn:(0<n)%Z)
    (pb:(0<b)%Z) (pm:(0<m)%Z) (order:(a^n<b^m)%Z) :
  IZR n*log_scale (IZR a)<IZR m*log_scale (IZR b).
Proof.
  rewrite <-seam_log_power by lia. rewrite <-seam_log_power by lia.
  apply (proj1 (proj2 laws)); [apply (IZR_lt 0), Z.pow_pos_nonneg; lia|now apply IZR_lt].
Qed.

Theorem seam_bracket : 9/31<seam_pitch<7/24.
Proof.
  pose proof (seam_log_order 2 84 3 53 ltac:(lia) ltac:(lia) ltac:(lia)
    ltac:(lia) ltac:(vm_compute; reflexivity)) as lo.
  pose proof (seam_log_order 3 41 2 65 ltac:(lia) ltac:(lia) ltac:(lia)
    ltac:(lia) ltac:(vm_compute; reflexivity)) as hi.
  pose proof seam_logs. pose proof seam_unit.
  split; apply Rmult_lt_reg_r with (log_scale 3-log_scale 2); lra || nra.
Qed.

Theorem seam_no_wrap : seam_aperiodic seam_pitch.
Proof.
  intros n l pos eq.
  set (m:=(2*n-l)%Z).
  assert (rate:IZR m=IZR n*(2-seam_pitch)).
  { unfold m. rewrite minus_IZR,mult_IZR. nra. }
  assert (pm:(0<m)%Z).
  { apply lt_IZR. rewrite rate. apply Rmult_lt_0_compat.
    - exact (IZR_lt 0 n pos).
    - pose proof seam_bracket. lra. }
  assert (same:IZR (3^m)=IZR (2^(n+m))).
  { apply seam_log_inv.
    - apply (IZR_lt 0), Z.pow_pos_nonneg; lia.
    - apply (IZR_lt 0), Z.pow_pos_nonneg; lia.
    - rewrite !seam_log_power by lia. rewrite plus_IZR, rate.
      pose proof (f_equal (Rmult (IZR n)) seam_unit). nra. }
  pose proof (f_equal Z.odd (eq_IZR _ _ same)) as parity.
  rewrite !Z.odd_pow in parity by lia. discriminate.
Qed.

(** Note: For $z=2-\log 2/(\log 3-\log 2)$ the pairs $(7,2),(24,7)$ have determinant one in the stated order and $0<7-24z<7z-2<1$. *)
Theorem seam_clock :
  seam_spec 7 24 2 7 seam_pitch (7*seam_pitch-2) (7-24*seam_pitch).
Proof.
  pose proof seam_bracket. unfold seam_spec. repeat split; try lia; lra.
Qed.

(** Note: If a count $t$ satisfies $qw\le v+t$, the strict budget $v<qw$ forces a positive count. *)
Theorem seam_cost (q w v t:R) (price:q*w<=v+t) (paid:v<q*w) : 0<t.
Proof. lra. Qed.

(** Note: A nonnegative missed length equal to the larger of zero and $g-e$ vanishes exactly for $g\le e$. *)
Theorem seam_width (g e y:R) (miss:0<=y /\ g-e<=y) (tight:y=0 \/ y=g-e) :
    (y=0 <-> g<=e) /\ (0<y <-> e<g).
Proof. intuition lra. Qed.

(** Each entry records a cell width and whether it was reached. *)
Fixpoint seam_missed (cells:list (R*bool)) :=
  match cells with
  | nil => 0
  | cons (w,b) rest => (if b then 0 else w)+seam_missed rest
  end.

(** Note: For a finite list of cells of widths at least $h>0$, total missed width strictly below $h$ rules out every missed cell. *)
Theorem seam_finite (h:R) (cells:list (R*bool)) (pos:0<h)
    (bound:forall w b, List.In (w,b) cells -> h<=w)
    (small:seam_missed cells<h) :
    forall w, List.In (w,false) cells -> False.
Proof.
  assert (lower:forall l:list (R*bool),
      (forall w b, List.In (w,b) l -> h<=w) -> 0<=seam_missed l).
  { induction l as [|[u b] l ih]; simpl; intro all; [lra|].
    specialize (ih ltac:(intros w c i; apply (all _ c); auto)).
    pose proof (all u b (or_introl eq_refl)). destruct b; lra. }
  induction cells as [|[u b] l ih]; simpl in *; intros w found; [contradiction|].
  assert (rest:forall v c, List.In (v,c) l -> h<=v)
    by (intros; apply (bound _ c); auto).
  pose proof (lower l rest). pose proof (bound u b (or_introl eq_refl)).
  destruct found as [eq|inside].
  - inversion eq; subst. simpl in *. lra.
  - apply (ih rest ltac:(destruct b; lra) w inside).
Qed.

(** Note: If the radial and vertical displacements lie between zero and $30/256$, $96/512$ respectively, their squared lengths sum to less than one. *)
Theorem seam_fold (a h:R) (side:0<=a<=30/256) (height:0<=h<=96/512) :
    a^2+h^2<1.
Proof. nra. Qed.

Definition seam_comma := 7*seam_pitch-2.

Definition seam_seen (s:bool) (x:R) (n:Z) :=
  exists j:Z, (0<=j<n)%Z /\
     (if s then seam_pin seam_pitch seam_comma x j<9
           else seam_pin seam_pitch seam_comma x j<=9).

Lemma seam_meter s x n : seam_seen s x n <-> seam_by s seam_pitch seam_comma x n.
Proof.
  assert (w:0<seam_comma<1) by (unfold seam_comma; pose proof seam_bracket; lra).
  unfold seam_seen, seam_by. split; intros [j [time ok]]; exists j; split; try assumption.
  - now apply seam_string.
  - now apply seam_string in ok.
Qed.

(** Note: For the stated step, the pin started at $-30z$ first permits contact at 24 and first permits slack at 55. *)
Theorem seam_named :
  let x:= -30*seam_pitch in
  seam_seen false x 24 /\ ~seam_seen false x 23 /\
  seam_seen true x 55 /\ ~seam_seen true x 54.
Proof.
  intro x. assert (at0:seam_exception 7 24 seam_pitch x 30).
  { split; [lia|]. exists 0%Z. unfold x. simpl. ring. }
  pose proof (seam_two_dates _ _ _ _ _ _ _ _ _ seam_clock at0) as [first last].
  unfold seam_first in *. rewrite !seam_meter. unfold seam_comma.
  exact (conj (proj1 first) (conj (proj2 first) last)).
Qed.

Theorem seam_all (n:Z) :
  ((forall x, seam_seen false x n) <-> (31<=n)%Z) /\
  ((forall x, seam_seen true x n) <-> (55<=n)%Z).
Proof.
  pose proof (seam_deadlines _ _ _ _ n _ _ _ seam_clock) as [a b].
  split; split.
  - intro h. apply a. intro x. apply seam_meter,h.
  - intros h x. apply seam_meter. apply (proj2 a h).
  - intro h. apply b. intro x. apply seam_meter,h.
  - intros h x. apply seam_meter. apply (proj2 b h).
Qed.

(** On the two sides of an exceptional starting phase, even the first
    dates of the strict and inclusive tests agree. *)
Theorem seam_nearby (a b p r i:Z) (z e d t:R)
    (spec:seam_spec a b p r z e d) (bounds:(a<=i<a+b)%Z)
    (small:0<t<d) (s:bool) :
    seam_first s z e (-IZR i*z-t) (i+1)%Z /\
    seam_first s z e (-IZR i*z+t) (i-a+1)%Z.
Proof.
  pose proof spec as [pa [pb [det [ed [dd [[pd de] se]]]]]].
  split; split.
  - exists i. split; [lia|]. exists 0%Z.
    destruct s; unfold seam_edge; simpl; split; nra.
  - intros [j [hj [m edge]]].
    assert (hit:-e<= -IZR i*z-t+IZR j*z-IZR m<0)
      by (destruct s; unfold seam_edge in edge; simpl in edge; lra).
    destruct (seam_lattice a b p r (j-i) m z e d spec ltac:(lia)
      ltac:(rewrite minus_IZR; nra)) as [[u v]|[u v]]; [|lia].
    assert (q:IZR j-IZR i= -IZR a).
    { rewrite <-minus_IZR, u, opp_IZR. reflexivity. }
    rewrite v,opp_IZR in hit. nra.
  - exists (i-a)%Z. split; [lia|]. exists (-p)%Z.
    destruct s; unfold seam_edge; rewrite minus_IZR,opp_IZR; simpl; split; nra.
  - intros [j [hj [m edge]]].
    assert (hit:-e<= -IZR i*z+t+IZR j*z-IZR m<0)
      by (destruct s; unfold seam_edge in edge; simpl in edge; lra).
    destruct (seam_basis a b p r (j-i) m det) as [u [v [hu lu]]].
    assert (price:-2*e<IZR u*e-IZR v*d<0).
    { assert (res:-2*e<IZR (j-i)*z-IZR m<0) by (rewrite minus_IZR; nra).
      rewrite hu,lu,!plus_IZR,!mult_IZR in res. subst e d. nra. }
    destruct (Z_lt_ge_dec u 0) as [neg|pos].
    + assert (nonneg:(0<=v)%Z) by nia.
      pose proof (IZR_le 0 v nonneg) as nv. simpl in nv.
      assert (nu:IZR u<= -2) by (apply (IZR_le u (-2)); nia).
      nra.
    + assert (nu:0<=IZR u) by (apply (IZR_le 0 u); lia).
      assert (nv:IZR v<=0) by (apply (IZR_le v 0); nia).
      nra.
Qed.

(** Note: Counting the initial placement, the two deadlines over all starts are 31 and 55. Moving $-30z$ back or forward by $0<t<d$ gives both tests first dates 31 or 24 respectively. *)
Theorem seam_calendar (n:Z) :
  ((forall x, seam_seen false x n) <-> (31<=n)%Z) /\
  ((forall x, seam_seen true x n) <-> (55<=n)%Z) /\
  forall t, 0<t<7-24*seam_pitch -> forall s,
    let x:= -30*seam_pitch in
    (seam_seen s (x-t) 31 /\ ~seam_seen s (x-t) 30) /\
    (seam_seen s (x+t) 24 /\ ~seam_seen s (x+t) 23).
Proof.
  destruct (seam_all n) as [a b]. split; [exact a|]. split; [exact b|].
  intros t tol s x.
  pose proof (seam_nearby 7 24 2 7 30 _ _ _ t seam_clock ltac:(lia) tol s) as dates.
  unfold seam_first in dates. rewrite !seam_meter. exact dates.
Qed.

End Halvings.
