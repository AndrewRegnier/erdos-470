import OMAReductions.R_Erdos470_erdos_470_variants_odd_weird_10_pow_21_R1_H2_R1_H2_R1_H4_R1_H2_R1_H3_R1
import FangFiveSupportPrefix
import FangFiveThirteenOnce34Part1
import PrimeFloor

/-! Apply the support-thirteen certificate for the prefix ending in 29 and 31. -/

open OddWeirdSubproblems

theorem OMA.solution :
    OMA.R_Erdos470_erdos_470_variants_odd_weird_10_pow_21_R1_H2_R1_H2_R1_H4_R1_H2_R1_H3_R1.H4 := by
  intro n hn ho ha hp h3 hc he hdiv
  obtain ⟨d7, d11, d13, d17, nd19, d23, d29, d31⟩ := hdiv
  have d5 : 5 ∣ n := (smallOddAbundant_has_three_or_five hn ho ha).resolve_left h3
  have h5pos : 1 ≤ n.factorization 5 :=
    Nat.Prime.factorization_pos_of_dvd (by decide : Nat.Prime 5) ho.pos.ne' d5
  have h5 : n.factorization 5 = 1 := Nat.le_antisymm he h5pos
  refine pseudoperfect_of_fangFiveSupportPrefix (ps := [7, 11, 13, 17, 23, 29, 31])
    FangFiveThirteenOnce34Part1_closed hn ho ha hp h5 (by decide) hc (by decide) ?_
  apply fangFiveSupportPrefix_of_divisibility ho h3 (by decide) (by decide)
  intro p hp' _
  simp only [List.mem_cons, List.not_mem_nil, or_false] at hp'
  rcases hp' with rfl | rfl | rfl | rfl | rfl | rfl | rfl | rfl | rfl <;>
    simp [d5, d7, d11, d13, d17, nd19, d23, d29, d31]
