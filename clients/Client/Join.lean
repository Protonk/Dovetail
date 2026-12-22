import Client.Halves
import Client.Fifth
import Client.Rulers

/-! The caller supplies the coordinates and the readings in one set of
units. The values of G on the recovered pair are the entries of a
symmetric form. The area hypotheses use its two nonnegative square roots. -/
namespace Client.Join
open Lean.Grind Dovetail.TwoReadings

theorem price {ι R : Type} [CommRing R] [LE R] [LT R] [Std.LawfulOrderLT R]
    [Std.IsLinearOrder R] [OrderedRing R] [DecidableLT R]
    (s t : Vector ι) (same : ∀ i, 2 ∣ (s i-t i)) (different : ∃ i j, s i*t j-s j*t i ≠ 0)
    (G : Vector ι → Vector ι → R) (K x l m r C : R)
    (data : l=K+x ∧ m=K ∧ r=K+x) :
    ∃ p q, Recovers s t p q ∧ Independent p q ∧
      ∀ A B : R, 0 ≤ A → 0 ≤ B → A^2 = G p p * G q q - G p q ^ 2 →
        B^2 = full (G p p) (G p q) (G q q) →
        (A ≤ C*magnitude x ↔ B ≤ 2*C*magnitude (l-2*m+r)) := by
  obtain ⟨p, q, h, ok⟩ := Halves.recover s t same different
  refine ⟨p, q, h, ok, ?_⟩
  intro A B pa pb a b
  have total : B^2 = 16*A^2 := by rw [a, b, expand, Rulers.determinant]
  have bend := (Fifth.readings _ _ _ _ _ data).2
  rw [Fifth.price A C _ x bend, Rulers.price A B _ ⟨pa, pb, total⟩]
  rw [show 2*C*magnitude (l-2*m+r) = 2*(C*magnitude (l-2*m+r)) by grind]

/-- In the exact formal setting of the published diagonal law, even
a shear law is unnecessary if we allow both inputs to vary. -/
theorem diagonal {ι R : Type} [Lean.Grind.CommRing R]
    (A : Vector ι → Vector ι → R)
    (law : ∀ s t p q, Recovers s t p q → A s t = 2*A p q)
    (accept : R → Prop) :
    (∃ s t, (∀ i, 2 ∣ (s i - t i : Int)) ∧ accept (A s t)) ↔
    ∃ p q, accept (2*A p q) := by
  constructor
  · rintro ⟨s,t,h,pay⟩
    obtain ⟨p,q,ok⟩ := Halves.halves s t h
    exact ⟨p,q,by rw [← law s t p q ok]; exact pay⟩
  · rintro ⟨p,q,pay⟩
    let s := fun i => p i + q i
    let t := fun i => p i - q i
    have h : Recovers s t p q := fun _ => ⟨rfl,rfl⟩
    exact ⟨s,t, fun i => (Halves.coordinate _ _).mp ⟨p i,q i,h i⟩,
       by rw [law s t p q h]; exact pay⟩

/-- Read the gap and the charge at separate centres. Neither affine
part nor the common stride magnitude has to be transmitted. -/
theorem synchronized {ι R : Type} [CommRing R] [LE R] [LT R] [Std.LawfulOrderLT R]
    [Std.IsLinearOrder R] [OrderedRing R] [DecidableLT R]
    (s t : Vector ι) (same : ∀ i, 2 ∣ (s i-t i)) (different : ∃ i j, s i*t j-s j*t i ≠ 0)
    (G : Vector ι → Vector ι → R) (K M x u H N v h k C : R)
    (common : h ≠ 0 ∧ h^2=k^2) :
    ∃ p q, Recovers s t p q ∧ Independent p q ∧
      ∀ A B : R, 0 ≤ A → 0 ≤ B → A^2 = G p p * G q q - G p q ^ 2 →
        B^2 = full (G p p) (G p q) (G q q) →
        (A ≤ C*magnitude x ↔
         Fifth.triple H N B v k ≤ 4*C*magnitude (Fifth.triple K M x u h)) := by
  obtain ⟨p, q, e, ok⟩ := Halves.recover s t same different
  refine ⟨p, q, e, ok, ?_⟩
  intro A B pa pb a b
  have total : B^2 = 16*A^2 := by rw [a, b, expand, Rulers.determinant]
  rw [Rulers.factor A B ⟨pa,pb,total⟩, Fifth.bend, Fifth.bend,
      Fifth.shared A C x (2*h^2*x) (2*k^2*A) h k ⟨common.1,common.2,rfl,rfl⟩]
  grind

/-- A is area on the half-height ruler. The two minima on the full
ruler differ even though the very same price comparison is used. -/
theorem thresholds {ι R : Type} [CommRing R] [LE R] [LT R] [Std.LawfulOrderLT R]
    [Std.IsLinearOrder R] [OrderedRing R]
    (A : Vector ι → Vector ι → R) (W y : R)
    (law : ∀ s t p q, Recovers s t p q → A s t = 2*A p q)
    (pos : 0 < W) (attained : ∃ p q, A p q = W)
    (least : ∀ p q, 0 < A p q → W ≤ A p q) :
    ((∃ s t, 0 < A s t ∧ 2*A s t ≤ y) ↔ 2*W ≤ y) ∧
    ((∃ s t, (∀ i, 2 ∣ (s i-t i)) ∧ 0 < A s t ∧ 2*A s t ≤ y) ↔ 4*W ≤ y) := by
  obtain ⟨p, q, h⟩ := attained
  constructor
  · constructor
    · rintro ⟨s, t, hs, hy⟩
      have := least s t hs
      grind
    · exact fun hy => ⟨p, q, by rw [h]; exact pos, by rw [h]; exact hy⟩
  · constructor
    · rintro ⟨s, t, same, hs, hy⟩
      obtain ⟨u, v, e⟩ := Halves.halves s t same
      rw [law s t u v e] at hs hy
      have := least u v (by grind)
      grind
    · intro hy
      let s := fun i => p i + q i
      let t := fun i => p i - q i
      have e := law s t p q (fun _ => ⟨rfl, rfl⟩)
      exact ⟨s, t, fun i => (Halves.coordinate _ _).mp ⟨p i, q i, rfl, rfl⟩,
        by rw [e, h]; grind, by rw [e, h]; grind⟩

end Client.Join
