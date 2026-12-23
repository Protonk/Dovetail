(** The sole bridge to the analytic construction of the natural logarithm.
    Keep its classical dependencies out of the rotation theorems. *)
From Stdlib Require Import Reals.
From Dovetail Require Import Seam.

Theorem seam_natural_log : seam_log ln.
Proof.
  split; [exact ln_1|].
  split; [exact ln_increasing|exact ln_pow].
Qed.

Check (seam_clock ln seam_natural_log).
Check (seam_no_wrap ln seam_natural_log).
Check (seam_named ln seam_natural_log).
Check (seam_calendar ln seam_natural_log).
