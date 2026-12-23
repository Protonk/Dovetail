(** Comparison of symmetrized occurrence counts and inward end counts. *)
From Stdlib Require Import List Bool Lia.
Import ListNotations.

Section EndComparison.
Variables Q R E F : list bool -> nat.
Hypothesis Q_sym : forall p, Q (rev p) = Q p.
Hypothesis R_sym : forall p, R (rev p) = R p.
Hypothesis Q_extend : forall p, Q (false::p) + Q (true::p) + E p = Q p.
Hypothesis R_extend : forall p, R (false::p) + R (true::p) + F p = R p.
Hypothesis empty_equal : Q [] = R [].
Hypothesis zero_equal : Q [false] = R [false].
Hypothesis one_equal : Q [true] = R [true].

Lemma turnpike_zero_extension p :
  Q p = R p -> E p = F p -> Q (true::p) = R (true::p) ->
  Q (false::p) = R (false::p).
Proof.
  intros. specialize (Q_extend p). specialize (R_extend p). lia.
Qed.

Lemma turnpike_reverse_comparison p :
  Q (rev p) = R (rev p) -> Q p = R p.
Proof. now rewrite Q_sym, R_sym. Qed.

Definition turnpike_one_ends k :=
  forall p, length (true::p++[true]) <= k ->
    Q (true::p++[true]) = R (true::p++[true]).

Lemma turnpike_one_zero k
    (ones:turnpike_one_ends k)
    (ends:forall p, length p < k -> E p = F p)
    p (bound:length (false::p++[true]) <= k)
    (short:Q (p++[true]) = R (p++[true])) :
    Q (false::p++[true]) = R (false::p++[true]).
Proof.
  apply turnpike_zero_extension; [exact short|apply ends|apply ones].
  all: simpl in *; lia.
Qed.

(** Note: For two natural-valued symmetric strip profiles satisfying the extension identities with their respective inward-end profiles, given equal empty and singleton counts, equality through length $k$ is equivalent to equality on strips of length two through $k$ with both ends equal to one and on all inward-end counts of length below $k$. *)
Theorem turnpike_ends k :
  (forall p, length p <= k -> Q p = R p) <->
  (turnpike_one_ends k /\ forall p, length p < k -> E p = F p).
Proof.
  split.
  - intro same. split.
    + exact (fun p h => same _ h).
    + intros p bound.
      specialize (Q_extend p). specialize (R_extend p).
      pose proof (same p ltac:(lia)).
      pose proof (same (false::p) ltac:(simpl; lia)).
      pose proof (same (true::p) ltac:(simpl; lia)).
      lia.
  - intros [ones ends].
    assert (bounded : forall n p, length p <= n -> n <= k -> Q p = R p).
    { induction n as [|n ih]; intros p len nk.
      - destruct p; [exact empty_equal|simpl in len; lia].
      - destruct p as [|b p]; [exact empty_equal|].
        destruct p as [|c rest].
        + destruct b; [exact one_equal|exact zero_equal].
        + assert (shorter:forall q, length q <= n -> Q q = R q).
          { intros q hq. apply ih; lia. }
          remember (c::rest) as tail eqn:htail.
          clear htail c rest.
          destruct (rev tail) as [|d mid] eqn:hrev.
          { apply (f_equal (@length bool)) in hrev.
            rewrite length_rev in hrev.
            destruct tail; simpl in *; [destruct b; assumption|lia]. }
          assert (tail_eq:tail = rev mid ++ [d]).
          { apply (f_equal (@rev bool)) in hrev.
            rewrite rev_involutive in hrev. exact hrev. }
          subst tail. simpl in len.
          rewrite length_app, length_rev in len. simpl in len.
          destruct b,d.
          * apply ones. simpl. rewrite length_app, length_rev. simpl. lia.
          * apply turnpike_reverse_comparison.
            simpl. rewrite rev_app_distr, rev_involutive. simpl.
            apply (turnpike_one_zero k ones ends mid).
            -- simpl. rewrite length_app. simpl. lia.
            -- apply shorter. rewrite length_app. simpl. lia.
          * apply (turnpike_one_zero k ones ends (rev mid)).
            -- simpl. rewrite length_app, length_rev. simpl. lia.
            -- apply shorter. rewrite length_app, length_rev. simpl. lia.
          * apply turnpike_zero_extension.
            -- apply shorter. rewrite length_app, length_rev. simpl. lia.
            -- apply ends. rewrite length_app, length_rev. simpl. lia.
            -- apply turnpike_reverse_comparison.
               simpl. rewrite rev_app_distr, rev_involutive. simpl.
               apply (turnpike_one_zero k ones ends mid).
               ++ simpl. rewrite length_app. simpl. lia.
               ++ apply shorter. rewrite length_app. simpl. lia.
    }
    intros p h. apply (bounded k); lia.
Qed.
End EndComparison.

(** An oriented prefix matches only when all its positions exist. *)
Fixpoint turnpike_prefix (p word:list bool) : nat :=
  match p,word with
  | [],_ => 1
  | b::p',c::word' => if Bool.eqb b c then turnpike_prefix p' word' else 0
  | _,[] => 0
  end.

(** Every suffix is tested, including the empty suffix for the
    empty pattern. This counts overlapping occurrences. *)
Fixpoint turnpike_occ (p word:list bool) : nat :=
  match word with
  | [] => turnpike_prefix p []
  | _::word' => turnpike_prefix p word + turnpike_occ p word'
  end.

Lemma turnpike_occ_extension p word :
  turnpike_occ (false::p) word + turnpike_occ (true::p) word +
    turnpike_prefix p word = turnpike_occ p word.
Proof.
  induction word as [|b rest ih].
  - reflexivity.
  - destruct b; simpl in *; lia.
Qed.

Definition turnpike_word_Q word p :=
  turnpike_occ p word + turnpike_occ p (rev word).

Definition turnpike_word_E word p :=
  turnpike_prefix p word + turnpike_prefix p (rev word).

Theorem turnpike_word_extension word p :
  turnpike_word_Q word (false::p) + turnpike_word_Q word (true::p) +
    turnpike_word_E word p = turnpike_word_Q word p.
Proof.
  unfold turnpike_word_Q, turnpike_word_E.
  pose proof (turnpike_occ_extension p word).
  pose proof (turnpike_occ_extension p (rev word)).
  lia.
Qed.

Definition turnpike_exact (p word:list bool) : nat :=
  if list_eq_dec Bool.bool_dec p word then 1 else 0.

Lemma turnpike_exact_cons b c p word :
  turnpike_exact (b::p) (c::word) =
    if Bool.eqb b c then turnpike_exact p word else 0.
Proof.
  unfold turnpike_exact.
  destruct b,c; simpl;
    repeat destruct (list_eq_dec Bool.bool_dec _ _);
    try reflexivity; congruence.
Qed.

Lemma turnpike_exact_reverse p word :
  turnpike_exact (rev p) (rev word) = turnpike_exact p word.
Proof.
  unfold turnpike_exact.
  repeat destruct (list_eq_dec Bool.bool_dec _ _); try reflexivity.
  - apply (f_equal (@rev bool)) in e. now rewrite !rev_involutive in e.
  - subst. contradiction.
Qed.

Lemma turnpike_prefix_append p word b :
  turnpike_prefix p (word++[b]) =
    turnpike_prefix p word + turnpike_exact p (word++[b]).
Proof.
  revert p. induction word as [|c word ih]; intro p.
  - destruct p as [|d [|e rest]]; destruct b; try destruct d; try destruct e;
      reflexivity.
  - destruct p as [|d p].
    + reflexivity.
    + simpl app. rewrite turnpike_exact_cons.
      simpl turnpike_prefix. destruct (Bool.eqb d c).
      * apply ih.
      * reflexivity.
Qed.

Lemma turnpike_occ_append p word b :
  turnpike_occ p (word++[b]) =
    turnpike_occ p word + turnpike_prefix (rev p) (rev (word++[b])).
Proof.
  induction word as [|c word ih].
  - destruct p as [|d [|e rest]].
    + reflexivity.
    + destruct b,d; reflexivity.
    + simpl rev.
      destruct (rev rest) as [|f [|g tail]]; destruct b,d,e; try destruct f; reflexivity.
  - change (turnpike_prefix p ((c::word)++[b]) +
      turnpike_occ p (word++[b]) =
      turnpike_prefix p (c::word) + turnpike_occ p word +
      turnpike_prefix (rev p) (rev ((c::word)++[b]))).
    rewrite ih, turnpike_prefix_append.
    change (rev ((c::word)++[b])) with (rev (word++[b]) ++ [c]).
    rewrite turnpike_prefix_append.
    change (rev (word++[b]) ++ [c]) with (rev ((c::word)++[b])).
    rewrite turnpike_exact_reverse. lia.
Qed.

Theorem turnpike_occ_reverse p word :
  turnpike_occ p (rev word) = turnpike_occ (rev p) word.
Proof.
  induction word as [|b word ih].
  - destruct p as [|b p]; [reflexivity|].
    simpl. destruct (rev p); reflexivity.
  - simpl rev. rewrite turnpike_occ_append, ih.
    rewrite rev_app_distr, rev_involutive. simpl.
    lia.
Qed.

Lemma turnpike_word_sym word p :
  turnpike_word_Q word (rev p) = turnpike_word_Q word p.
Proof.
  unfold turnpike_word_Q.
  rewrite !turnpike_occ_reverse, rev_involutive. lia.
Qed.

Corollary turnpike_word_ends word other k
    (empty : turnpike_word_Q word [] = turnpike_word_Q other [])
    (zero : turnpike_word_Q word [false] = turnpike_word_Q other [false])
    (one : turnpike_word_Q word [true] = turnpike_word_Q other [true]) :
  (forall p, length p <= k -> turnpike_word_Q word p = turnpike_word_Q other p) <->
  (turnpike_one_ends (turnpike_word_Q word) (turnpike_word_Q other) k /\
   forall p, length p < k -> turnpike_word_E word p = turnpike_word_E other p).
Proof.
  apply turnpike_ends; try apply turnpike_word_sym;
    try apply turnpike_word_extension; assumption.
Qed.
