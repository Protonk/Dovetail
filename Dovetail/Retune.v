(** Integer recovery after rescaling the transported walk. *)
From Stdlib Require Import ZArith Lia.
Open Scope Z_scope.

Definition retune_code (eps eta : Z) := eta - 2*eps.
Definition retune_center (n k : Z) := 8*(n-133*k)+k.
Definition retune_decode (center : Z) := (center+2) mod 8 - 2.

(** Note: For every integer $n$ and movement coefficient $-2\le k\le1$, the centre $M=8(n-133k)+k$ recovers $k$ as $(M+2)\bmod8-2$. *)
Theorem retune_recover (n k : Z) (kb : -2 <= k <= 1) :
  retune_decode (retune_center n k) = k.
Proof.
  unfold retune_decode, retune_center.
  replace (8*(n-133*k)+k+2) with ((k+2)+(n-133*k)*8) by ring.
  rewrite Z.mod_add by lia.
  rewrite Z.mod_small by lia. lia.
Qed.

Lemma retune_code_range (eps eta : Z)
    (eb : 0 <= eps <= 1) (hb : 0 <= eta <= 1) :
  -2 <= retune_code eps eta <= 1.
Proof. unfold retune_code. lia. Qed.

(** Two centres $8(n-133k)+k$ and $8(m-133l)+l$ for coefficients from $-2$ through $1$ agree only when both the coefficients and the transports agree. *)
Theorem retune_unique (n m k l : Z)
    (kb : -2 <= k <= 1) (lb : -2 <= l <= 1)
    (same : retune_center n k = retune_center m l) : k = l /\ n = m.
Proof.
  pose proof (retune_recover n k kb) as hk.
  pose proof (retune_recover m l lb) as hl.
  rewrite same in hk. assert (k = l) by lia.
  subst l. unfold retune_center in same. lia.
Qed.

Definition retune_movements (center : Z) : Z * Z :=
  let k := retune_decode center in
  (if k <? 0 then 1 else 0, k mod 2).

(** Note: For bits $\epsilon,\eta\in\{0,1\}$ and any integer transport $n$, the centre for $k=\eta-2\epsilon$ recovers the ordered pair $(\epsilon,\eta)$ by the sign and parity of the decoded coefficient. *)
Theorem retune_movements_recover (n eps eta : Z)
    (eb : 0 <= eps <= 1) (hb : 0 <= eta <= 1) :
  retune_movements (retune_center n (retune_code eps eta)) = (eps, eta).
Proof.
  unfold retune_movements.
  rewrite retune_recover by (apply retune_code_range; assumption).
  assert (eps = 0 \/ eps = 1) as [e0|e1] by lia;
  assert (eta = 0 \/ eta = 1) as [h0|h1] by lia; subst; reflexivity.
Qed.

(** Note: If $q\ge4$ is an integer, then $M=q m+k$ recovers every coefficient $k$ from $-2$ through $1$ as $(M+2)\bmod q-2$. *)
Theorem retune_general_residue (q m k : Z) (large : 4 <= q)
    (kb : -2 <= k <= 1) : ((q*m+k+2) mod q)-2 = k.
Proof.
  replace (q*m+k+2) with ((k+2)+m*q) by ring.
  rewrite Z.mod_add by lia.
  rewrite Z.mod_small by lia. lia.
Qed.

Example retune_small_collision : 3*0+1 = 3*1+(-2).
Proof. reflexivity. Qed.

Definition phase_recovers (d : Z) :=
  forall m n k l, -2 <= k <= 1 -> -2 <= l <= 1 ->
    (d | 8*m+k-(8*n+l)) -> k = l.

(** If some multiple of the period is two modulo four, then
    codes zero and minus two can occupy the same phase. *)
Lemma phase_collision (d h : Z) (two : (d | 4*h+2)) :
    ~phase_recovers d.
Proof.
  intros safe. destruct two as [a eq].
  destruct (Z.Even_or_Odd h) as [[t even]|[t odd]].
  - assert (0 = -2).
    { apply (safe t 0); try lia. exists a. lia. }
    lia.
  - assert (-2 = 0).
    { apply (safe (t+1) 0); try lia. exists a. lia. }
    lia.
Qed.

(** Note: For any positive integer $d$, the residue of $8m+k$ modulo $d$ determines $k$ for every integer $m$ and $-2\le k\le1$ exactly when $4$ divides $d$. *)
Theorem turn_phase (d : Z) (pos : 0 < d) :
  phase_recovers d <-> (4 | d).
Proof.
  split.
  - intros safe. destruct (Z.Even_or_Odd d) as [[b even]|[b odd]].
    + destruct (Z.Even_or_Odd b) as [[a twice]|[a once]].
      * exists a. lia.
      * exfalso. apply (phase_collision d a); [exists 1; lia|assumption].
    + exfalso. apply (phase_collision d b); [exists 2; lia|assumption].
  - intros four m n k l kb lb same.
    destruct (Z.divide_trans 4 d _ four same) as [a eq]. lia.
Qed.

Definition phase_decode (j : Z) := (j+2) mod 4 - 2.

Lemma phase_at_turn (n k : Z) (kb : -2<=k<=1) :
    phase_decode (retune_center n k) = k.
Proof.
  unfold phase_decode, retune_center.
  replace (8*(n-133*k)+k+2) with ((k+2)+(2*(n-133*k))*4) by ring.
  rewrite Z.mod_add by lia. rewrite Z.mod_small by lia. lia.
Qed.
