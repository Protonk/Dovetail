(** A single public review for three independent inputs. We work inside
    the preimage of one review. Only observations and possibilities enter. *)
From Stdlib Require Import Reals Lra ZArith Lia Bool.
From Dovetail Require Import Reprint SevenReview ReviewSlope.
Open Scope R_scope.

Record first_page := {
  start_bit : bool; end_bit : bool;
  start_beat : Z; end_beat : Z;
  unit_change : R
}.

Section OnePrinting.
(* A first page, first letter, first move and curvature that fit this review. *)
Variable fits : first_page -> bool -> Z -> R -> Prop.

Definition has_page p := exists e k c, fits p e k c.

Definition preserves_triples :=
  forall p, has_page p -> forall e k, seven_move k ->
    fits p e k 0 /\ exists c, c <> 0 /\ fits p e k c.

Definition joint_succeeds :=
  forall p q e e' k k' c c' f f' h h' x,
    fits p e k c -> fits q e' k' c' ->
    seven_move h -> seven_move h' -> x <> 0 ->
    xorb (start_bit p) e = xorb (start_bit q) e' ->
    xorb (end_bit p) f = xorb (end_bit q) f' ->
    seven_eq (start_beat p+k) (start_beat q+k') ->
    seven_eq (end_beat p+h) (end_beat q+h') ->
    review_slope_change (unit_change p) c x =
    review_slope_change (unit_change q) c' x ->
    f=f' /\ h=h' /\ (c=0 <-> c'=0).

Definition joint_discloses :=
  forall p q, has_page p -> has_page q ->
    end_bit p = end_bit q /\ seven_eq (end_beat p) (end_beat q) /\
    unit_change p = unit_change q.

Lemma printing_collision (keep : preserves_triples) p q
    (hp : has_page p) (hq : has_page q) e e' k k'
    (hk : seven_move k) (hk' : seven_move k') :
    exists c x, fits p e k 0 /\ fits q e' k' c /\ x<>0 /\
       review_slope_change (unit_change p) 0 x =
       review_slope_change (unit_change q) c x /\
       (c=0 -> unit_change p = unit_change q).
Proof.
  destruct (keep p hp e k hk) as [a _].
  destruct (keep q hq e' k' hk') as [b [c [ne ok]]].
  unfold review_slope_change.
  destruct (Req_EM_T (unit_change p) (unit_change q)) as [same | diff].
  - exists 0, 1. repeat split; auto; lra.
  - exists c, ((unit_change p-unit_change q)/c).
    assert (equal : unit_change p = unit_change q + c*((unit_change p-unit_change q)/c))
      by (field; exact ne).
    repeat split; auto; try lra. intro z. rewrite z in equal. lra.
Qed.

Theorem printing_criterion (keep : preserves_triples) :
    joint_succeeds <-> joint_discloses.
Proof.
  split.
  - intros safe p q hp hq.
    destruct (seven_overlap (start_beat p) (start_beat q)) as [k [k' [hk [hk' opening]]]].
    destruct (seven_overlap (end_beat p) (end_beat q)) as [h [h' [hh [hh' closing]]]].
    destruct (printing_collision keep p q hp hq (start_bit p) (start_bit q)
               k k' hk hk') as [c [x [a [b [nx [equal back]]]]]].
    specialize (safe p q _ _ _ _ _ _ (end_bit p) (end_bit q) h h' x a b hh hh' nx).
    rewrite !xorb_nilpotent in safe.
    destruct (safe eq_refl eq_refl opening closing equal) as [bit [step zero]].
    subst h'. split; [exact bit|]. split.
    + destruct closing as [t ht]. exists t. lia.
    + apply back. apply zero. reflexivity.
  - intros knows p q e e' k k' c c' f f' h h' x a b hh hh' nx _ last _ close change.
    destruct (knows p q (ex_intro _ e (ex_intro _ k (ex_intro _ c a)))
                    (ex_intro _ e' (ex_intro _ k' (ex_intro _ c' b)))) as [bit [beat slope]].
    rewrite bit in last. unfold review_slope_change in change.
    split; [destruct (end_bit q), f, f'; simpl in last; congruence|]. split.
    + apply seven_eq_small; try assumption.
      destruct beat as [t ht], close as [u hu]. exists (u-t)%Z. lia.
    + assert (c=c') by (apply (Rmult_eq_reg_r x); [lra|assumption]).
      now subst c'.
Qed.
End OnePrinting.

(** Build a first label from the printed pair and either proposed letter. *)
Lemma printing_label (s r e : bool) :
  exists w, reprint_pair w e = (s,r).
Proof.
  exists (reprint_bits false (xorb r e) (xorb s (xorb r e)) false).
  destruct s,r,e; reflexivity.
Qed.

(** Weaken preservation to the three separate projections on two answers.
    The extra bit depends on the two openings ALREADY fixed at publication. *)
Definition beat_ink (u : Z) := Z.odd (u mod 7).
Definition ink_bit (s : bool) (x : Z) (e : bool) (k : Z) (curved : bool) :=
  xorb curved (xorb (xorb s e) (beat_ink (x+k))).

Lemma ink_both (x : Z) b : exists k, seven_move k /\ beat_ink (x+k) = b.
Proof.
  pose proof (Z.mod_pos_bound x 7 ltac:(lia)).
  assert (choice : forall t : Z, seven_move t -> Z.odd ((x mod 7+t) mod 7) = b ->
            exists k, seven_move k /\ beat_ink (x+k) = b).
  { intros t legal same. exists t. split; [assumption|].
    unfold beat_ink. rewrite Z.add_mod_idemp_l in same by lia. exact same. }
  assert (cases : (x mod 7 = 0 \/ x mod 7 = 1 \/ x mod 7 = 2 \/
    x mod 7 = 3 \/ x mod 7 = 4 \/ x mod 7 = 5 \/ x mod 7 = 6)%Z) by lia.
  destruct b; destruct cases as [E|[E|[E|[E|[E|[E|E]]]]]];
    first [apply (choice 0%Z); [unfold seven_move; lia|rewrite E; reflexivity]
          |apply (choice 1%Z); [unfold seven_move; lia|rewrite E; reflexivity]
          |apply (choice (-1)%Z); [unfold seven_move; lia|rewrite E; reflexivity]].
Qed.

Lemma printing_pairs s x z :
    (forall e k, exists h, ink_bit s x e k h = z) /\
    (forall e h, exists k, seven_move k /\ ink_bit s x e k h = z) /\
    (forall k h, exists e, ink_bit s x e k h = z).
Proof.
  unfold ink_bit. split.
  - intros e k. exists (xorb z (xorb (xorb s e) (beat_ink (x+k)))).
    destruct z, (xorb (xorb s e) (beat_ink (x+k))); reflexivity.
  - split.
    + intros e h. destruct (ink_both x (xorb (xorb s e) (xorb h z))) as [k [ok eq]].
      exists k. split; [assumption|]. rewrite eq. destruct s,e,h,z; reflexivity.
    + intros k h. exists (xorb s (xorb (beat_ink (x+k)) (xorb h z))).
      destruct s,h,z,(beat_ink (x+k)); reflexivity.
Qed.

Lemma printing_read_ink s x e k h :
  xorb (ink_bit s x e k h) (xorb (xorb s e) (beat_ink (x+k))) = h.
Proof. unfold ink_bit. destruct h, (xorb (xorb s e) (beat_ink (x+k))); reflexivity. Qed.

(** Two sheets with d=C observed at -1 both give zero. The group of
    twenty-eight first inputs therefore needs pairwise distinct reviews. *)
Definition ink_number (h : bool) : R := if h then 1 else 0.
Definition ink_page r y h : first_page :=
  Build_first_page false r 0%Z y (ink_number h).

Theorem printing_separates fits (safe : joint_succeeds fits) r r' y y' h h'
    (left : fits (ink_page r y h) false 0%Z (ink_number h))
    (right : fits (ink_page r' y' h') false 0%Z (ink_number h'))
    (yb : (0 <= y < 7)%Z) (yb' : (0 <= y' < 7)%Z) :
    r=r' /\ y=y' /\ h=h'.
Proof.
  destruct (seven_overlap y y') as [i [j [hi [hj equal]]]].
  specialize (safe _ _ _ _ _ _ _ _ r r' i j (-1) left right hi hj ltac:(lra)).
  cbn [ink_page start_bit end_bit start_beat end_beat unit_change] in safe.
  rewrite !xorb_nilpotent in safe.
  destruct (safe eq_refl eq_refl ltac:(exists 0%Z; lia) equal
      ltac:(unfold review_slope_change; ring)) as [bits [beats zero]].
  split; [exact bits|]. split.
  - destruct equal as [w eq]. lia.
  - destruct h,h'; simpl in *; try reflexivity; exfalso; intuition lra.
Qed.
