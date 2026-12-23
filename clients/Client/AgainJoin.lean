import Client.AgainTen
import Client.AgainSignal
import Client.AgainDesk
import Client.AgainPins

namespace Client.AgainJoin

/-- After clearing the positive denominators, different labels can share
    a reading exactly when h ≤ e. The caller supplies the labelled station.
    Before contact every rival agrees. From contact give one distinct rival
    for pin 76 at the same station. -/
theorem window (d t h e : Int) (day : 1 ≤ d) (station : t=0 ∨ t=1)
    (scale : h=3*(2*d+1)*(d+8) ∧ e=12*(d+1)^2) :
    (d<5 → ∀ j k : Int,
      (88-12*j=88-12*k ∨ (88-12*j)+(88-12*k)=2*(88-6*t)) →
      ((1 ≤ j ↔ 1 ≤ k) ∨ h ≤ e) → j=k) ∧
    (5 ≤ d → ∃ k : Int, -4 ≤ k ∧ k ≤ 0 ∧ 76+(88-12*k)=2*(88-6*t) ∧ h ≤ e) := by
  have cut := AgainDesk.previous 4 5 d rfl
  have budget := AgainPins.separate d h e scale
  have sharp := AgainSignal.visit d day
  constructor
  · intro before j k same allowed
    exact AgainTen.side j k t ⟨station, (AgainPins.station j k t).mp same, by omega⟩
  · intro after
    have rival := AgainPins.rival t (t-1) ⟨station,rfl⟩
    exact ⟨t-1, by omega, rival.1, rival.2, by omega⟩

end Client.AgainJoin
