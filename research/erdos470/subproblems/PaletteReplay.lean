import BoxPalette
import LiftedPoint

namespace OddWeirdSubproblems

private def paletteCertificate (b : Box) (tag : ℕ) (data : List ℕ) :
    Option ((ℕ × CentralCoverData) × List ℕ) :=
  if 1024 ≤ tag then do
    let (growth, rest) ← decodeRankDivisors b.minimum data
    pure ((tag - 1024, centralCoverFromGrowth b.minimum growth), rest)
  else some ((tag, buildCentralCover b.minimum), data)

private def verifyLiftedPalette (b : Box) (tag : ℕ) (input : List ℕ) : Option (Bool × List ℕ) := do
  let (slot, rest) ← readVarNat 64 input
  let (p, e) ← b.minimum[slot / 8]?
  let a := slot % 8
  let fs := (p, a) :: b.minimum.erase (p, e)
  let (data, tail) ← readCentralCover (decide (3072 ≤ tag)) fs rest
  if paletteLiftOk b (tag % 1024) p e a data then some (true, tail) else none

private theorem verifyLiftedPalette_sound {b : Box} {tag : ℕ} {input tail : List ℕ}
    (h : verifyLiftedPalette b tag input = some (true, tail)) : b.Closed := by
  unfold verifyLiftedPalette at h
  obtain ⟨⟨slot, rest⟩, _, h⟩ := Option.bind_eq_some_iff.mp h
  dsimp only at h
  obtain ⟨⟨p, e⟩, hslot, h⟩ := Option.bind_eq_some_iff.mp h
  dsimp only at h
  obtain ⟨⟨data, found⟩, _, h⟩ := Option.bind_eq_some_iff.mp h
  dsimp only at h
  split at h
  · exact paletteLiftOk_closes (List.mem_of_getElem? hslot) ‹_›
  · contradiction

def palettePruning : BranchPruning where
  verify b data := do
    let (gap, rest) ← readVarNat 64 data
    if gap = 0 then some (false, rest)
    else if 2048 ≤ gap then verifyLiftedPalette b gap rest
    else do
      let ((bound, cert), rest) ← paletteCertificate b gap rest
      if paletteWithOk b bound cert then some (true, rest) else none
  sound := by
    intro b data tail h
    obtain ⟨⟨gap, rest⟩, _, h⟩ := Option.bind_eq_some_iff.mp h
    dsimp only at h
    split at h
    · simp at h
    split at h
    · exact verifyLiftedPalette_sound h
    · obtain ⟨⟨⟨bound, cert⟩, rest⟩, _, h⟩ := Option.bind_eq_some_iff.mp h
      dsimp only at h
      split at h
      · exact paletteWithOk_closes ‹_›
      · contradiction

end OddWeirdSubproblems
