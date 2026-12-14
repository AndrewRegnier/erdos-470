import FangThreeSixOnceNoFivePart000
import FangFiveSupportPrefix

/-! Apply the support-six certificate when three occurs once and five is absent. -/

namespace OddWeirdSubproblems

theorem noPrimitiveWeird10Pow21_threeOnce_six_of_not_five_dvd {n : ℕ}
    (hn : n < 10 ^ 21) (ho : Odd n) (h3 : 3 ∣ n) (hc : n.primeFactors.card = 6)
    (hproper : ∀ d ∈ n.properDivisors, d.Deficient)
    (he : n.factorization 3 = 1) (h5 : ¬ 5 ∣ n) : ¬ n.Weird := by
  intro hw
  apply hw.2
  have hfit : Slot.Fits ⟨3, 1, true⟩ (3, n.factorization 3) := by
    rw [he]
    unfold Slot.Fits
    decide
  refine pseudoperfect_of_fangSupportPrefix
    (head := ⟨3, 1, true⟩) (ps := []) fangThreeSixOnceNoFive_closed
    hn ho hw.1 hproper hfit (by decide) hc (by decide) ?_
  apply fangSupportPrefix_of_divisibility ho (by decide) (by decide)
  intro p hp hlt
  simp only [List.mem_cons, List.not_mem_nil, or_false] at hp
  rcases hp with rfl | rfl | rfl | rfl | rfl | rfl | rfl | rfl | rfl | rfl <;>
    norm_num at hlt <;> simp [h3, h5]

#print axioms noPrimitiveWeird10Pow21_threeOnce_six_of_not_five_dvd

end OddWeirdSubproblems
