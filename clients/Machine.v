(** Three fixed input desks. See reports/machine for the external
    hypotheses, real comparisons, precision and failure cases. *)
From Stdlib Require Import List Bool ZArith Lia Reals Lra.
From Dovetail Require Import RecordReader RoundTrip RevisionCost Comparisons Scale.
Import ListNotations.
Open Scope nat_scope.

(** The normalized old table R modulo 25 has R(3)=5 and R(22)=15.
    The inputs are r = R(u), d = parameter mod 25.
    Output 11 means at least 11. The other two outputs are exact. *)
Definition capped (d r : nat) : nat :=
  if Nat.eqb d r then 11 else if Nat.eqb (d mod 5) (r mod 5) then 10 else 9.
Definition floor75 (k d : nat) := Nat.leb k (capped d 5).
Definition ask550 (k : nat) : verdict nat :=
  lookup Bool.bool_dec Nat.eq_dec (seq 0 25) (floor75 k) capped true 15.
Definition both11 (d : nat) := floor75 11 d && Nat.leb 11 (capped d 15).
Example too_early : ask550 10 = ambiguous.
Proof. vm_compute. reflexivity. Qed.
Example one_more : ask550 11 = value 10.
Proof. vm_compute. reflexivity. Qed.
Example conflicting :
  lookup Bool.bool_dec Nat.eq_dec (seq 0 25) both11 capped true 15 = unattained.
Proof. vm_compute. reflexivity. Qed.

(** Unpack the finite certificate. The domain is inhabited. Every allowed
    residue gives 10 at 550, which lies strictly below the cap. *)
Theorem all_parameters :
  (exists d, In d (seq 0 25) /\ floor75 11 d = true) /\
  forall d, In d (seq 0 25) -> floor75 11 d = true -> capped d 15 = 10.
Proof.
  exact (proj1 (lookup_iff Bool.bool_dec Nat.eq_dec (seq 0 25)
                   (floor75 11) capped true 15 10) one_more).
Qed.

Open Scope Z_scope.
(** A transfer with incompatible source and target conditions.
    Legal rows are the 500 triples of the small formal experiment.
    Use G = F/T^2, so reading G(25) modulo 125 reads F(25) modulo 5^7.
    A change to a multiple of 25 in the linear coefficient becomes 0
    in this finite table. Lifting reflection to series is external. *)
Record triple := Coefs { x0 : Z; x1 : Z; x2 : Z }.
Definition rows500 :=
  flat_map (fun a => flat_map (fun b =>
      map (fun c => Coefs (5*Z.of_nat a) (5*Z.of_nat b) (Z.of_nat c)) (seq 1 4))
      (seq 0 5)) (seq 0 25).
Definition g (x : triple) (t : Z) := (x0 x + x1 x*t + x2 x*t*t) mod 125.
Definition floors x := (g x 5 =? 0) && (g x 10 =? 0).
Definition change x := Coefs (x0 x) 0 (x2 x).
Definition two y := (y mod 25 =? 0) && negb (y =? 0).
Inductive question := keeps25 | keeps15 | keepsFloors | exact6 | losesBoth.
Definition ask (x : triple) (query : question) :=
  let y := change x in
  match query with
  | keeps25 => g x 25 =? g y 25
  | keeps15 => g x 15 =? g y 15
  | keepsFloors => floors y
  | exact6 => two (g y 25)
  | losesBoth => negb (g y 5 =? 0) && negb (g y 10 =? 0)
  end.
Definition answer := lookup Bool.bool_dec Bool.bool_dec rows500 floors ask true.
Theorem census :
  length rows500 = 500%nat /\ length (filter floors rows500) = 4%nat /\
  answer keeps25 = value true /\ answer exact6 = value true /\
  answer keeps15 = value false /\ answer keepsFloors = value false /\
  answer losesBoth = value true.
Proof. vm_compute. tauto. Qed.
Theorem every_transfer :
  (exists x, In x rows500 /\ floors x = true) /\
  forall x, In x rows500 -> floors x = true -> two (g (change x) 25) = true.
Proof.
  apply (proj1 (lookup_iff Bool.bool_dec Bool.bool_dec rows500 floors ask true exact6 true)).
  vm_compute. reflexivity.
Qed.

Definition a := Q 80 15.
Definition b := Q 72 2.
Definition border := Q 50 0.
Definition top := Q 100 0.
Definition wait := Row border border 0 0.
Definition jump := Row border top 1 0.
Definition book := [Row a b 0 10; Row b b 0 0; wait; jump; Row top top 0 0].
Example works : check 100 a book = true.
Proof. vm_compute. reflexivity. Qed.
Example unpriced : check 100 a [Row a b 0 20] = false.
Proof. vm_compute. reflexivity. Qed.
Example equality_allows_a_late_jump :
  allowed 100 wait = true /\ allowed 100 jump = true /\ check 100 border book = false.
Proof. vm_compute. auto. Qed.

Example integer_margin : excludes 10 5 10 1 2 1 = true.
Proof. reflexivity. Qed.
Example boundary_rejected : excludes 10 10 0 0 10 0 = false.
Proof. reflexivity. Qed.

Open Scope R_scope.
(** Omitting the middle discrepancy would falsely certify zero here. *)
Example jump_is_needed :
  route 1 1 0 1 0 0 1 0 /\ 1 * 0 < 1.
Proof. unfold route, within. repeat split; lra. Qed.

(** A fully priced example. Feed the observer the externally justified
    bound on x = L(1) and the period implication on 389a1. *)
Definition period_table : list (list Z) := [[1000000; -10]; [-144; 1]]%Z.

Theorem constant_389 (x : R) (box : -8 <= 1000000 * x <= 10)
    (period : x <> 0 -> 1 <= 144 * Rabs x) : x = 0.
Proof.
  apply (zero_from_table x period_table [1;10]%Z).
  - intro nz. specialize (period nz). exists [Rabs x;1].
    split; [now apply Rabs_pos_lt|].
    assert (upper : 1000000 * Rabs x <= 10).
    { destruct (Rle_dec 0 x); [rewrite Rabs_right|rewrite Rabs_left]; lra. }
    intros u [<-|[<-|[]]]; cbn [real_dot]; lra.
  - vm_compute. reflexivity.
Qed.

Open Scope Z_scope.
Example before_period :
  survivor [[1000000; -10]] [1;100000] = true.
Proof. reflexivity. Qed.

(** Every release may be truthful about the very same zero. The only
    difference is whether it can rule out another value. *)
Definition release_row (seen : bool) : list (list Z) :=
  [[if seen then 1 else 0]].

Lemma release_exact seen :
    (exists w, exclusion (release_row seen) w = true) <-> seen = true.
Proof.
  destruct seen.
  - split; [auto|]. intro. exists [1]. reflexivity.
  - split; [|discriminate]. intros [w pass].
    exact (False_rect _ (alternatives_disjoint _ _ [1] pass eq_refl)).
Qed.

Theorem universal_release (p : nat -> nat -> bool) :
    (forall i, exists n w, exclusion (release_row (p i n)) w = true) <->
    (forall i, exists n, p i n = true).
Proof.
  split; intros h i.
  - destruct (h i) as [n hw]. exists n. now apply release_exact.
  - destruct (h i) as [n he]. exists n. now apply release_exact.
Qed.

(** Give everybody improving precision, even if they never receive
    the separate disjunction "zero or magnitude at least one".
    Only on the nonzero branch may that disjunction give the gap row.
    Each part by itself always has a rival. *)
Definition accuracy (n : nat) := 2 + Z.of_nat n.
Definition gap_rows (b : bool) : list (list Z) := if b then [[-1;1]] else [].
Definition received (p : nat -> bool) n := existsb p (seq 0 (S n)).

Lemma receipt_at p n : received p n = true <->
    exists t, (t <= n)%nat /\ p t = true.
Proof.
  unfold received. rewrite existsb_exists.
  split; intros (t & h & eq); exists t; split; try exact eq.
  - apply in_seq in h. lia.
  - apply in_seq. lia.
Qed.

Lemma rows_retained p n k (later : (n <= k)%nat) :
    incl (gap_rows (received p n)) (gap_rows (received p k)).
Proof.
  destruct (received p n) eqn:old.
  - apply receipt_at in old. destruct old as (t & before & yes).
    assert (new : received p k = true).
    { apply receipt_at. exists t. split; [lia|exact yes]. }
    rewrite new. apply incl_refl.
  - intros u impossible. inversion impossible.
Qed.

Lemma separately_open b n :
    survivor (gap_rows b) [1;1] = true /\
    survivor (sharpen (accuracy n) []) [1;accuracy n] = true.
Proof.
  split; [destruct b; reflexivity|].
  unfold survivor. rewrite andb_true_iff. split; [reflexivity|].
  cbn [sharpen forallb]. rewrite andb_true_iff. split; [|reflexivity].
  apply Z.leb_le. cbn [integer_dot]. lia.
Qed.

Lemma together_exact b n :
    closes (sharpen (accuracy n) (gap_rows b)) <-> b = true.
Proof.
  destruct b.
  - split; [auto|]. intros _. exists [1;1].
    unfold exclusion. rewrite andb_true_iff. split; [reflexivity|].
    cbn [sharpen gap_rows weighted_rows row_sum map positive_axis].
    apply andb_true_iff. split; [apply Z.ltb_lt; unfold accuracy; lia|reflexivity].
  - split; [|discriminate]. intros [w pass].
    exact (False_rect _ (alternatives_disjoint _ w _ pass (proj2 (separately_open false n)))).
Qed.

Theorem coverage_with_precision (p : nat -> nat -> bool) :
    (forall i, exists n, closes (sharpen (accuracy n) (gap_rows (received (p i) n)))) <->
    (forall i, exists t, p i t = true).
Proof.
  split; intros all i.
  - destruct (all i) as [n h]. apply together_exact, receipt_at in h.
    destruct h as (t & _ & yes). now exists t.
  - destruct (all i) as [t yes]. exists t. apply together_exact, receipt_at.
    exists t. auto.
Qed.
