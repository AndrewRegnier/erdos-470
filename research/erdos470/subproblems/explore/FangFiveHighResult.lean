import FangIntegration
import FangHighSupport
import FangFiveFourteenPart011

namespace OddWeirdSubproblems

theorem noPrimitiveWeird10Pow21_coprimeThree_atLeastFourteen {n : ℕ}
    (hn : n < 10 ^ 21) (ho : Odd n) (h3 : ¬ 3 ∣ n)
    (hc : 14 ≤ n.primeFactors.card)
    (hproper : ∀ d ∈ n.properDivisors, d.Deficient) : ¬ n.Weird := by
  have hupper := coprimeThreeOddBelow10Pow21_primeFactors_card_le_fifteen hn ho h3
  by_cases h14 : n.primeFactors.card = 14
  · exact noPrimitiveWeird10Pow21_coprimeThree_of_root fangFiveFourteenRoot_closed
      hn ho h3 h14 hproper
  · exact noPrimitiveWeird10Pow21_coprimeThree_of_root fangFiveFifteenRoot_closed
      hn ho h3 (by omega) hproper

#print axioms noPrimitiveWeird10Pow21_coprimeThree_atLeastFourteen

end OddWeirdSubproblems
