import Mathlib.NumberTheory.ArithmeticFunction.Misc
import Mathlib.Tactic.LinearCombination

namespace OddWeird

/-- The signed change in deficiency after adjoining a coprime prime power.
The geometric sum is empty when the exponent is zero. -/
theorem primePowerDeficiencyChange {m p a : ℕ} (hp : p.Prime) (hc : m.Coprime p) :
    (2 * ((m * p ^ a : ℕ) : ℤ) - ∑ d ∈ (m * p ^ a).divisors, (d : ℤ)) -
        (2 * (m : ℤ) - ∑ d ∈ m.divisors, (d : ℤ)) =
      ((2 * (m : ℤ) - ∑ d ∈ m.divisors, (d : ℤ)) * p - 2 * (m : ℤ)) *
        ∑ i ∈ Finset.range a, (p : ℤ) ^ i := by
  have hσ := (hc.pow_right a).sum_divisors_mul
  rw [Nat.sum_divisors_prime_pow hp] at hσ
  have hσℤ := congrArg (fun n : ℕ => (n : ℤ)) hσ
  push_cast at hσℤ
  push_cast
  rw [hσℤ, Finset.sum_range_succ]
  linear_combination -(2 * (m : ℤ) - ∑ d ∈ m.divisors, (d : ℤ)) * geom_sum_mul (p : ℤ) a

/-- The exponent-one divisor-sum ratio has numerator `p + 1` and denominator `p`. -/
theorem primeDivisorSumExact {p : ℕ} (hp : p.Prime) :
    (∑ d ∈ p.divisors, d) = p + 1 := by
  rw [← pow_one p, Nat.sum_divisors_prime_pow hp, geom_sum_two, pow_one]

/-- The divisor-sum ratio of `p ^ a` is bounded below by the ratio at any
smaller exponent `b` and above by `p / (p - 1)`, with denominators cleared. -/
theorem primePowerDivisorSumEnvelope {p a b : ℕ} (hp : p.Prime) (hab : b ≤ a) :
    p ^ a * (∑ d ∈ (p ^ b).divisors, d) ≤ p ^ b * (∑ d ∈ (p ^ a).divisors, d) ∧
      (p - 1) * (∑ d ∈ (p ^ a).divisors, d) < p * p ^ a := by
  simp only [Nat.sum_divisors_prime_pow hp]
  constructor
  · refine Nat.le_induction le_rfl (fun n _ ih => ?_) a hab
    rw [pow_succ' p n, geom_sum_succ (x := p) (n := n + 1), Nat.mul_add]
    calc
      p * p ^ n * _ = p * (p ^ n * _) := Nat.mul_assoc ..
      _ ≤ p * (p ^ b * _) := Nat.mul_le_mul_left p ih
      _ = p ^ b * (p * _) := by ac_rfl
      _ ≤ _ := Nat.le_add_right ..
  · have h := geom_sum_mul_add (p - 1) (a + 1)
    rw [Nat.sub_add_cancel hp.one_lt.le, pow_succ'] at h
    rw [Nat.mul_comm (p - 1)]
    omega

end OddWeird
