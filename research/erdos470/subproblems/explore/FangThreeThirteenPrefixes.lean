import FangFiveSupportPrefix
import FangThreeThirteenFortyFiveWithoutSeven
import FangThreeThirteenOneOhFive

/-! Two support-thirteen branches from the resumed bounded search at three. -/

namespace OddWeirdSubproblems

theorem noPrimitiveWeird10Pow21_thirteen_of_105_dvd {n : ℕ}
    (hn : n < 10 ^ 21) (ho : Odd n) (hc : n.primeFactors.card = 13)
    (hproper : ∀ d ∈ n.properDivisors, d.Deficient) (hd : 105 ∣ n) : ¬ n.Weird := by
  intro hw
  apply hw.2
  have h3 : 3 ∣ n := (by decide : 3 ∣ 105).trans hd
  have h5 : 5 ∣ n := (by decide : 5 ∣ 105).trans hd
  have h7 : 7 ∣ n := (by decide : 7 ∣ 105).trans hd
  have hprime : (3 : ℕ).Prime := by decide
  have he := hprime.factorization_pos_of_dvd ho.pos.ne' h3
  refine pseudoperfect_of_fangSupportPrefix
    (head := ⟨3, 1, false⟩) (ps := [5, 7]) fangThreeThirteenOneOhFive_closed
    hn ho hw.1 hproper ⟨hprime, rfl, he, by simp⟩ (by decide) hc (by decide) ?_
  apply fangSupportPrefix_of_divisibility ho (by decide) (by decide)
  intro p hp hlt
  simp only [List.mem_cons, List.not_mem_nil, or_false] at hp
  rcases hp with rfl | rfl | rfl | rfl | rfl | rfl | rfl | rfl | rfl | rfl <;>
    norm_num at hlt <;> simp [h3, h5, h7]

theorem noPrimitiveWeird10Pow21_thirteen_of_45_dvd_of_not_seven_dvd {n : ℕ}
    (hn : n < 10 ^ 21) (ho : Odd n) (hc : n.primeFactors.card = 13)
    (hproper : ∀ d ∈ n.properDivisors, d.Deficient) (hd : 45 ∣ n) (h7 : ¬ 7 ∣ n) :
    ¬ n.Weird := by
  intro hw
  apply hw.2
  have h3 : 3 ∣ n := (by decide : 3 ∣ 45).trans hd
  have h5 : 5 ∣ n := (by decide : 5 ∣ 45).trans hd
  have hprime : (3 : ℕ).Prime := by decide
  have he := (hprime.pow_dvd_iff_le_factorization ho.pos.ne').mp
    ((by decide : 3 ^ 2 ∣ 45).trans hd)
  refine pseudoperfect_of_fangSupportPrefix
    (head := ⟨3, 2, false⟩) (ps := [5]) fangThreeThirteenFortyFiveWithoutSeven_closed
    hn ho hw.1 hproper ⟨hprime, rfl, he, by simp⟩ (by decide) hc (by decide) ?_
  apply fangSupportPrefix_of_divisibility ho (by decide) (by decide)
  intro p hp hlt
  simp only [List.mem_cons, List.not_mem_nil, or_false] at hp
  rcases hp with rfl | rfl | rfl | rfl | rfl | rfl | rfl | rfl | rfl | rfl <;>
    norm_num at hlt <;> simp [h3, h5, h7]

#print axioms noPrimitiveWeird10Pow21_thirteen_of_105_dvd
#print axioms noPrimitiveWeird10Pow21_thirteen_of_45_dvd_of_not_seven_dvd

end OddWeirdSubproblems
