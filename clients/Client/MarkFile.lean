import Dovetail.Commission

namespace Client.MarkFile

theorem centre (x : Int) :
    (x ≤ 9 ∧ 17-x ≤ 9) ↔ (x = 8 ∨ x = 9) := by omega

theorem largest (x y l m : Int)
    (h : 0 ≤ x ∧ x ≤ y ∧ y ≤ l ∧ y-x = m ∧ l-x ≤ m) :
    y = l ∧ x = l-m := by omega

end Client.MarkFile
