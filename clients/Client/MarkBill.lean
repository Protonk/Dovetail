import Dovetail.Commission

namespace Client.MarkBill

def rulers : List (List Nat) :=
  [[0,1,3,4,5,10,12,14,17], [0,1,3,8,10,12,13,14,17],
   [0,3,4,5,7,9,14,16,17], [0,3,5,7,12,13,14,16,17]]

def entry (z : List Nat) : Int × Int :=
  let hits := (List.range 14).filter (fun i =>
    [0,1,3,4].all (fun j => z.contains (i+j)) && !(z.contains (i+2)))
  let price := z.foldl (fun q x => min q (max x (17-x))) 17
  (Int.ofNat hits.length, Int.ofNat price)

def bill (t x : Int) := (t, x) ∈ rulers.map entry

theorem table : rulers.map entry = [(1,10), (0,9), (0,9), (1,10)] := by decide

theorem classes (t x : Int) :
    bill t x ↔ (t = 0 ∧ x = 9 ∨ t = 1 ∧ x = 10) := by
  simp only [bill, table, List.mem_cons, List.not_mem_nil, Prod.mk.injEq]
  grind

theorem extension (u v w d a b c f : Int)
    (h : u+v+w = d ∧ a+b+c = f ∧ d = f ∧ v = b) :
    u = a ↔ w = c := by omega

end Client.MarkBill
