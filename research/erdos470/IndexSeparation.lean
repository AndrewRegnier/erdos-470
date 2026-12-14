import SquarefreeAbundancy
import Mathlib.NumberTheory.FactorisationProperties
import Mathlib.Tactic.NormNum

namespace OddWeird

/-- The signed integer cross difference for distinct odd squarefree
integers has absolute value at least one. -/
theorem oddSquarefreeCrossDifference {m n : ℕ} (hm : Squarefree m) (hn : Squarefree n)
    (hmo : Odd m) (hno : Odd n) (hne : m ≠ n) :
    1 ≤ |((∑ d ∈ m.divisors, d : ℕ) : ℤ) * n - ((∑ d ∈ n.divisors, d : ℕ) : ℤ) * m| := by
  apply Int.one_le_abs
  intro h
  have he := sub_eq_zero.mp h
  apply hne (oddSquarefreeEqOfDivisorSumCrossMul hm hn hmo hno ?_)
  exact_mod_cast he

/-- The rational abundancy indices of distinct odd squarefree integers
are separated by at least the reciprocal of their product. -/
theorem oddSquarefreeAbundancyGap {m n : ℕ} (hm : Squarefree m) (hn : Squarefree n)
    (hmo : Odd m) (hno : Odd n) (hne : m ≠ n) :
    1 / ((m : ℚ) * n) ≤ |m.abundancyIndex - n.abundancyIndex| := by
  have hm' : 0 < (m : ℚ) := by exact_mod_cast Nat.pos_of_ne_zero hm.ne_zero
  have hn' : 0 < (n : ℚ) := by exact_mod_cast Nat.pos_of_ne_zero hn.ne_zero
  have hp : 0 < (m : ℚ) * n := mul_pos hm' hn'
  rw [Nat.abundancyIndex, Nat.abundancyIndex, div_sub_div _ _ hm'.ne' hn'.ne',
    abs_div, abs_of_pos hp]
  apply (div_le_div_iff_of_pos_right hp).mpr
  rw [mul_comm (m : ℚ)]
  exact_mod_cast oddSquarefreeCrossDifference hm hn hmo hno hne

/-- The reciprocal product gap in a multiplicative form without division. -/
theorem oddSquarefreeAbundancyGapMul {m n : ℕ} (hm : Squarefree m) (hn : Squarefree n)
    (hmo : Odd m) (hno : Odd n) (hne : m ≠ n) :
    1 ≤ |m.abundancyIndex - n.abundancyIndex| * ((m : ℚ) * n) := by
  have hm' : 0 < (m : ℚ) := by exact_mod_cast Nat.pos_of_ne_zero hm.ne_zero
  have hn' : 0 < (n : ℚ) := by exact_mod_cast Nat.pos_of_ne_zero hn.ne_zero
  exact (div_le_iff₀ (mul_pos hm' hn')).mp (oddSquarefreeAbundancyGap hm hn hmo hno hne)

/-- A common upper bound for the integers gives a uniform spacing
bound for their abundancy indices. -/
theorem oddSquarefreeAbundancyGapOfLe {m n M : ℕ} (hm : Squarefree m) (hn : Squarefree n)
    (hmo : Odd m) (hno : Odd n) (hne : m ≠ n) (hmM : m ≤ M) (hnM : n ≤ M) :
    1 / (M : ℚ)^2 ≤ |m.abundancyIndex - n.abundancyIndex| := by
  have hm' : 0 < (m : ℚ) := by exact_mod_cast Nat.pos_of_ne_zero hm.ne_zero
  have hn' : 0 < (n : ℚ) := by exact_mod_cast Nat.pos_of_ne_zero hn.ne_zero
  have hmul : (m : ℚ) * n ≤ (M : ℚ)^2 := by
    rw [pow_two]
    exact_mod_cast Nat.mul_le_mul hmM hnM
  exact (one_div_le_one_div_of_le (mul_pos hm' hn') hmul).trans
    (oddSquarefreeAbundancyGap hm hn hmo hno hne)

end OddWeird
