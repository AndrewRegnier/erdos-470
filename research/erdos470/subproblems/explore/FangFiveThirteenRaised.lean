import FangFiveThirteenAt3
import FangFiveThirteenAt4
import FangFiveThirteenAt5
import FangFiveThirteenAt6
import FangIntegration

namespace OddWeirdSubproblems

theorem fangFiveThirteenAtLeastThree_closed :
    (⟨[⟨5, 3, false⟩], 7, 12⟩ : Box).ClosedBelow (10 ^ 21) := by
  apply closeBelow_split_slot (i := 0) (s := ⟨5, 3, false⟩) rfl rfl
  · exact fangFiveThirteenAt3_closed
  apply closeBelow_split_slot (i := 0) (s := ⟨5, 4, false⟩) rfl rfl
  · exact fangFiveThirteenAt4_closed
  apply closeBelow_split_slot (i := 0) (s := ⟨5, 5, false⟩) rfl rfl
  · exact fangFiveThirteenAt5_closed
  · exact fangFiveThirteenAt6_closed

/-- The support-thirteen sector starting at five with exponent at least three. -/
theorem noPrimitiveWeird10Pow21_coprimeThree_thirteen_of_125_dvd {n : ℕ}
    (hn : n < 10 ^ 21) (ho : Odd n) (h3 : ¬ 3 ∣ n)
    (hc : n.primeFactors.card = 13)
    (hproper : ∀ d ∈ n.properDivisors, d.Deficient) (h125 : 125 ∣ n) : ¬ n.Weird :=
  noPrimitiveWeird10Pow21_coprimeThree_of_exponentRoot fangFiveThirteenAtLeastThree_closed
    hn ho h3 hc hproper ((by decide : (5 : ℕ).Prime).pow_dvd_iff_le_factorization ho.pos.ne' |>.mp h125)
    (by simp)

#print axioms noPrimitiveWeird10Pow21_coprimeThree_thirteen_of_125_dvd

end OddWeirdSubproblems
