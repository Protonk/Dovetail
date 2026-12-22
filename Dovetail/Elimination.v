(** Completeness of the two certificate formats for every finite table.
    Keep combinations of the original rows through each projection.
    Reverse the projections by scaling and appending one integer. *)
From Stdlib Require Import List ZArith Lia.
From Dovetail Require Import Comparisons.
Import ListNotations.
Open Scope Z_scope.

Definition weights_ok (m : list (list Z)) (w : list Z) :=
  length w = length m /\ forallb (Z.leb 0) w = true.

Lemma sum_at i u v :
    nth i (row_sum u v) 0 = nth i u 0 + nth i v 0.
Proof.
  revert i v. induction u as [|a u ih]; intros [|i] [|b v]; simpl; auto; lia.
Qed.

Lemma scale_at i k u :
    nth i (map (Z.mul k) u) 0 = k * nth i u 0.
Proof.
  revert i. induction u; intros [|i]; simpl; auto; lia.
Qed.

Definition mix_rows (p : Z) (u : list Z) (q : Z) (v : list Z) :=
  row_sum (map (Z.mul p) u) (map (Z.mul q) v).

Lemma mix_ok m p u q v
    (hu : weights_ok m u) (hv : weights_ok m v)
    (hp : 0 <= p) (hq : 0 <= q) :
    weights_ok m (mix_rows p u q v).
Proof.
  unfold weights_ok in *. revert u v hu hv.
  induction m as [|a m ih]; intros [|b u] [|c v] [lu pu] [lv pv];
    simpl in *; try discriminate; try (split; reflexivity).
  apply Bool.andb_true_iff in pu as [hb pu], pv as [hc pv].
  apply Z.leb_le in hb, hc.
  destruct (ih u v (conj (Nat.succ_inj _ _ lu) pu) (conj (Nat.succ_inj _ _ lv) pv)) as [l ok].
  unfold mix_rows in *. simpl. split; [lia|].
  apply Bool.andb_true_iff. split; [apply Z.leb_le; nia|exact ok].
Qed.

Lemma mix_at i m p u q v (hu : length u = length m) (hv : length v = length m) :
    nth i (weighted_rows m (mix_rows p u q v)) 0 =
    p * nth i (weighted_rows m u) 0 + q * nth i (weighted_rows m v) 0.
Proof.
  revert u v hu hv.
  induction m as [|a m ih]; intros [|b u] [|c v] hu hv; simpl in *; try discriminate.
  - destruct i; simpl; ring.
  - unfold mix_rows in *. simpl.
    rewrite !sum_at, !scale_at, ih by lia. ring.
Qed.

Lemma dot_by_columns s u v p q x
    (h : forall i, nth i s 0 = p * nth i u 0 + q * nth i v 0) :
    integer_dot s x = p * integer_dot u x + q * integer_dot v x.
Proof.
  revert s u v h. induction x as [|a x ih]; intros s u v h.
  - destruct s,u,v; simpl; ring.
  - assert (head := h 0%nat).
    assert (tail : forall i, nth i (tl s) 0 =
              p * nth i (tl u) 0 + q * nth i (tl v) 0).
    { intro i. specialize (h (S i)). destruct s,u,v,i; exact h. }
    specialize (ih _ _ _ tail).
    apply (f_equal (fun z => z*a)) in head.
    destruct s,u,v; simpl in *; nia.
Qed.

Lemma extend_dot u x r t :
    integer_dot u (map (Z.mul r) x ++ [t]) =
    r * integer_dot u x + nth (length x) u 0 * t.
Proof.
  revert u. induction x as [|a x ih]; intros [|b u]; simpl; try ring.
  - destruct u; simpl; ring.
  - rewrite ih. ring.
Qed.

(** A finite set of inequalities b(i) + a(i)*t <= 0. When an old
    solution misses the new bound, move to that bound exactly. *)
Lemma lift_interval {I : Type} (a b : I -> Z) (xs : list I)
    (flat : forall i, In i xs -> a i = 0 -> b i <= 0)
    (pairs : forall i j, In i xs -> In j xs -> a i < 0 -> 0 < a j ->
                   a j * b i - a i * b j <= 0) :
    exists r t, 0 < r /\ forall i, In i xs -> r*b i + a i*t <= 0.
Proof.
  induction xs as [|x xs ih].
  - exists 1, 0. split; [lia|intros i h; inversion h].
  - destruct (ih (fun i hi => flat i (or_intror hi))
               (fun i j hi hj => pairs i j (or_intror hi) (or_intror hj)))
      as (r & t & pos & old).
    destruct (Z_le_gt_dec (r*b x + a x*t) 0) as [fits|miss].
    { exists r, t. split; [assumption|]. intros i [<-|hi]; auto. }
    assert (ne : a x <> 0).
    { intro hz. specialize (flat x (or_introl eq_refl) hz). nia. }
    destruct (Z_lt_ge_dec (a x) 0) as [neg|nonneg].
    + exists (-a x), (b x). split; [lia|]. intros i [<-|hi]; [nia|].
      destruct (Z_lt_ge_dec 0 (a i)) as [gt|le].
      * specialize (pairs x i (or_introl eq_refl) (or_intror hi) neg gt). nia.
      * specialize (old i hi).
        assert (h1 : -a x * (r*b i+a i*t) <= 0) by nia.
        assert (h2 : a i * (r*b x+a x*t) <= 0) by nia.
        assert (h3 : r * (-a x*b i+a i*b x) <= 0) by nia. nia.
    + exists (a x), (-b x). split; [lia|]. intros i [<-|hi]; [nia|].
      destruct (Z_lt_ge_dec (a i) 0) as [lt|ge].
      * specialize (pairs i x (or_intror hi) (or_introl eq_refl) lt ltac:(lia)). nia.
      * specialize (old i hi).
        assert (h1 : a x * (r*b i+a i*t) <= 0) by nia.
        assert (h2 : -a i * (r*b x+a x*t) <= 0) by nia.
        assert (h3 : r * (a x*b i+a i*(-b x)) <= 0) by nia. nia.
Qed.

Definition eliminate (a : list Z -> Z) (ws : list (list Z)) :=
  filter (fun u => a u =? 0) ws ++
  flat_map (fun u => map (fun v => mix_rows (a v) u (-a u) v)
      (filter (fun v => 0 <? a v) ws))
    (filter (fun u => a u <? 0) ws).

Lemma eliminate_spec a ws w :
  In w (eliminate a ws) <->
    (In w ws /\ a w = 0) \/
    exists u v, In u ws /\ In v ws /\ a u < 0 /\ 0 < a v /\
                 w = mix_rows (a v) u (-a u) v.
Proof.
  unfold eliminate. rewrite in_app_iff, filter_In, Z.eqb_eq, in_flat_map.
  split.
  - intros [h|(u & hu & h)]; [now left|].
    apply in_map_iff in h as [v [e hv]].
    rewrite filter_In, Z.ltb_lt in hu, hv. right. exists u,v. intuition.
  - intros [h|(u & v & hu & hv & neg & pos & ->)]; [now left|].
    right. exists u. split.
    + rewrite filter_In, Z.ltb_lt. auto.
    + apply in_map_iff. exists v. rewrite filter_In, Z.ltb_lt. auto.
Qed.

Lemma axis_ready u (pos : 0 < nth 0 u 0)
    (tail : forall i, (1 <= i)%nat -> nth i u 0 = 0) :
    positive_axis u = true.
Proof.
  destruct u as [|a u]; [simpl in pos; lia|].
  apply Bool.andb_true_iff. split; [now apply Z.ltb_lt|].
  rewrite forallb_forall. intros b member.
  destruct (In_nth _ _ 0 member) as [i [_ e]].
  apply Z.eqb_eq. rewrite <- e. symmetry. exact (tail (S i) ltac:(lia)).
Qed.

(** Eliminate from the right. The first coordinate is never eliminated. *)
Lemma alternatives_at_width m n ws
    (good : forall w, In w ws -> weights_ok m w)
    (zero : forall w, In w ws -> forall i, (n < i)%nat ->
              nth i (weighted_rows m w) 0 = 0) :
  (exists w, exclusion m w = true) \/
  (exists x, length x = S n /\ 0 < hd 0 x /\
      forall w, In w ws -> integer_dot (weighted_rows m w) x <= 0).
Proof.
  revert ws good zero. induction n as [|n ih]; intros ws good zero.
  - destruct (existsb (fun w => 0 <? nth 0 (weighted_rows m w) 0) ws) eqn:h.
    + apply existsb_exists in h as [w [hw p]]. apply Z.ltb_lt in p.
      destruct (good w hw) as [len nn]. left. exists w.
      unfold exclusion. rewrite len, Nat.eqb_refl, nn. simpl.
      apply axis_ready; [exact p|exact (zero w hw)].
    + right. exists [1]. split; [reflexivity|]. split; [simpl; lia|].
      intros w hw.
      assert (p : nth 0 (weighted_rows m w) 0 <= 0).
      { apply Z.ltb_ge. destruct (0 <? nth 0 (weighted_rows m w) 0) eqn:e; auto.
        exfalso. apply Bool.diff_false_true. rewrite <- h. apply existsb_exists.
        exists w. auto. }
      destruct (weighted_rows m w) as [|a [|b u]]; simpl in *; lia.
  - set (a := fun w => nth (S n) (weighted_rows m w) 0).
    assert (valid : forall w, In w (eliminate a ws) -> weights_ok m w).
    { intros w hw. apply eliminate_spec in hw as [[old _]|(u & v & hu & hv & neg & pos & ->)].
      - now apply good.
      - apply mix_ok; [now apply good|now apply good|lia|lia]. }
    assert (tail : forall w, In w (eliminate a ws) -> forall i,
              (n < i)%nat -> nth i (weighted_rows m w) 0 = 0).
    { intros w hw i hi. apply eliminate_spec in hw as
           [[old van]|(u & v & hu & hv & neg & pos & ->)].
      - destruct (Nat.eq_dec i (S n)) as [->|ne]; [exact van|].
        apply zero; [exact old|lia].
      - rewrite mix_at by first [exact (proj1 (good u hu))|exact (proj1 (good v hv))].
        destruct (Nat.eq_dec i (S n)) as [->|ne]; [unfold a; ring|].
        rewrite (zero u hu i), (zero v hv i) by lia. ring. }
    destruct (ih _ valid tail) as [yes|(y & len & pos & fits)]; [now left|].
    set (b := fun w => integer_dot (weighted_rows m w) y).
    assert (flat : forall w, In w ws -> a w = 0 -> b w <= 0).
    { intros w hw e. apply fits. apply eliminate_spec. auto. }
    assert (cross : forall u v, In u ws -> In v ws -> a u < 0 -> 0 < a v ->
                     a v*b u - a u*b v <= 0).
    { intros u v hu hv neg gt. unfold b.
      assert (mem : In (mix_rows (a v) u (-a u) v) (eliminate a ws)).
      { apply eliminate_spec. right. exists u,v. auto. }
      specialize (fits _ mem).
      rewrite (dot_by_columns _ _ _ _ _ _ (fun i =>
        mix_at i m _ u _ v (proj1 (good u hu)) (proj1 (good v hv)))) in fits.
      nia. }
    destruct (lift_interval _ _ _ flat cross) as (r & t & hr & inside).
    right. exists (map (Z.mul r) y ++ [t]). split.
    + rewrite length_app, length_map, len. simpl. lia.
    + split.
      * destruct y; simpl in *; nia.
      * intros w hw. rewrite extend_dot, len. exact (inside w hw).
Qed.

Lemma row_padding m w i
    (short : forall u, In u m -> (length u <= i)%nat) :
    nth i (weighted_rows m w) 0 = 0.
Proof.
  revert w. induction m as [|a m ih]; intros [|k w]; simpl; try (destruct i; reflexivity).
  rewrite sum_at, scale_at, ih, nth_overflow with (l:=a).
  - ring.
  - apply short. now left.
  - intros u hu. apply short. now right.
Qed.

Lemma zeros_at m i :
    nth i (weighted_rows m (repeat 0 (length m))) 0 = 0.
Proof.
  induction m as [|a m ih].
  - destruct i; reflexivity.
  - simpl. rewrite sum_at, scale_at, ih. ring.
Qed.

Lemma initial_weights m :
    exists ws, (forall w, In w ws -> weights_ok m w) /\
      forall u, In u m -> exists w, In w ws /\
        forall i, nth i (weighted_rows m w) 0 = nth i u 0.
Proof.
  induction m as [|a m (ws & valid & rep)].
  - exists []. split; intros x hx; inversion hx.
  - exists ((1::repeat 0 (length m)) :: map (cons 0) ws). split.
    + intros w [<-|h].
      * unfold weights_ok. simpl. rewrite repeat_length. split; [reflexivity|].
        apply forallb_forall. intros k hk.
        apply repeat_spec in hk. subst k. reflexivity.
      * apply in_map_iff in h as [u [<- hu]].
        destruct (valid _ hu) as [l p]. unfold weights_ok. simpl. auto.
    + intros u [<-|hu].
      * exists (1::repeat 0 (length m)). split; [now left|]. intro i.
        simpl. rewrite sum_at, scale_at, zeros_at. ring.
      * destruct (rep _ hu) as (w & hw & h).
        exists (0::w). split; [right; now apply in_map|].
        intro i. simpl. rewrite sum_at, scale_at, h. ring.
Qed.

(** The input name is a finite matrix, with a distinguished first
    coordinate. There is no restriction on its coefficients or row count.
    Padding shorter rows with zero gives the same two verdicts. *)
Theorem comparison_complete m n
    (width : forall u, In u m -> (length u <= S n)%nat) :
    (exists w, exclusion m w = true) \/
    (exists x, length x = S n /\ survivor m x = true).
Proof.
  destruct (initial_weights m) as (ws & ok & rep).
  assert (short : forall w, In w ws -> forall i, (n < i)%nat ->
             nth i (weighted_rows m w) 0 = 0).
  { intros w _ i hi. apply row_padding. intros u hu. specialize (width _ hu). lia. }
  destruct (alternatives_at_width m n ws ok short) as [h|(x & len & pos & h)].
  - now left.
  - right. exists x. split; [assumption|]. apply Bool.andb_true_iff. split.
    + now apply Z.ltb_lt.
    + apply forallb_forall. intros u hu. apply Z.leb_le.
      destruct (rep _ hu) as (w & hw & same). specialize (h w hw).
      assert (e : forall i, nth i (weighted_rows m w) 0 =
                            1 * nth i u 0 + 0 * nth i u 0).
      { intro i. rewrite same. ring. }
      rewrite (dot_by_columns _ _ _ _ _ _ e) in h. lia.
Qed.

(** Any obstruction to a real rival has integer evidence. *)
Corollary comparison_iff m n
    (width : forall u, In u m -> (length u <= S n)%nat) :
    (exists w, exclusion m w = true) <-> ~ exists x, rival_vector m x.
Proof.
  split.
  - intros [w hw] [x hx]. exact (exclusion_sound _ _ hw _ hx).
  - intro h. destruct (comparison_complete _ _ width) as [yes|(x & _ & ok)].
    + exact yes.
    + exfalso. apply h. eexists. exact (survivor_sound m x ok).
Qed.

(** Search through finite releases from a fixed producer. This says
    exactly what an outside theorem about those releases must buy. *)
Theorem release_criterion {I : Type} (send : I -> nat -> list (list Z))
    (width : I -> nat -> nat)
    (sized : forall i t u, In u (send i t) -> (length u <= S (width i t))%nat) :
    (forall i, exists t w, exclusion (send i t) w = true) <->
    (forall i, exists t, ~ exists x, rival_vector (send i t) x).
Proof.
  split; intros h i; destruct (h i) as [t ht]; exists t.
  - exact (proj1 (comparison_iff _ _ (sized i t)) ht).
  - exact (proj2 (comparison_iff _ _ (sized i t)) ht).
Qed.
