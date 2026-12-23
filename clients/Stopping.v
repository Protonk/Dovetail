(** One turn is 55 units. The first mark has index zero. *)
From Stdlib Require Import Reals ZArith Lra Lia.
From Dovetail Require Import Seam.
Open Scope R_scope.

Lemma stop_strip : seam_spec 7 24 2 7 (16/55) (2/55) (1/55).
Proof. unfold seam_spec. repeat split; try lia; simpl; lra. Qed.

Theorem stop_prices (n:Z) :
  ((forall x, seam_by false (16/55) (2/55) x n) <-> (31<=n)%Z) /\
  ((forall x, seam_by true (16/55) (2/55) x n) <-> (55<=n)%Z).
Proof. exact (seam_deadlines _ _ _ _ n _ _ _ stop_strip). Qed.

Theorem stop_fifteen :
  seam_first false (16/55) (2/55) (15/55) 24 /\
  seam_first true (16/55) (2/55) (15/55) 55.
Proof.
  assert (start:seam_exception 7 24 (16/55) (15/55) 30).
  { split; [lia|]. exists 9%Z. simpl. lra. }
  exact (seam_two_dates _ _ _ _ _ _ _ _ _ stop_strip start).
Qed.

(** At the excluded equality of the gaps the integer start zero never
    enters the open strip, including after any number of full periods. *)
Theorem stop_open_forever (n:Z) : ~ seam_by true (9/31) (1/31) 0 n.
Proof.
  intros [j [_ [l edge]]].
  unfold seam_edge in edge. simpl in edge.
  assert (narrow: -1 < IZR (9*j-31*l) < 0).
  { rewrite minus_IZR, !mult_IZR. simpl. lra. }
  pose proof (lt_IZR (-1) _ (proj1 narrow)).
  pose proof (lt_IZR _ 0 (proj2 narrow)). lia.
Qed.
