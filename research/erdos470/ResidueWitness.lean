import Excess
import Mathlib.Data.ZMod.Basic

namespace OddWeird

/-- For a missing-excess certificate only proper divisors up to the
excess need inspecting; a modular obstruction suffices. -/
theorem weirdOfMissingResidue {n e M : ℕ} (he : 0<e)
    (hs : ∑ i ∈ n.divisors, i = 2*n+e)
    (hgap : ∀ t ⊆ n.properDivisors.filter (· ≤ e),
      (∑ i ∈ t, (i : ZMod M)) ≠ (e : ZMod M)) : n.Weird := by
  apply weirdOfMissingExcess he hs
  intro t ht hsum
  apply hgap t
  · intro d hd
    exact Finset.mem_filter.mpr ⟨ht hd, hsum ▸
      Finset.single_le_sum (f := id) (fun _ _ => Nat.zero_le _) hd⟩
  · simpa only [Nat.cast_sum] using congrArg (fun k : ℕ => (k : ZMod M)) hsum

end OddWeird
