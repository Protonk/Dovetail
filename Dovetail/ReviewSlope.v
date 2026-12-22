(** Exact signed unit changes, in coordinates (constant, first change, curvature). *)
From Stdlib Require Import Reals Lra.
Open Scope R_scope.

Definition review_slope_change (d c x : R) := d+c*x.

Definition review_slope_private {T : Type} (review : R -> R -> R -> T) :=
  forall a d c, exists a0 a1 c1,
    c1 <> 0 /\ review a d c = review a0 d 0 /\
    review a d c = review a1 d c1.

Definition review_slope_success {T : Type} (sites : R -> Prop)
    (review : R -> R -> R -> T) :=
  forall x a d c a' d' c', sites x ->
    review a d c = review a' d' c' ->
    review_slope_change d c x = review_slope_change d' c' x ->
    (c=0 <-> c'=0).

Definition review_slope_discloses {T : Type} (review : R -> R -> R -> T) :=
  forall a d c a' d' c', review a d c = review a' d' c' -> d=d'.

(** Note: For real quadratics, suppose each review and first unit change $d$ allow both zero and nonzero curvature. If the review with a signed unit change at any nonzero real site settles vanishing of curvature, the review alone determines $d$. *)
Theorem review_slope_all_sites {T : Type} (review : R -> R -> R -> T)
    (privacy : review_slope_private review)
    (success : review_slope_success (fun x => x <> 0) review) :
    review_slope_discloses review.
Proof.
  intros a d c a' d' c' same.
  destruct (Req_EM_T d d') as [eq|ne]; [exact eq|].
  destruct (privacy a d c) as [a0 [a1 [v [vn [z n]]]]].
  destruct (privacy a' d' c') as [b0 [b1 [w [wn [z' n']]]]].
  assert (site : (d-d')/w <> 0).
  { intro e. apply ne. apply (Rmult_eq_reg_r (/w));
    [unfold Rdiv in e; nra|apply Rinv_neq_0_compat; exact wn]. }
  assert (changes : review_slope_change d 0 ((d-d')/w) =
                    review_slope_change d' w ((d-d')/w)).
  { unfold review_slope_change. field; exact wn. }
  assert (reviews : review a0 d 0 = review b1 d' w) by congruence.
  pose proof (success _ _ _ _ _ _ _ site reviews changes) as H.
  exfalso. apply wn. apply H. reflexivity.
Qed.

Definition review_slope_special (y a d c : R) : Prop :=
  (d=0 /\ c= /y) \/ (d=1 /\ c= - /y) \/
  ((d=0 \/ d=1) /\ a=0 /\ c=0).

Definition review_slope_rival (y a d c : R) : option R :=
  if Req_EM_T d 0 then
    if Req_EM_T c (/y) then None else
    if Req_EM_T a 0 then if Req_EM_T c 0 then None else Some d else Some d
  else if Req_EM_T d 1 then
    if Req_EM_T c (- /y) then None else
    if Req_EM_T a 0 then if Req_EM_T c 0 then None else Some d else Some d
  else Some d.

Lemma review_slope_rival_special y a d c :
  review_slope_rival y a d c = None <-> review_slope_special y a d c.
Proof.
  unfold review_slope_rival, review_slope_special.
  repeat destruct Req_EM_T; simpl; split; intro H; try discriminate; try tauto;
    try (exfalso; intuition lra); try (f_equal; lra).
Qed.

Lemma review_slope_rival_ordinary y a d c r :
  review_slope_rival y a d c = Some r -> d=r.
Proof.
  unfold review_slope_rival. repeat destruct Req_EM_T; congruence.
Qed.

Lemma review_slope_special_change y a d c x (yn : y<>0)
    (xn : x<>0) (xy : x<>y) (special : review_slope_special y a d c) :
    (review_slope_change d c x = 0 \/ review_slope_change d c x = 1) <-> c=0.
Proof.
  unfold review_slope_special in special.
  assert (inv : /y <> 0) by (apply Rinv_neq_0_compat; exact yn).
  assert (prod : (/y)*y=1) by (apply Rinv_l; exact yn).
  destruct special as [[-> ->]|[[-> ->]|[[-> | ->] [_ ->]]]];
    unfold review_slope_change; split; intro H;
    try (left; ring); try (right; ring); try reflexivity;
    try (exfalso; lra).
  all: destruct H as [H|H]; exfalso.
  all: first [apply xn; apply (Rmult_eq_reg_r (/y)); [nra|exact inv] |
              apply xy; apply (Rmult_eq_reg_r (/y)); [nra|exact inv]].
Qed.

(** Note: Omitting any one nonzero real site permits a review preserving both first answers and settling vanishing of curvature at every remaining nonzero site, while leaving two first changes possible. *)
Theorem review_slope_missing_site (y : R) (yn : y<>0) :
  review_slope_private (review_slope_rival y) /\
  review_slope_success (fun x => x<>0 /\ x<>y) (review_slope_rival y) /\
  ~ review_slope_discloses (review_slope_rival y).
Proof.
  assert (inv : /y <> 0) by (apply Rinv_neq_0_compat; exact yn).
  split.
  - intros a d c.
    destruct (review_slope_rival y a d c) as [r|] eqn:obs.
    + assert (eq : d=r) by (eapply review_slope_rival_ordinary; eauto).
      subst r. exists 1, 1, (2*/y). split; [lra|].
      split; symmetry;
        destruct (review_slope_rival y 1 d _) as [r|] eqn:E;
        try (eapply review_slope_rival_ordinary in E; now subst r);
        apply review_slope_rival_special in E;
        unfold review_slope_special in E; intuition lra.
    + apply review_slope_rival_special in obs.
      assert (d=0 \/ d=1) by (unfold review_slope_special in obs; tauto).
      destruct H as [-> | ->].
      * exists 0, 0, (/y). split; [exact inv|].
        split; symmetry; apply review_slope_rival_special;
          unfold review_slope_special; tauto.
      * exists 0, 0, (- /y). split; [lra|].
        split; symmetry; apply review_slope_rival_special;
          unfold review_slope_special; tauto.
  - split.
    + intros x a d c a' d' c' [xn xy] same changes.
      destruct (review_slope_rival y a d c) as [r|] eqn:obs.
      * assert (eq : d=r) by (eapply review_slope_rival_ordinary; eauto).
        assert (eq' : d'=r).
        { eapply review_slope_rival_ordinary. symmetry; exact same. }
        assert (c=c').
        { apply (Rmult_eq_reg_r x); [unfold review_slope_change in changes; nra|exact xn]. }
        now subst c'.
      * assert (s : review_slope_special y a d c) by (apply review_slope_rival_special; exact obs).
        assert (s' : review_slope_special y a' d' c') by (apply review_slope_rival_special; symmetry; exact same).
        rewrite <- (review_slope_special_change y a d c x yn xn xy s).
        rewrite <- (review_slope_special_change y a' d' c' x yn xn xy s').
        now rewrite changes.
    + intro H.
      assert (z : review_slope_rival y 0 0 0 = None) by
        (apply review_slope_rival_special; unfold review_slope_special; tauto).
      assert (o : review_slope_rival y 0 1 0 = None) by
        (apply review_slope_rival_special; unfold review_slope_special; tauto).
      specialize (H 0 0 0 0 1 0 ltac:(congruence)). lra.
Qed.

Lemma review_slope_publish_first :
  review_slope_private (fun _ d _ => d) /\
  review_slope_success (fun x => x<>0) (fun _ d _ => d).
Proof.
  split.
  - intros a d c. exists 0, 0, 1. split; [lra|auto].
  - intros x a d c a' d' c' xn same changes. subst d'.
    unfold review_slope_change in changes.
    assert (c=c') by (apply (Rmult_eq_reg_r x); [lra|exact xn]).
    now subst c'.
Qed.

(** Note: For an even quadratic gap the signed unit change at site $x$ settles whether curvature vanishes exactly when $x$ is different from $-1/2$, and the first change at zero already settles it. *)
Theorem review_slope_reflection (x : R) :
  (forall c, review_slope_change (c/2) c x = 0 <-> c=0) <-> x<> -1/2.
Proof.
  split.
  - intros H eq. subst x. specialize (H 1). assert (e : review_slope_change (1/2) 1 (-1/2)=0) by
      (unfold review_slope_change; field). apply H in e. lra.
  - intros xn c. unfold review_slope_change. split; intro H; [|subst c; field].
    assert (factor : c*(x+1/2)=0) by nra.
    apply Rmult_integral in factor. destruct factor; lra.
Qed.
