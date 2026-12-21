(** A listening experiment, a client of Dovetail.Retune. A shared origin is unknown.
    Each turn is observed only by its place in a repeating cycle. *)
From Stdlib Require Import ZArith Lia.
From Dovetail Require Import Retune.
Open Scope Z_scope.

Definition pair_of_turns (d m k a : Z) :=
  ((m+a) mod d,(8*m+k+a) mod d).
Definition determines_both (d : Z) :=
  forall m k a m' k' a', -2 <= k <= 1 -> -2 <= k' <= 1 ->
    pair_of_turns d m k a = pair_of_turns d m' k' a' -> k = k'.

Definition relative (p : Z * Z) :=
  ((snd p mod 7 - fst p mod 7) mod 7 + 2) mod 7 - 2.

Lemma subtract_turns (d m k a : Z) (div : (7|d)) (kb : -2<=k<=1) :
    relative (pair_of_turns d m k a) = k.
Proof.
  unfold relative,pair_of_turns. cbn [fst snd].
  rewrite !Z.mod_mod_divide by exact div.
  rewrite <- Zminus_mod, Zplus_mod_idemp_l.
  replace (8*m+k+a-(m+a)+2) with ((k+2)+m*7) by ring.
  rewrite Z.mod_add by lia. rewrite Z.mod_small by lia. lia.
Qed.

Lemma can_hide_one (d : Z) (pos : 0 < d) (miss : ~(7|d)) :
  exists m, pair_of_turns d 0 0 0 = pair_of_turns d m 1 (-m).
Proof.
  assert (nz: d mod 7 <> 0) by (rewrite Z.mod_divide by lia; assumption).
  assert (one: Z.gcd d 7 = 1).
  { rewrite <- Z.gcd_mod_l.
    pose proof (Z.mod_pos_bound d 7 ltac:(lia)).
    remember (d mod 7) as t eqn:Ht. clear Ht.
    assert (t=1 \/ t=2 \/ t=3 \/ t=4 \/ t=5 \/ t=6) by lia.
    repeat match goal with H : _ \/ _ |- _ => destruct H end;
      subst t; reflexivity. }
  destruct (Z.gcd_bezout d 7 1 one) as [x [y eq]].
  exists (-y). unfold pair_of_turns.
  replace (-y + - -y) with 0 by ring.
  replace (8*(-y)+1+ - -y) with (-7*y+1) by ring.
  replace (8*0+0+0) with 0 by ring.
  replace (0+0) with 0 by ring.
  f_equal. symmetry.
  rewrite Z.mod_0_l by lia. apply Z.mod_divide; [lia|].
  exists x. lia.
Qed.

Theorem unmarked_duet (d : Z) (pos : 0 < d) :
    determines_both d <-> (7|d).
Proof.
  split.
  - intro clear. destruct (Z.eq_dec (d mod 7) 0) as [yes|no].
    + apply Z.mod_divide; lia.
    + assert (miss : ~(7|d)) by (rewrite <- Z.mod_divide by lia; assumption).
      destruct (can_hide_one d pos miss) as [m same].
      specialize (clear 0 0 0 m 1 (-m) ltac:(lia) ltac:(lia) same). lia.
  - intros div m k a m' k' a' kb kb' same.
    rewrite <- (subtract_turns d m k a div kb).
    rewrite <- (subtract_turns d m' k' a' div kb'). now rewrite same.
Qed.

(** The one-copy recording can be made before either choice. Its
    transport and reference need only agree in sum modulo seven. *)
Lemma before_the_moves (n0 k0 a0 n k a : Z) (kb : -2<=k<=1)
    (same : (n0+a0) mod 7 = (n+a) mod 7) :
  relative (((n0-133*k0+a0) mod 7),((retune_center n k+a) mod 7)) = k.
Proof.
  replace (n0-133*k0+a0) with ((n0+a0)+(-19*k0)*7) by ring.
  rewrite Z.mod_add by lia. rewrite same.
  replace ((n+a) mod 7) with ((n-133*k+a) mod 7).
  - apply (subtract_turns 7 (n-133*k) k a); [exists 1; lia|assumption].
  - replace (n-133*k+a) with ((n+a)+(-19*k)*7) by ring.
    rewrite Z.mod_add by lia. reflexivity.
Qed.

Example four_can_fail : pair_of_turns 4 0 0 0 = pair_of_turns 4 1 1 (-1).
Proof. reflexivity. Qed.

(** The bar starts two steps before the turn. Its bass marks the site
    numbered zero in the common count. A delayed bass is one slot later.
    Slots run from one to seven. *)
Definition bass_slot (turn origin delay : Z) : Z :=
  1 + ((2-turn-origin+delay) mod 7).

Theorem recover_bass (m k origin delay : Z) (kb : -2<=k<=1) :
    (bass_slot m origin 0 - bass_slot (8*m+k) origin delay
      + delay + 2) mod 7 - 2 = k.
Proof.
  unfold bass_slot. rewrite (Z.mod_eq (2-m-origin+0) 7),
    (Z.mod_eq (2-(8*m+k)-origin+delay) 7) by lia.
  remember ((2-m-origin+0)/7) as a.
  remember ((2-(8*m+k)-origin+delay)/7) as b.
  replace (1+(2-m-origin+0-7*a) - (1+(2-(8*m+k)-origin+delay-7*b))
    +delay+2) with ((k+2)+(m+b-a)*7) by ring.
  rewrite Z.mod_add by lia. rewrite Z.mod_small by lia. lia.
Qed.

(** Alice alone with a steady count and both players with the second
    count a beat late. These are the actual turns for transport 2. *)
Example late_downbeat :
  bass_slot (retune_center 2 (-2)) 2 0 =
  bass_slot (retune_center 2 (-1)) 2 1.
Proof. reflexivity. Qed.
