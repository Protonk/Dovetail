(** Small operations used when passing from one measurement to another.
    The witnesses, field data and identification of a reader come separately. *)
From Stdlib Require Import ZArith Lia Bool Reals Lra List.
From Dovetail Require Import Receipts.
Open Scope Z_scope.

(** Note: At a fixed good prime the trace determines the group order and conversely. Equal traces at two primes give orders differing by the difference of the primes. *)
Theorem count_invert p q a b :
  (population p a = population p b <-> a=b) /\
  population q a - population p a = q-p.
Proof. unfold population. lia. Qed.

(** Note: Keeping the group order fixed forces a change of trace equal to the change of prime. *)
Theorem count_keep p q a b :
  population p a = population q b <-> b-a=q-p.
Proof. unfold population. lia. Qed.

(** Note: With a common trace $a$, moving from prime $p$ to $q$ changes the square-index coefficient $a^2-p$ by $p-q$ and the power trace $a^2-2p$ by $2(p-q)$. *)
Theorem prime_square (p q a : Z) :
  (a*a-q)-(a*a-p)=p-q /\ (a*a-2*q)-(a*a-2*p)=2*(p-q).
Proof. lia. Qed.

(** Note: The second grid preserves the squared length of every displacement on the first. Its horizontal stops have exactly the coordinates $25t$ for integer $t$. *)
Theorem two_sheets :
  (forall i j, (3*i-4*j)^2+(4*i+3*j)^2=(5*i)^2+(5*j)^2) /\
  (forall x, (exists i j, 4*i+3*j=0 /\ 3*i-4*j=x) <-> (25 | x)).
Proof.
  split; [intros; ring|]. intro x. split.
  - intros [i [j [h e]]]. exists (-i-j). lia.
  - intros [t eq]. exists (3*t),(-4*t). lia.
Qed.

(** Note: Knowing $2i+j$ and $j$ modulo eight determines $i$ modulo four. Adding four to $i$ preserves both readings. *)
Theorem paired_residues (i j k l : Z) :
  ((8 | 2*i+j-(2*k+l)) -> (8 | j-l) -> (4 | i-k)) /\
  (8 | 2*(i+4)+j-(2*i+j)) /\ (8 | j-j).
Proof.
  split; [intros [x X] [y Y]; exists (x-y); lia|].
  split; [exists 1|exists 0]; lia.
Qed.

(** Note: In a list of integer requirements, one residue modulo a multiple of every modulus suffices if its representative meets every requirement. *)
Theorem nested_promises {I : Type} (m r : I -> Z) (i : I)
    (largest : forall j, (m j | m i))
    (ok : forall j, (m j | r i - r j)) z :
    (m i | z-r i) <-> forall j, (m j | z-r j).
Proof.
  split; [|intro all; apply all]. intros [k eq] j.
  destruct (largest j) as [a u]. destruct (ok j) as [b v].
  exists (k*a+b). rewrite u in eq. nia.
Qed.

(** Note: If eight protected entries must remain, an image promised to have size four or sixteen has size sixteen. *)
Theorem protected_entries n : 8<=n -> (n=4 \/ n=16) -> n=16.
Proof. lia. Qed.

(** Note: Two signs with product $+1$ determine each other even if neither sign is fixed in advance. *)
Theorem endpoint_sign x y : (x=1 \/ x= -1) -> x*y=1 -> x=y.
Proof. intros [->| ->]; lia. Qed.

(** Note: If the secret labels are bits, changing both by the same bit preserves their sum modulo two and changing just one reverses it. *)
Theorem move_pair x y z :
  xorb (xorb x z) (xorb y z)=xorb x y /\
  xorb (negb x) y=negb (xorb x y).
Proof. destruct x,y,z; split; reflexivity. Qed.

(** Note: If twice each of two residues agrees modulo eight, the residues coincide or differ by four. Both cases occur. *)
Theorem doubled_residue (u v : Z) :
   ((8 | 2*u-2*v) <-> (8 | u-v) \/ (8 | u-v-4)) /\
   (8 | 2*(u+4)-2*u) /\ ~ (8 | u+4-u).
Proof.
  split.
  - split.
    + intros [k h]. destruct (Z.Even_or_Odd k) as [[a eq]|[a eq]].
      * left. exists a. lia.
      * right. exists a. lia.
    + intros [[a eq]|[a eq]]; [exists (2*a)|exists (2*a+1)]; lia.
  - split; [exists 1|intros [a eq]]; lia.
Qed.

Section Evidence.
Context {X I : Type} (fits : X -> I -> Prop).
Definition retained (seen : I -> Prop) x := forall i, seen i -> fits x i.

(** Note: A list isolates a specified admissible candidate exactly when every rival fails some retained test, for a finite list with decidable tests and candidate equality. *)
Theorem isolate_by_tests (xs : list I) (target : X)
    (compare : forall x, {x=target}+{x<>target})
    (dec : forall x i, {fits x i}+{~fits x i})
    (ok : forall i, In i xs -> fits target i) :
    (forall x, (forall i, In i xs -> fits x i) -> x=target) <->
    (forall x, x<>target -> exists i, In i xs /\ ~fits x i).
Proof.
  split.
  - intros uniq x diff.
    destruct (Forall_dec (fits x) (dec x) xs) as [all|bad].
    + rewrite Forall_forall in all. contradiction (diff (uniq x all)).
    + clear ok uniq diff. induction xs as [|i rest ih].
      * exfalso. apply bad. constructor.
      * destruct (dec x i) as [yes|no].
        -- destruct (ih ltac:(intro h; apply bad; constructor; assumption)) as [j [mem n]].
           exists j. split; [right|]; assumption.
        -- exists i. split; [left; reflexivity|assumption].
  - intros hit x legal.
    destruct (compare x) as [eq|ne]; [exact eq|].
    destruct (hit x ne) as [i [mem n]]. contradiction (n (legal i mem)).
Qed.

(** Note: If a rival fails just one test, any selection isolating the target must retain that test. *)
Theorem essential_test (target rival : X) j (seen : I -> Prop)
    (other : rival<>target) (miss : ~fits rival j)
    (rest : forall i, ~fits rival i -> i=j)
    (unique : forall x, retained seen x -> x=target)
    (included : {seen j}+{~seen j})
    (choose : forall i, {fits rival i}+{~fits rival i}) :
    seen j.
Proof.
  destruct included as [ok|absent]; [assumption|]. exfalso. apply other, unique. intros i keep.
  destruct (choose i) as [yes|no]; [exact yes|].
  rewrite (rest i no) in keep. contradiction.
Qed.

(** Note: For tests applied separately to each candidate, remembering the full surviving set preserves every later intersection. *)
Theorem keep_candidates old old' (more : I -> Prop)
    (same : forall x, retained old x <-> retained old' x) x :
    retained (fun i => old i \/ more i) x <->
    retained (fun i => old' i \/ more i) x.
Proof. unfold retained in *. specialize (same x). firstorder. Qed.

(** Note: A common reply cannot determine an entry if two different entries give it. Even a continuation of each entry cannot be chosen from that reply if the continuation must project back to it. *)
Theorem no_common_lift {Y Z : Type} (view : X -> Y) (project : Z -> X)
    a b (diff : a<>b) (same : view a=view b) :
    (~ exists read : Y -> X, read (view a)=a /\ read (view b)=b) /\
    (~ exists lift : Y -> Z, project (lift (view a))=a /\ project (lift (view b))=b).
Proof. split; intros [f [l r]]; congruence. Qed.

(** Note: Once the witnessed and permitted sets agree, any intermediate set of answers agrees with both. *)
Theorem sandwiched (lo actual hi : X -> Prop)
    (l : forall x, lo x -> actual x) (r : forall x, actual x -> hi x)
    (eq : forall x, lo x <-> hi x) x : lo x <-> actual x.
Proof. firstorder. Qed.
End Evidence.

Section Differences.
Open Scope R_scope.

(** Note: Adding the same amount to two readings preserves their difference. Every pair with the same difference arises this way. *)
Theorem equal_changes (a b c d : R) :
    a-b=c-d <-> exists t, c=a+t /\ d=b+t.
Proof. split; [intro; exists (c-a)|intros [t [u v]]]; lra. Qed.

(** Note: For a gap $tx$ at site $x$, knowing it at one nonzero site determines $t$. At zero all slopes agree. *)
Theorem slope_site (t u x : R) :
  (x<>0 -> t*x=u*x -> t=u) /\ t*0=u*0.
Proof. split; [intros ne eq; apply (Rmult_eq_reg_r x); assumption|ring]. Qed.

(** Note: A straight and a curved change $d$ and $d'+Ct$ with $d\ne d'$ and $C\ne0$ meet at a nonzero request. *)
Theorem meeting_site (d e c : R) (ne : d<>e) (nz : c<>0) :
  exists t, t<>0 /\ d=e+c*t.
Proof.
  exists ((d-e)/c). assert (eq : d=e+c*((d-e)/c)) by (field; assumption).
  split; [intro z; rewrite z in eq; lra|exact eq].
Qed.

(** Note: Multiplying a proposed generator by four multiplies the two-by-two Gram determinant by sixteen, which can exactly replace a missing factor of sixteen. *)
Theorem scale_area (a b c : R) :
  a*(16*c)-(4*b)^2=16*(a*c-b^2).
Proof. ring. Qed.
End Differences.

(** Note: A common period permits two distinct steps with identical records at every visit. With steps 1 and $1+m$ for period $m>0$, even their squares differ. *)
Theorem period_rival {X : Type} (f : Z -> X) (m : Z) (hm : 0<m)
    (same : forall u v, (m | u-v) -> f u=f v) :
  (forall n, f (n*1)=f (n*(1+m))) /\ 1^2<>(1+m)^2.
Proof. split; [intro n; apply same; exists (-n); ring|nia]. Qed.

(** Note: Knowing three bits whose sum modulo two is fixed, one can flip any two together and preserve the sum. Flipping all three reverses it. *)
Theorem flip_two a b c :
  let p := fun x y z => xorb x (xorb y z) in
  p a b c=p (negb a) (negb b) c /\
  p a b c=p (negb a) b (negb c) /\
  p a b c=p a (negb b) (negb c) /\
  p a b c<>p (negb a) (negb b) (negb c).
Proof. destruct a,b,c; simpl; repeat split; discriminate. Qed.

(** Note: A displacement on the second grid determines both counts. Modulo five, mapping the east and north steps to 2 and 1 kills both arrows, while 3 and 1 returns 3 and 1. *)
Theorem grid_marks :
  (forall i j k l : Z, 3*i-4*j=3*k-4*l -> 4*i+3*j=4*k+3*l -> i=k /\ j=l) /\
  (3*2+4) mod 5=0 /\ (-4*2+3) mod 5=0 /\
  (3*3+4) mod 5=3 /\ (-4*3+3) mod 5=1.
Proof. split; [intros; lia|repeat split; reflexivity]. Qed.

(** Note: For two marks $3i+j$ and $2i+j$ modulo five, vanishing of both forces each coefficient to vanish modulo five. *)
Theorem common_line i j :
  (5 | 3*i+j) -> (5 | 2*i+j) -> (5 | i) /\ (5 | j).
Proof. intros [x a] [y b]. split; [exists (x-y)|exists (3*y-2*x)]; lia. Qed.

(** Note: If the same number is added to two readings modulo seven, their difference still determines the signed move in $[-2,1]$. Independent changes need not preserve it. *)
Theorem shared_offset (x k l a : Z) (hk : -2<=k<=1) (hl : -2<=l<=1) :
  ((7 | ((x+k+a)-(x+a))-l) -> k=l) /\
  (exists b, (7 | ((x+k+b)-(x+a))-l)).
Proof. split; [intros [q e]; lia|exists (a+l-k),0; lia]. Qed.

(** Note: If two residues are opposite both before and after the same step, twice the step is zero modulo the period. *)
Theorem opposite_step x y h m :
    (m | x+y) -> (m | (x+h)+(y+h)) -> (m | 2*h).
Proof. intros [u a] [v b]. exists (v-u). lia. Qed.

(** Note: A shared bit can be removed from a sum modulo two by adding it once more. If the changes are independent, the same sum allows either first bit. *)
Theorem common_bit a b :
    xorb (xorb a b) b=a /\ forall c, exists d, xorb c d=xorb a b.
Proof.
  split; [destruct a,b; reflexivity|].
  intro c. exists (xorb c (xorb a b)). destruct a,b,c; reflexivity.
Qed.

(** Note: If two possible authors can each give either answer with the same visible record, one further bit cannot identify both the author and the answer. *)
Theorem four_in_two (send : bool -> bool -> bool) :
    ~ (forall a b c d, send a b=send c d -> a=c /\ b=d).
Proof.
  intro h. assert (k : forall x y, send false x <> send true y)
    by (intros x y e; destruct (h _ _ _ _ e); discriminate).
  assert (u : send false false <> send false true)
    by (intro e; destruct (h _ _ _ _ e); discriminate).
  specialize (k false false) as l. specialize (k true false) as r.
  destruct (send false false), (send false true), (send true false); congruence.
Qed.

(** Note: Given the sum modulo two of three bits, knowing the last two recovers the first. If either added bit is free, both original bits fit. *)
Theorem masked_bit h a b :
   xorb (xorb (xorb (xorb h a) b) b) a = h /\
   (forall k, exists c, xorb (xorb k c) b=xorb (xorb h a) b) /\
   (forall k, exists c, xorb (xorb k a) c=xorb (xorb h a) b).
Proof.
  destruct h,a,b; split; try reflexivity; split; intros [];
    first [exists false; reflexivity | exists true; reflexivity].
Qed.

(** Note: Two positions modulo 18 and 20 can come from one integer exactly when their parities agree. *)
Theorem clock_pair (a b : Z) :
    (exists x, (18 | x-a) /\ (20 | x-b)) <-> (2 | a-b).
Proof.
  split.
  - intros [x [[u hu] [v hv]]]. exists (10*v-9*u). lia.
  - intros [k hk]. exists (a+18*k). split; exists k; lia.
Qed.

(** Note: If the entries for a mark are exactly two specified choices, a bit that differs on them resolves the entry. *)
Theorem pair_label {X I : Type} (mark : X -> I) (bit : X -> bool)
    (i : I) (a b : X) (two : forall x, mark x=i <-> x=a \/ x=b)
    (opposite : bit a<>bit b) :
    a<>b /\ mark a=i /\ mark b=i /\
    forall x y, mark x=i -> mark y=i -> bit x=bit y -> x=y.
Proof.
  split; [congruence|]. split; [apply two; auto|]. split; [apply two; auto|].
  intros x y u v. apply two in u. apply two in v. destruct u,v; congruence.
Qed.

(** Note: For a linear reading $x_2y_3+x_3y_2$ modulo two, agreement against both coordinate vectors is equivalent to agreement against every pair. *)
Theorem two_coordinates (a b c d : bool) :
  let test := fun x y u v => xorb (x && v) (y && u) in
  (test a b true false=test c d true false /\
   test a b false true=test c d false true) <->
  (forall u v, test a b u v=test c d u v).
Proof.
  cbn. split; [|intros h; split; apply h].
  destruct a,b,c,d; simpl; intros [h k] u v; try discriminate; reflexivity.
Qed.

(** Note: For an even fifth gap $K+Cx^2/2$ the difference from the value at zero vanishes at $x=1$ exactly when $C=0$. At $x=0$ every $C$ gives the same value. *)
Theorem unit_probe (K C : R) :
  ((K+C*1^2/2=K <-> C=0) /\ K+C*0^2/2=K)%R.
Proof. split; [split; nra|nra]. Qed.

(** Note: All pairs of bits and just those ending in zero give identical first coordinates. A request ending in one separates the two sets. *)
Theorem coarse_enough :
  (forall p : bool*bool, exists a : bool*bool, snd a=false /\ fst a=fst p) /\
  (forall p : bool*bool, snd p=true -> ~exists a : bool*bool, snd a=false /\ a=p).
Proof.
  split; [intro p; exists (fst p,false); auto|intros p h [a [u v]]; congruence].
Qed.
