import Dovetail.Continuation

/-! Two file versions share the same public text. A signed copy records
the text, the version and a signature bit. -/
namespace Client.Files

open Dovetail.Continuation

abbrev Version := Nat × Bool
abbrev Copy := Version × Bool

def first : Version := (7, false)
def second : Version := (7, true)
def project (z : Copy) := z.1
def publicText (e : Version) := e.1

-- Fix the text now. The version can be chosen once the request is known.
def wants (version : Version) (z : Copy) := project z = version

example : after (publicText ∘ project) (wants first) (wants second) 7 :=
  ⟨⟨(first, true), rfl, rfl⟩, ⟨(second, true), rfl, rfl⟩⟩

example : ¬ before (publicText ∘ project) (wants first) (wants second) 7 := by
  rintro ⟨z, _, h, k⟩
  exact no_common_of_separated (p := project) Prod.snd
    (a := first) (b := second) (by decide) ⟨z, h, k⟩

-- Both copies have the requested text. Only one continues the first version.
example : publicText (project (second, true)) = publicText first ∧
    project (second, true) ≠ first := by decide

-- An ambiguous projection still suffices if the second request uses only text.
example : before (publicText ∘ project) (wants first) (fun z => z.1.1 = 7) 7 ↔
    after (publicText ∘ project) (wants first) (fun z => z.1.1 = 7) 7 :=
  before_iff_of_agreement fun _ _ hx _ _ => hx

end Client.Files
