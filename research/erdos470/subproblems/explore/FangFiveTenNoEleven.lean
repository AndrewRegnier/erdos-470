import FangIntegration
import FangFiveSupportPrefix
import FangFiveTenThirdThirteen

/-! A bounded support-ten completion with no factor eleven has third prime thirteen. -/

namespace OddWeirdSubproblems

theorem noPrimitiveWeird10Pow21_coprimeThree_ten_of_not_eleven_dvd {n : ℕ}
    (hn : n < 10 ^ 21) (ho : Odd n) (h3 : ¬ 3 ∣ n) (hc : n.primeFactors.card = 10)
    (hproper : ∀ d ∈ n.properDivisors, d.Deficient) (h11 : ¬ 11 ∣ n) :
    ¬ n.Weird := by
  intro hw
  apply hw.2
  have h5 : 5 ∣ n := (smallOddAbundant_has_three_or_five hn ho hw.1).resolve_left h3
  have hprime : (5 : ℕ).Prime := by decide
  have hfit : Slot.Fits ⟨5, 1, false⟩ (5, n.factorization 5) :=
    ⟨hprime, rfl, hprime.factorization_pos_of_dvd ho.pos.ne' h5, by simp⟩
  by_cases h7 : 7 ∣ n
  · by_cases h13 : 13 ∣ n
    · refine pseudoperfect_of_fangSupportPrefix
        (head := ⟨5, 1, false⟩) (ps := [7, 13]) fangFiveTenThirdThirteen_closed
        hn ho hw.1 hproper hfit (by decide) hc (by decide) ?_
      apply fangSupportPrefix_of_divisibility ho (by decide) (by decide)
      intro p hp hlt
      simp only [List.mem_cons, List.not_mem_nil, or_false] at hp
      rcases hp with rfl | rfl | rfl | rfl | rfl | rfl | rfl | rfl | rfl | rfl <;>
        norm_num at hlt <;> simp [h3, h5, h7, h11, h13]
    · have root : (⟨[⟨5, 1, false⟩, ⟨7, 1, false⟩], 15, 8⟩ : Box).ClosedBelow (10 ^ 21) :=
        closedBelow_of_closed (close_of_ranked_upper (by decide) ⟨7, rfl⟩ (by decide +kernel)) _
      refine pseudoperfect_of_fangSupportPrefix
        (head := ⟨5, 1, false⟩) (ps := [7]) root
        hn ho hw.1 hproper hfit (by decide) hc (by decide) ?_
      apply fangSupportPrefix_of_divisibility ho (by decide) (by decide)
      intro p hp hlt
      simp only [List.mem_cons, List.not_mem_nil, or_false] at hp
      rcases hp with rfl | rfl | rfl | rfl | rfl | rfl | rfl | rfl | rfl | rfl <;>
        norm_num at hlt <;> simp [h3, h5, h7, h11, h13]
  · have root : (⟨[⟨5, 1, false⟩], 9, 9⟩ : Box).ClosedBelow (10 ^ 21) :=
      closedBelow_of_closed (close_of_ranked_upper (by decide) ⟨4, rfl⟩ (by decide +kernel)) _
    refine pseudoperfect_of_fangSupportPrefix
      (head := ⟨5, 1, false⟩) (ps := []) root
      hn ho hw.1 hproper hfit (by decide) hc (by decide) ?_
    apply fangSupportPrefix_of_divisibility ho (by decide) (by decide)
    intro p hp hlt
    simp only [List.mem_cons, List.not_mem_nil, or_false] at hp
    rcases hp with rfl | rfl | rfl | rfl | rfl | rfl | rfl | rfl | rfl | rfl <;>
      norm_num at hlt <;> simp [h3, h5, h7]

#print axioms noPrimitiveWeird10Pow21_coprimeThree_ten_of_not_eleven_dvd

end OddWeirdSubproblems
