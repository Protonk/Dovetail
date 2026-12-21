import Client.Anonymous
import Dovetail.Request

namespace Client.Request
open Dovetail.Anonymous Dovetail.Request Client.JointMoves Client.Anonymous

-- As in Client.Anonymous, false selects 47, true selects 233.
def Works (choose : W → Bool) :=
  Settles (archive choose) (fun x => left x.1) Prod.snd

def Agree (w : W) := left w = right w
def asks47 (choose : W → Bool) (w : W) := !(choose w)

theorem valid {choose : W → Bool} (ok : Works choose) (w : W)
    (ask : asks47 choose w = true) : Agree w := by
  have eq := (owes choose).mp ok w
  have chosen : choose w = false := by simpa [asks47] using ask
  simpa [Agree, first, chosen] using eq

/-- On every positive request, if 47 has seen just A so far, the
request itself supplies the missing evidence. -/
theorem first_notice {choose : W → Bool} (ok : Works choose) {w : W}
    (ask : asks47 choose w = true) : Learns left (asks47 choose) Agree w := by
  apply (on_receipt (valid ok) ask).mpr
  -- Add label 6, preserving even the opening at 263.
  obtain ⟨a,b,c,d⟩ := w
  refine ⟨(a,!b,!c,d), rfl, ?_⟩
  have same := valid ok (a,b,c,d) ask
  cases a <;> cases c <;> simp_all [Agree, left, right]

/-- Select 47 exactly on agreement. -/
def selectWriter (w : W) := left w != right w

theorem works : Works selectWriter := by
  apply (owes selectWriter).mpr
  intro w
  have eq : ∀ a b : Bool, (if a != b then b else a) = b := by decide
  exact eq (left w) (right w)

/-- Same writer, same start, same request. Now open the review first. -/
theorem already {choose : W → Bool} (ok : Works choose) {w : W}
    (ask : asks47 choose w = true) :
    Knows (fun z => (left z, right z)) Agree w := by
  intro y eq
  exact (congrArg Prod.fst eq).trans
    ((valid ok w ask).trans (congrArg Prod.snd eq).symm)

-- With B as the only input to the selector, any positive choice
-- would also invite 47 at a disagreement.
theorem alone (issue : Bool → Bool) (ok : Works (fun w => issue (right w))) :
    ∀ b, issue b = true := by
  intro b
  have eq := (owes _).mp ok (!b,false,true,false)
  cases b <;> simp [first, left, right] at eq ⊢ <;> simp_all

-- Negative control. Publish the name too. Let 233 choose directly from B.
-- The name supplies B to the reader, whether or not the reviews agree.
theorem signed_call (x : Case) :
    let v := archive right x
    x.2 = (right x.1 ^^ left x.1 ^^ v.2.1 ^^ v.2.2) := by
  rcases x with ⟨⟨a,b,c,d⟩,e⟩
  revert a b c d e
  decide

theorem signed_request : asks47 right (bits 5) = true ∧ ¬ Agree (bits 5) := by
  unfold Agree
  decide

def SignedWorks (choose : W → Bool) :=
  Settles (archive choose) (fun x => (left x.1, choose x.1)) Prod.snd

def departure (w : W) := w.1 ^^ w.2.1 ^^ w.2.2.2

-- Choose the instruction that makes the mark on return zero.
private theorem zero_return (choose : W → Bool) (w : W) :
    archive choose (w, departure w) = (first choose w, total w, false) := by
  refine Prod.ext rfl (Prod.ext rfl ?_)
  change (departure w ^^ departure w) = false
  cases departure w <;> rfl

/-- Under every successful signed rule, 47 can recover B from the
request, A and the opening. The return mark need not be available. -/
theorem opening {choose : W → Bool} (ok : SignedWorks choose) {u v : W}
    (asked : choose u = false) (also : choose v = false)
    (a : left u = left v) (s : total u = total v) : right u = right v := by
  have equal : departure u = departure v :=
    ok (u, departure u) (v, departure v)
      (by rw [zero_return, zero_return]; simp [first, asked, also, a, s])
      (Prod.ext a (asked.trans also.symm))
  have row : ∀ w, right w = (left w ^^ total w ^^ departure w) := by
    rintro ⟨i,j,k,l⟩
    revert i j k l
    decide
  rw [row u, row v, a, s, equal]

/-- With only A and B as inputs to the rule, 47 can already recover B
on receipt. Realize both pairs with zero opening. -/
theorem two_inputs (rule : Bool → Bool → Bool)
    (ok : SignedWorks (fun w => rule (left w) (right w))) {a b c : Bool}
    (asked : rule a b = false) (also : rule a c = false) : b = c := by
  let w := fun t => (a,t,a ^^ t,false)
  have rows : ∀ t, right (w t) = t ∧ total (w t) = false := by
    cases a <;> decide +revert
  have same := opening (u := w b) (v := w c) ok
    (by simp only [left, (rows b).1]; exact asked)
    (by simp only [left, (rows c).1]; exact also)
    rfl ((rows b).2.trans (rows c).2.symm)
  exact (rows b).1.symm.trans (same.trans (rows c).1)

end Client.Request
