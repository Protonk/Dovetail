From Stdlib Require Import List Bool Lia.
Import ListNotations.

Fixpoint turnpike_changes_from (b : bool) (s : list bool) : list bool :=
  match s with
  | [] => []
  | c::tail => xorb b c :: turnpike_changes_from c tail
  end.

Definition turnpike_changes_word (s : list bool) : list bool :=
  match s with
  | [] => []
  | b::tail => turnpike_changes_from b tail
  end.

Lemma turnpike_changes_from_complement b s :
  turnpike_changes_from (negb b) (map negb s)=turnpike_changes_from b s.
Proof.
  revert b. induction s as [|c s ih]; intros b; simpl; [reflexivity|].
  rewrite ih. destruct b,c; reflexivity.
Qed.

Lemma turnpike_changes_complement s :
  turnpike_changes_word (map negb s)=turnpike_changes_word s.
Proof.
  destruct s; simpl; [reflexivity|apply turnpike_changes_from_complement].
Qed.

Lemma turnpike_changes_from_injective b s t :
  turnpike_changes_from b s=turnpike_changes_from b t -> s=t.
Proof.
  revert b t. induction s as [|c s ih]; intros b [|d t] eq; simpl in eq;
    try discriminate; [reflexivity|].
  injection eq as head tail.
  assert (c=d) by (destruct b,c,d; simpl in head; congruence).
  subst d. f_equal. now apply (ih c).
Qed.

Lemma turnpike_changes_direct s t :
  length s=length t ->
  (turnpike_changes_word s=turnpike_changes_word t <->
   s=t \/ s=map negb t).
Proof.
  destruct s as [|b s], t as [|c t]; simpl; intro len; try discriminate.
  - intuition.
  - split.
    + intro eq. destruct b,c.
      * left. f_equal. now apply (turnpike_changes_from_injective true).
      * right. simpl. f_equal.
        apply (turnpike_changes_from_injective true).
        rewrite <- (turnpike_changes_from_complement false t) in eq.
        exact eq.
      * right. simpl. f_equal.
        apply (turnpike_changes_from_injective false).
        rewrite <- (turnpike_changes_from_complement true t) in eq.
        exact eq.
      * left. f_equal. now apply (turnpike_changes_from_injective false).
    + intros [eq|eq]; inversion eq; subst; try reflexivity.
      all: apply turnpike_changes_from_complement.
Qed.

Lemma turnpike_last_default (s : list bool) b c d :
  last (d::s) b=last (d::s) c.
Proof. revert d. induction s; intro d; simpl; [reflexivity|apply IHs]. Qed.

Lemma turnpike_changes_from_snoc b s c :
  turnpike_changes_from b (s++[c])=
  turnpike_changes_from b s ++ [xorb (last s b) c].
Proof.
  revert b. induction s as [|d s ih]; intro b; simpl; [reflexivity|].
  rewrite ih. destruct s; [reflexivity|].
  rewrite (turnpike_last_default s d b b0). reflexivity.
Qed.

Lemma turnpike_changes_snoc b s :
  turnpike_changes_word (s++[b])=
  match s with
  | [] => []
  | c::tail => turnpike_changes_word s++[xorb (last tail c) b]
  end.
Proof.
  destruct s; simpl; [reflexivity|apply turnpike_changes_from_snoc].
Qed.

Lemma turnpike_changes_from_reverse b s :
  turnpike_changes_word (rev s++[b]) = rev (turnpike_changes_from b s).
Proof.
  revert b. induction s as [|c s ih]; intro b; [reflexivity|].
  simpl rev.
  change (turnpike_changes_word ((rev s++[c])++[b]) =
    rev (turnpike_changes_from c s) ++ [xorb b c]).
  rewrite <- (ih c).
  rewrite turnpike_changes_snoc.
  destruct (rev s) as [|d t].
  - simpl. now rewrite xorb_comm.
  - simpl. rewrite last_last. now rewrite xorb_comm.
Qed.

Lemma turnpike_changes_reversal s :
  turnpike_changes_word (rev s)=rev (turnpike_changes_word s).
Proof.
  destruct s; simpl; [reflexivity|apply turnpike_changes_from_reverse].
Qed.

(** Note: For two binary strips of equal length, their adjacent-change words agree up to reversal exactly when the strips agree up to reversal and bitwise complementation. *)
Theorem turnpike_changes s t (len : length s=length t) :
  (turnpike_changes_word s=turnpike_changes_word t \/
   turnpike_changes_word s=rev (turnpike_changes_word t)) <->
  (s=t \/ s=map negb t \/ s=rev t \/ s=map negb (rev t)).
Proof.
  rewrite <- turnpike_changes_reversal.
  rewrite (turnpike_changes_direct s t len).
  rewrite (turnpike_changes_direct s (rev t)) by now rewrite length_rev.
  tauto.
Qed.

(** Note: For $k$ consecutive blocks of $a$ letters with $k$ at least two and $a$ positive, a strip touching both outside blocks needs at least $(k-2)a+2$ letters. Equality forces the last letter of the first and the first of the last as endpoints. *)
Theorem turnpike_stretch (k a x y:nat)
   (blocks : 2<=k) (width : 1<=a)
   (first : 1<=x<=a) (last : (k-1)*a<y<=k*a) :
   (k-2)*a+2 <= y+1-x /\
   (y+1-x = (k-2)*a+2 <-> x=a /\ y=(k-1)*a+1).
Proof. split; [|split]; nia. Qed.
