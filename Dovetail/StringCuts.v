(** Entry b 0 records visit 1, the cut from string 0 to string 1.
    The index n in saved_length and cut_width counts the number of bits already known. *)
From Stdlib Require Import Reals Lra Lia Arith QArith ConstructiveCauchyReals
  ConstructiveRcomplete ConstructiveLUB ConstructiveReals ClassicalDedekindReals.
Open Scope R_scope.

Definition cut_width (n:nat) := (1/16)^n.
Definition cut_diary := nat -> bool.
Fixpoint saved_length (b:cut_diary) (n:nat) : R :=
  match n with
  | O => 0
  | S k => saved_length b k + (if b k then 15*cut_width (S k) else 0)
  end.
Definition cut_value (b:cut_diary) (x:R) :=
  forall n, saved_length b n <= x <= saved_length b n + cut_width n.

Lemma cut_positive n : 0 < cut_width n.
Proof. apply pow_lt. lra. Qed.
Lemma cut_step n : cut_width n = 16 * cut_width (S n).
Proof. unfold cut_width. simpl. field. Qed.

Lemma nested_cuts b n m (h:(n<=m)%nat) :
  saved_length b n <= saved_length b m /\ saved_length b m + cut_width m <= saved_length b n + cut_width n.
Proof.
  induction h; [split; lra|].
  pose proof (cut_step m). pose proof (cut_positive (S m)).
  cbn [saved_length]. destruct (b m); split; lra.
Qed.

Lemma cut_cap b n m : saved_length b m <= saved_length b n + cut_width n.
Proof.
  destruct (le_dec n m) as [h|h].
  - pose proof (nested_cuts b n m h). pose proof (cut_positive m). lra.
  - pose proof (nested_cuts b m n ltac:(lia)). pose proof (cut_positive n). lra.
Qed.

(** Only a countable cut is needed. The general real completeness lemma
    asks for a decision principle for arbitrary propositions. Use the
    rational upper bounds of the partial sums. Deciding an upper bound
    here uses sig_forall_dec. The finite replay needs no such decision. *)
Definition above_cuts (b:cut_diary) (q:Q) :=
  forall n, CRealLe (Rrepr (saved_length b n)) (inject_Q q).

Lemma above_dec b q : {above_cuts b q}+{~above_cuts b q}.
Proof.
  assert (h:forall n, {saved_length b n <= Rabst (inject_Q q)}+
                     {~saved_length b n <= Rabst (inject_Q q)}) by (intro; apply Rle_dec).
  destruct (sig_forall_dec _ h) as [[n hno]|ok].
  - right. intro yes. apply hno. apply Rrepr_le. rewrite Rquot2. apply yes.
  - left. intro n. specialize (ok n). apply Rrepr_le in ok. rewrite Rquot2 in ok. exact ok.
Qed.

Lemma above_mono b q r (le:(q<=r)%Q) (h:above_cuts b q) : above_cuts b r.
Proof. intro n. exact (CReal_le_trans _ _ _ (h n) (inject_Q_le _ _ le)). Qed.

Theorem exists_reading b : exists x, cut_value b x.
Proof.
  assert (pr:forall q r, (q==r)%Q -> above_cuts b q -> above_cuts b r).
  { intros q r e. apply above_mono. now apply Qle_lteq, or_intror. }
  assert (high:above_cuts b 1%Q).
  { intro n. assert (h:saved_length b n<=1).
    { pose proof (cut_cap b O n) as h. cbn in h. lra. }
    apply Rrepr_le in h. rewrite Rrepr_1 in h. exact h. }
  assert (low:~above_cuts b (-1)%Q).
  { intro e. specialize (e O). cbn [saved_length] in e.
    rewrite Rrepr_0 in e. apply e. apply inject_Q_lt. reflexivity. }
  pose (cut := Build_DedekindDecCut (above_cuts b) pr (-1)%Q 1%Q
               (above_dec b) (above_mono b) high low).
  destruct (@glb_dec_Q CRealConstructive cut) as [x h].
  exists (Rabst x). intro n. split; apply Rrepr_le; rewrite Rquot2.
  - intro lt.
    destruct (CR_Q_dense CRealConstructive x (Rrepr (saved_length b n)) lt) as [q [f g]].
    exact ((proj1 (h q) f) n g).
  - intro lt.
    destruct (CR_Q_dense CRealConstructive (Rrepr (saved_length b n+cut_width n)) x lt) as [q [f g]].
    apply (proj2 (h q) g). intro m.
    apply (CReal_le_trans _ (Rrepr (saved_length b n+cut_width n))).
    + apply Rrepr_le, cut_cap.
    + exact (CRealLt_asym _ _ f).
Qed.

Lemma reading_order b x y (f:cut_value b x) (g:cut_value b y) : x<=y.
Proof.
  destruct (Rle_dec x y) as [ok|bad]; [assumption|].
  destruct (pow_lt_1_zero (1/16) ltac:(rewrite Rabs_right; lra)
            (x-y) ltac:(lra)) as [n e].
  specialize (e n ltac:(lia)). change (Rabs (cut_width n) < x-y) in e.
  rewrite Rabs_right in e by (pose proof (cut_positive n); lra).
  specialize (f n). specialize (g n). lra.
Qed.

Theorem unique_reading b : exists! x, cut_value b x.
Proof.
  destruct (exists_reading b) as [x f]. exists x. split; [assumption|].
  intros y g. apply RIneq.Rle_antisym; eapply reading_order; eassumption.
Qed.

Lemma same_cuts b c n (h:forall i, (i<n)%nat -> b i = c i) :
  saved_length b n = saved_length c n.
Proof.
  induction n; [reflexivity|]. cbn [saved_length].
  rewrite (h n ltac:(lia)), IHn; [reflexivity|].
  intros. apply h; lia.
Qed.

Theorem full_width b c n x y (h:forall i, (i<n)%nat -> b i = c i)
  (f:cut_value b x) (g:cut_value c y) : Rabs (x-y)<=cut_width n.
Proof.
  specialize (f n). specialize (g n). rewrite (same_cuts b c n h) in f.
  apply Rabs_le. lra.
Qed.

(** No assumption of agreement before the flipped bit is needed. *)
Lemma separated_cuts b c n :
  saved_length b n = saved_length c n \/
  saved_length b n + 15*cut_width n <= saved_length c n \/
  saved_length c n + 15*cut_width n <= saved_length b n.
Proof.
  induction n as [|n ih]; [left; reflexivity|].
  pose proof (cut_step n). pose proof (cut_positive (S n)).
  cbn [saved_length]. destruct (b n), (c n); destruct ih as [e|[e|e]];
    first [left; lra | right; left; lra | right; right; lra].
Qed.

Theorem anti_gap b c n x y (different:b n <> c n)
  (f:cut_value b x) (g:cut_value c y) : 14*cut_width (S n) <= Rabs (x-y).
Proof.
  specialize (f (S n)). specialize (g (S n)).
  pose proof (cut_step n). pose proof (cut_positive (S n)).
  pose proof (Rle_abs (x-y)). pose proof (Rle_abs (y-x)).
  replace (y-x) with (-(x-y)) in * by ring.
  rewrite Rabs_Ropp in *.
  cbn [saved_length] in f,g. destruct (b n), (c n); try congruence;
    destruct (separated_cuts b c n) as [h|[h|h]]; lra.
Qed.

(** Note: The diary made by reversing letter $i$ in entry $i$ of a list misses that entry in saved length by at least $14\,16^{-i}$, numbering from one. *)
Theorem cantor_diagonal (rows:nat -> cut_diary) x
  (f:cut_value (fun i => negb (rows i i)) x) (n:nat) y (g:cut_value (rows n) y) :
  14*cut_width (S n) <= Rabs (x-y).
Proof. eapply anti_gap; [|exact f|exact g]. simpl. destruct (rows n n); discriminate. Qed.

Definition possible_value b n x :=
  exists c, (forall i, (i<n)%nat -> b i=c i) /\ cut_value c x.
Definition extend_cuts b n d : cut_diary := fun i => if Nat.ltb i n then b i else d.

Lemma follows_cuts b n d : forall i, (i<n)%nat -> b i = extend_cuts b n d i.
Proof.
  intros i h. unfold extend_cuts. apply Nat.ltb_lt in h. now rewrite h.
Qed.

Lemma constant_tail b n d m (h:(n<=m)%nat) :
  saved_length (extend_cuts b n d) m + (if d then cut_width m else 0) =
  saved_length b n + (if d then cut_width n else 0).
Proof.
  induction h.
  - now rewrite (same_cuts b _ n (follows_cuts b n d)).
  - cbn [saved_length]. assert (z:extend_cuts b n d m=d).
    { unfold extend_cuts. apply Nat.ltb_ge in h. now rewrite h. }
    rewrite z. pose proof (cut_step m). destruct d; lra.
Qed.

Theorem both_endpoints b n (d:bool) :
  possible_value b n (saved_length b n + (if d then cut_width n else 0)).
Proof.
  exists (extend_cuts b n d). split; [apply follows_cuts|].
  intro m. pose proof (cut_positive m). pose proof (cut_positive n).
  destruct (le_dec n m) as [h|h].
  - pose proof (constant_tail b n d m h). destruct d; lra.
  - pose proof (nested_cuts (extend_cuts b n d) m n ltac:(lia)) as nested_here.
    rewrite <- (same_cuts b _ n (follows_cuts b n d)) in nested_here. destruct d; lra.
Qed.

Lemma next_intervals b n x (e:possible_value b n x) :
   saved_length b n <= x <= saved_length b n+cut_width (S n) \/
   saved_length b n+15*cut_width (S n) <= x <= saved_length b n + cut_width n.
Proof.
  destruct e as [c [p g]]. specialize (g (S n)). cbn [saved_length] in g.
  rewrite (same_cuts b c n p). pose proof (cut_step n). destruct (c n); [right|left]; lra.
Qed.

Definition cut_covers b n z r :=
  forall x, possible_value b n x -> Rabs (z-x)<=r.

Lemma endpoints_necessary b n z r (h:cut_covers b n z r) :
  z-saved_length b n<=r /\ saved_length b n+cut_width n-z<=r.
Proof.
  pose proof (h _ (both_endpoints b n false)) as l.
  pose proof (h _ (both_endpoints b n true)) as u.
  cbn in l,u.
  pose proof (Rle_abs (z-(saved_length b n+0))).
  pose proof (Rle_abs (-(z-(saved_length b n+cut_width n)))) as t.
  rewrite Rabs_Ropp in t. lra.
Qed.

Theorem real_radius b n :
  cut_covers b n (saved_length b n + cut_width n / 2) (cut_width n / 2) /\
  (forall z r, cut_covers b n z r -> cut_width n/2<=r).
Proof.
  split.
  - intros x [c [h f]]. specialize (f n).
    rewrite (same_cuts b c n h). apply Rabs_le. lra.
  - intros z r h. pose proof (endpoints_necessary b n z r h). lra.
Qed.

Theorem diary_radius b n :
  (exists z, possible_value b n z /\ cut_covers b n z (15*cut_width (S n))) /\
  (forall z r, possible_value b n z -> cut_covers b n z r -> 15*cut_width (S n)<=r).
Proof.
  pose proof (cut_step n). pose proof (cut_positive (S n)). split.
  - set (c:=extend_cuts b n false).
    assert (h:forall i, (i<n)%nat -> b i=c i) by apply follows_cuts.
    assert (e:c n=false) by (unfold c,extend_cuts; now rewrite Nat.ltb_irrefl).
    exists (saved_length b n + cut_width (S n)). split.
    + destruct (both_endpoints c (S n) true) as [a [g f]].
      exists a. split.
      * intros i hi. rewrite (h i hi). apply g; lia.
      * cbn [saved_length] in f. rewrite e, Rplus_0_r, <- (same_cuts b c n h) in f. exact f.
    + intros x [a [q f]]. specialize (f n).
      rewrite (same_cuts b a n q). apply Rabs_le. lra.
  - intros z r p h. pose proof (endpoints_necessary b n z r h).
    destruct (next_intervals b n z p); lra.
Qed.

(** The geometry supplies q = (k*a)^2 on the branch with k strips and
    r = 1/k^2. The second choice has 2k strips and squared excess 4q. *)
Theorem string_margin r q one zero noise
    (visit:0<r<=1/16) (rise:9*r<=q /\ 9*q<=100*r)
    (heights:0<=one /\ 0<=zero /\ one^2=64+q /\ zero^2=64+4*q)
    (uncertainty: -(11/36)*r<=noise<=(11/36)*r) :
    one + noise < 8+r < zero + noise.
Proof.
  destruct heights as [a [b [e f]]].
  assert (l:one<8+(25/36)*r).
  { assert (g:one^2<(8+(25/36)*r)^2) by nra. nra. }
  assert (h:zero>8+(47/36)*r).
  { assert (g:(8+(47/36)*r)^2<zero^2) by nra. nra. }
  lra.
Qed.

Definition height2 (q:nat->R) (b:cut_diary) n :=
  64 + (if b n then q n else 4*q n).
Definition height_error q b c n := Rabs (height2 q b n-height2 q c n).

Lemma height_gap q b c n (h:0<q n) :
  (b n=c n -> height_error q b c n=0) /\
  (b n<>c n -> height_error q b c n=3*q n).
Proof.
  unfold height_error, height2. split.
  - intro e. rewrite e,Rminus_diag,Rabs_R0. reflexivity.
  - destruct (b n), (c n); try congruence; intros;
      [rewrite Rabs_left|rewrite Rabs_right]; lra.
Qed.

(** If i is the first mismatch, the uniform error of squared heights
    over the entire history is attained at i. *)
Theorem first_maximum (q:nat->R) (b c:cut_diary) i
  (rise:forall n, 9*cut_width (S n)<=q n /\ 9*q n<=100*cut_width (S n))
  (before:forall j,(j<i)%nat -> b j=c j) (hit:b i<>c i) :
  27*cut_width (S i)<=height_error q b c i<=100/3*cut_width (S i) /\
  (forall j, j<>i -> height_error q b c j < height_error q b c i).
Proof.
  assert (pos:forall n,0<q n).
  { intro n. pose proof (cut_positive (S n)). specialize (rise n). lra. }
  rewrite (proj2 (height_gap q b c i (pos i)) hit).
  pose proof (rise i). split; [lra|].
  intros j diff. destruct (height_gap q b c j (pos j)) as [eq neq].
  destruct (Bool.bool_dec (b j) (c j)) as [e|e].
  - rewrite (eq e). specialize (pos i). lra.
  - rewrite (neq e).
    assert (order:(S i<=j)%nat).
    { destruct (le_dec i j); [lia|]. exfalso. apply e, before. lia. }
    pose proof (cut_step j). pose proof (rise j). pose proof (pos i).
    assert (cut_width j<=cut_width (S i)).
    { clear -order. induction order; [lra|]. pose proof (cut_step m).
      pose proof (cut_positive (S m)). lra. }
    lra.
Qed.

(** Compare the distance in the pile of cut lengths with the largest
    difference in squared roll heights. *)
Theorem compare_histories (q:nat->R) (b c:cut_diary) i x y
  (rise:forall n, 9*cut_width (S n)<=q n /\ 9*q n<=100*cut_width (S n))
  (before:forall j,(j<i)%nat -> b j=c j) (hit:b i<>c i)
  (f:cut_value b x) (g:cut_value c y) :
  27/16*Rabs(x-y) <= height_error q b c i <= 50/21*Rabs(x-y).
Proof.
  pose proof (proj1 (first_maximum q b c i rise before hit)).
  pose proof (anti_gap b c i x y hit f g).
  pose proof (full_width b c i x y before f g).
  pose proof (cut_step i). lra.
Qed.

(** Note: A run of ones from visit $a+1$ through $z$ saves exactly $s_a-s_z$, where $s_n=8+16^{-n}$. *)
Theorem run_length b a z (ha:(a<=z)%nat)
  (yes:forall i,(a<=i<z)%nat -> b i=true) :
  saved_length b z - saved_length b a = (8+cut_width a)-(8+cut_width z).
Proof.
  induction ha as [|m h ih]; [ring|].
  assert (g:b m=true) by (apply yes; lia).
  specialize (ih ltac:(intros; apply yes; lia)).
  cbn [saved_length]. rewrite g. pose proof (cut_step m). lra.
Qed.

Theorem length_account b n :
  saved_length b n + saved_length (fun i => negb (b i)) n + cut_width n = 1.
Proof.
  induction n as [|m ih]; [cbn [saved_length]; unfold cut_width; simpl; lra|].
  cbn [saved_length]. pose proof (cut_step m). destruct (b m); cbn [negb]; lra.
Qed.

(** After the first difference, two identical tails give an exact error. *)
Theorem single_letter b c n x y (p:forall i,(i<n)%nat -> b i=c i)
  (here:b n=false /\ c n=true) (later:forall i,(n<i)%nat -> b i=c i)
  (f:cut_value b x) (g:cut_value c y) : y-x=15*cut_width (S n).
Proof.
  assert (h:forall m,(S n<=m)%nat -> saved_length c m-saved_length b m=15*cut_width (S n)).
  { intros m order. induction order as [|m o ih].
    - cbn [saved_length]. rewrite (proj1 here), (proj2 here), (same_cuts b c n p). lra.
    - cbn [saved_length]. rewrite (later m ltac:(lia)). lra. }
  assert (e:cut_value b (y-15*cut_width (S n))).
  { intro k. set (m:=Nat.max k (S n)).
    pose proof (nested_cuts b k m (Nat.le_max_l _ _)).
    specialize (h m (Nat.le_max_r _ _)). specialize (g m). lra. }
  pose proof (reading_order b x _ f e). pose proof (reading_order b _ x e f). lra.
Qed.
