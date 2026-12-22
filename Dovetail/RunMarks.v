(** Cut a string between numbered visits. Delete the names of both
    endpoints before giving the amount to the reader. *)
From Stdlib Require Import Reals Lra List Lia PeanoNat Permutation.
Import ListNotations.
Open Scope R_scope.

Section OneRuler.
Variable U:nat -> R.
Variable N:nat.
Hypothesis positive : 0 < U N.
Hypothesis half : forall i, (i<N)%nat -> 2*U (S i) <= U i.

Lemma mark_reserve i (hi:(i<=N)%nat) : U N <= U i.
Proof.
  remember (N-i)%nat as d eqn:h. revert i hi h.
  induction d as [|d ih]; intros i hi h.
  - replace i with N by lia. lra.
  - specialize (ih (S i) ltac:(lia) ltac:(lia)).
    pose proof (half i ltac:(lia)). lra.
Qed.

Lemma mark_jump i j (h:(i<j<=N)%nat) : 2*U j <= U i.
Proof.
  destruct h as [ij bound]. induction ij as [|j lt ih].
  - apply half. lia.
  - specialize (ih ltac:(lia)).
    pose proof (half j ltac:(lia)).
    pose proof (mark_reserve (S j) bound). lra.
Qed.

Lemma earlier_mark i j k l (a:(i<j<=N)%nat) (b:(k<l<=N)%nat) (c:(i<k)%nat) :
  U N + (U k-U l) <= U i-U j.
Proof.
  pose proof (mark_jump _ _ a).
  pose proof (mark_jump i k ltac:(lia)).
  pose proof (mark_reserve l ltac:(lia)). lra.
Qed.

(** Note: On a finite schedule with positive last reserve $u$ and each reserve at least twice the next, different pairs of marks give absolute lengths at least $u$ apart. *)
Theorem marked_separation i j k l (a:(i<j<=N)%nat) (b:(k<l<=N)%nat) :
  (i=k /\ j=l) \/ U N <= Rabs ((U i-U j)-(U k-U l)).
Proof.
  pose proof (Rle_abs ((U i-U j)-(U k-U l))).
  pose proof (Rle_abs (-((U i-U j)-(U k-U l)))) as neg.
  rewrite Rabs_Ropp in neg.
  destruct (Nat.lt_trichotomy i k) as [lt|[eq|gt]].
  - right. pose proof (earlier_mark i j k l a b lt). lra.
  - subst k. destruct (Nat.lt_trichotomy j l) as [lt|[eq|gt]].
    + right. pose proof (mark_jump j l ltac:(lia)).
      pose proof (mark_reserve l ltac:(lia)). lra.
    + now left.
    + right. pose proof (mark_jump l j ltac:(lia)).
      pose proof (mark_reserve j ltac:(lia)). lra.
  - right. pose proof (earlier_mark k l i j b a gt). lra.
Qed.

(** Note: On the same positive schedule through visit $N$, with each reserve at least twice the next, a reading within $e$ of two lengths identifies the same endpoints if $2e$ is below the last reserve. *)
Theorem marked_precision i j k l (a:(i<j<=N)%nat) (b:(k<l<=N)%nat)
   x e (fine:2*e<U N)
   (f:Rabs (x-(U i-U j))<=e) (g:Rabs (x-(U k-U l))<=e) : i=k /\ j=l.
Proof.
  destruct (marked_separation i j k l a b) as [done|apart]; [assumption|].
  unfold Rabs in *. repeat destruct Rcase_abs; lra.
Qed.
End OneRuler.

Open Scope nat_scope.

(** If the first multiplier is 12 and all later ones are 4, the
    denominator of a reset share has the extra factor 9 exactly once
    when starting at zero. Durations are positive. *)
Definition reset_denominator i d := if Nat.eqb i 0 then 9*16^d else 16^d.

Lemma plain_remainder d : 16^d mod 3=1.
Proof.
  induction d as [|d ih]; [reflexivity|].
  rewrite Nat.pow_succ_r by lia. rewrite Nat.Div0.mul_mod. rewrite ih. reflexivity.
Qed.

(** Note: For a block of $d$ visits the integers $9\cdot16^d$ at start zero and $16^d$ at positive starts are distinguished exactly by divisibility by three. *)
Theorem origin_factor i d : Nat.divide 3 (reset_denominator i d) <-> i=0.
Proof.
  destruct i as [|i].
  - split; [auto|]. intro. exists (3*16^d). unfold reset_denominator.
    rewrite Nat.eqb_refl. ring.
  - change (Nat.divide 3 (16^d) <-> S i=0).
    rewrite <- Nat.Lcm0.mod_divide. rewrite plain_remainder. lia.
Qed.

Definition denominators (blocks:list (nat*nat)) :=
  map (fun z => reset_denominator (fst z) (snd z)) blocks.

(** Note: In any file of blocks using these denominators, $9\cdot16^d$ occurs exactly when the file includes the block starting at zero of duration $d$. *)
Theorem first_row blocks d :
  In (9*16^d) (denominators blocks) <-> In (0,d) blocks.
Proof.
  unfold denominators. rewrite in_map_iff. split.
  - intros [[i e] [eq ok]]. cbn [fst snd] in eq.
    assert (z:i=0).
    { apply (proj1 (origin_factor i e)). rewrite eq. exists (3*16^d). ring. }
    subst i. change (9*16^e=9*16^d) in eq.
    assert (p:16^e=16^d) by lia.
    apply Nat.pow_inj_r in p; [now subst e|lia].
  - intro ok. exists (0,d). auto.
Qed.

(** Two complete inventories. Marks are increasing, the first run is
    on the left. Count every pair, even if several distances coincide. *)
Definition first_marks := [0;1;3;4;5;10;12;14;17].
Definition next_marks := [0;1;3;8;10;12;13;14;17].

Fixpoint run_insert (x:nat) (xs:list nat) :=
  match xs with
  | [] => [x]
  | y::ys => if x <=? y then x::xs else y::run_insert x ys
  end.
Definition run_sort (xs:list nat) := fold_right run_insert [] xs.

Fixpoint run_intervals (xs:list nat) :=
  match xs with
  | [] => []
  | x::ys => map (fun y => y-x) ys ++ run_intervals ys
  end.

Fixpoint alternating_gaps (xs:list nat) : list nat * list nat :=
  match xs with
  | x::((y::_) as ys) =>
    let '(r,l) := alternating_gaps ys in ((y-x)::l, r)
  | _ => ([],[])
  end.

Definition by_envelope xs :=
  let '(l,r) := alternating_gaps xs in (run_sort l, run_sort r).

Definition postmark_cost n (xs:list nat) :=
  fold_right Nat.min n (map (fun i => Nat.max i (n-i)) xs).

(** Note: The two lists of nine marks give equal bags of all 36 distances and equal sorted runs for each envelope. Their least errors using a mark are 10 and 9. *)
Theorem postmark_price :
  run_sort (run_intervals first_marks) = run_sort (run_intervals next_marks) /\
  by_envelope first_marks = ([1;1;2;5],[1;2;2;3]) /\
  by_envelope next_marks = by_envelope first_marks /\
  postmark_cost 17 first_marks = 10 /\ postmark_cost 17 next_marks = 9.
Proof. vm_compute. repeat split. Qed.

(** Each list begins at zero. The two totals are both 9a+4b.
    Adjacent gaps are (a,b,a,a,3a+b,b,2a,a+b) and
    (a,b,3a+b,2a,b,a,a,a+b). *)
Definition early_marks a b :=
  [0; a; a+b; 2*a+b; 3*a+b; 6*a+2*b; 6*a+3*b; 8*a+3*b; 9*a+4*b].
Definition late_marks a b :=
  [0; a; a+b; 4*a+2*b; 6*a+2*b; 6*a+3*b; 7*a+3*b; 8*a+3*b; 9*a+4*b].

(** Match the first remaining length to one equal length in the other
    file. Removing precisely that occurrence preserves multiplicity. *)
Local Ltac find_amount x l r :=
  lazymatch r with
  | ?y :: ?ys =>
    first [ let h := fresh in
            assert (h:x=y) by lia;
            let tail := eval cbv [app] in (l ++ ys) in
            eapply Permutation_trans with (l':=y::tail);
            [ try rewrite h at 1; clear h; apply perm_skip
            | exact (Permutation_middle l ys y) ]
          | let next := eval cbv [app] in (l ++ [y]) in find_amount x next ys ]
  end.

Local Ltac match_amounts :=
  repeat lazymatch goal with
  | |- Permutation (?x::_) ?ys => find_amount x (@nil nat) ys
  end; apply Permutation_refl.

(** Note: For all positive integers $a,b$ the two lists of nine marks in the family have the same 36 distances, counting repetitions. *)
Theorem matched_blocks a b (pa:0<a) (pb:0<b) :
  Permutation (run_intervals (early_marks a b)) (run_intervals (late_marks a b)).
Proof.
  cbv beta iota delta [early_marks late_marks run_intervals map app].
  match_amounts.
Qed.

Lemma early_gaps a b :
  alternating_gaps (early_marks a b) =
    ([a;a;3*a+b;2*a],[b;a;b;a+b]).
Proof.
  cbv beta iota delta [alternating_gaps early_marks].
  repeat (first [ solve [lia] | progress f_equal ]).
Qed.

Lemma late_gaps a b :
  alternating_gaps (late_marks a b) =
    ([a;3*a+b;b;a],[b;2*a;a;a+b]).
Proof.
  cbv beta iota delta [alternating_gaps late_marks].
  repeat (first [ solve [lia] | progress f_equal ]).
Qed.

Definition paired_runs xs ys :=
  Permutation (fst (alternating_gaps xs)) (fst (alternating_gaps ys)) /\
  Permutation (snd (alternating_gaps xs)) (snd (alternating_gaps ys)).

Lemma both_inventories a b :
  paired_runs (early_marks a b) (late_marks a b) <-> b=2*a.
Proof.
  unfold paired_runs. rewrite early_gaps, late_gaps. cbn [fst snd].
  split.
  - intros [e _]. apply Permutation_cons_inv in e.
    pose proof (Permutation_trans (perm_swap _ _ _) e) as f.
    apply Permutation_cons_inv in f.
    pose proof (Permutation_trans f (perm_swap _ _ _)) as g.
    apply Permutation_cons_inv in g. symmetry. now apply Permutation_length_1.
  - intros ->. split; match_amounts.
Qed.

Lemma postmark_exact n xs r (cap:r<=n)
  (small:forall x, In x xs -> r<=x \/ r<=n-x)
  (attain:exists x, In x xs /\ x<=r /\ n-x<=r) :
  postmark_cost n xs=r.
Proof.
  unfold postmark_cost. apply Nat.le_antisymm.
  - destruct attain as [x [mem [lo hi]]].
    clear small. induction xs as [|y ys ih]; [contradiction|].
    destruct mem as [e|mem]; cbn [fold_right map].
    + eapply Nat.le_trans; [apply Nat.le_min_l|]. subst y. lia.
    + eapply Nat.le_trans; [apply Nat.le_min_r|now apply ih].
  - clear attain. induction xs as [|x ys ih]; [assumption|].
    cbn [fold_right map]. apply Nat.min_glb.
    + specialize (small x (or_introl eq_refl)). lia.
    + apply ih. intros y hy. apply small. now right.
Qed.

(** Note: The separate run inventories agree precisely for $b=2a$. The two least marked errors for positive $a,b$ are $6a+2b$ and $5a+2b$. *)
Theorem priced_runs a b (pa:0<a) (pb:0<b) :
  (paired_runs (early_marks a b) (late_marks a b) <-> b=2*a) /\
  postmark_cost (9*a+4*b) (early_marks a b)=6*a+2*b /\
  postmark_cost (9*a+4*b) (late_marks a b)=5*a+2*b.
Proof.
  split; [apply both_inventories|].
  split; apply postmark_exact; try lia.
  - cbn [early_marks In]. intros x h. intuition lia.
  - exists (6*a+2*b). cbn [early_marks In]. intuition lia.
  - cbn [late_marks In]. intros x h. intuition lia.
  - exists (4*a+2*b). cbn [late_marks In]. intuition lia.
Qed.
