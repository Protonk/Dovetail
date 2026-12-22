"""Send one set of integer tables through both independent kernels."""
from pathlib import Path
import subprocess
import tempfile
from unittest import TestCase

from comparison_check import check
from scale_joint import ZERO, table, lift, tight_rows

ROOT = Path(__file__).resolve().parents[1]


def data(sign):
    p = table(sign)
    v = [9, 0, 9, 9 if sign > 0 else 0, 9 if sign < 0 else 0, 2, 0, 0]
    base = lift(p, ZERO, v)["base"]["vector"]
    marked = [p["rows"][i] for i in tight_rows(p, ZERO)]
    # Hypothetical minimum <= |x|, C = 1. Keep the original table separate.
    q = table(sign, loan=1)
    limit = -p["rows"][0][1]
    weights = [526] + [0]*(len(p["rows"])-2) + [limit, 1000*limit]
    check(q, {"weights": weights})
    assert q["rows"][:-1] == p["rows"]
    return dict(rows=p["rows"], z=ZERO, start=v, tight=marked, finish=base,
                extra=q["rows"][-1], weights=weights)


def literal(a, sep):
    if type(a) is int:
        return str(a)
    return "[" + sep.join(literal(x, sep) for x in a) + "]"


def clients(name, fields):
    lean, rocq = [f"namespace {name}"], [f"Module {name}."]
    for key, a in fields.items():
        tab = isinstance(a[0], list)
        lean.append(f"def {key} : {'Table' if tab else 'Row'} := {literal(a, ',')}")
        rocq.append(f"Definition {key} : {'list (list Z)' if tab else 'list Z'} := {literal(a, ';')}.")
    lean.append(f"""
theorem ok : Fits rows z := by unfold Fits; decide +kernel
example : active rows z = tight := by decide +kernel
example : Closes rows ↔ Closes tight := by
  rw [active_criterion (z := z) rfl ok, show active rows z = tight by decide +kernel]
example : Survivor rows finish := by
  have step : Survivor (active rows z) start := by unfold Survivor Fits; decide +kernel
  have eq : finish = add start (scale (copies rows start) z) := by decide +kernel
  rw [eq]
  exact lift_active rfl ok step
example : Exclusion (rows ++ [extra]) weights := by
  constructor
  · simp [rows, weights, Valid]
  · unfold Axis
    decide +kernel
end {name}""")
    rocq.append(f"""
Lemma ok : fits_at rows z.
Proof.
  assert (e : forallb (fun u => integer_dot u z <=? 0) rows = true) by reflexivity.
  rewrite forallb_forall in e. intros u hu. now apply Z.leb_le, e.
Qed.
Example kept : active_at rows z = tight. Proof. reflexivity. Qed.
Example criterion : closes rows <-> closes tight.
Proof. rewrite <-kept. exact (active_criterion rows z eq_refl ok). Qed.
Example live : survivor rows finish = true.
Proof. exact (lift_active rows z start eq_refl ok eq_refl). Qed.
Example priced : exclusion (rows ++ [extra]) weights = true. Proof. reflexivity. Qed.
End {name}.""")
    return "\n".join(lean), "\n".join(rocq)


class TwoKernels(TestCase):
    def test_same_integers(self):
        lean = ["import Dovetail.ActiveRows", "open Dovetail.ActiveRows"]
        rocq = ["From Stdlib Require Import List ZArith.",
                "From Dovetail Require Import Comparisons Scale ActiveRows.",
                "Import ListNotations. Open Scope Z_scope."]
        for name, sign in (("Positive", 1), ("Negative", -1)):
            l, r = clients(name, data(sign))
            lean.append(l)
            rocq.append(r)
            with self.assertRaises(ValueError):
                tight_rows(table(sign, loan=1), ZERO)
        subprocess.run(["lake", "build", "Dovetail.ActiveRows"], cwd=ROOT, check=True)
        subprocess.run(["lake", "env", "lean", "--stdin"], cwd=ROOT, check=True,
                       text=True, input="\n".join(lean))
        with tempfile.TemporaryDirectory() as path:
            work = Path(path)
            (work/"Dovetail").mkdir()
            libs = [f"Dovetail/{n}.v" for n in ("Comparisons", "Elimination", "Scale", "ActiveRows")]
            for lib in libs:
                (work/lib).write_bytes((ROOT/lib).read_bytes())
            (work/"Replay.v").write_text("\n".join(rocq))
            for source in (*libs, "Replay.v"):
                subprocess.run(["rocq", "compile", "-q", "-Q", "Dovetail", "Dovetail", source],
                               cwd=work, check=True)
