(** A trial is the pair (true label, returned label). Labels are coded
    by distinct integer weights. A repeated trial has the same pair in
    both books. Positive weights give literal repetition counts. *)
From Stdlib Require Import List ZArith Lia Reals Lra.
Open Scope Z_scope.

Fixpoint tally_sum {X : Type} (g : X -> Z) (xs : list X) : Z :=
  match xs with
  | nil => 0
  | x :: rest => g x + tally_sum g rest
  end.

Definition tally_covers (keys : list Z) (trials : list (Z * Z)) :=
  Forall (fun xy => In (fst xy) keys /\ In (snd xy) keys) trials.

Definition tally_mark (t x : Z) := if Z.eqb t x then 1 else 0.

(** Returns less truths in the column t. The repeat count always comes
    from the truth, even on a trial where the clerk made an error. *)
Definition tally_delta (copies : Z -> Z) (trials : list (Z * Z)) (t : Z) :=
  tally_sum (fun xy => copies (fst xy) *
    (tally_mark t (snd xy) - tally_mark t (fst xy))) trials.

Definition tally_score (keys : list Z) (e f : Z -> Z) :=
  tally_sum (fun t => t^2 * e t - 2*t * f t) keys.

Definition tally_observed (keys : list Z) (trials : list (Z * Z)) :=
  tally_score keys (tally_delta (fun _ => 1) trials)
                   (tally_delta (fun x => x) trials).

Lemma tally_absent keys x (g : Z -> Z) :
  ~ In x keys -> tally_sum (fun t => g t * tally_mark t x) keys = 0.
Proof.
  induction keys as [|k ks ih]; [reflexivity|].
  intro missing. cbn [tally_sum]. rewrite ih by (intro; apply missing; now right).
  unfold tally_mark. destruct (Z.eqb_spec k x); [exfalso; apply missing; now left|ring].
Qed.

Lemma tally_found keys x (g : Z -> Z) :
  NoDup keys -> In x keys -> tally_sum (fun t => g t * tally_mark t x) keys = g x.
Proof.
  induction keys as [|k ks ih]; [intros _ []|].
  intros unique present. inversion unique as [|? ? missing tail]; subst.
  cbn [tally_sum]. unfold tally_mark at 1. destruct (Z.eqb_spec k x) as [->|apart].
  - rewrite tally_absent by assumption. ring.
  - destruct present as [same|there]; [contradiction|].
    rewrite ih by assumption. ring.
Qed.

Lemma tally_insert keys x y trials :
  tally_observed keys ((x,y)::trials) =
    tally_sum (fun t => (t^2 - 2*t*x) * tally_mark t y) keys -
    tally_sum (fun t => (t^2 - 2*t*x) * tally_mark t x) keys +
    tally_observed keys trials.
Proof.
  unfold tally_observed, tally_score, tally_delta.
  induction keys as [|k ks ih]; [reflexivity|].
  cbn [tally_sum fst snd] in ih |- *. rewrite ih. ring.
Qed.

Theorem tally_identity keys trials (unique : NoDup keys)
    (full : tally_covers keys trials) :
  tally_observed keys trials = tally_sum (fun xy => (fst xy - snd xy)^2) trials.
Proof.
  induction full as [|[x y] rest [hx hy] _ ih].
  - unfold tally_observed, tally_score, tally_delta.
    induction keys; [reflexivity|]. cbn [tally_sum] in IHkeys |- *.
    rewrite IHkeys by (inversion unique; assumption). ring.
  - rewrite tally_insert.
    rewrite (tally_found keys y (fun t => t^2 - 2*t*x) unique hy).
    rewrite (tally_found keys x (fun t => t^2 - 2*t*x) unique hx).
    rewrite ih. cbn [tally_sum fst snd]. ring.
Qed.

Lemma tally_nonnegative (trials : list (Z * Z)) :
  0 <= tally_sum (fun xy => (fst xy - snd xy)^2) trials.
Proof. induction trials; cbn [tally_sum]; nia. Qed.

Theorem tally_zero_iff keys trials (unique : NoDup keys)
    (full : tally_covers keys trials) :
  tally_observed keys trials = 0 <-> Forall (fun xy => fst xy = snd xy) trials.
Proof.
  rewrite tally_identity by assumption. clear full.
  induction trials as [|[x y] rest ih]; [split; constructor|].
  rewrite Forall_cons_iff, <- ih. cbn [tally_sum fst snd].
  pose proof (tally_nonnegative rest). split; [split|intros []]; nia.
Qed.

Theorem tally_pass_iff keys trials (unique : NoDup keys)
    (full : tally_covers keys trials) :
  (forall t, In t keys -> tally_delta (fun _ => 1) trials t = 0 /\
                          tally_delta (fun x => x) trials t = 0) <->
  Forall (fun xy => fst xy = snd xy) trials.
Proof.
  split.
  - intro agree. apply (tally_zero_iff keys trials unique full).
    clear unique full. unfold tally_observed, tally_score.
    induction keys as [|k ks ih]; [reflexivity|].
    cbn [tally_sum]. destruct (agree k (or_introl eq_refl)) as [e f].
    rewrite e, f, ih; [ring|]. intros t present. apply agree. now right.
  - clear unique full. intro correct. intros t _.
    unfold tally_delta. induction correct as [|xy rest same _ [ih1 ih2]].
    + split; reflexivity.
    + cbn [tally_sum]. rewrite same, ih1, ih2. split; ring.
Qed.

Theorem tally_binary trials (full : tally_covers (1::2::nil) trials) :
  tally_observed (1::2::nil) trials =
    tally_sum (fun xy => if Z.eqb (fst xy) (snd xy) then 0 else 1) trials.
Proof.
  rewrite tally_identity; [|repeat constructor; simpl; intuition discriminate|assumption].
  induction full as [|[x y] rest [hx hy] _ ih]; [reflexivity|].
  cbn [tally_sum fst snd]. rewrite ih.
  cbn [fst snd] in hx, hy.
  destruct hx as [<-|[<-|[]]], hy as [<-|[<-|[]]]; reflexivity.
Qed.

(** A marked error costs one actual error. The converse needs separation
    only on pairs that can occur together, even when the file is large. *)
Section Mark.
Context {X : Type} (same : forall x y : X, {x = y} + {x <> y}) (mark : X -> Z).

Definition tally_marked (trials : list (X * X)) :=
  map (fun xy => (mark (fst xy), mark (snd xy))) trials.

Definition tally_errors (trials : list (X * X)) :=
  tally_sum (fun xy => if same (fst xy) (snd xy) then 0 else 1) trials.

Lemma tally_marked_bound trials :
  tally_sum (fun xy => if Z.eqb (fst xy) (snd xy) then 0 else 1)
    (tally_marked trials) <= tally_errors trials.
Proof.
  unfold tally_marked, tally_errors. induction trials as [|[x y] rest ih]; [reflexivity|].
  cbn [tally_sum map fst snd]. destruct (same x y) as [->|apart].
  - rewrite Z.eqb_refl. lia.
  - destruct (Z.eqb (mark x) (mark y)); lia.
Qed.

Theorem tally_binary_exact trials (full : tally_covers (1::2::nil) (tally_marked trials)) :
  tally_observed (1::2::nil) (tally_marked trials) = tally_errors trials <->
  Forall (fun xy => mark (fst xy) = mark (snd xy) -> fst xy = snd xy) trials.
Proof.
  rewrite tally_binary by assumption. clear full.
  unfold tally_marked, tally_errors.
  induction trials as [|[x y] rest ih]; [split; constructor|].
  rewrite Forall_cons_iff, <- ih. cbn [tally_sum map fst snd].
  destruct (same x y) as [->|apart].
  - rewrite Z.eqb_refl. intuition lia.
  - destruct (Z.eqb_spec (mark x) (mark y)).
    + pose proof (tally_marked_bound rest) as bound.
      unfold tally_marked, tally_errors in bound. intuition lia.
    + intuition lia.
Qed.
End Mark.

(** The supervisor knows the truth. A fixed table sees just the surviving
    record and a ticket number. An omitted history or ticket earns no
    conclusion. Repetitions in either list cause no difficulty. *)
Section Table.
Context {H O I : Type} (read : H -> O) (truth : H -> Z) (reply : O -> I -> Z).

Definition tally_trials (histories : list H) (tickets : list I) :=
  map (fun hi => (truth (fst hi), reply (read (fst hi)) (snd hi)))
      (list_prod histories tickets).

Theorem tally_table_iff keys histories tickets (unique : NoDup keys)
    (full : tally_covers keys (tally_trials histories tickets)) :
  tally_observed keys (tally_trials histories tickets) = 0 <->
  forall h i, In h histories -> In i tickets -> truth h = reply (read h) i.
Proof.
  rewrite tally_zero_iff by assumption. unfold tally_trials.
  rewrite Forall_map, Forall_forall. split.
  - intros correct h i present chosen. apply (correct (h,i)). now apply in_prod.
  - intros correct [h i] both. apply in_prod_iff in both as [present chosen].
    exact (correct h i present chosen).
Qed.
End Table.

Open Scope R_scope.

(** The same ticket fractions u,v are used on both mixtures. *)
Theorem tally_two_mixtures (p q u v : R) (apart : p <> q)
    (first : (1+p)*u + (2-p)*v = 1) (second : (1+q)*u + (2-q)*v = 1) :
  3*u = 1 /\ 3*v = 1.
Proof.
  assert (equal : (p-q)*(u-v)=0) by nra.
  apply Rmult_integral in equal. destruct equal; [exfalso; apply apart; lra|].
  replace v with u in first by lra. split; nra.
Qed.

(** An absolute error eps in each output fraction costs 3*eps before
    normalization. Keeping the factor |p-q| also covers identical books. *)
Theorem tally_mixture_error (p q u v eps : R)
    (first : Rabs (((1+p)*u + (2-p)*v)/3 - 1/3) <= eps)
    (second : Rabs (((1+q)*u + (2-q)*v)/3 - 1/3) <= eps) :
  Rabs (p-q) * Rabs (u-v) <= 6*eps.
Proof.
  rewrite <- Rabs_mult. apply Rabs_le.
  unfold Rabs in first, second. repeat destruct Rcase_abs; split; lra.
Qed.

Definition tally_best (p : R) :=
  5/9 + 2*(2*p-1)^2/(9*(1+p)*(2-p)).

(** Rows (a,b,c) and (x,y,z) give white, grey, black on AB and A.
    With row sums fixed, the white and black checks imply the grey one. *)
Theorem tally_mixture_price (p a b c x y z : R) (range : 0<=p<=1)
    (ab : a+b+c=1) (only_a : x+y+z=1)
    (white : (1+p)*a+(2-p)*x=1) (black : (1+p)*c+(2-p)*z=1) :
  (a+p*b+(1-p)*y+z)/3 = tally_best p - (1-p)*x/(1+p) - p*c/(2-p).
Proof.
  assert (first : a-x=(1-3*x)/(1+p)).
  { apply Rmult_eq_reg_l with (1+p); [field_simplify; nra|lra]. }
  assert (second : z-c=(1-3*c)/(2-p)).
  { apply Rmult_eq_reg_l with (2-p); [field_simplify; nra|lra]. }
  replace (a+p*b+(1-p)*y+z) with (1+(1-p)*(a-x)+p*(z-c)).
  - rewrite first, second. unfold tally_best. field; lra.
  - replace b with (1-a-c) by lra. replace y with (1-x-z) by lra. ring.
Qed.

Theorem tally_mixture_upper (p a b c x y z : R) (range : 0<=p<=1)
    (unused : 0<=x /\ 0<=c) (ab : a+b+c=1) (only_a : x+y+z=1)
    (white : (1+p)*a+(2-p)*x=1) (black : (1+p)*c+(2-p)*z=1) :
  (a+p*b+(1-p)*y+z)/3 <= tally_best p.
Proof.
  rewrite (tally_mixture_price p a b c x y z) by assumption.
  assert (0 <= (1-p)*x/(1+p)) by
    (apply Rmult_le_pos; [nra|apply Rlt_le, Rinv_0_lt_compat; lra]).
  assert (0 <= p*c/(2-p)) by
    (apply Rmult_le_pos; [nra|apply Rlt_le, Rinv_0_lt_compat; lra]).
  lra.
Qed.

Theorem tally_mixture_attains (p : R) (range : 0<=p<=1) :
  exists a b y z : R,
    0<=a /\ 0<=b /\ 0<=y /\ 0<=z /\ a+b=1 /\ y+z=1 /\
    (1+p)*a=1 /\ (1+p)*b+(2-p)*y=1 /\ (2-p)*z=1 /\
    (a+p*b+(1-p)*y+z)/3 = tally_best p.
Proof.
  exists (1/(1+p)), (p/(1+p)), ((1-p)/(2-p)), (1/(2-p)).
  unfold tally_best. repeat split.
  all: try (apply Rmult_le_pos; [lra|apply Rlt_le, Rinv_0_lt_compat; lra]).
  all: field; lra.
Qed.

Theorem tally_mixture_floor (p : R) (range : 0<=p<=1) :
  5/9 <= tally_best p /\ (tally_best p = 5/9 <-> 2*p=1).
Proof.
  unfold tally_best. destruct (Req_dec (2*p) 1) as [same|apart].
  - rewrite same. unfold Rdiv. split; [lra|split; lra].
  - assert (0 < 2*(2*p-1)^2/(9*(1+p)*(2-p))).
    { apply Rdiv_lt_0_compat; [nra|apply Rmult_lt_0_compat; lra]. }
    split; [lra|split; lra].
Qed.
