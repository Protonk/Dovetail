From Stdlib Require Import List Arith Lia Sorting.Sorted Sorting.Permutation.
Import ListNotations.

(** A finite universe of ordered sublists of a given length. *)
Fixpoint tf_choose (universe : list nat) (k : nat) : list (list nat) :=
  match k with
  | 0 => [[]]
  | S j =>
    match universe with
    | [] => []
    | x::xs => map (cons x) (tf_choose xs j) ++ tf_choose xs (S j)
    end
  end.

Lemma tf_choose_complete u xs :
  StronglySorted lt u ->
  StronglySorted lt xs ->
  (forall x, In x xs -> In x u) ->
  In xs (tf_choose u (length xs)).
Proof.
  revert xs.
  induction u as [|a u IH]; intros xs Hu Hs Hsub.
  - destruct xs; cbn; auto. exfalso. specialize (Hsub n (or_introl eq_refl)).
    exact Hsub.
  - destruct xs as [|b xs]; [cbn; auto|].
    inversion Hu as [|? ? Hu' Ha]; subst.
    inversion Hs as [|? ? Hs' Hb]; subst.
    cbn [length tf_choose]. apply in_or_app.
    destruct (Nat.eq_dec a b) as [->|Hneq].
    + left. apply in_map. apply IH; auto.
      intros x Hx. specialize (Hsub x (or_intror Hx)).
      apply Forall_forall with (x:=x) in Hb; auto.
      destruct Hsub as [He|Hin]; [lia|assumption].
    + right. apply IH; auto.
      intros x Hx. pose proof (Hsub x Hx) as Hxu.
      destruct Hxu as [He|Hin]; [|assumption].
      subst x. destruct Hx as [He|Hin]; [congruence|].
      apply Forall_forall with (x:=a) in Hb; auto.
      assert (In b (a::u)) as Hbu by (apply Hsub; now left).
      destruct Hbu as [He|Hbu]; [congruence|].
      apply Forall_forall with (x:=b) in Ha; auto. lia.
Qed.

Definition tf_universe := [1;2;3;4;5;6;7;8;9;10;11;12;13;14;15;16].
Definition tf_marks (xs : list nat) := 0 :: xs ++ [17].

Fixpoint tf_distances (xs : list nat) : list nat :=
  match xs with
  | [] => []
  | x::ys => map (fun y => y-x) ys ++ tf_distances ys
  end.

Fixpoint tf_insert (x : nat) (xs : list nat) : list nat :=
  match xs with
  | [] => [x]
  | y::ys => if x <=? y then x::xs else y::tf_insert x ys
  end.
Definition tf_bag xs := fold_right tf_insert [] (tf_distances xs).
Lemma tf_insert_permutation x xs :
  Permutation (tf_insert x xs) (x::xs).
Proof.
  induction xs as [|y ys IH]; cbn; [reflexivity|].
  destruct (x <=? y); [reflexivity|].
  etransitivity; [apply perm_skip, IH|apply perm_swap].
Qed.

Lemma tf_sort_permutation xs :
  Permutation (fold_right tf_insert [] xs) xs.
Proof.
  induction xs as [|x xs IH]; cbn; [reflexivity|].
  etransitivity; [apply tf_insert_permutation|now apply perm_skip].
Qed.

Lemma tf_sorted_unique xs ys :
  StronglySorted le xs -> StronglySorted le ys ->
  Permutation xs ys -> xs = ys.
Proof.
  revert ys.
  induction xs as [|x xs IH]; intros ys Hx Hy Hp.
  - apply Permutation_nil in Hp. congruence.
  - destruct ys as [|y ys].
    { apply Permutation_sym, Permutation_nil in Hp. discriminate. }
    inversion Hx as [|? ? Hxs Hxl]; subst.
    inversion Hy as [|? ? Hys Hyl]; subst.
    assert (In x (y::ys)) as Hxy.
    { apply (Permutation_in x Hp). now left. }
    assert (In y (x::xs)) as Hyx.
    { apply (Permutation_in y (Permutation_sym Hp)). now left. }
    assert (x <= y) as Hle.
    { destruct Hyx as [->|H]; auto. now apply Forall_forall with (x:=y) in Hxl. }
    assert (y <= x) as Hge.
    { destruct Hxy as [->|H]; auto. now apply Forall_forall with (x:=x) in Hyl. }
    assert (x=y) by lia. subst y.
    f_equal. apply IH; auto. now apply Permutation_cons_inv in Hp.
Qed.

Lemma tf_insert_sorted x xs :
  StronglySorted le xs -> StronglySorted le (tf_insert x xs).
Proof.
  intros H. induction H as [|y ys Hs IH Hall]; cbn.
  - repeat constructor.
  - destruct (x <=? y) eqn:Hxy.
    + apply Nat.leb_le in Hxy. constructor; [constructor; assumption|].
      constructor; [assumption|].
      apply Forall_forall. intros z Hz.
      apply Forall_forall with (x:=z) in Hall; auto. lia.
    + apply Nat.leb_gt in Hxy. constructor; [assumption|].
      apply Forall_forall. intros z Hz.
      apply (Permutation_in z (tf_insert_permutation x ys)) in Hz.
      destruct Hz as [->|Hz]; [lia|].
      now apply Forall_forall with (x:=z) in Hall.
Qed.

Lemma tf_sort_sorted xs :
  StronglySorted le (fold_right tf_insert [] xs).
Proof.
  induction xs as [|x xs IH]; cbn; [constructor|].
  now apply tf_insert_sorted.
Qed.

Definition tf_slips :=
  [1;1;1;2;2;2;2;3;3;3;4;4;4;5;5;5;6;7;7;7;8;9;9;9;
   10;10;11;11;12;12;13;13;14;14;16;17].

Lemma tf_bag_spec xs :
  tf_bag xs = tf_slips <-> Permutation (tf_distances xs) tf_slips.
Proof.
  unfold tf_bag. split.
  - intro H. rewrite <- H. apply Permutation_sym, tf_sort_permutation.
  - intro H. apply tf_sorted_unique.
    + apply tf_sort_sorted.
    + unfold tf_slips. repeat constructor; lia.
    + etransitivity; [apply tf_sort_permutation|assumption].
Qed.

Fixpoint tf_eqb (xs ys : list nat) : bool :=
  match xs, ys with
  | [], [] => true
  | x::xs, y::ys => (x =? y) && tf_eqb xs ys
  | _, _ => false
  end.

Lemma tf_eqb_spec xs ys : tf_eqb xs ys = true <-> xs = ys.
Proof.
  revert ys. induction xs as [|x xs IH]; intros [|y ys]; cbn;
    try (split; congruence).
  rewrite Bool.andb_true_iff, Nat.eqb_eq, IH. split.
  - intros [-> ->]. reflexivity.
  - intro H. injection H; auto.
Qed.

Definition tf_candidates :=
  [[1;3;4;5;10;12;14]; [1;3;8;10;12;13;14];
   [3;4;5;7;9;14;16]; [3;5;7;12;13;14;16]].

Lemma tf_search :
  filter (fun xs => tf_eqb (tf_bag (tf_marks xs)) tf_slips)
    (tf_choose tf_universe 7) = tf_candidates.
Proof. vm_compute. reflexivity. Qed.

Lemma tf_sorted_universe : StronglySorted lt tf_universe.
Proof.
  unfold tf_universe. repeat constructor; lia.
Qed.

(** Note: Among seven strictly increasing interior marks from 1 through 16, the file of 36 distances with endpoints 0 and 17 admits precisely the four stated rulers, counting reflections. *)
Theorem turnpike_file_exhaustive xs
  (len : length xs = 7) (sorted : StronglySorted lt xs)
  (inside : forall x, In x xs -> 1 <= x <= 16) :
  Permutation (tf_distances (tf_marks xs)) tf_slips <-> In xs tf_candidates.
Proof.
  assert (In xs (tf_choose tf_universe 7)) as Hchoose.
  { rewrite <- len. apply tf_choose_complete; auto using tf_sorted_universe.
    intros x Hx. specialize (inside x Hx).
    unfold tf_universe. cbn [In]. lia. }
  rewrite <- tf_bag_spec, <- tf_search, filter_In, tf_eqb_spec. tauto.
Qed.

Definition tf_cost xs :=
  fold_right Nat.min 17 (map (fun p => Nat.max p (17-p)) xs).

(** Note: The four rulers have least marked costs 10, 9, 9 and 10 respectively. *)
Theorem turnpike_file_prices :
  map (fun xs => tf_cost (tf_marks xs)) tf_candidates = [10;9;9;10].
Proof. reflexivity. Qed.

Lemma tf_candidates_domain xs :
  In xs tf_candidates ->
  length xs = 7 /\ StronglySorted lt xs /\
  (forall x, In x xs -> 1 <= x <= 16).
Proof.
  unfold tf_candidates. cbn [In].
  intros [<-|[<-|[<-|[<-|[]]]]].
  all: split; [reflexivity|].
  all: split; [repeat constructor; lia|intros x H; cbn [In] in H; lia].
Qed.

Corollary tf_file_exact xs :
  length xs = 7 /\ StronglySorted lt xs /\
  (forall x, In x xs -> 1 <= x <= 16) /\
  Permutation (tf_distances (tf_marks xs)) tf_slips
  <-> In xs tf_candidates.
Proof.
  split.
  - intros [Hlen [Hsorted [Hinside Hbag]]].
    now apply (turnpike_file_exhaustive xs Hlen Hsorted Hinside).
  - intro H. destruct (tf_candidates_domain xs H) as [Hlen [Hsorted Hinside]].
    split; [exact Hlen|]. split; [exact Hsorted|]. split; [exact Hinside|].
    now apply (turnpike_file_exhaustive xs Hlen Hsorted Hinside).
Qed.
