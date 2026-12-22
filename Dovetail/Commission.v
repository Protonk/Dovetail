(** Readings are scalar, but a clerk must return an actual history.
    Project only after the current receipts have been applied. *)
From Stdlib Require Import Reals Lra ZArith Lia List Permutation.
From Dovetail Require Import StringCuts.
Import ListNotations.
Open Scope R_scope.

Definition slip_ends (s:R -> Prop) l h :=
  s l /\ s h /\ forall x, s x -> l<=x<=h.
Definition fits_slips (s:R -> Prop) x c :=
  forall y, s y -> Rabs (x-y)<=c.
Definition commissioned (s:R -> Prop) c :=
  exists x, s x /\ fits_slips s x c.

Lemma slip_abs x c : Rabs x<=c <-> -c<=x<=c.
Proof.
  split; [|apply Rabs_le]. intro a.
  pose proof (Rle_abs x). pose proof (Rle_abs (-x)) as e.
  rewrite Rabs_Ropp in e. lra.
Qed.

(** Note: Two bits $i,j$ have an even sum precisely when they agree. *)
Theorem even_slip (i j:Z) (a:(0<=i<=1)%Z) (b:(0<=j<=1)%Z) :
  ((exists k, (i+j=2*k)%Z) <-> i=j).
Proof. split; [intros [k h]; lia|intro e; exists i; lia]. Qed.

(** Note: With attained extremes $l,h$, a quotation $x$ meets error $c$ exactly when $h-c\le x\le l+c$. *)
Theorem slip_band s l h x c (ends:slip_ends s l h) :
  fits_slips s x c <-> h-c<=x<=l+c.
Proof.
  destruct ends as [a [b k]]. split.
  - intro f. pose proof (proj1 (slip_abs _ _) (f l a)).
    pose proof (proj1 (slip_abs _ _) (f h b)). lra.
  - intros g y v. specialize (k y v). apply slip_abs. lra.
Qed.

(** Note: Twice the required allowance for $x$ is the span $h-l$ plus the displacement $|2x-l-h|$, when both extremes are attained. *)
Theorem slip_distance s l h x c (ends:slip_ends s l h) :
  fits_slips s x c <-> h-l+Rabs (2*x-l-h)<=2*c.
Proof.
  rewrite (slip_band _ _ _ _ _ ends). unfold Rabs.
  destruct (Rcase_abs (2*x-l-h)); split; lra.
Qed.

(** Note: If the quoted slip survives a restriction, its former allowance still suffices. *)
Theorem keep_slip (s t:R -> Prop) x c (sub:forall y,t y -> s y)
    (old:fits_slips s x c) (still:t x) : commissioned t c.
Proof. exists x. split; [exact still|intros y hy; apply old, sub, hy]. Qed.

(** Note: At centre one, the contrast of $1+(7-e)t^2+et^2$ is $56r$ for every radius $r$. *)
Theorem site_receipt (e r:R) :
  2*((1+(7-e)*(1+r)^2+e*(1+r)^2)-(1+(7-e)*(1-r)^2+e*(1-r)^2))=56*r.
Proof. ring. Qed.

(** Note: For $x=14-2e$, the unsigned reading $|2e-1|=1$ permits exactly $x=12$ and $x=14$. *)
Theorem unsigned_gauge e x (h:x=14-2*e) :
  Rabs (2*e-1)=1 <-> x=12 \/ x=14.
Proof. unfold Rabs. destruct (Rcase_abs (2*e-1)); split; intros; intuition lra. Qed.

(** Note: After an affordable opening, refusal with new attained extremes $l,h$ is equivalent to excluding every survivor from $[h-c,l+c]$. *)
Theorem lost_slip s t l h c (start:commissioned s c) (ends:slip_ends t l h) :
  (commissioned s c /\ ~commissioned t c) <->
  forall y, t y -> y<h-c \/ l+c<y.
Proof.
  split.
  - intros [_ no] y v. destruct (Rlt_dec y (h-c)); [left; assumption|].
    destruct (Rlt_dec (l+c) y); [right; assumption|].
    exfalso. apply no. exists y. split; [assumption|].
    apply (slip_band _ _ _ _ _ ends). lra.
  - intro cut. split; [assumption|]. intros [y [v f]].
    apply (slip_band _ _ _ _ _ ends) in f. specialize (cut y v). lra.
Qed.

(** Note: The three readings $16,144,400$ require $256$ with a slip. Removing $144$ raises the requirement to $384$. *)
Theorem order_charge c :
  (commissioned (fun x => x=16 \/ x=144 \/ x=400) c <-> 256<=c) /\
  (commissioned (fun x => x=16 \/ x=400) c <-> 384<=c).
Proof.
  unfold commissioned, fits_slips.
  split; split.
  - intros [x [v h]]. destruct v as [-> |[-> | ->]].
    + specialize (h 400 ltac:(auto)). apply slip_abs in h. lra.
    + specialize (h 400 ltac:(auto)). apply slip_abs in h. lra.
    + specialize (h 16 ltac:(auto)). apply slip_abs in h. lra.
  - intro. exists 144. split; [auto|]. intros y v. apply slip_abs. intuition lra.
  - intros [x [v h]]. destruct v as [-> | ->].
    + specialize (h 400 ltac:(auto)). apply slip_abs in h. lra.
    + specialize (h 16 ltac:(auto)). apply slip_abs in h. lra.
  - intro. exists 16. split; [auto|]. intros y v. apply slip_abs. intuition lra.
Qed.

(** Note: With orders $16$ and $900$ still possible, a slip at most $400$ or at least $484$ needs at least $468$. *)
Theorem opening_charge (s:R -> Prop) x c (lo:s 16) (hi:s 900)
  (gap:x<=400 \/ 484<=x) (fits:fits_slips s x c) : 468<=c.
Proof.
  pose proof (proj1 (slip_abs _ _) (fits 16 lo)).
  pose proof (proj1 (slip_abs _ _) (fits 900 hi)). lra.
Qed.

(** Search permutations of announced receipts. Histories may have
    identical readings but survive different later exclusions. *)
Section Delivery.
Context {A H:Type} (keep:A -> H -> Prop) (value:H -> R).

Definition live_price (live:H -> Prop) c :=
  commissioned (fun x => exists h, live h /\ value h=x) c.

Fixpoint on_route (live:H -> Prop) c (xs:list A) : Prop :=
  match xs with
  | [] => live_price live c
  | a::ys => live_price live c /\ on_route (fun h => live h /\ keep a h) c ys
  end.

Definition can_deliver live c (xs:list A) :=
  exists ys, Permutation xs ys /\ on_route live c ys.

(** Note: A nonempty file admits a funded order exactly when the opening is funded and some first receipt leaves a funded order for the rest. *)
Theorem first_delivery live c xs (nonempty:xs<>[]) :
  can_deliver live c xs <->
  live_price live c /\ exists l a r, xs=l++a::r /\
     can_deliver (fun h => live h /\ keep a h) c (l++r).
Proof.
  split.
  - intros [[|a ys] [perm good]].
    + symmetry in perm. apply Permutation_nil in perm. contradiction.
    + destruct good as [openok tail]. split; [assumption|].
      assert (member:In a xs).
      { eapply Permutation_in; [symmetry; exact perm|now left]. }
      destruct (in_split a xs member) as [l [r e]]. subst xs.
      exists l,a,r. split; [reflexivity|]. exists ys. split; [|assumption].
      apply (Permutation_cons_inv (a:=a)). eapply Permutation_trans;
        [apply Permutation_middle|exact perm].
  - intros [openok [l [a [r [-> [ys [perm tail]]]]]]].
    exists (a::ys). split.
    + eapply Permutation_trans; [symmetry; apply Permutation_middle|now apply perm_skip].
    + now split.
Qed.
End Delivery.

Definition two_piles (s:R -> Prop) (a x:R) := s x \/ s (x-a).

Lemma pile_bounds s u a (e:slip_ends s 0 u) (pos:0<=a) :
  slip_ends (two_piles s a) 0 (a+u).
Proof.
  destruct e as [lo [hi bounds]]. split; [now left|]. split.
  - right. now replace (a+u-a) with u by ring.
  - intros x [f|f]; specialize (bounds _ f); lra.
Qed.

(** Note: If the remaining totals have attained extremes $0,u$ and a piece $a\ge0$ can be included or omitted independently, allowance $a$ suffices exactly when $u\le a$. *)
Theorem earliest_cut s u a (e:slip_ends s 0 u) (pos:0<=a) :
  commissioned (two_piles s a) a <-> u<=a.
Proof.
  pose proof (pile_bounds _ _ _ e pos) as ends.
  split.
  - intros [x [_ ok]]. apply (slip_band _ _ _ _ _ ends) in ok. lra.
  - intro. exists a. split.
    + right. replace (a-a) with 0 by ring. apply e.
    + apply (slip_band _ _ _ _ _ ends). lra.
Qed.

(** Note: For a free piece $a$ at least as long as the remaining range $[0,u]$ with both ends available, the least allowance with a slip is $a$. *)
Theorem two_pile_price s u a c (e:slip_ends s 0 u) (big:u<=a) :
  commissioned (two_piles s a) c <-> a<=c.
Proof.
  assert (pos:0<=a) by (pose proof (proj2 (proj2 e) 0 (proj1 e)); lra).
  pose proof (pile_bounds _ _ _ e pos) as ends.
  split.
  - intros [x [v ok]]. apply (slip_band _ _ _ _ _ ends) in ok.
    destruct v as [h|h]; pose proof (proj2 (proj2 e) _ h); lra.
  - intro. exists a. split.
    + right. replace (a-a) with 0 by ring. apply e.
    + apply (slip_band _ _ _ _ _ ends). lra.
Qed.

(** Note: For every finite prefix with remaining length $W$, the optimal errors are $W/2$ for a number and $15W/16$ for a compatible diary. *)
Theorem two_estimates b n :
  (forall c, (exists x, cut_covers b n x c) <-> cut_width n/2<=c) /\
  (forall c, (exists x, possible_value b n x /\ cut_covers b n x c)
      <-> 15*cut_width n/16<=c).
Proof.
  destruct (real_radius b n) as [f opt]. destruct (diary_radius b n) as [[x [v g]] best].
  pose proof (cut_step n). split; intro c; split.
  - intros [y ok]. exact (opt _ _ ok).
  - intro. exists (saved_length b n+cut_width n/2). intros z a. specialize (f z a). lra.
  - intros [y [p ok]]. specialize (best _ _ p ok). lra.
  - intro. exists x. split; [assumption|]. intros z a. specialize (g z a). lra.
Qed.

(** Note: With a one at visit one, the total is $15/16$ exactly when every later reply is zero. *)
Theorem last_cut b x (f:cut_value b x) (start:b O=true) :
  x=15/16 <-> forall j, (0<j)%nat -> b j=false.
Proof.
  assert (first:saved_length b 1=15/16).
  { cbn [saved_length]. rewrite start. unfold cut_width. simpl. field. }
  split.
  - intros eq j hj. destruct (b j) eqn:e; [|reflexivity].
    pose proof (nested_cuts b 1 j hj). specialize (f (S j)).
    cbn [saved_length] in f.
    rewrite e in f. pose proof (cut_positive (S j)). lra.
  - intro later.
    assert (r:cut_value b (saved_length b 1+0)).
    { intros [|j]; [specialize (f O); cbn [saved_length] in *; rewrite start in *;
                      unfold cut_width in *; simpl in *; lra|].
      assert (same:saved_length b (S j)=saved_length b 1).
      { induction j; [reflexivity|].
        change (saved_length b (S j)+(if b (S j) then 15*cut_width (S (S j)) else 0)=saved_length b 1).
        rewrite later by lia. lra. }
      rewrite same. pose proof (cut_positive (S j)). lra. }
    pose proof (reading_order b _ _ f r). pose proof (reading_order b _ _ r f). lra.
Qed.

(** Note: For prices $1,2,1,0$ at opening, distance alone, side alone and both, an allowance of $2c$ pays for all stages except distance alone exactly when $1\le2c<2$. *)
Theorem gauge_window c :
  (1<=2*c /\ ~2<=2*c /\ 1<=2*c /\ 0<=2*c) <-> 1<=2*c<2.
Proof. split; intros; lra. Qed.

(** Note: For prices $256,384,128,0$ at opening, A alone, B alone and both, the required two delivery patterns hold exactly for $2\le3c$ and $c<1$ at allowance $384c$. *)
Theorem order_window c :
  (256<=384*c /\ ~384<=384*c /\ 128<=384*c /\ 0<=384*c) <-> 2<=3*c /\ c<1.
Proof. split; intros; lra. Qed.

(** Note: If $W=nu$ with $u>0$, the block $W-u$ covers its tail $u$ exactly when $n\ge2$. Its share is then $(n-1)/n$. *)
Theorem run_share W u n (size:W=n*u) (pos:0<u) :
  (u<=W-u <-> 2<=n) /\ (2<=n -> (W-u)/W=(n-1)/n).
Proof.
  subst W. split; [split; intros; nra|]. intro big.
  assert (nz:n<>0) by lra. assert (uz:u<>0) by lra. field; auto.
Qed.

(** Note: For $l\le x\le h$, the distance to the nearer end plus the worst error against the two ends is exactly $h-l$. *)
Theorem allowance_depth l h x (inrange:l<=x<=h) :
  Rmin (x-l) (h-x) + Rmax (Rabs (x-l)) (Rabs (x-h)) = h-l.
Proof.
  rewrite Rabs_right by lra. rewrite Rabs_left1 by lra.
  unfold Rmin, Rmax. repeat destruct Rle_dec; lra.
Qed.
