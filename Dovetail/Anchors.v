(** Two quadratic gap records with trusted readings. *)
From Stdlib Require Import Reals Lra.
From Dovetail Require Import Connections.
Open Scope R_scope.

(** Note: If two quadratic rulers have quadratic coefficients $c,c'$ and agree at two distinct sites $r,s$, their difference (second ruler less first) at every site $t$ is $(c'-c)(t-r)(t-s)$. *)
Theorem two_anchors (a b c a' b' c' r s : R)
    (distinct : r <> s)
    (first : q a b c r = q a' b' c' r)
    (second_anchor : q a b c s = q a' b' c' s) :
    forall t, q a' b' c' t-q a b c t = (c'-c)*(t-r)*(t-s).
Proof.
  assert (factor : (s-r)*(b'-b+(c'-c)*(r+s))=0).
  { unfold q in first, second_anchor. nra. }
  assert (slope : b'-b+(c'-c)*(r+s)=0).
  { apply Rmult_integral in factor. destruct factor; [lra|assumption]. }
  intro t.
  replace (q a' b' c' t-q a b c t) with
      (q a' b' c' r-q a b c r+(t-r)*(b'-b+(c'-c)*(t+r)))
    by (unfold q; ring).
  rewrite <- first.
  replace (b'-b+(c'-c)*(t+r)) with
      (b'-b+(c'-c)*(r+s)+(c'-c)*(t-s)) by ring.
  rewrite slope. ring.
Qed.

Lemma anchored_site (a b c a' b' c' r s : R)
    (distinct : r <> s)
    (first : q a b c r = q a' b' c' r)
    (second_anchor : q a b c s = q a' b' c' s)
    (changed : c <> c') (t : R) :
    q a' b' c' t = q a b c t <-> t=r \/ t=s.
Proof.
  pose proof (two_anchors a b c a' b' c' r s distinct first second_anchor t) as factor.
  split.
  - intro equality. rewrite equality, Rminus_diag_eq in factor by reflexivity.
    symmetry in factor. apply Rmult_integral in factor.
    destruct factor as [product|zero]; [|right; lra].
    apply Rmult_integral in product. destruct product; [lra|left; lra].
  - intros [-> | ->]; symmetry; assumption.
Qed.

Lemma anchored_difference (a b c a' b' c' r s : R)
    (distinct : r <> s)
    (first : q a b c r = q a' b' c' r)
    (second_anchor : q a b c s = q a' b' c' s)
    (x y : R) :
    (q a' b' c' y-q a' b' c' x)-(q a b c y-q a b c x) =
    (c'-c)*(y-x)*(x+y-r-s).
Proof.
  replace ((q a' b' c' y-q a' b' c' x)-(q a b c y-q a b c x))
    with ((q a' b' c' y-q a b c y)-(q a' b' c' x-q a b c x)) by ring.
  rewrite !(two_anchors a b c a' b' c' r s distinct first second_anchor).
  ring.
Qed.

(** Note: If two even quadratic rulers have different quadratic coefficients and agree at a site $r$, they agree exactly at the sites with square $r^2$. The signed differences taken between sites $x,y$ on the two rulers agree exactly when $x^2=y^2$. *)
Theorem even_anchor (a c a' c' r : R)
    (first : q a 0 c r = q a' 0 c' r)
    (changed : c <> c') :
    (forall t, q a' 0 c' t = q a 0 c t <-> t*t=r*r) /\
    (forall x y, q a' 0 c' y-q a' 0 c' x =
                  q a 0 c y-q a 0 c x <-> x*x=y*y).
Proof.
  assert (factor : forall t, q a' 0 c' t-q a 0 c t =
                     (c'-c)*(t*t-r*r)).
  { intro t. unfold q in first |- *. nra. }
  split.
  - intro t. pose proof (factor t) as e. split.
    + intro eq. rewrite eq, Rminus_diag_eq in e by reflexivity.
      symmetry in e. apply Rmult_integral in e. destruct e; lra.
    + intro squares. rewrite squares in e. nra.
  - intros x y. pose proof (factor x) as ex.
    pose proof (factor y) as ey.
    assert (e : (q a' 0 c' y-q a' 0 c' x) -
                (q a 0 c y-q a 0 c x) = (c'-c)*(y*y-x*x)) by nra.
    split.
    + intro eq. rewrite eq, Rminus_diag_eq in e by reflexivity.
      symmetry in e. apply Rmult_integral in e. destruct e; lra.
    + intro squares. rewrite squares in e. nra.
Qed.

Definition unordered_anchors (a b c a' b' c' r : R) :=
  exists shift : R,
    (q a' b' c' (-r) = q a b c (-r)+shift /\
     q a' b' c' r = q a b c r+shift) \/
    (q a' b' c' (-r) = q a b c r+shift /\
     q a' b' c' r = q a b c (-r)+shift).

(** Note: If two quadratic rulers give the same pair of readings at $-r,r$ up to a common additive shift and possible exchange, with $r\ne0$, the magnitudes of their signed changes from $-h$ to $h$ agree for every real $h$. *)
Theorem outside_anchored (a b c a' b' c' r : R)
    (radius : r <> 0) (record : unordered_anchors a b c a' b' c' r) :
    forall h, Rabs (q a' b' c' h-q a' b' c' (-h)) =
              Rabs (q a b c h-q a b c (-h)).
Proof.
  intro h.
  destruct record as [shift [[left right]|[left right]]].
  - assert (l : q (a+shift) b c (-r) = q a' b' c' (-r)).
    { rewrite left. unfold q. ring. }
    assert (s : q (a+shift) b c r = q a' b' c' r).
    { rewrite right. unfold q. ring. }
    pose proof (anchored_difference (a+shift) b c a' b' c' (-r) r
      ltac:(lra) l s (-h) h) as e.
    assert (same : q a' b' c' h-q a' b' c' (-h) =
                   q a b c h-q a b c (-h)).
    { unfold q in *. nra. }
    now rewrite same.
  - assert (l : q (a+shift) (-b) c (-r) = q a' b' c' (-r)).
    { rewrite left. unfold q. ring. }
    assert (s : q (a+shift) (-b) c r = q a' b' c' r).
    { rewrite right. unfold q. ring. }
    pose proof (anchored_difference (a+shift) (-b) c a' b' c' (-r) r
      ltac:(lra) l s (-h) h) as e.
    assert (reversed : q a' b' c' h-q a' b' c' (-h) =
                   -(q a b c h-q a b c (-h))).
    { unfold q in *. nra. }
    rewrite reversed. apply Rabs_Ropp.
Qed.
