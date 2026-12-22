import Std

/-! ActiveRows.v, independently in Lean. As in Rocq, trailing coordinates
are zero. Here we transport the weights themselves in both directions.
No theorem of alternatives is needed. -/
namespace Dovetail.ActiveRows

abbrev Row := List Int
abbrev Table := List Row

def dot : Row → Row → Int
  | a::u, b::v => a*b + dot u v
  | _, _ => 0

def add : Row → Row → Row
  | [], v => v
  | u, [] => u
  | a::u, b::v => (a+b)::add u v

def scale (k : Int) (u : Row) := u.map (k * ·)

def weighted : Table → Row → Row
  | u::m, k::w => add (scale k u) (weighted m w)
  | _, _ => []

def Valid : Table → Row → Prop
  | [], [] => True
  | _::m, k::w => 0 ≤ k ∧ Valid m w
  | _, _ => False

def Axis (u : Row) := 0 < u.headD 0 ∧ ∀ i ∈ u.tail, i = 0
def Exclusion (m : Table) (w : Row) := Valid m w ∧ Axis (weighted m w)
def Closes (m : Table) := ∃ w, Exclusion m w
def Fits (m : Table) (z : Row) := ∀ u ∈ m, dot u z ≤ 0
def Survivor (m : Table) (v : Row) := 0 < v.headD 0 ∧ Fits m v
def active (m : Table) (z : Row) := m.filter fun u => dot u z == 0

def Skips (z : Row) : Table → Row → Prop
  | [], [] => True
  | u::m, k::w => (dot u z < 0 → k = 0) ∧ Skips z m w
  | _, _ => False

theorem dot_add (u v x : Row) : dot (add u v) x = dot u x + dot v x := by
  induction u generalizing v x with
  | nil => simp [dot, add]
  | cons a u ih =>
    cases v <;> cases x <;> simp [dot, add, ih] <;> grind

theorem dot_scale (k : Int) (u x : Row) : dot (scale k u) x = k * dot u x := by
  unfold scale
  induction u generalizing x with
  | nil => simp [dot]
  | cons a u ih => cases x <;> simp [dot, ih] <;> grind

theorem dot_comm (u x : Row) : dot u x = dot x u := by
  induction u generalizing x with
  | nil => cases x <;> rfl
  | cons a u ih => cases x <;> simp [dot, ih, Int.mul_comm]

private theorem zero_iff (u : Row) : (∀ x, dot u x = 0) ↔ ∀ i ∈ u, i = 0 := by
  induction u with
  | nil => simp [dot]
  | cons a u ih =>
    rw [List.forall_mem_cons, ← ih]
    constructor
    · intro h
      have : a = 0 := by simpa [dot] using h [1]
      exact ⟨this, fun x => by simpa [dot] using h (0::x)⟩
    · rintro ⟨rfl, h⟩ x
      cases x <;> simp [dot, h]

theorem axis_iff (u : Row) :
    Axis u ↔ ∃ d : Int, 0 < d ∧ ∀ x : Row, dot u x = d * x.headD 0 := by
  cases u with
  | nil =>
    constructor
    · intro h
      simp [Axis] at h
    · rintro ⟨d, pos, h⟩
      have : 0 = d := by simpa [dot] using h [1]
      omega
  | cons a u =>
    change (0 < a ∧ ∀ i ∈ u, i = 0) ↔ _
    rw [← zero_iff]
    constructor
    · rintro ⟨pos, h⟩
      exact ⟨a, pos, fun x => by cases x <;> simp [dot, h]⟩
    · rintro ⟨d, pos, h⟩
      have : a = d := by simpa [dot] using h [1]
      exact ⟨by omega, fun x => by simpa [dot] using h (0::x)⟩

private theorem nonpos {m : Table} {z w : Row} (fits : Fits m z) (ok : Valid m w) :
    dot (weighted m w) z ≤ 0 := by
  induction m generalizing w with
  | nil => cases w <;> simp [weighted, dot]
  | cons u m ih =>
    cases w with
    | nil => contradiction
    | cons k w =>
      simp only [Valid] at ok
      have h := ih (w := w) (fun v hv => fits v (by simp [hv])) ok.2
      rw [weighted, dot_add, dot_scale]
      exact Int.add_nonpos (Int.mul_nonpos_of_nonneg_of_nonpos ok.1 (fits u (by simp))) h

private theorem restrict {m : Table} {z w : Row} (fits : Fits m z) (ok : Valid m w)
    (bill : dot (weighted m w) z = 0) :
    Skips z m w ∧ ∃ t, Valid (active m z) t ∧
      ∀ x, dot (weighted (active m z) t) x = dot (weighted m w) x := by
  induction m generalizing w with
  | nil =>
    cases w with
    | nil => exact ⟨trivial, [], trivial, fun _ => rfl⟩
    | cons => contradiction
  | cons u m ih =>
    cases w with
    | nil => contradiction
    | cons k w =>
      simp only [Valid] at ok
      have tail : Fits m z := fun v hv => fits v (by simp [hv])
      have le := fits u (by simp)
      have hn := nonpos tail ok.2
      have hk := ok.1
      rw [weighted, dot_add, dot_scale] at bill
      have product := Int.mul_nonpos_of_nonneg_of_nonpos hk le
      have skip : dot u z < 0 → k = 0 := by
        intro neg
        have := Int.mul_le_mul_of_nonneg_left (show dot u z ≤ -1 by omega) hk
        omega
      obtain ⟨sk, t, vt, eq⟩ := ih tail ok.2 (by omega)
      refine ⟨⟨skip, sk⟩, ?_⟩
      by_cases e : dot u z = 0
      · rw [show active (u::m) z = u::active m z by simp [active, e]]
        exact ⟨k::t, ⟨hk, vt⟩, fun x => by simp only [weighted, dot_add, eq]⟩
      · rw [show active (u::m) z = active m z by simp [active, e]]
        exact ⟨t, vt, fun x => by simp [eq, weighted, dot_add, dot_scale, skip (by omega)]⟩

private theorem extend (m : Table) (z t : Row) (ok : Valid (active m z) t) :
    ∃ w, Valid m w ∧ ∀ x, dot (weighted m w) x = dot (weighted (active m z) t) x := by
  induction m generalizing t with
  | nil => exact ⟨t, ok, fun _ => rfl⟩
  | cons u m ih =>
    by_cases e : dot u z = 0
    · rw [show active (u::m) z = u::active m z by simp [active, e]] at *
      cases t with
      | nil => contradiction
      | cons k t =>
        simp only [Valid] at ok
        obtain ⟨w, vw, eq⟩ := ih t ok.2
        exact ⟨k::w, ⟨ok.1, vw⟩, fun x => by simp only [weighted, dot_add, eq]⟩
    · rw [show active (u::m) z = active m z by simp [active, e]] at *
      obtain ⟨w, vw, eq⟩ := ih t ok
      exact ⟨0::w, ⟨by decide, vw⟩, fun x => by simp [weighted, dot_add, dot_scale, eq]⟩

theorem unused_if_strict {m : Table} {z w : Row} (zero : z.headD 0 = 0)
    (fits : Fits m z) (pass : Exclusion m w) : Skips z m w := by
  obtain ⟨_, _, h⟩ := (axis_iff _).mp pass.2
  exact (restrict fits pass.1 (by rw [h, zero, Int.mul_zero])).1

theorem active_criterion {m : Table} {z : Row} (zero : z.headD 0 = 0)
    (fits : Fits m z) : Closes m ↔ Closes (active m z) := by
  constructor
  · rintro ⟨w, ok, axis⟩
    obtain ⟨d, pos, h⟩ := (axis_iff _).mp axis
    obtain ⟨t, vt, eq⟩ := (restrict fits ok (by rw [h, zero, Int.mul_zero])).2
    exact ⟨t, vt, (axis_iff _).mpr ⟨d, pos, fun x => (eq x).trans (h x)⟩⟩
  · rintro ⟨t, ok, axis⟩
    obtain ⟨d, pos, h⟩ := (axis_iff _).mp axis
    obtain ⟨w, vw, eq⟩ := extend m z t ok
    exact ⟨w, vw, (axis_iff _).mpr ⟨d, pos, fun x => (eq x).trans (h x)⟩⟩

def copies : Table → Row → Int
  | [], _ => 0
  | u::m, v => max (dot u v) (copies m v)

theorem enough (m : Table) (v : Row) :
    0 ≤ copies m v ∧ ∀ u ∈ m, dot u v ≤ copies m v := by
  induction m with
  | nil => simp [copies]
  | cons a m ih =>
    simp only [copies, List.forall_mem_cons, Int.max_def]
    split <;> grind

theorem lift_active {m : Table} {z v : Row} (zero : z.headD 0 = 0)
    (fits : Fits m z) (live : Survivor (active m z) v) :
    Survivor m (add v (scale (copies m v) z)) := by
  constructor
  · have pos := live.1
    cases v <;> cases z <;> simp_all [add, scale]
  · intro u hu
    have hz := fits u hu
    have h := enough m v
    have hi := h.2 u hu
    rw [dot_comm, dot_add, dot_scale, dot_comm v, dot_comm z]
    by_cases e : dot u z = 0
    · rw [e, Int.mul_zero]
      have := live.2 u (by simp [active, e, hu])
      omega
    · have := Int.mul_le_mul_of_nonneg_left (show dot u z ≤ -1 by omega) h.1
      omega

theorem precision_unused {m : Table} {h : Int} {t : Row} (d : Int) (pos : 0 < h)
    (fits : Fits m (0::h::t)) : Closes ([d,-1]::m) ↔ Closes m := by
  have strict : dot [d,-1] (0::h::t) < 0 := by simp [dot, pos]
  have ok : Fits ([d,-1]::m) (0::h::t) := by
    intro u hu
    rcases List.mem_cons.mp hu with rfl | mem
    · exact Int.le_of_lt strict
    · exact fits u mem
  rw [active_criterion rfl ok, active_criterion rfl fits]
  simp [active, Int.ne_of_lt strict]

end Dovetail.ActiveRows
