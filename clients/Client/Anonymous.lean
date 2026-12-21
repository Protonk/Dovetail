import Dovetail.Anonymous
import Client.JointMoves

namespace Client.Anonymous
open Dovetail.Anonymous Client.JointMoves

-- False means 47 for the writer and R for the instruction.
abbrev Play := Case × Bool
abbrev Record := Bool × Bool × Bool
def turn (x : Play) := x.1.2
def writer (x : Play) := x.2
def at47 (x : Play) := left x.1.1
def at233 (x : Play) := right x.1.1
def at13 (x : Play) := x.1.1.2.2.1
def entry (x : Play) := if writer x then at233 x else at47 x
def see (x : Play) : Record := (entry x, (card (bits 0, bits 0) x.1).2.2)

-- A start for either writer and either instruction on each public record.
def make (v : Record) (e p : Bool) : Play :=
  let (m,s,r) := v
  let c := s ^^ r ^^ e
  let a := if p then m ^^ c else m
  (((a,s ^^ a ^^ c,c,false), e), p)

theorem realize : ∀ m s r e p, see (make (m,s,r) e p) = (m,s,r) := by decide

theorem unnamed (message : Play → Bool) (wins : Settles see message turn)
    (x : Play) (p : Bool) :
    ∃ y, see y = see x ∧ message y = message x ∧ turn y = turn x ∧ writer y = p := by
  apply all_writers _ wins x p
  intro t e w
  exact ⟨make (see t) e w, realize _ _ _ _ _, rfl, rfl⟩

-- Through 8 both comparisons at 47 and 13 are available. Give a single
-- reply naming every comparison through 4 which could have supplied m.
inductive Reply where
  | both | only47 | only233
  deriving DecidableEq

def reply (x : Play) : Reply :=
  if at13 x then (if entry x == at47 x then .only47 else .only233) else .both

def decode (v : Record) (a : Reply) := v.2.1 ^^ v.2.2 ^^ (a != .both)

theorem three (x : Play) : decode (see x) (reply x) = turn x ∧
    (reply x = .both ↔ at47 x = at233 x) ∧
    (at47 x ≠ at233 x → reply x = if writer x then .only233 else .only47) := by
  rcases x with ⟨⟨⟨a,b,c,d⟩,e⟩,p⟩
  revert a b c d e p
  decide

-- The writer may be chosen as a function of the start. The second
-- report is the surviving 47 comparison. Test the chosen entry itself.
def first (choose : W → Bool) (w : W) :=
  if choose w then right w else left w
def archive (choose : W → Bool) (x : Case) : Record :=
  (first choose x.1, (card (bits 0, bits 0) x).2.2)

private theorem rival : ∀ a b d p : Bool,
    let w := (a,b,true,d)
    let v := (a,!b,false,d)
    (if p then right v else left v) = left w ∧
    (card (bits 0, bits 0) (w,false)).2.2 =
      (card (bits 0, bits 0) (v,true)).2.2 := by decide

/-- A successful archive must contain exactly the 233 bit. -/
theorem owes (choose : W → Bool) :
    Settles (archive choose) (fun x => left x.1) Prod.snd ↔
      ∀ w, first choose w = right w := by
  constructor
  · intro wins w
    by_cases h : first choose w = right w
    · exact h
    have old : first choose w = left w := by
      unfold first at *
      split <;> simp_all
    obtain ⟨a,b,c,d⟩ := w
    cases c
    · simpa [right, left] using old
    · let v : W := (a,!b,false,d)
      have pair := rival a b d (choose v)
      have same : archive choose ((a,b,true,d),false) = archive choose (v,true) :=
        Prod.ext (old.trans pair.1.symm) pair.2
      exact absurd (wins _ _ same rfl) (by decide : false ≠ true)
  · intro keep x y same a
    have b : first choose x.1 = first choose y.1 := congrArg Prod.fst same
    rw [keep, keep] at b
    have tail := congrArg Prod.snd same
    have all : card (bits 0,bits 0) x = card (bits 0,bits 0) y := by
      refine Prod.ext ?_ (Prod.ext ?_ tail)
      · exact congrArg (fun t => t ^^ left (bits 0)) a
      · exact congrArg (fun t => t ^^ right (bits 0)) b
    exact (law (bits 0,bits 0) x).trans
      ((congrArg (fun v => total v ^^ change (bits 0,bits 0)) all).trans
        (law (bits 0,bits 0) y).symm)

end Client.Anonymous
