(** The paired step recurrence and a finite lower bound on the
    winning index. The analytic limit is separate. *)
From Stdlib Require Import Reals Lra Lia.
Open Scope R_scope.

(** Note: With $s=1-2x^2$, the denominator $27-25s$ is twice $1+25x^2$. The folded function takes the same value as the original. *)
Theorem cut_fold (s x:R) (fold:s=1-2*x^2) :
   27-25*s=2*(1+25*x^2) /\ 2/(27-25*s)=1/(1+25*x^2).
Proof.
  assert (0<1+25*x^2) by nra.
  assert (e:27-25*s=2*(1+25*x^2)) by (rewrite fold; ring).
  split; [exact e|]. rewrite e. field. lra.
Qed.

Lemma cs_ratio (m i a:R) (hm:3<=m) (hi:1<=i<=m-1) (ha:a=m-1/2) :
  (m-i+1)*(a^2-(i-1)^2) < (m+i)*(a^2-i^2).
Proof.
  assert (g:0<a^2-i^2-(m-i+1)).
  { pose proof (Rmult_le_pos (m-1-i) (m+i-2) ltac:(lra) ltac:(lra)). nra. }
  pose proof (Rmult_lt_0_compat (2*i-1) (a^2-i^2-(m-i+1)) ltac:(lra) g). nra.
Qed.

(** Note: For a positive strictly decreasing sequence $r$ starting at one, start $v$ at one and replace it at each step by twice the new $r$ minus the previous $v$. At every positive index, $2r-1$ bounds $v$ below and $|v|<1$. *)
Theorem cut_rates (r v:nat->R) (j:nat)
    (r0:r O=1) (v0:v O=1)
    (down:forall i, (i<j)%nat -> 0<r (S i)<r i)
    (rule:forall i, (i<j)%nat -> v (S i)=2*r (S i)-v i) :
    2*r j-1<=v j /\ v j<=1 /\ ((0<j)%nat -> Rabs (v j)<1).
Proof.
  induction j as [|j ih].
  - rewrite v0, r0. repeat split; try lra; lia.
  - specialize (ih (fun i hi => down i ltac:(lia)) (fun i hi => rule i ltac:(lia))).
    specialize (down j ltac:(lia)). rewrite rule by lia.
    unfold Rabs. destruct Rcase_abs; repeat split; try lra; intros; lra.
Qed.

Lemma cs_product (p:nat->R) (j:nat) (m:R) (hm:0<m) (p0:p O=1)
    (step:forall i, (i<j)%nat ->
       p (S i)*(m+INR (S i))=p i*(m-INR (S i)+1))
    (inside:INR j<=m) :
    m*(1-p j)<=INR j^2.
Proof.
  induction j as [|j ih].
  - rewrite p0. simpl. lra.
  - assert (id:INR (S j)=INR j+1) by apply S_INR.
    specialize (ih (fun i hi => step i ltac:(lia)) ltac:(lra)).
    specialize (step j ltac:(lia)).
    pose proof (pos_INR j).
    rewrite id in *.
    assert (q:(m-INR j)*(INR j^2-m*(1-p j))>=0) by
      (apply Rle_ge; apply Rmult_le_pos; lra).
    apply Rmult_le_reg_l with (m+INR j+1); [lra|].
    pose proof (f_equal (Rmult m) step). nra.
Qed.

Lemma cs_div_le (x y z:R) : 0<y -> x<=z*y -> x/y<=z.
Proof.
  intros. apply Rmult_le_reg_r with y; [assumption|].
  replace (x/y*y) with x by (field; lra). assumption.
Qed.

Lemma cs_lt_div (x y z:R) : 0<y -> z*y<x -> z<x/y.
Proof.
  intros. apply Rmult_lt_reg_r with y; [assumption|].
  replace (x/y*y) with x by (field; lra). assumption.
Qed.

(** Note: For half-degree $m$ at least $64h^2$ with $h$ at least one, a normalized response at $2h$ of at least $7/8$ in magnitude gives a larger Runge charge there than at any index from zero through $h$ with response of magnitude at most one. *)
Theorem cut_away (h m i v w:R) (hh:1<=h) (hm:64*h^2<=m)
     (hi:0<=i<=h) (big:7/8<=Rabs v) (small:Rabs w<=1) :
  Rabs w*(2*i+1)/((1+25*i^2/m^2)*(1+25*(i+1)^2/m^2))
   < Rabs v*(4*h+1)/((1+25*(2*h)^2/m^2)*(1+25*(2*h+1)^2/m^2)).
Proof.
  assert (mh:64*h<=m) by nra.
  assert (m0:0<m) by lra.
  assert (mp:0<m^2) by (apply pow_lt; assumption).
  assert (ga:forall x, 0<=x<=2*h+1 -> 1<=1+25*x^2/m^2<=17/16).
  { intros x hx. assert (0<=25*x^2/m^2<=1/16).
    { split.
      - unfold Rdiv. apply Rmult_le_pos; [nra|apply Rlt_le, Rinv_0_lt_compat; lra].
      - apply cs_div_le; [lra|].
        pose proof (Rmult_le_pos (m-20*x) (m+20*x) ltac:(lra) ltac:(lra)). nra. }
    lra. }
  pose proof (ga i ltac:(lra)).
  pose proof (ga (i+1) ltac:(lra)).
  pose proof (ga (2*h) ltac:(lra)).
  pose proof (ga (2*h+1) ltac:(lra)).
  apply Rle_lt_trans with (2*h+1).
  - apply cs_div_le; [apply Rmult_lt_0_compat; lra|].
    assert (1<=(1+25*i^2/m^2)*(1+25*(i+1)^2/m^2)) by nra.
    nra.
  - apply cs_lt_div; [apply Rmult_lt_0_compat; lra|].
    assert ((1+25*(2*h)^2/m^2)*(1+25*(2*h+1)^2/m^2)<=289/256) by nra.
    nra.
Qed.

Lemma cs_trial (r v p:nat->R) (j:nat) (m h:R)
    (r0:r O=1) (v0:v O=1) (p0:p O=1)
    (down:forall i, (i<j)%nat -> 0<r (S i)<r i)
    (rule:forall i, (i<j)%nat -> v (S i)=2*r (S i)-v i)
    (step:forall i, (i<j)%nat ->
       p (S i)*(m+INR (S i))=p i*(m-INR (S i)+1))
    (inflated:p j<=r j)
    (hh:1<=h) (trial:INR j=2*h) (hm:64*h^2<=m) :
    7/8<=Rabs (v j).
Proof.
  assert (inside:INR j<=m) by nra.
  assert (mp:0<m) by lra.
  pose proof (cs_product p j m mp p0 step inside).
  pose proof (cut_rates r v j r0 v0 down rule) as [a _].
  assert (15/16<=p j).
  { apply Rmult_le_reg_l with m; [assumption|]. rewrite trial in *. nra. }
  pose proof (Rle_abs (v j)). lra.
Qed.

(** Note: In the recurrence $v_i=2p_i d_i-v_{i-1}$ with $2p_i=t_i+t_{i-1}$, each step adds at most $t_{i-1}(d_i-d_{i-1})$ to the absolute discrepancy from $t_i d_i$ when $t_{i-1}$ is nonnegative and $d$ increases. *)
Theorem cut_remainder (v w p s t a b:R)
    (recurrence:w=2*p*b-v) (split:2*p=s+t) (pos:0<=s) (up:a<=b) :
    Rabs (w-t*b) <= Rabs (v-s*a)+s*(b-a).
Proof.
  replace (w-t*b) with (s*(b-a) + -(v-s*a)) by (rewrite recurrence, split; ring).
  eapply Rle_trans; [apply Rabs_triang|].
  rewrite Rabs_Ropp, (Rabs_right (s*(b-a))) by nra. lra.
Qed.

(** Note: If two scores at every trial are within $e$ of their respective comparison values, a winner can trail the better comparison value by at most $2e$. *)
Theorem cut_peak (u v x y e:R) (winner:v<=u)
    (first:Rabs (u-x)<=e) (other:Rabs (v-y)<=e) : y-x<=2*e.
Proof. unfold Rabs in *. repeat destruct Rcase_abs; lra. Qed.

(** Note: For $m$ at least nine, a normalized magnitude $b$ at the first neighbouring cut with $(m+1)b$ at least $m-1$ satisfies $3m^2 b>m^2+100$. Thus its charge beats the centre when their rises have ratio $3m^2/(m^2+100)$. *)
Theorem cut_after (m b:R) (late:9<=m) (price:m-1<=(m+1)*b) :
   m^2+100 < 3*m^2*b.
Proof.
  assert (low:4/5<=b).
  { apply Rmult_le_reg_l with (m+1); lra. }
  pose proof (Rmult_le_pos (m^2) (b-4/5) ltac:(nra) ltac:(lra)).
  nra.
Qed.
