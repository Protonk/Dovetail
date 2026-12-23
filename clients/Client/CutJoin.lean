import Client.CutOrder
import Client.CutSum
import Client.CutScale

namespace Client.CutJoin

/-- Compare estimated magnitudes at the only two possible winners.
    Units are sixteenths. The true probe and the estimate are both 58. -/
theorem winner (a b c u v e : Int)
    (bag : (a=5 ∨ a=25 ∨ a=35) ∧ (b=5 ∨ b=25 ∨ b=35) ∧
      (c=5 ∨ c=25 ∨ c=35) ∧ a+b+c=65)
    (same : 15*(58+a)-5*(58+a+b)+(58+a+b+c) = 16*58)
    (precision : 2*e < 15 ∧ u-290 ≤ e ∧ 290-u ≤ e ∧ v-11*a ≤ e ∧ 11*a-v ≤ e) :
    4*b < 290 ∧ c < 290 ∧ (u < v ↔ a=35) ∧ (v < u ↔ a=25) := by
  have sum := CutSum.account 58 a b c
  have orders := (CutOrder.receipts a b c bag).mp (by omega)
  have left : v ≤ u → 11*a-290 ≤ 2*e := fun h =>
    CutScale.peak 290 (11*a) u v e ⟨h, precision.2.1, precision.2.2.2.2⟩
  have right : u ≤ v → 290-11*a ≤ 2*e := fun h =>
    CutScale.peak (11*a) 290 v u e ⟨h, precision.2.2.2.1, precision.2.2.1⟩
  have fine := precision.1
  clear sum bag same precision
  omega

end Client.CutJoin
