(** Exact rules for a reader who can keep receiving evidence. *)
From Stdlib Require Import ZArith Lia Bool Reals Lra.
Open Scope Z_scope.

Definition population (p a : Z) := p + 1 - a.

(** Note: For fixed primes, shifting two traces by the same amount preserves the difference of their point counts, and this is the only way to preserve it. *)
Theorem population_shift p q a b c d :
  population q b - population p a = population q d - population p c
  <-> a - c = b - d.
Proof. unfold population. lia. Qed.

(** Note: The trace pairs $(-4,-5)$ and $(-3,-4)$ at 5 and 7 give different counts at both primes. Both give three more points at 7. *)
Theorem population_pair :
  population 5 (-4) <> population 5 (-3) /\
  population 7 (-5) <> population 7 (-4) /\
  population 7 (-5) - population 5 (-4) = 3 /\
  population 7 (-4) - population 5 (-3) = 3.
Proof. unfold population. lia. Qed.

(** Note: If two observations differ between the only two rows, retaining either value of the first determines the second. A test accepting just the first row selects the same row as its first value. *)
Theorem trade_entry {X Y : Type} (x x' : X) (y y' : Y) (pass : X -> Y -> Prop)
    (hx : x <> x') (hy : y <> y') (yes : pass x y) (no : ~pass x' y')
    a b (row : (a=x /\ b=y) \/ (a=x' /\ b=y')) :
    (a=x <-> b=y) /\ (a=x' <-> b=y') /\ (pass a b <-> a=x).
Proof. destruct row as [[-> ->]|[-> ->]]; intuition congruence. Qed.

(** Note: Equal total counts in two bins joined together and unequal counts in the first bin force unequal counts in the second. *)
Theorem split_count (l r l' r' : Z) :
  l+r=l'+r' -> l<>l' -> r<>r'.
Proof. lia. Qed.

Section Costs.
Open Scope R_scope.

(** Note: At a real ordinate, multiplying a nonnegative weight by one plus or minus a number in $[-1,1]$ gives two nonnegative contributions. Their sum is twice the weight. *)
Theorem complementary_cost (w c : R) (hw : 0<=w) (hc : -1<=c<=1) :
  0<=w*(1+c) /\ 0<=w*(1-c) /\ w*(1+c)+w*(1-c)=2*w.
Proof. split; [nra|]. split; [nra|ring]. Qed.

(** Note: For totals $C+D-J$ and $C-D+J$, lower sums $P,M$ put $J$ in $[M-C+D,C+D-P]$. The width is the sum of the two totals less $P+M$. *)
Theorem omitted_masses (C D A P M : R) :
    P <= C+D-A -> M <= C-D+A ->
    M-C+D <= A <= C+D-P /\
    (C+D-P)-(M-C+D) = (C+D-A-P)+(C-D+A-M).
Proof. intros. split; [lra|ring]. Qed.

(** Note: An interval of width less than the absolute step cannot contain two different integer multiples of a nonzero real step. *)
Theorem isolate_integer (l r d : R) (i j : Z)
    (size : r-l < Rabs d) (hi : l<=d*IZR i<=r) (hj : l<=d*IZR j<=r) : i=j.
Proof.
  destruct (Z.eq_dec i j) as [ok|ne]; [exact ok|].
  assert (u : 1 <= Rabs (IZR i - IZR j)).
  { destruct (Z.lt_total i j) as [lt|[eq|gt]]; [|contradiction|].
    - pose proof (IZR_le (i+1) j ltac:(lia)) as h.
      rewrite plus_IZR in h. pose proof (Rle_abs (-(IZR i-IZR j))) as k.
      rewrite Rabs_Ropp in k. simpl in h. lra.
    - pose proof (IZR_le (j+1) i ltac:(lia)) as h.
      rewrite plus_IZR in h. pose proof (Rle_abs (IZR i-IZR j)). simpl in h. lra. }
  assert (w : Rabs (d*(IZR i-IZR j)) <= r-l).
  { rewrite Rmult_minus_distr_l. apply Rabs_le. lra. }
  rewrite Rabs_mult in w. pose proof (Rabs_pos d). nra.
Qed.
End Costs.

(** Note: A new charge selects the first of two rows in one inequality exactly when it exceeds the second allowance and does not exceed the first. Equality with the second still admits it. *)
Theorem strict_charge a b w :
    ((w<=a /\ ~w<=b) <-> b<w<=a) /\ (w=b -> w<=b).
Proof. lia. Qed.

(** Note: Nonnegative charges can be added in either order. Exceeding the allowance on a subset rules out every extension. *)
Theorem spend_once (s u v : Z) (hu : 0<=u) (hv : 0<=v) :
    s-u-v=s-v-u /\ (s<u \/ s<v -> s<u+v).
Proof. lia. Qed.

(** Note: Two separately affordable charges defeat the same allowance together exactly when either one exceeds the balance left by the other. *)
Theorem money_left s u v (hu : 0<=u<=s) (hv : 0<=v<=s) :
    (s<u+v <-> s-u<v) /\ (s<u+v <-> s-v<u).
Proof. lia. Qed.

(** Note: At allowance $6396526521$, each of $3548124247$ and $5744627519$ fits alone. Together they leave $-2896225245$. *)
Theorem split_bill :
  3548124247 <= 6396526521 /\ 5744627519 <= 6396526521 /\
  6396526521 - 3548124247 - 5744627519 = -2896225245.
Proof. lia. Qed.

(** Note: Equal remaining allowances for each candidate and test give identical lists after any common further charges. *)
Theorem same_allowances {X I : Type} (s t : X -> I -> Z)
    (h : forall x i, s x i = t x i) (u : I -> Z) x :
    (forall i, u i<=s x i) <-> (forall i, u i<=t x i).
Proof. split; intros ok i; [rewrite <- h|rewrite h]; apply ok. Qed.

Section Continuations.
Context {H F A : Type} (answer : H -> F -> A).

Definition sound_message {M : Type} (send : H -> M) :=
  forall h k, send h=send k -> forall f, answer h f = answer k f.

(** Note: A single answer function works for each attained message exactly when histories sharing that message agree on every allowed continuation. *)
Theorem future_decoder {M : Type} (send : H -> M) :
    sound_message send <->
    forall m, (exists h, send h=m) ->
       exists g : F -> A, forall h, send h=m -> forall f, g f = answer h f.
Proof.
  split.
  - intros safe m [h hit]. exists (answer h).
    intros k other. apply safe. congruence.
  - intros read h k eq f.
    destruct (read (send k) (ex_intro _ k eq_refl)) as [g ok].
    rewrite <- (ok h eq f), <- (ok k eq_refl f). reflexivity.
Qed.

(** Note: Two histories with the same present answer need different messages if one common later choice gives different answers. *)
Theorem later_choice {M : Type} (send : H -> M) (safe : sound_message send)
    h k now later (same : answer h now = answer k now)
    (diff : answer h later <> answer k later) :
    send h <> send k /\ ~ sound_message (fun x => answer x now).
Proof. split; intro e; apply diff; [apply safe|apply e]; assumption. Qed.

(** Note: If every future answer depends only on the present answer and the new input, reporting the present answer suffices. Each attained present answer then has one table of future answers. *)
Theorem present_table now :
    (exists step : A -> F -> A, forall h f, answer h f=step (answer h now) f) ->
    sound_message (fun h => answer h now) /\
    (forall a, (exists h, answer h now=a) ->
      exists g : F -> A, forall h, answer h now=a -> forall f, g f=answer h f).
Proof.
  intros [step rule]. split.
  - intros h k eq f. rewrite (rule h f), (rule k f), eq. reflexivity.
  - intros a _. exists (step a). intros h e f. rewrite (rule h f), e. reflexivity.
Qed.
End Continuations.

(** One decisive receipt so far, one early small receipt, one later
    decisive receipt, one later small receipt. True means B is out. *)
Definition settled (u v w z : bool) := u || w || (v && z).
Inductive status := open_both | credit | finished.
Definition send_status (u v : bool) :=
  if u then finished else if v then credit else open_both.
Definition resume_status (m : status) (w z : bool) :=
  match m with finished => true | credit => w || z | open_both => w end.

(** Note: For the rule $u\lor w\lor(v\land z)$, sending whether $u$ holds and, only if it fails, whether $v$ holds, suffices for every later $w,z$. *)
Theorem three_suffice u v w z :
    resume_status (send_status u v) w z = settled u v w z.
Proof. destruct u,v,w,z; reflexivity. Qed.

(** Note: For $u\lor w\lor(v\land z)$, early pairs $(0,0),(0,1),(1,0)$ must receive distinct messages. The two possible later pairs $(0,0),(0,1)$ already force this. *)
Theorem three_required {M : Type} (send : bool -> bool -> M)
    (safe : forall u v a b, send u v=send a b ->
       forall z, settled u v false z=settled a b false z) :
    send false false <> send false true /\
    send false false <> send true false /\
    send false true <> send true false.
Proof.
  split; [|split]; intro eq;
    [pose proof (safe _ _ _ _ eq true)|
     pose proof (safe _ _ _ _ eq false)|
     pose proof (safe _ _ _ _ eq false)]; discriminate.
Qed.

(** Note: A rule triggered by any of 38, 40, 41, 42, 43 or by the pair 39 and 44 fails to trigger on exactly three selections of these seven places. *)
Theorem seven_rule (a b c d e f g : bool) :
  settled (a || c || d || e || f) b false g = false <->
    a=false /\ c=false /\ d=false /\ e=false /\ f=false /\
    ((b=false /\ g=false) \/ (b=true /\ g=false) \/ (b=false /\ g=true)).
Proof.
  unfold settled. rewrite !Bool.orb_false_iff, Bool.andb_false_iff.
  destruct b,g; intuition congruence.
Qed.

(** A test is named by its position in the original list. *)
From Stdlib Require Import List.
Import ListNotations.

(** Note: If two trials are each rejected by just one test and those tests differ, every selection preserving both rejections must keep both tests. *)
Theorem force_both {X : Type} (failures : X -> list nat) (keep : nat -> bool)
    x y i j (left : failures x = [i]) (right : failures y = [j]) (different : i<>j)
    (safe : forall u, failures u <> [] -> existsb keep (failures u) = true) :
    keep i = true /\ keep j = true /\ i<>j.
Proof.
  pose proof (safe x ltac:(rewrite left; discriminate)) as a.
  pose proof (safe y ltac:(rewrite right; discriminate)) as b.
  rewrite left in a. rewrite right in b.
  simpl in a,b. rewrite Bool.orb_false_r in a,b. auto.
Qed.

(** A finite list of requests for congruences at one prime. A nonpositive
    precision imposes no condition. The same site may occur more than once. *)
Open Scope Z_scope.
Section Precision.
Context {X : Type} (site need : X -> Z).

Lemma strongest_slip x xs :
  exists j, In j (x :: xs) /\
    forall i, In i (x :: xs) -> need i <= need j.
Proof.
  revert x. induction xs as [|a xs IH]; intro x.
  - exists x. split; [left; reflexivity|]. intros i [<-|[]]. lia.
  - destruct (IH a) as [j [hj best]].
    destruct (Z_le_dec (need x) (need j)) as [le|gt].
    + exists j. split; [right; exact hj|].
      intros i [<-|hi]; auto.
    + exists x. split; [left; reflexivity|].
      intros i [<-|hi]; [lia|]. specialize (best i hi). lia.
Qed.

Definition slip_agreement i j r :=
  (5 ^ (Z.max 0 r) | site i - site j).

Lemma inspect_slips j xs :
  (forall i, In i xs -> slip_agreement i j (need i)) \/
  (exists i, In i xs /\ ~ slip_agreement i j (need i)).
Proof.
  induction xs as [|i xs IH].
  - left. inversion 1.
  - destruct IH as [pass|[w [hw bad]]].
    + unfold slip_agreement in *.
      destruct (Z.eq_dec ((site i-site j) mod 5 ^ Z.max 0 (need i)) 0) as [e|e].
      * left. intros w [<-|hw]; [|apply pass; exact hw].
        apply Z.mod_divide; [apply Z.pow_nonzero; lia|exact e].
      * right. exists i. split; [left; reflexivity|].
        intro div. apply e. apply Z.mod_divide; [apply Z.pow_nonzero; lia|exact div].
    + right. exists w. split; [right|]; assumption.
Qed.

(** One site meets every request or two sites disagree even at the
    weaker precision. In the latter case no third integer can meet both. *)
Theorem two_slips_or_one_site x xs :
    (exists j, In j (x :: xs) /\
       forall i, In i (x :: xs) -> slip_agreement i j (need i)) \/
    (exists i j, In i (x :: xs) /\ In j (x :: xs) /\
       ~ slip_agreement i j (Z.min (need i) (need j))).
Proof.
  destruct (strongest_slip x xs) as [j [hj best]].
  destruct (inspect_slips j (x::xs)) as [all|[i [hi bad]]].
  - left. now exists j.
  - right. exists i,j. rewrite Z.min_l by now apply best. auto.
Qed.
End Precision.

(** An exact last digit is stable under an error divisible by one
    further power. Take m = p^r for a valuation at a prime p. *)
Definition last_digit (p m x : Z) := (m | x) /\ ~ (p*m | x).

Theorem keep_digit p m x y
    (old : last_digit p m x) (error : (p*m | y-x)) :
    last_digit p m y.
Proof.
  destruct old as [[k e] strict], error as [l f]. split.
  - exists (k+l*p).
    nia.
  - intros [j h]. apply strict. exists (j-l). nia.
Qed.

(** Charge the chosen witnesses once. Every occurrence left over has
    nonnegative weight. An additional occurrence here is too expensive. *)
Theorem no_spare_copy (paid limit price extras rest : Z)
    (counts : 0 <= extras) (tail : 0 <= rest) (fits : paid <= limit)
    (budget : paid + extras*price + rest <= limit)
    (gap : limit - paid < price) : extras = 0.
Proof. nia. Qed.

(** A finite change of coordinates can preserve the list of answers
    with multiplicities, even when it changes each named input. The
    answer can itself be a pair of a reading and its assigned weight. *)
From Stdlib Require Import Sorting.Permutation.

Theorem same_reading_counts {A B C : Type} (old : list A) (fresh : list B)
    (move : A -> B) (f : A -> C) (g : B -> C)
    (covers : Permutation (map move old) fresh)
    (agrees : forall x, In x old -> f x = g (move x)) :
    Permutation (map f old) (map g fresh).
Proof.
  eapply Permutation_trans; [|exact (Permutation_map g covers)].
  rewrite map_map. apply Permutation_refl'.
  apply map_ext_in. exact agrees.
Qed.
