(** Two independent reversals on a ruler. *)
From Stdlib Require Import Reals Lra.
Open Scope R_scope.

Definition diagonal_contrast (a b c d : R) : R := a-b-c+d.

(** Note: Adding arbitrary row and column offsets to a two-by-two table preserves its diagonal contrast $a-b-c+d$. *)
Theorem diagonal_contrast_invariant (a b c d p q u v : R) :
  diagonal_contrast (a+p+u) (b+p+v) (c+q+u) (d+q+v)
    = diagonal_contrast a b c d.
Proof. unfold diagonal_contrast. ring. Qed.

(** Note: For any real two-by-two table with diagonal contrast $D$, row and column offsets can bring every entry to magnitude at most $e$ exactly when $|D|/4\le e$. *)
Theorem diagonal_residual_sharp (a b c d e : R) :
  (exists p q u v : R,
     Rabs (a+p+u) <= e /\ Rabs (b+p+v) <= e /\
     Rabs (c+q+u) <= e /\ Rabs (d+q+v) <= e) <->
  Rabs (diagonal_contrast a b c d)/4 <= e.
Proof.
  split.
  - intros (p & q & u & v & Ha & Hb & Hc & Hd).
    pose proof (diagonal_contrast_invariant a b c d p q u v) as contrast.
    unfold diagonal_contrast in contrast |- *.
    pose proof (Rle_abs (a+p+u)).
    pose proof (Rle_abs (b+p+v)).
    pose proof (Rle_abs (c+q+u)).
    pose proof (Rle_abs (d+q+v)).
    pose proof (Rle_abs (-(a+p+u))).
    pose proof (Rle_abs (-(b+p+v))).
    pose proof (Rle_abs (-(c+q+u))).
    pose proof (Rle_abs (-(d+q+v))).
    rewrite !Rabs_Ropp in *.
    assert (Hbound : Rabs (a-b-c+d) <= 4*e).
    { apply Rabs_le. lra. }
    lra.
  - intro bound.
    set (k := diagonal_contrast a b c d/4) in *.
    exists 0, (a-c-2*k), (k-a), (-k-b).
    replace (a+0+(k-a)) with k by ring.
    replace (b+0+(-k-b)) with (-k) by ring.
    replace (c+(a-c-2*k)+(k-a)) with (-k) by ring.
    replace (d+(a-c-2*k)+(-k-b)) with k
      by (unfold k, diagonal_contrast; field).
    rewrite !Rabs_Ropp.
    unfold k, Rdiv. rewrite Rabs_mult, Rabs_inv by lra.
    replace (Rabs 4) with 4 by (rewrite Rabs_right; lra).
    tauto.
Qed.

Definition reversal_reading (a b c x r : R) : R :=
  a+b*(x+r)+c*(x+r)^2.

(** Note: For a quadratic ruler $a+bt+ct^2$, the diagonal contrast of the four readings at $x+\sigma\tau r$ for all four sign choices is $4r(b+2cx)$. *)
Theorem shifted_quadratic_contrast (a b c x r : R) :
  diagonal_contrast
    (reversal_reading a b c x r) (reversal_reading a b c x (-r))
    (reversal_reading a b c x (-r)) (reversal_reading a b c x r)
  = 4*r*(b+2*c*x).
Proof. unfold diagonal_contrast, reversal_reading. ring. Qed.

(** Note: With two distinct radii $r,s$, if their reported diagonal contrasts equal $4rM+E_r$ and $4sM+E_s$, subtracting and dividing by $4(r-s)$ returns $M$ within $|E_r-E_s|/(4|r-s|)$. *)
Theorem matched_contrast_drift (r s M Er Es : R) (distinct : r <> s) :
  Rabs (((4*r*M+Er)-(4*s*M+Es))/(4*(r-s))-M)
  = Rabs (Er-Es)/(4*Rabs (r-s)).
Proof.
  replace (((4*r*M+Er)-(4*s*M+Es))/(4*(r-s))-M)
    with ((Er-Es)/(4*(r-s))) by (field; lra).
  unfold Rdiv. rewrite Rabs_mult, Rabs_inv by lra.
  rewrite Rabs_mult.
  replace (Rabs 4) with 4 by (rewrite Rabs_right; lra).
  reflexivity.
Qed.
