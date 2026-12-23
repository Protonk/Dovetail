import Dovetail.Commission
import Client.NearSheet
import Client.NearIndex
import Client.NearScale
import Client.NearPins

namespace Client.NearJoin
open Lean.Grind
variable {R : Type} [CommRing R] [LE R] [LT R] [Std.LawfulOrderLT R]
    [Std.IsLinearOrder R] [OrderedRing R]

/-- Two allowances. The caller supplies the current distance certificate
    in index units, not a date inferred from an earlier winning cut. -/
theorem send (m j x s p u v n q b h S L Y : R)
    (radius : m*x=j ∧ s=1-2*x^2 ∧ u=m*(1-s))
    (goal : p=2 ∨ p=4)
    (dated : 0<m ∧ 12*(2*j^2-m*(p-1)) ≤ m ∧ 12*(m*(p-1)-2*j^2) ≤ m)
    (place : 8 ≤ n ∧ n^2*v=4*q ∧ 4*q-n^2*u ≤ 4 ∧ n^2*u-4*q ≤ 4)
    (paper : 27 ≤ b ∧ b ≤ 30 ∧ n*h=8 ∧ n^2*S=h^2+b^2 ∧ L=h^2+b^2)
    (stop : 16*Y=v^2*L) :
    (Y<81 ↔ p=2) ∧ (81<Y ↔ p=4) := by
  have r := NearSheet.ruler m j x s ⟨radius.1, radius.2.1⟩
  have e : m*u=2*j^2 := by rw [radius.2.2]; grind
  have measured := NearScale.scale m j p u ⟨dated.1,e,dated.2⟩
  have rounded := NearPins.rounding n q u v place
  have both := NearIndex.errors v u (p-1) ⟨rounded.1, rounded.2, measured⟩
  have lengths := NearPins.strip n b h S L ⟨by grind, paper⟩
  have prices := NearPins.bit v L Y ⟨lengths.2.2.2.1, lengths.2.2.2.2.1, stop⟩
  rcases goal with g | g
  · have := prices.1 (by grind)
    grind
  · have := prices.2 (by grind)
    grind

end Client.NearJoin
