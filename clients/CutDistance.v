(** Instantiate the finite comparison of How Deep? on its stated
    recurrence. The Lagrange product and the asymptotic argument are
    derived separately on paper. Only the unshortened gaps enter here. *)
From Stdlib Require Import Reals Lra Lia.
From Dovetail Require Import CutScale.
Open Scope R_scope.

Section Paired.
Variable m:R.
Hypothesis large : 3<=m.
Definition cd_a := m-1/2.
Definition cd_den j := cd_a^2-INR j^2.

Fixpoint cd_p (j:nat) : R :=
  match j with
  | O => 1
  | S i => cd_p i * (m-INR (S i)+1)/(m+INR (S i))
  end.

Definition cd_r j := cd_p j * cd_a^2 / cd_den j.
Fixpoint cd_v (j:nat) : R :=
  match j with O => 1 | S i => 2*cd_r (S i)-cd_v i end.

Lemma cd_step i :
   cd_p (S i)*(m+INR (S i))=cd_p i*(m-INR (S i)+1).
Proof.
  change (cd_p i*(m-INR (S i)+1)/(m+INR (S i))*(m+INR (S i))=cd_p i*(m-INR (S i)+1)).
  pose proof (pos_INR (S i)). field. lra.
Qed.

Lemma cd_pos j (inside:INR j<=m-1) :
    0<cd_den j /\ 0<cd_p j.
Proof.
  split.
  - unfold cd_den, cd_a. pose proof (pos_INR j).
    pose proof (Rmult_lt_0_compat (m-1/2-INR j) (m-1/2+INR j)
      ltac:(lra) ltac:(lra)). nra.
  - induction j as [|j ih].
    + simpl. lra.
    + pose proof (cd_step j). pose proof (pos_INR (S j)).
      apply Rmult_lt_reg_r with (m+INR (S j)); [lra|].
      rewrite H, Rmult_0_l. apply Rmult_lt_0_compat; [apply ih; rewrite S_INR in inside|]; lra.
Qed.

Lemma cd_up j (inside:INR j<=m-1) : cd_p j<=cd_r j.
Proof.
  destruct (cd_pos j inside) as [den p].
  unfold cd_r. apply Rmult_le_reg_r with (cd_den j); [assumption|].
  replace (cd_p j*cd_a^2/cd_den j*cd_den j) with (cd_p j*cd_a^2) by (field; lra).
  apply Rmult_le_compat_l; [lra|]. unfold cd_den. nra.
Qed.

Lemma cd_down i (inside:INR (S i)<=m-1) : 0<cd_r (S i)<cd_r i.
Proof.
  pose proof (pos_INR i). pose proof (S_INR i) as next.
  destruct (cd_pos i ltac:(lra)) as [d p].
  destruct (cd_pos (S i) inside) as [e q].
  split; [pose proof (cd_up (S i) inside); lra|].
  assert (r:(m-INR (S i)+1)*cd_den i < (m+INR (S i))*cd_den (S i)).
  { unfold cd_den. replace (INR i) with (INR (S i)-1) by lra.
    apply cs_ratio; unfold cd_a; lra. }
  apply Rmult_lt_reg_r with (cd_den i*cd_den (S i)*(m+INR (S i))).
  - repeat apply Rmult_lt_0_compat; lra.
  - unfold cd_r.
    replace (cd_p (S i)*cd_a^2/cd_den (S i)*(cd_den i*cd_den (S i)*(m+INR (S i))))
      with (cd_p (S i)*(m+INR (S i))*cd_a^2*cd_den i) by (field; lra).
    rewrite cd_step.
    replace (cd_p i*cd_a^2/cd_den i*(cd_den i*cd_den (S i)*(m+INR (S i))))
      with (cd_p i*cd_a^2*((m+INR (S i))*cd_den (S i))) by (field; lra).
    replace (cd_p i*(m-INR (S i)+1)*cd_a^2*cd_den i)
      with (cd_p i*cd_a^2*((m-INR (S i)+1)*cd_den i)) by ring.
    apply Rmult_lt_compat_l; [|exact r]. apply Rmult_lt_0_compat; [exact p|].
    unfold cd_a. apply pow_lt; lra.
Qed.

Lemma cd_zero : cd_r O=1.
Proof. unfold cd_r, cd_den, cd_a. simpl. field. lra. Qed.

Theorem cd_risk j (positive:(0<j)%nat) (inside:INR j<=m-1) : Rabs (cd_v j)<1.
Proof.
  apply (proj2 (proj2 (cut_rates cd_r cd_v j cd_zero eq_refl
    (fun i hi => cd_down i ltac:(eapply Rle_trans; [apply le_INR; exact hi | exact inside]))
    (fun _ _ => eq_refl)))). assumption.
Qed.

Definition cd_score j :=
  Rabs (cd_v j)*(2*INR j+1)/((1+25*INR j^2/m^2)*(1+25*(INR j+1)^2/m^2)).

Theorem cd_distance (h i:nat) (positive:(1<=h)%nat)
   (fine:64*INR h^2<=m) (early:(i<=h)%nat) :
   (INR (2*h)+1<=m-1) /\ cd_score i < cd_score (2*h).
Proof.
  assert (hh:1<=INR h) by exact (le_INR 1 h positive).
  assert (trial:INR (2*h)=2*INR h) by (rewrite mult_INR; simpl; ring).
  assert (room:INR (2*h)+1<=m-1) by nra.
  split; [exact room|].
  pose proof (le_INR _ _ early).
  assert (big:7/8<=Rabs (cd_v (2*h))).
  { apply (cs_trial cd_r cd_v cd_p (2*h) m (INR h) cd_zero eq_refl eq_refl).
    - intros k before. apply cd_down. eapply Rle_trans; [apply le_INR; exact before|lra].
    - intros; reflexivity.
    - intros; apply cd_step.
    - apply cd_up. lra.
    - exact hh.
    - exact trial.
    - exact fine. }
  assert (small:Rabs (cd_v i)<=1).
  { destruct i.
    - simpl. rewrite Rabs_R1. lra.
    - apply Rlt_le, cd_risk; [lia|lra]. }
  unfold cd_score. rewrite trial. replace (2*(2*INR h)) with (4*INR h) by ring.
  apply cut_away; try assumption. pose proof (pos_INR i). lra.
Qed.
End Paired.

(** One rival is enough to rule out a reunion, regardless of every
    charge farther out. These scores have the common multiplier m²/25. *)
Theorem cd_after (m:R) (late:9<=m) : cd_score m O < cd_score m 1.
Proof.
  assert (large:3<=m) by lra.
  assert (v:m-1<=(m+1)*Rabs (cd_v m 1)).
  { pose proof (cd_up m large 1 ltac:(simpl; lra)) as up.
    pose proof (cd_step m large O) as rel.
    pose proof (Rle_abs (cd_v m 1)) as abs.
    change (cd_p m 1 * (m+1)=1*(m-1+1)) in rel.
    change (2*cd_r m 1-1 <= Rabs (cd_v m 1)) in abs.
    nra. }
  pose proof (cut_after m _ late v) as bigger.
  unfold cd_score.
  change (Rabs 1*(2*0+1)/((1+25*0^2/m^2)*(1+25*(0+1)^2/m^2)) <
     Rabs (cd_v m 1)*(2*1+1)/((1+25*1^2/m^2)*(1+25*(1+1)^2/m^2))).
  rewrite Rabs_R1.
  assert (mp:0<m^2) by (apply pow_lt; lra).
  replace (1*(2*0+1)/((1+25*0^2/m^2)*(1+25*(0+1)^2/m^2))) with
          (m^2/(m^2+25)) by (field; nra).
  replace (Rabs (cd_v m 1)*(2*1+1)/((1+25*1^2/m^2)*(1+25*(1+1)^2/m^2))) with
          (m^2/(m^2+25)*(3*m^2*Rabs (cd_v m 1)/(m^2+100))) by (field; nra).
  apply Rmult_lt_reg_r with (m^2+100); [lra|].
  rewrite Rmult_assoc. replace (3*m^2*Rabs (cd_v m 1)/(m^2+100)*(m^2+100))
      with (3*m^2*Rabs (cd_v m 1)) by (field; lra).
  apply Rmult_lt_compat_l; [unfold Rdiv; apply Rmult_lt_0_compat;
    [lra|apply Rinv_0_lt_compat; lra]|exact bigger].
Qed.

(** Include both pieces of the outside gap. The probe step omits just
    the outer pair, so its magnitude is twice that of the last r. *)
Lemma cd_prob (m:R) (large:3<=m) (j:nat) (room:INR j<=m-1) :
   cd_p m j<=1.
Proof.
  induction j as [|j ih]; [simpl; lra|].
  rewrite S_INR in room. specialize (ih ltac:(lra)).
  pose proof (cd_step m large j) as rel. rewrite S_INR in rel.
  pose proof (pos_INR j).
  apply Rmult_le_reg_r with (m+(INR j+1)); [lra|].
  rewrite rel. nra.
Qed.

Lemma cd_outside (n:nat) (large:(3<=n)%nat) :
   Rabs (2*cd_r (INR n) n)<1.
Proof.
  assert (real:3<=INR n).
  { pose proof (le_INR 3 n large). simpl in H. lra. }
  assert (cap:0<=2*INR n*cd_p (INR n) n<=1).
  { destruct n as [|j]; [lia|].
    pose proof (cd_prob _ real j ltac:(rewrite S_INR; lra)).
    pose proof (proj2 (cd_pos _ real j ltac:(rewrite S_INR; lra))).
    pose proof (cd_step _ real j). nra. }
  assert (ge:0<=cd_p (INR n) n).
  { apply Rmult_le_reg_l with (2*INR n); [lra|nra]. }
  assert (lt:2*cd_p (INR n) n*(INR n-1/2)^2<INR n-1/4).
  { apply Rmult_lt_reg_l with (INR n); [lra|].
    pose proof (Rmult_le_compat_r ((INR n-1/2)^2) _ _ ltac:(nra) (proj2 cap)).
    nra. }
  unfold cd_r, cd_den, cd_a.
  replace (2*(cd_p (INR n) n*(INR n-1/2)^2/((INR n-1/2)^2-INR n^2)))
    with (-(2*cd_p (INR n) n*(INR n-1/2)^2/(INR n-1/4))) by (field; nra).
  rewrite Rabs_Ropp, Rabs_right.
  - apply Rmult_lt_reg_r with (INR n-1/4); [lra|].
    replace (2*cd_p (INR n) n*(INR n-1/2)^2/(INR n-1/4)*(INR n-1/4))
      with (2*cd_p (INR n) n*(INR n-1/2)^2) by (field; lra).
    lra.
  - apply Rle_ge. unfold Rdiv. apply Rmult_le_pos.
    + apply Rmult_le_pos; nra.
    + apply Rlt_le, Rinv_0_lt_compat. lra.
Qed.

Definition cd_unit n i :=
  if Nat.eqb i n then Rabs (2*cd_r (INR n) n) else Rabs (cd_v (INR n) i).

Definition cd_gap (m x y:R) :=
  (y^2-x^2)/((1+25*x^2/m^2)*(1+25*y^2/m^2)).

Definition cd_cost n i :=
  let m := INR n in
  if Nat.eqb i n then cd_unit n i * cd_gap m (m-1/2) m else
  if Nat.eqb (S i) n then cd_unit n i * cd_gap m (INR i) (m-1/2)
  else cd_score m i.

Theorem cd_top n i (large:(3<=n)%nat) (idx:(0<i<=n)%nat) :
    cd_unit n i<1.
Proof.
  unfold cd_unit. destruct (Nat.eqb i n) eqn:eq.
  - apply cd_outside. assumption.
  - apply Nat.eqb_neq in eq. apply cd_risk; [|lia|].
    + pose proof (le_INR 3 n large). simpl in H. lra.
    + pose proof (le_INR (S i) n ltac:(lia)). rewrite S_INR in H. lra.
Qed.

Lemma cd_at_eight (i:nat) (idx:(0<i<=8)%nat) :
  cd_cost 8 i < cd_cost 8 0.
Proof.
  assert (one:cd_cost 8 0=64/89).
  { unfold cd_cost, cd_score. simpl. rewrite Rabs_R1. field. }
  rewrite one.
  destruct i as [|[|j]]; [lia| |].
  - assert (v:cd_v (INR 8) 1=179/221).
    { simpl. unfold cd_r, cd_den, cd_a. simpl. field. }
    unfold cd_cost, cd_score. cbn [Nat.eqb]. rewrite v, Rabs_right by (unfold Rge; lra).
    simpl. field_simplify. lra.
  - pose proof (cd_top 8 (S (S j)) ltac:(lia) idx) as bound.
    unfold cd_cost.
    assert (cases:(j=0 \/ j=1 \/ j=2 \/ j=3 \/ j=4 \/ j=5 \/ j=6)%nat) by lia.
    destruct cases as [->|[->|[->|[->|[->|[->| ->]]]]]].
    all: cbn [Nat.eqb]; unfold cd_score, cd_gap; unfold cd_unit in *;
      cbn [Nat.eqb] in *; cbn [INR] in *; lra.
Qed.

(** Degree sixteen is the last agreement in the positive even degrees.
    Index n here denotes the extra probe and the constant step has been
    omitted. The scores are magnitudes in the same units at every cut. *)
Theorem cd_last :
   (forall n i, (8<=n)%nat -> (0<i<=n)%nat -> cd_unit n i<cd_unit n 0) /\
   (forall i, (0<i<=8)%nat -> cd_cost 8 i<cd_cost 8 0) /\
   (forall n, (8<n)%nat -> cd_cost n 0<cd_cost n 1).
Proof.
  split.
  - intros n i h hi. destruct n as [|n]; [lia|].
    replace (cd_unit (S n) 0) with 1 by (change (1=Rabs 1); now rewrite Rabs_R1).
    apply cd_top; lia.
  - split; [exact cd_at_eight|].
    intros n h. assert (late:9<=INR n).
    { pose proof (le_INR 9 n h). simpl in H. lra. }
    destruct n as [|[|[|n]]]; try lia. cbn [cd_cost Nat.eqb].
    apply cd_after; exact late.
Qed.
