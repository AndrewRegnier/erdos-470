import ExactNineFive
import FangAnchorResult
import PrimitiveDivisor
import Mathlib.Data.Nat.Squarefree

/-! A primitive weird divisor preserves prime support at the six-prime lower bound.
Combined with the checked primitive exclusion at 1155, this excludes its odd weird
multiples with six distinct prime factors. -/

namespace OddWeirdSubproblems

/-- At the six-prime lower bound, a primitive weird divisor of an odd weird
number has the same prime support as the original number. -/
theorem primitiveWeirdDivisor_samePrimeFactors_of_odd_card_le_six
    {n : ℕ} (ho : Odd n) (hw : n.Weird) (hc : n.primeFactors.card ≤ 6) :
    ∃ d : ℕ, d ∣ n ∧ Odd d ∧ d.Weird ∧
      (∀ k ∈ d.properDivisors, k.Deficient) ∧
      d.primeFactors = n.primeFactors := by
  obtain ⟨d, hd, hdw, hproper⟩ := primitiveWeirdDivisor hw
  have hdo : Odd d := ho.of_dvd_nat hd
  have hdcard : 6 ≤ d.primeFactors.card := oddWeird_primeFactors_card_ge_six d hdo hdw
  refine ⟨d, hd, hdo, hdw, hproper, ?_⟩
  exact Finset.eq_of_subset_of_card_le (Nat.primeFactors_mono hd hw.1.pos.ne')
    (hc.trans hdcard)

/-- Squarefree divisibility is preserved when the prime support is preserved. -/
theorem squarefree_dvd_of_samePrimeFactors {m n d : ℕ} (hm : Squarefree m)
    (hd : d ≠ 0) (hmn : m ∣ n) (hn : n ≠ 0)
    (heq : d.primeFactors = n.primeFactors) : m ∣ d := by
  rw [← Nat.prod_primeFactors_of_squarefree hm, Nat.prod_primeFactors_dvd_iff hd, heq]
  exact Nat.primeFactors_mono hmn hn

/-- No odd weird number with exactly six distinct prime factors is divisible by
the squarefree integer 1155. -/
theorem noOddWeird_six_of_1155 {n : ℕ} (ho : Odd n) (hw : n.Weird)
    (hc : n.primeFactors.card = 6) (h : 1155 ∣ n) : False := by
  obtain ⟨d, _, hdo, hdw, hproper, heq⟩ :=
    primitiveWeirdDivisor_samePrimeFactors_of_odd_card_le_six ho hw hc.le
  have hsq : Squarefree (1155 : ℕ) := by decide +kernel
  have hanchor := squarefree_dvd_of_samePrimeFactors hsq hdw.1.pos.ne' h hw.1.pos.ne' heq
  exact noPrimitiveOddWeird_six_of_1155 hdo hdw hproper (by rw [heq, hc]) hanchor

#print axioms primitiveWeirdDivisor_samePrimeFactors_of_odd_card_le_six
#print axioms squarefree_dvd_of_samePrimeFactors
#print axioms noOddWeird_six_of_1155

end OddWeirdSubproblems
