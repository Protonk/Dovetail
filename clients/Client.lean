import Client.ExactJoin
import Client.Stop
import Client.SeamJoin
import Client.AgainJoin
import Client.NearJoin
import Client.Packet
import Client.Runge
import Client.CutString
import Client.CutJoin
import Client.Diary
import Client.Turnpike
import Client.FourSlips
import Client.ActiveRows
import Client.Join
import Client.Lantern
import Client.Completeness
import Client.Connections
import Client.Depth
import Client.Meeting
import Client.Diagonals
import Client.AfterReading
import Client.RoundOdd
import Client.SignRows
import Client.GramError
import Client.GramTests
import Client.ThirdDirection
import Client.Origin
import Client.CommonEstimate
import Client.VisibleDimension
import Client.ZeroEditor
import Client.LocalCosets
import Client.ResidualChord
import Client.UsingLocalSigns
import Client.UsingJointImage
import Client.Recovery
import Client.VanishingTests
import Client.Continuation
import Client.Exchange
import Client.PublicHints
import Client.JointMoves
import Client.Anonymous
import Client.Request
import Client.Interchange
import Client.Promises
import Dovetail.Reader
import Dovetail.Recognition
import Dovetail.Revision
import Dovetail.Signs
import Dovetail.Unsigned
open Dovetail Bound

theorem atStop (s : Reports) (a b t : Nat) (h : s.Sound a b)
    (e : s.B t = finite (s.A t)) (guard : a ≤ b) :
    a = s.A t ∧ b = s.A t := by
  obtain ⟨l, u⟩ := s.meeting h t e
  exact ⟨Nat.le_antisymm (Nat.le_trans guard l) u,
    Nat.le_antisymm l (Nat.le_trans u guard)⟩

-- A single early equality can hide a strict gap in the true values.
def late : Reports := ⟨fun t => if t = 0 then 0 else 1, fun _ => finite 0⟩

theorem lateChange : late.Agrees 0 ∧ ¬ late.FixedFrom 0 := by
  refine ⟨rfl, fun done => ?_⟩
  have bad : (1 : Nat) = 0 := (done 1 (Nat.zero_le _)).1
  contradiction

-- Exactly the inequalities in Stein's file, with a hypothetical additional bound.
theorem oneShort (a b : Nat) (points : 4 ≤ a) (orders : b = 2 ∨ b = 4)
    (extra : (a : Int) - b ≤ 1) : b = 4 ∧ (a = 4 ∨ a = 5) := by
  omega

-- The equation and the two arithmetic constructions are supplied by the caller.
theorem allInputs {E : Type} (logs : E → Reports) (rank order : E → Nat)
    (sound : ∀ e, (logs e).Sound (rank e) (order e))
    (keep : ∀ e, (logs e).Accumulates)
    (attain : ∀ e, (logs e).Attains (rank e) (order e)) :
    (∀ e, rank e = order e) ↔
    ∀ e, ∃ t, (logs e).Agrees t ∧ (logs e).FixedFrom t := by
  exact forall_congr' fun e => (logs e).equal_iff (sound e) (keep e) (attain e)

theorem hidden : late.B 0 = finite (late.A 0) ∧ late.A 1 > 0 ∧ late.Sound 1 0 := by
  refine ⟨rfl, by decide, fun t => ⟨?_, Nat.le_refl 0⟩⟩
  change (if t = 0 then 0 else 1) ≤ 1
  split <;> decide

def short : Reports := ⟨fun _ => 2, fun _ => finite 1⟩

theorem bothShort : short.Sound 3 0 ∧ short.Close 3 0 ∧ ¬ short.Attains 3 0 := by
  refine ⟨fun _ => ⟨Nat.le_succ 2, Nat.zero_le 1⟩, ?_, ?_⟩
  · exact ⟨0, 1, 1, 1, rfl, by decide, by decide, Or.inr (Or.inl (by decide))⟩
  · rintro ⟨⟨t, e⟩, _⟩
    exact absurd (show 2 = 3 from e) (by decide)

namespace Mixed
open Dovetail.Reader

-- The two choices ask for the coefficient tuple modulo n+1 or cap at depth n+1.
-- Replies can be encoded as lists of naturals. See notes/delay.md for the input.
abbrev Query := Bool × Nat

theorem oneFoil {X : Type} (rank : X → Nat)
    (see : X → Query → List Nat) (target : X)
    (foils : ∀ n, ∃ x, rank x = 0 ∧ ∀ q : Query, q.2 ≤ n → see x q = see target q)
    (rules : List (Rule Query (List Nat)))
    (runs : ∀ next ∈ rules, Ends next (see target) [] true) :
    ∃ x, rank x = 0 ∧ ∀ next ∈ rules, Ends next (see x) [] true := by
  obtain ⟨qs, replay⟩ := jointUse rules runs
  obtain ⟨n, bound⟩ := ceiling Prod.snd qs
  obtain ⟨x, zero, agree⟩ := foils n
  exact ⟨x, zero, replay _ (fun q h => agree q (bound q h))⟩

theorem obstruction {X : Type} (rank : X → Nat)
    (see : X → Query → List Nat) (target : X)
    (foils : ∀ n, ∃ x, rank x = 0 ∧ ∀ q : Query, q.2 ≤ n → see x q = see target q)
    (next : Rule Query (List Nat))
    (sound : ∀ x, Ends next (see x) [] true → rank x > 0) :
    ¬ Ends next (see target) [] true := by
  intro run
  obtain ⟨x, zero, accept⟩ := oneFoil rank see target foils [next] (by simpa using run)
  exact Nat.ne_of_gt (sound x (accept next List.mem_cons_self)) zero

end Mixed

namespace Appointments
open Dovetail.Reader

-- A single named reader can witness a sufficient group at a bounded stage.
theorem named (i : Nat) : AtSomeStage (fun A => A i) :=
  fun _ _ cover _ hit => (cover i).mp hit

-- Require every sufficiently late appointment to be right, separately on each input.
def lateEnough : Standard Nat := fun A => ∃ k, ∀ i, k ≤ i → A i

theorem common (A B : Nat → Prop) (a : lateEnough A) (b : lateEnough B) :
    ∃ i, A i ∧ B i := by
  obtain ⟨k, u⟩ := a
  obtain ⟨j, v⟩ := b
  exact ⟨max k j, u _ (Nat.le_max_left _ _), v _ (Nat.le_max_right _ _)⟩

theorem noStage : ¬ AtSomeStage lateEnough := by
  intro stage
  obtain ⟨n, k, tail⟩ := stage (fun _ => True) (fun n i => i ≤ n)
    (fun i => ⟨fun _ => ⟨i, Nat.le_refl i⟩, fun _ => trivial⟩)
    (fun _ _ le _ h => Nat.le_trans h le) ⟨0, fun _ _ => trivial⟩
  have := tail (k+n+1) (by omega)
  omega

-- Appointment i asks at depth i+1. A positive reply says reference.
def consult (i : Nat) : Rule Nat Nat
  | [] => .ask (i+1)
  | (_, a) :: _ => .stop (decide (0 < a))

theorem settles :
    lateEnough (fun i => Ends (consult i) (fun _ => 2) [] true) ∧
    ∀ h : Nat, lateEnough (fun i =>
      Ends (consult i) (fun j => if j ≤ h then 2 else 0) [] false) := by
  refine ⟨⟨0, fun i _ => .step (q := i+1) rfl (.done rfl)⟩, fun h => ⟨h, ?_⟩⟩
  intro i hi
  exact .step (q := i+1) rfl (.done (by simp [consult, show ¬ i+1 ≤ h by omega]))

end Appointments

namespace Delayed
open Dovetail.Recognition

-- Input 0 has value zero. Input j > 0 has value g / 2^j. Charles
-- identifies j from day j onwards. At day n the box has radius g / 2^n.
def send (j i : Nat) := if j ≤ i then j else 0
def inside (j n : Nat) := j = 0 ∨ n ≤ j

theorem identifies {j k : Nat} (h : ∀ i, send j i = send k i) : j = k := by
  simpa [send, Nat.le_max_left, Nat.le_max_right] using h (max j k)

theorem noGap (n : Nat) : ¬ Gap send inside (· = 0) 0 id n := by
  intro gap
  have same : Through (send (n + 1)) (send 0) n := by
    intro i hi
    simp [send, show ¬ n + 1 ≤ i by omega]
  exact Nat.succ_ne_zero n (gap (n + 1) same (Or.inr (Nat.le_succ n)))

end Delayed

namespace CommonSigns
open Dovetail.Signs

-- The two sums on 12 and 13, with sign at 3 fixed positive.
-- Clear the denominator 6. Adding two copies of the second test
-- makes the old choice inadmissible at 13.
theorem reversal :
    pick ⟨6, 1⟩ = false ∧ pick ⟨-6, 3⟩ = true ∧ ¬ fits ⟨-6, 3⟩ (pick ⟨6, 1⟩) := by
  simp [pick, fits]

-- On 8 and 9 the positive cost is admissible, even though its opposite
-- would lower the score.
theorem spend : pick ⟨1, 1⟩ = true ∧ fits ⟨1, 1⟩ true ∧ fits ⟨1, 1⟩ false := by
  simp [pick, fits]

end CommonSigns

namespace LaterReports
open Dovetail.Unsigned

-- Give away even the second sign. Both earlier values still fit.
theorem two :
    next 16 (-10) = -40 ∧ next 0 10 = -40 ∧
    ∀ a b : Int, b.natAbs = 10 → next a b = -40 → a = 0 ∨ a = 16 := by
  refine ⟨rfl, rfl, ?_⟩
  unfold next
  omega

-- The additional report decides the old zero without any sign.
theorem three :
    next (-10) (-40) = 210 ∧ next 10 (-40) = 110 ∧
    recover 10 40 210 = 32000 ∧ recover 10 40 110 = 0 := by decide

end LaterReports
