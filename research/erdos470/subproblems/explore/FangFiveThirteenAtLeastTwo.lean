import FangFiveThirteenAt2Part008
import FangFiveThirteenRaised

/-! Combine the two checked support-thirteen sectors with exponent at least two at five. -/

namespace OddWeirdSubproblems

theorem fangFiveThirteenAtLeastTwo_closed :
    (⟨[⟨5, 2, false⟩], 7, 12⟩ : Box).ClosedBelow (10 ^ 21) := by
  apply closeBelow_split_slot (i := 0) (s := ⟨5, 2, false⟩) rfl rfl
  · exact fangFiveThirteenAt2_closed
  · exact fangFiveThirteenAtLeastThree_closed

/-- The support-thirteen sector starting at five with exponent at least two. -/
theorem noPrimitiveWeird10Pow21_coprimeThree_thirteen_of_factorization_five_ge_two
    {n : ℕ} (hn : n < 10 ^ 21) (ho : Odd n) (h3 : ¬ 3 ∣ n)
    (hc : n.primeFactors.card = 13) (hproper : ∀ d ∈ n.properDivisors, d.Deficient)
    (hfive : 2 ≤ n.factorization 5) : ¬ n.Weird :=
  noPrimitiveWeird10Pow21_coprimeThree_of_exponentRoot fangFiveThirteenAtLeastTwo_closed
    hn ho h3 hc hproper hfive (by simp)

#print axioms noPrimitiveWeird10Pow21_coprimeThree_thirteen_of_factorization_five_ge_two

end OddWeirdSubproblems
