import Client.Exchange
import Dovetail.PublicHints

namespace Client.PublicHints
open Dovetail.PublicHints Client.Exchange

-- Use the four local comparison rows supplied by the paper in the order
-- 613, 1193, 1321, 263. A translation is true and a reflection false.
def starts (t : Bool) :=
  (List.finRange 16).filter fun w => (marks w).2.2.2 == t

theorem eight : ∀ t, (starts t).length = 8 := by decide

theorem no_four {H : Type} [DecidableEq H] (give : List Bool → Fin 16 → Bool → H)
    (t : Bool) : ¬ Room give [] (starts t) 4 := by
  intro ok
  have h := capacity ok
  rw [eight] at h
  contradiction

def state (w : Fin 16) : List Bool → Fin 16
  | [] => w
  | c :: cs => if c then flip (state w cs) else state w cs

theorem change : ∀ w, marks (flip w) =
    ((marks w).1, (marks w).2.1, !(marks w).2.2.1, !(marks w).2.2.2) := by decide

theorem transport (w : Fin 16) (past : List Bool) :
    marks (state w past) =
      let (u,v,r,t) := marks w
      (u,v,carry r past,carry t past) := by
  induction past with
  | nil => rfl
  | cons c cs ih =>
    cases c <;> simp [state, carry, change, ih]

-- Before the first switch of ending, fix every previous solution. The
-- initial 263 bit determines the whole old 263 record by transport.
theorem prepared (past : List Bool) :
    Closes (fun w => ((marks w).2.2.2, (marks w).2.2.1))
      (fun w => (marks (state w past)).2.2.1) := by
  rw [criterion]
  intro x y same
  simp only [transport]
  exact congrArg (fun r => carry r past) (congrArg Prod.snd same)

theorem unprepared (past : List Bool) :
    ¬ Closes (fun w => (marks w).2.2.2)
      (fun w => (marks (state w past)).2.2.1) := by
  rw [criterion]
  intro h
  have eq := h 0 6 (by decide)
  clear h
  simp only [transport] at eq
  change carry false past = carry true past at eq
  induction past with
  | nil => contradiction
  | cons c cs ih =>
    cases c <;> simp [carry] at eq <;> exact ih eq

-- Adding the label P₂ + L negates every odd visit. On the disputed
-- return, changing the decision leaves the difference L instead.
theorem follow (w : Fin 16) (past : List Bool) :
    state (w ^^^ 15) past = (state w past ^^^ 15) := by
  have commute : ∀ z : Fin 16, flip (z ^^^ 15) = (flip z ^^^ 15) := by decide
  induction past with
  | nil => rfl
  | cons c cs ih => cases c <;> simp [state, ih, commute]

theorem opposite {V : Type} (see : Fin 16 → V)
    (unsigned : ∀ k, see (k ^^^ 13) = see k) (w : Fin 16)
    (past : List Bool) (c : Bool) :
    (marks (state (w ^^^ 15) past)).2.2.2 = (marks (state w past)).2.2.2 ∧
    see (state (w ^^^ 15) ((!c) :: past)) = see (state w (c :: past)) := by
  have same : ∀ z : Fin 16, (marks (z ^^^ 15)).2.2.2 = (marks z).2.2.2 := by decide
  have last : ∀ (z : Fin 16) (d : Bool),
      (if !d then flip (z ^^^ 15) else z ^^^ 15) =
        ((if d then flip z else z) ^^^ 13) := by decide
  constructor
  · rw [follow, same]
  · simp only [state, follow, last, unsigned]

def give (past : List Bool) (w : Fin 16) (_ : Bool) :=
  let m := marks (state w past)
  match past with
  | [] => m.1
  | [_] => m.2.1
  | _ => m.2.2.1

-- Work backwards from any three requested hints and the first two
-- decisions to one compatible departure, then check all four marks.
theorem fill : ∀ u v r t c d : Bool,
    let w := decode (u,v,r ^^ c ^^ d,t)
    (marks w).2.2.2 = t ∧ give [] w false = u ∧
      give [c] w false = v ∧ give [d,c] w false = r := by decide

theorem three (t : Bool) : Room give [] (starts t) 3 := by
  have ready (u v r c d e : Bool) :
      (((starts t).filter fun x => decide (give [] x c = u)).filter
        fun x => decide (give [c] x d = v)).filter
        (fun x => decide (give [d,c] x e = r)) ≠ [] := by
    have h := fill u v r t c d
    apply List.ne_nil_of_mem (a := decode (u,v,r ^^ c ^^ d,t))
    simp only [starts, List.mem_filter, List.mem_finRange, true_and,
      beq_iff_eq, decide_eq_true_eq]
    exact ⟨⟨⟨h.1, h.2.1⟩, h.2.2.1⟩, h.2.2.2⟩
  have step (u v c d : Bool) :
      Room give [d,c] (((starts t).filter fun x => decide (give [] x c = u)).filter
        fun x => decide (give [c] x d = v)) 1 := by
    rw [Room]
    exact ⟨false, true, by decide, fun e =>
      ⟨ready u v false c d e, ready u v true c d e⟩⟩
  have second (u c : Bool) :
      Room give [c] ((starts t).filter fun x => decide (give [] x c = u)) 2 := by
    rw [Room]
    exact ⟨false, true, by decide, fun d =>
      ⟨step u false c d, step u true c d⟩⟩
  rw [Room]
  exact ⟨false, true, by decide, fun c => ⟨second false c, second true c⟩⟩

end Client.PublicHints
