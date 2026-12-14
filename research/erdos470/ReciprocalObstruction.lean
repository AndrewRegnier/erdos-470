import Excess
import PrimitiveReduction

namespace OddWeird

/-- Weird inputs may have a pseudoperfect least common multiple. A
positive-density reciprocal-sum theorem alone cannot supply closure. -/
theorem weirdInputsPseudoperfectLcm :
    (70 : ℕ).Weird ∧ (836 : ℕ).Weird ∧ (Nat.lcm 70 836).Pseudoperfect := by
  refine ⟨Nat.weird_seventy, ?_, ?_⟩
  · apply weirdOfMissingExcess (by decide : 0 < 8)
    · decide
    intro t ht hsum
    have hsub : t ⊆ ({1,2,4} : Finset ℕ) := by
      intro d hd
      have hle : d ≤ 8 := hsum ▸ Finset.single_le_sum (f := id) (fun i _ => Nat.zero_le i) hd
      have hdiv := (Nat.mem_properDivisors.mp (ht hd)).1
      interval_cases d <;> first | decide | omega
    have hsmall := Finset.sum_le_sum_of_subset (f := id) hsub
    have : ∑ i ∈ ({1,2,4} : Finset ℕ), id i = 7 := by decide
    change ∑ i ∈ t, id i = 8 at hsum
    omega
  · have h28 : (28 : ℕ).Pseudoperfect :=
      ⟨by decide, {1,2,4,7,14}, by decide, by decide⟩
    exact (show Nat.lcm 70 836 = 28*1045 by decide) ▸ scalePseudoperfect h28 (by decide)

end OddWeird
