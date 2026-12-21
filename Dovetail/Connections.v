(** Three visits.  The curve supplies a record, its exact period and
    the quadratic law for its height.  No analytic oracle is used here. *)
From Stdlib Require Import ZArith Lia Reals Lra.

Open Scope Z_scope.

Definition track {X : Type} (r : Z -> X) (k : Z) (n : nat) : X :=
  r (Z.of_nat n * k).

Definition Exact {X : Type} (r : Z -> X) (m : Z) :=
  forall i j, r i = r j <-> (m | i - j).

Lemma history {X : Type} (r : Z -> X) (m : Z) (period : Exact r m) (i j : Z) :
  (forall n, track r i n = track r j n) <-> (m | i-j).
Proof.
  unfold track. split.
  - intro all. specialize (all 1%nat). change (r (1*i) = r (1*j)) in all.
    rewrite !Z.mul_1_l in all. now apply period.
  - intros [u e] n. apply period. exists (Z.of_nat n*u).
    rewrite <- Z.mul_sub_distr_l, e. ring.
Qed.

Definition effective (m h : Z) := m / Z.gcd m h.

Lemma cancel_gcd (m h x : Z) (pm : 0 < m) :
  (m | h*x) <-> (effective m h | x).
Proof.
  set (g := Z.gcd m h).
  assert (pg : 0 < g).
  { pose proof (Z.gcd_nonneg m h). unfold g.
    assert (Z.gcd m h <> 0) by (rewrite Z.gcd_eq_0; lia). lia. }
  pose proof (Znumtheory.Zdivide_Zdiv_eq _ _ pg (Z.gcd_divide_l m h)) as em.
  pose proof (Znumtheory.Zdivide_Zdiv_eq _ _ pg (Z.gcd_divide_r m h)) as eh.
  unfold effective. fold g. split.
  - intros [w e]. apply (Z.gauss _ (h/g)).
    + exists w. apply (Z.mul_reg_l _ _ g); [lia|].
      rewrite Z.mul_assoc, <- eh, (Z.mul_comm w), Z.mul_assoc, <- em. lia.
    + now apply Z.gcd_div_gcd; [lia|].
  - intros [w e]. exists (h/g*w). rewrite e.
    replace ((h/g*w)*m) with ((g*(m/g))*(h/g*w)) by (rewrite <- em; ring).
    replace (g*(m/g)*(h/g*w)) with ((g*(h/g))*(w*(m/g))) by ring.
    rewrite <- eh. ring.
Qed.

Definition visits {X : Type} (r : Z -> X) (h k : Z) :=
  (r 0, r (h*k), r (2*h*k)).

(** Note: If positions agree in the record exactly modulo $m>0$, visits $0,h,2h$ for an integer $h>0$ distinguish integer steps exactly modulo $m/\gcd(m,h)$. *)
Theorem sampling {X : Type} (r : Z -> X) (m h : Z)
    (pm : 0 < m) (ph : 0 < h) (period : Exact r m) (i j : Z) :
  visits r h i = visits r h j
    <-> (effective m h | i-j).
Proof.
  rewrite <- cancel_gcd by assumption. split.
  - unfold visits. intro same. rewrite Z.mul_sub_distr_l. apply period.
    now injection same.
  - intros [u e]. unfold visits.
    assert (one : r (h*i) = r (h*j)).
    { apply period. exists u. now rewrite <- Z.mul_sub_distr_l. }
    assert (two : r (2*h*i) = r (2*h*j)).
    { apply period. exists (2*u). rewrite <- Z.mul_sub_distr_l, <- Z.mul_assoc, e. ring. }
    now rewrite one, two.
Qed.

Definition determined (m a b : Z) (f : Z -> Z) :=
  forall i j, a <= i <= b -> a <= j <= b -> (m | i-j) -> f i = f j.

Lemma narrow (m a b : Z) (pm : 0 < m) (ab : a <= b) :
    determined m a b (fun k => k) <-> b-a < m.
Proof.
  split.
  - intro d. destruct (Z_lt_ge_dec (b-a) m); [assumption|].
    specialize (d (a+m) a ltac:(lia) ltac:(lia) ltac:(exists 1; lia)). cbv beta in d. lia.
  - intros w i j hi hj [q e].
    destruct (Z.lt_trichotomy q 0) as [l|[z|g]]; nia.
Qed.

(** Note: If steps agree in the record exactly modulo $m>0$, the record determines $k^2$ throughout a nonempty integer interval $[a,b]$ precisely when $b-a<m$, or $b-a=m$ and $a=-b$. *)
Theorem boundary (m a b : Z) (pm : 0 < m) (ab : a <= b) :
  determined m a b (fun k => k*k) <-> b-a < m \/ (b-a = m /\ a = -b).
Proof.
  split.
  - intro d. destruct (Z_lt_ge_dec (b-a) m); [now left|]. right.
    pose proof (d (a+m) a ltac:(lia) ltac:(lia) ltac:(exists 1; lia)) as first. cbv beta in first.
    assert (2*a+m = 0) by nia.
    destruct (Z.eq_dec (b-a) m); [lia|].
    pose proof (d (a+1+m) (a+1) ltac:(lia) ltac:(lia) ltac:(exists 1; lia)) as next. cbv beta in next. nia.
  - intros [w|[w center]] i j hi hj same.
    + now rewrite ((proj2 (narrow m a b pm ab) w) i j hi hj same).
    + destruct same as [q e].
      destruct (Z.lt_trichotomy q 0) as [l|[z|g]]; nia.
Qed.

(** Use the two results together on the actual triples. *)
Theorem sampled_square {X : Type} (r : Z -> X) (m h a b : Z)
    (pm : 0 < m) (ph : 0 < h) (period : Exact r m) (ab : a <= b) :
  (forall i j, a <= i <= b -> a <= j <= b ->
    visits r h i = visits r h j -> i*i = j*j)
  <-> b-a < effective m h \/ (b-a = effective m h /\ a = -b).
Proof.
  assert (pg : 0 < Z.gcd m h).
  { pose proof (Z.gcd_nonneg m h).
    assert (Z.gcd m h <> 0) by (rewrite Z.gcd_eq_0; lia). lia. }
  assert (pe : 0 < effective m h).
  { unfold effective. apply Z.div_str_pos.
    pose proof (Z.divide_pos_le _ _ pm (Z.gcd_divide_l m h)). lia. }
  rewrite <- (boundary _ _ _ pe ab).
  split; intros d i j ai aj e; apply (d i j ai aj).
  - now apply (proj2 (sampling r m h pm ph period i j)).
  - now apply (proj1 (sampling r m h pm ph period i j)).
Qed.

Open Scope R_scope.

Definition second (x y z : R) := x - 2*y + z.
Definition q (a b c x : R) := a + b*x + c*x*x.
Definition score (a b c : R) (k : Z) :=
  second (q a b c 0) (q a b c (10*IZR k)) (q a b c (20*IZR k)).

(** Note: For $q(t)=a+bt+ct^2$ the weights $1,-2,1$ at $x-h,x,x+h$ give $2ch^2$, independently of $x$. *)
Theorem bend (a b c x h : R) :
  second (q a b c (x-h)) (q a b c x) (q a b c (x+h)) = 2*c*h^2.
Proof. unfold second, q. ring. Qed.

Lemma scored (a b c : R) (k : Z) : score a b c k = 200*c*(IZR k)^2.
Proof. unfold score, second, q. ring. Qed.

Lemma filtered {X : Type} (r : Z -> X) (m : Z) (period : Exact r m)
    (f : X -> R) (k : Z) :
  second (f (r 0%Z)) (f (r (m*k)%Z)) (f (r (2*m*k)%Z)) = 0.
Proof.
  assert (one : r (m*k)%Z = r 0%Z) by (apply period; exists k; ring).
  assert (two : r (2*m*k)%Z = r 0%Z) by (apply period; exists (2*k)%Z; ring).
  rewrite one, two. unfold second. ring.
Qed.

(** Note: If positions agree in the record exactly modulo ten, changing the integer step $k$ to $11k$ preserves every reply. For the same ruler $q(t)=a+bt+ct^2$ it multiplies $q(0)-2q(10k)+q(20k)$ by 121. *)
Theorem replay {X : Type} (r : Z -> X) (period : Exact r 10) (a b c : R) (k : Z) :
  (forall n, track r (11*k) n = track r k n) /\
  score a b c (11*k) = 121 * score a b c k.
Proof.
  split.
  - apply (proj2 (history r 10 period _ _)). exists k. ring.
  - rewrite !scored, mult_IZR. simpl. ring.
Qed.

Theorem no_rule {X : Type} (r : Z -> X) (m : Z)
    (pm : (0 < m)%Z) (period : Exact r m) (a b c : R) (pos : 0 < c) :
  ~ exists answer : (nat -> X) -> R,
    (forall u v, (forall n, u n = v n) -> answer u = answer v) /\
    (forall k, (0 < k)%Z -> answer (track r k) = score a b c k).
Proof.
  intros [answer [ext correct]].
  assert (eq : answer (track r (1+m)) = answer (track r 1)).
  { apply ext. apply (proj2 (history r m period _ _)). exists 1%Z. ring. }
  rewrite !correct in eq by lia. rewrite !scored, plus_IZR in eq.
  pose proof (IZR_lt _ _ pm). simpl in *. nra.
Qed.

(** Note: If two readings differ by $K+Mt+Ct^2/2$ at every $t$, applying the weights $1,-2,1$ to each at $x-h,x,x+h$ and subtracting gives $Ch^2$. *)
Theorem fifth (left right : R -> R) (K M C : R)
    (gap : forall t, left t - right t = q K M (C/2) t) (x h : R) :
  second (left (x-h)) (left x) (left (x+h)) -
  second (right (x-h)) (right x) (right (x+h)) = C*h^2.
Proof.
  replace (C*h^2) with (2*(C/2)*h^2) by field.
  rewrite <- (bend K M (C/2) x h), <- !gap. unfold second. ring.
Qed.

(** The interval for the coefficients comes from six height bounds. The
    point 0 and point 1 give the exceptional pair in increasing order. *)
Theorem closest (a b c : R) (hb : -203 < b < -197) (hc : 125 < c < 128)
    (i j : Z) (ordered : (i < j)%Z) :
    ((i = 0 /\ j = 1)%Z /\ 69 < q a b c (IZR i) - q a b c (IZR j) < 78)
    \/ 94 < Rabs (q a b c (IZR j) - q a b c (IZR i)).
Proof.
  assert (diff : q a b c (IZR j) - q a b c (IZR i) =
      IZR (j-i) * (b + c * IZR (i+j))).
  { rewrite minus_IZR, plus_IZR. unfold q. ring. }
  assert (step : 1 <= IZR (j-i)) by (apply IZR_le; lia).
  destruct (Z.eq_dec (i+j) 1) as [one|other].
  - destruct (Z.eq_dec i 0) as [zero|nonzero].
    + left. assert (j = 1)%Z by lia. subst. unfold q. simpl. split; [auto|lra].
    + right. rewrite diff, one.
      assert (3 <= IZR (j-i)) by (apply IZR_le; lia).
      rewrite Rabs_left; simpl; nra.
  - right. rewrite diff.
    destruct (Z_le_gt_dec (i+j) 0) as [neg|pos].
    + assert (IZR (i+j) <= 0) by (apply IZR_le; lia).
      assert (b+c*IZR (i+j) < -197) by nra.
      rewrite Rabs_left; nra.
    + destruct (Z.eq_dec (i+j) 2) as [two|large].
      * assert (2 <= IZR (j-i)) by (apply IZR_le; lia).
        rewrite two. simpl. rewrite Rabs_right; nra.
      * assert (3 <= IZR (i+j)) by (apply IZR_le; lia).
        assert (150 < b+c*IZR (i+j)) by nra.
        rewrite Rabs_right; nra.
Qed.

(** Only uniqueness, for a common, fixed ruler. *)
Corollary window (a b c lo hi : R) (hb : -203 < b < -197) (hc : 125 < c < 128)
    (width : hi-lo <= 64) (i j : Z)
    (first : lo <= q a b c (IZR i) <= hi)
    (other : lo <= q a b c (IZR j) <= hi) : i = j.
Proof.
  destruct (Z.lt_trichotomy i j) as [lt | [eq | gt]]; [|assumption|].
  - destruct (closest a b c hb hc i j lt) as [[_ gap]|gap]; [lra|].
    unfold Rabs in gap. destruct Rcase_abs; lra.
  - destruct (closest a b c hb hc j i gt) as [[_ gap]|gap]; [lra|].
    unfold Rabs in gap. destruct Rcase_abs; lra.
Qed.

(** The linear term changes sign when the departure is negated. *)
Theorem reflection {X : Type} (r : Z -> X) (m k : Z)
    (period : Exact r m) (half : (m | 2*k)%Z) (a b c : R) :
  forall n, track r k n = track r (-k) n /\
    q a b c (INR n * IZR k) = q a (-b) c (INR n * IZR (-k)).
Proof.
  intro n. split.
  - apply (proj2 (history r m period k (-k))).
    now replace (k - -k)%Z with (2*k)%Z by ring.
  - rewrite opp_IZR. unfold q. ring.
Qed.

(** A test with no division or rounding on the instruction indices. *)
Theorem between_integers (a b c d : R) (s : Z)
    (positive : 0 < c) (margin : 0 < d)
    (below : b + c*IZR s < -d) (above : d < b + c*IZR (s+1))
    (i j : Z) (ascending : (i < j)%Z) :
  d < Rabs (q a b c (IZR j) - q a b c (IZR i)).
Proof.
  replace (q a b c (IZR j) - q a b c (IZR i))
    with (IZR (j-i) * (b+c*IZR (i+j))) by
    (rewrite minus_IZR, plus_IZR; unfold q; ring).
  assert (step : 1 <= IZR (j-i)) by (apply IZR_le; lia).
  destruct (Z_le_gt_dec (i+j) s).
  - assert (IZR (i+j) <= IZR s) by (apply IZR_le; lia).
    assert (b+c*IZR (i+j) < -d) by nra.
    rewrite Rabs_left; nra.
  - assert (IZR (s+1) <= IZR (i+j)) by (apply IZR_le; lia).
    assert (d < b+c*IZR (i+j)) by nra.
    rewrite Rabs_right; nra.
Qed.

(** A usable departure gives a finite certificate checked before any step. *)
Definition cut (b c d : R) :=
  exists z : Z, b+c*IZR z < -d /\ d < b+c*IZR (z+1).

Lemma bracket (b c d : R) (pos : 0 < c) :
  cut b c d \/ exists z : Z, -d <= b+c*IZR z <= d.
Proof.
  pose proof (archimed ((d-b)/c)) as [lower upper].
  set (n := up ((d-b)/c)) in *.
  assert (e : c*((d-b)/c) = d-b) by (field; lra).
  assert (hi : d < b+c*IZR n) by nra.
  assert (lo : b+c*IZR (n-1) <= d) by (rewrite minus_IZR; simpl; nra).
  destruct (Rlt_dec (b+c*IZR (n-1)) (-d)) as [good|bad].
  - left. exists (n-1)%Z. replace (n-1+1)%Z with n by lia. auto.
  - right. exists (n-1)%Z. lra.
Qed.

Theorem either_departure (b u c d : R) (pos : 0 < c) (shift : cut u c (2*d)) :
    cut b c d \/ cut (b+u) c d.
Proof.
  destruct (bracket b c d pos) as [ok|[i first]]; [now left|].
  destruct (bracket (b+u) c d pos) as [ok|[j other]]; [now right|].
  destruct shift as [z [lo hi]].
  destruct (Z_le_gt_dec (j-i) z).
  - assert (IZR (j-i) <= IZR z) by (apply IZR_le; lia).
    rewrite minus_IZR in *. exfalso. nra.
  - assert (IZR (z+1) <= IZR (j-i)) by (apply IZR_le; lia).
    rewrite minus_IZR in *. exfalso. nra.
Qed.

Corollary cut_separates (a b c d : R) (pos : 0 < c) (gap : 0 < d) (ok : cut b c d)
    (i j : Z) (ij : (i < j)%Z) :
  d < Rabs (q a b c (IZR j) - q a b c (IZR i)).
Proof.
  destruct ok as [s [l h]]. exact (between_integers a b c d s pos gap l h i j ij).
Qed.
