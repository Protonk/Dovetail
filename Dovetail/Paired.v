(** Additive readings of paired clocks. Integer coordinates are supplied
    by finite arithmetic on the two local groups. *)
From Stdlib Require Import ZArith Lia.
Open Scope Z_scope.

Definition label (a b : Z) := (b-2*a) mod 8.
Definition exchange (a b : Z) :=
  if Z.eqb (label a b) 0 then b+4 else b.

Lemma label_wrap (a b i j : Z) :
  label (a+20*i) (b+16*j) = label a b.
Proof.
  unfold label.
  replace (b+16*j-2*(a+20*i)) with (b-2*a+(2*j-5*i)*8) by ring.
  rewrite Z.mod_add by lia. reflexivity.
Qed.

Lemma label_add (a b c d : Z) :
  label (a+c) (b+d) = (label a b+label c d) mod 8.
Proof.
  unfold label. replace (b+d-2*(a+c)) with (b-2*a+(d-2*c)) by ring.
  apply Z.add_mod. lia.
Qed.

Lemma label_diagonal (i : Z) : label i (2*i) = 0.
Proof. unfold label. replace (2*i-2*i) with 0 by ring. reflexivity. Qed.

(** Note: For integer coordinates $a,b$, keep the residue of $b-2a$ modulo eight and add four to $b$ precisely when this reading is zero. The reading is unchanged by adding one to $a$ and two to $b$, and after the choice it is nonzero for every arrival. *)
Theorem paired_exchange (a b : Z) :
  label (a+1) (b+2) = label a b /\ label a (exchange a b) <> 0.
Proof.
  split.
  { rewrite label_add, label_diagonal. unfold label.
    rewrite Z.add_0_r, Z.mod_mod by lia. reflexivity. }
  unfold exchange. destruct (Z.eqb_spec (label a b) 0) as [e|e]; [|exact e].
  replace a with (a+0) at 1 by lia.
  rewrite label_add, e. discriminate.
Qed.

(** An orbit in the image of an additive reader, after quotienting by
    the image of the diagonal. Equality transports under each shift. *)
(** Note: Suppose a reading on the integers has period eight, equality of readings persists under every common integer translation, and the readings at zero and four differ. Then the eight readings at integers zero through seven are pairwise distinct. *)
Theorem eight_distinct {X : Type} (read : Z -> X)
    (period : forall i, read (i+8) = read i)
    (translate : forall i j k, read i = read j -> read (i+k) = read (j+k))
    (separate : read 4 <> read 0) :
    forall i j, 0 <= i < j -> j < 8 -> read i <> read j.
Proof.
  intros i j bound upper same.
  specialize (translate i j (-i) same) as eq.
  replace (i + -i) with 0 in eq by lia.
  replace (j + -i) with (j-i) in eq by lia.
  assert (d : j-i=1 \/ j-i=2 \/ j-i=3 \/ j-i=4 \/
                 j-i=5 \/ j-i=6 \/ j-i=7) by lia.
  destruct d as [d|[d|[d|[d|[d|[d|d]]]]]]; rewrite d in eq; apply separate.
  - pose proof (translate 0 1 1 eq) as e1.
    pose proof (translate 0 1 2 eq) as e2.
    pose proof (translate 0 1 3 eq) as e3. cbn in *.
    congruence.
  - pose proof (translate 0 2 2 eq) as e. cbn in *. congruence.
  - pose proof (translate 0 3 3 eq) as e1.
    pose proof (translate 0 3 6 eq) as e2.
    pose proof (translate 0 3 9 eq) as e3.
    specialize (period 1) as p1. specialize (period 4) as p4.
    cbn in *. congruence.
  - symmetry. exact eq.
  - pose proof (translate 0 5 5 eq) as e1.
    pose proof (translate 0 5 10 eq) as e2.
    pose proof (translate 0 5 15 eq) as e3.
    specialize (period 2) as p2. specialize (period 7) as p7.
    specialize (period 12) as p12. specialize (period 4) as p4.
    cbn in *. congruence.
  - pose proof (translate 0 6 6 eq) as e. specialize (period 4) as p.
    cbn in *. congruence.
  - pose proof (translate 0 7 1 eq) as e. specialize (period 0) as p.
    assert (one : read 0 = read 1) by (cbn in *; congruence).
    pose proof (translate 0 1 1 one) as e1.
    pose proof (translate 0 1 2 one) as e2.
    pose proof (translate 0 1 3 one) as e3. cbn in *.
    congruence.
Qed.
